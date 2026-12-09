"""Audit released CSV history reachable from a fixed METR main commit.

Clones source artifacts into ignored cache if needed; never executes source code.
Unpublished history, deleted refs and pre-release data are outside this audit.
"""
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".cache/metr-history"
REPOSITORY = "https://github.com/METR/Measuring-Early-2025-AI-on-Exp-OSS-Devs.git"
REV = "7ff2d7670235f531dff77eff58355bd77392f396"
EXPECTED = "1493fc46dc379b15d2c39273fa7a7ee98767ff0d90dea113f300d7338f165746"
CORE = ["dev_id", "issue_id", "predicted_time_no_ai", "ai_treatment",
        "initial_implementation_time", "post_review_implementation_time"]


def git(*args):
    return subprocess.check_output(["git", "-C", str(CACHE), *args])


def main():
    if not CACHE.exists():
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", REPOSITORY, str(CACHE)], check=True)
    if git("rev-parse", "--is-shallow-repository").strip() != b"false":
        raise ValueError("Full history required; shallow clone is insufficient")
    if hashlib.sha256(git("show", f"{REV}:data_complete.csv")).hexdigest() != EXPECTED:
        raise ValueError("Pinned CSV hash mismatch")
    commits = git("rev-list", "--reverse", REV).decode().splitlines()
    snapshots = []
    first_core = None
    for commit in commits:
        content = git("show", f"{commit}:data_complete.csv")
        reader = csv.DictReader(io.StringIO(content.decode()))
        rows = list(reader)
        core = [{key: row[key] for key in CORE} for row in rows]
        if first_core is None:
            first_core = core
        snapshots.append({
            "commit": commit,
            "committed_at": git("show", "-s", "--format=%cI", commit).decode().strip(),
            "subject": git("show", "-s", "--format=%s", commit).decode().strip(),
            "csv_sha256": hashlib.sha256(content).hexdigest(),
            "regression_sha256": hashlib.sha256(git("show", f"{commit}:regression.py")).hexdigest(),
            "columns": reader.fieldnames,
            "rows": len(rows),
            "missing_post_review_times": sum(row["post_review_implementation_time"] == "" for row in rows),
            "core_regression_columns_identical_to_first_release": core == first_core,
        })
    result = {
        "source_id": "S17", "repository": REPOSITORY, "pinned_tip": REV,
        "scope": "All ancestors of the pinned main tip, including that tip; not all historical/private/deleted refs",
        "snapshots": snapshots,
        "unique_csv_versions": len({r["csv_sha256"] for r in snapshots}),
        "unique_regression_versions": len({r["regression_sha256"] for r in snapshots}),
        "all_core_regression_columns_unchanged": all(r["core_regression_columns_identical_to_first_release"] for r in snapshots),
        "interpretation": "The visible main history does not reconcile the paper's 27 missing review times with 16 in released CSVs. No claim about unpublished/pre-release records.",
    }
    (ROOT / "results/metr-history-audit.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
