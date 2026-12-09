"""Audit published aggregate arithmetic, not the Copilot trial's raw data or CIs.

No participant-level observations are constructed. Conditional completion times
and joint task/survey completion fractions remain explicitly separate outcomes.
"""
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "sources/extractions/copilot-paper-v1.json"


def audit(extraction):
    claims = extraction["claims"]

    def value(name):
        return claims[name]["value"]

    treated = value("assigned_copilot")
    control = value("assigned_control")
    randomized = value("randomized_developers")
    joint_completed = value("completed_task_and_survey_per_group")
    for count in (treated, control, randomized, joint_completed):
        if type(count) is not int or count <= 0:
            raise ValueError("Participant counts must be positive integers")
    if treated + control != randomized or joint_completed > min(treated, control):
        raise ValueError("Inconsistent participant counts")

    ai_minutes = value("copilot_mean_minutes_among_completers")
    control_minutes = value("control_mean_minutes_among_completers")
    if not all(math.isfinite(x) and x > 0 for x in (ai_minutes, control_minutes)):
        raise ValueError("Completion-time means must be finite and positive")
    ratio = ai_minutes / control_minutes
    reduction = 100 * (1 - ratio)
    joint_difference = 100 * (joint_completed / treated - joint_completed / control)
    return {
        "source_id": extraction["source_id"],
        "scope": "Arithmetic from published rounded aggregates; not a participant-level reproduction",
        "conditional_completion_time": {
            "copilot_to_control_mean_ratio": ratio,
            "difference_minutes": ai_minutes - control_minutes,
            "relative_time_change_percent": 100 * (ratio - 1),
            "time_reduction_percent": reduction,
            "reported_reduction_percent": value("reported_time_reduction_percent"),
            "matches_reported_reduction_to_one_decimal": round(reduction, 1) == value("reported_time_reduction_percent"),
            "reported_reduction_ci95_percent_not_recomputed": value("reported_reduction_ci95_percent"),
            "reciprocal_mean_time_ratio": 1 / ratio,
            "reciprocal_interpretation": "A units illustration only: inverse ratio of group mean completion times, not observed throughput or an average individual speedup.",
        },
        "joint_task_and_survey_completion": {
            "copilot_fraction": joint_completed / treated,
            "control_fraction": joint_completed / control,
            "difference_percentage_points": joint_difference,
            "randomized_not_in_joint_completion_count": randomized - 2 * joint_completed,
            "qualification": "Do not label the remaining participants task failures: task-only success and survey nonresponse are not separated by these aggregate counts.",
        },
        "paper_reported_task_success": {
            "difference_percentage_points": value("reported_success_difference_percentage_points"),
            "ci95_percentage_points_not_recomputed": [100 * x for x in value("reported_success_difference_ci95_proportion")],
            "qualification": "Retained independently of the joint completion calculation; exact task-only counts and interval calculation were not recovered.",
        },
        "limits": "Conditioning on task completion can select different populations after randomization. No missing times imputed, no p-value or confidence interval recomputed, no pooled METR/Copilot effect estimated.",
    }


def main():
    result = audit(json.loads(INPUT.read_text()))
    result["extraction_sha256"] = hashlib.sha256(INPUT.read_bytes()).hexdigest()
    destination = ROOT / "results/copilot-summary-audit.json"
    destination.parent.mkdir(exist_ok=True)
    destination.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
