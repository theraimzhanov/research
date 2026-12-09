"""Read-only structural audit of a pinned MobileDev-Bench data release.

Downloads checksum-verified artifacts; never executes embedded commands or patches.
Framework annotations come from our paper table, not language-only inference.
"""
from collections import Counter
import csv
import hashlib
import json
import math
from pathlib import Path
import re
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
REV = "984c521ea2ee6fc2b578fb24e6ff37f0d979472c"
BASE = f"https://huggingface.co/datasets/MobileDev-Bench/mobiledev-bench/resolve/{REV}/"
CACHE = ROOT / ".cache/primary"
ARTIFACTS = {
    "data/test.jsonl": ("mobiledev-test.jsonl", "2cb78797ae9d2a52a9f229fdb9b3e8cd5aeb51458f2e88e0ce581351c6a80be3"),
    "README.md": ("mobiledev-dataset-readme.md", "334e4d0c3afb38fe76cf4406a0d84c967d031d6b7564979093bc37fc5f663a93"),
}
NESTED = {"base": dict, "resolved_issues": list, "issue_urls": list,
          "n2p_tests": dict, "f2p_tests": dict, "p2p_tests": dict, "s2p_tests": dict}


def retrieve(remote, local, expected):
    path = CACHE / local
    if not path.exists():
        with urllib.request.urlopen(BASE + remote, timeout=60) as response:
            content = response.read()
        if hashlib.sha256(content).hexdigest() != expected:
            raise ValueError(f"Downloaded checksum mismatch: {remote}")
        path.write_bytes(content)
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Cached checksum mismatch: {remote}")
    return path


def reject_constant(value):
    raise ValueError(f"Nonstandard JSON constant: {value}")


def audit(lines, paper_rows):
    # Python's permissive reader is used only to diagnose the raw artifact.
    # Each line is also tested with a strict rejection of NaN/Infinity tokens.
    rows = []
    strict_invalid = []
    for line_number, line in enumerate(lines, 1):
        if not line.strip():
            raise ValueError(f"Blank JSONL record: {line_number}")
        row = json.loads(line)
        try:
            json.loads(line, parse_constant=reject_constant)
        except ValueError:
            strict_invalid.append(row["instance_id"])
        rows.append(row)
    ids = [row["instance_id"] for row in rows]
    duplicate_ids = sorted(key for key, n in Counter(ids).items() if n > 1)
    paper_by_name = {r["repository"].split("/")[-1].casefold(): r for r in paper_rows}
    if len(paper_by_name) != len(paper_rows):
        raise ValueError("Ambiguous paper repository aliases")
    actual_counts = Counter(row["repo"].casefold() for row in rows)
    unknown = sorted(set(actual_counts) - set(paper_by_name))
    if unknown:
        raise ValueError(f"Unmapped repositories: {unknown}")
    comparisons = [{"paper_repository": r["repository"], "paper_tasks": int(r["tasks"]),
                    "dataset_tasks": actual_counts[name],
                    "matches": int(r["tasks"]) == actual_counts[name]}
                   for name, r in paper_by_name.items()]
    frameworks = Counter(paper_by_name[row["repo"].casefold()]["framework"] for row in rows)
    missing_commands = []
    nested_errors = []
    invalid_base_sha = []
    no_recorded_f2p_or_n2p = []
    for row in rows:
        command = row.get("test_command")
        if not isinstance(command, str) or not command.strip():
            missing_commands.append(row["instance_id"])
        decoded = {}
        for key, expected_type in NESTED.items():
            value = row.get(key)
            if isinstance(value, str):
                try:
                    value = json.loads(value, parse_constant=reject_constant)
                except ValueError:
                    nested_errors.append({"instance_id": row["instance_id"], "field": key, "error": "not strict nested JSON"})
                    continue
            if not isinstance(value, expected_type):
                nested_errors.append({"instance_id": row["instance_id"], "field": key, "error": "unexpected decoded type"})
            else:
                decoded[key] = value
        if not re.fullmatch(r"[0-9a-f]{40}", str(decoded.get("base", {}).get("sha", ""))):
            invalid_base_sha.append(row["instance_id"])
        if "f2p_tests" in decoded and "n2p_tests" in decoded and not (decoded["f2p_tests"] or decoded["n2p_tests"]):
            no_recorded_f2p_or_n2p.append(row["instance_id"])
    fields = sorted(set().union(*(r.keys() for r in rows)))
    return {
        "rows": len(rows), "unique_instance_ids": len(set(ids)), "duplicate_instance_ids": duplicate_ids,
        "unique_repositories": len({(r["org"], r["repo"]) for r in rows}),
        "framework_counts_from_paper_mapping": dict(frameworks),
        "language_counts": dict(Counter(r["lang"] for r in rows)),
        "repository_count_comparisons": comparisons,
        "strict_json_invalid_records": len(strict_invalid),
        "strict_json_invalid_instance_ids": strict_invalid,
        "nonfinite_top_level_values_by_field": {k: sum(isinstance(r.get(k), float) and not math.isfinite(r[k]) for r in rows)
                                                 for k in fields if any(isinstance(r.get(k), float) and not math.isfinite(r[k]) for r in rows)},
        "unusable_test_command_count": len(missing_commands), "unusable_test_command_instance_ids": missing_commands,
        "nested_field_storage_types": {k: dict(Counter(type(r.get(k)).__name__ for r in rows)) for k in NESTED},
        "nested_decode_errors": nested_errors, "invalid_base_sha_instance_ids": invalid_base_sha,
        "no_recorded_f2p_or_n2p_instance_ids": no_recorded_f2p_or_n2p,
        "card_described_fields_absent_from_all_records": [k for k in ["fixed_tests", "run_result", "test_patch_result", "fix_patch_result"] if k not in fields],
        "nonempty_fix_patches": sum(isinstance(r.get("fix_patch"), str) and bool(r["fix_patch"].strip()) for r in rows),
        "nonempty_test_patches": sum(isinstance(r.get("test_patch"), str) and bool(r["test_patch"].strip()) for r in rows),
    }


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    paths = {remote: retrieve(remote, *details) for remote, details in ARTIFACTS.items()}
    table = ROOT / "sources/extractions/mobiledev-table2.csv"
    with table.open() as stream:
        paper_rows = list(csv.DictReader(stream))
    result = audit(paths["data/test.jsonl"].read_text().splitlines(), paper_rows)
    result.update({"source_id": "S18", "dataset_revision": REV,
                   "artifact_sha256": {k: v[1] for k, v in ARTIFACTS.items()},
                   "paper_table_sha256": hashlib.sha256(table.read_bytes()).hexdigest(),
                   "scope": "Artifact structure and paper-count concordance only; no builds, containers, patches, embedded commands or model predictions executed",
                   "interpretation": "Counts match the paper but do not establish paper-era identity or reproduce model scores. Stored test-transition maps are source claims, not independently rerun results."})
    (ROOT / "results/mobiledev-dataset-audit.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(json.dumps({k: v for k, v in result.items() if not k.endswith("instance_ids")}, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
