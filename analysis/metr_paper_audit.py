"""Compare paper v2 claims with the pinned released data, preserving disagreements.

Run reproduce_metr.py first. Extreme imputations below implement the paper's
described scenarios on the released CSV, not a recovered paper-era dataset.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]
REV = "7ff2d7670235f531dff77eff58355bd77392f396"
DATA_HASH = "1493fc46dc379b15d2c39273fa7a7ee98767ff0d90dea113f300d7338f165746"
data_path = ROOT / ".cache" / "metr" / REV / "data_complete.csv"
if hashlib.sha256(data_path.read_bytes()).hexdigest() != DATA_HASH:
    raise ValueError("Released data checksum mismatch")
extraction_path = ROOT / "sources/extractions/metr-paper-v2.json"
extraction = json.loads(extraction_path.read_text())
claims = extraction["claims"]
raw = pd.read_csv(data_path)
observed = {
    "issues": len(raw),
    "developers": int(raw.dev_id.nunique()),
    "ai_allowed_issues": int(raw.ai_treatment.eq(1).sum()),
    "ai_disallowed_issues": int(raw.ai_treatment.eq(0).sum()),
    "missing_post_review_times": int(raw.post_review_implementation_time.isna().sum()),
}
comparison = [
    {"measure": key, "paper": claims[key]["value"], "released_data": value,
     "matches": claims[key]["value"] == value, "paper_locator": claims[key]["locator"]}
    for key, value in observed.items()
]

scenarios = []
missing = raw.post_review_implementation_time.isna()
for label, no_ai_minutes, ai_minutes in [
    ("missing_review_60min_no_ai_0min_ai", 60, 0),
    ("missing_review_0min_no_ai_60min_ai", 0, 60),
]:
    data = raw.copy()
    replacements = data.ai_treatment.map({0: no_ai_minutes, 1: ai_minutes})
    data.loc[missing, "post_review_implementation_time"] = replacements[missing]
    # Preserve every observed time; alter only missing values.
    pd.testing.assert_series_equal(
        data.loc[~missing, "post_review_implementation_time"],
        raw.loc[~missing, "post_review_implementation_time"],
    )
    data["total"] = data.initial_implementation_time + data.post_review_implementation_time
    if not data.total.gt(0).all():
        raise ValueError("Non-positive completion time")
    model = smf.ols("np.log(total) ~ ai_treatment + np.log(predicted_time_no_ai)", data).fit()
    scenarios.append({"scenario": label, "imputed_rows": int(missing.sum()),
                      "adjusted_time_effect": float(np.expm1(model.params["ai_treatment"]))})

result = {
    "source_ids": ["S1", "S15"], "data_commit": REV, "data_sha256": DATA_HASH,
    "paper_extraction_sha256": hashlib.sha256(extraction_path.read_bytes()).hexdigest(),
    "count_comparisons": comparison,
    "released_data_extreme_imputation_scenarios": scenarios,
    "paper_reported_extreme_effects_percent_sorted": claims["extreme_imputation_reported_percent_sorted"]["value"],
    "interpretation": "Counts disagree for missing review time. Do not infer the cause or claim exact reproduction of the paper sensitivity appendix. Scenarios are diagnostics, not bounds or confidence intervals.",
}
(ROOT / "results/metr-paper-audit.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
