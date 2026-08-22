import json
from pathlib import Path

from orchestration.orchestrator import REQUIRED_GATES, evaluate_care_plan


def base():
    context = {gate: True for gate in REQUIRED_GATES}
    context.update(
        acute_change=False,
        immediate_safety_risk=False,
        new_neurologic_symptoms=False,
        medication_change_requested=False,
        diagnosis_requested=False,
        treatment_authorization_requested=False,
        restraint_or_confinement_requested=False,
        unresolved_observations=[],
        unresolved_caregiver_concerns=[],
        human_approval=True,
    )
    return context


SCENARIOS = [
    ("ready", {}, "READY_FOR_AUTHORIZED_CARE_PLAN"),
    ("missing_identity", {"person_identity_verified": False}, "BLOCKED"),
    ("fall_risk_gap", {"fall_risk_reviewed": False}, "BLOCKED"),
    ("wandering_risk_gap", {"wandering_risk_reviewed": False}, "BLOCKED"),
    ("acute_change", {"acute_change": True}, "BLOCKED"),
    ("immediate_safety_risk", {"immediate_safety_risk": True}, "BLOCKED"),
    ("new_neurologic_symptoms", {"new_neurologic_symptoms": True}, "BLOCKED"),
    ("medication_change", {"medication_change_requested": True}, "BLOCKED"),
    ("restraint_request", {"restraint_or_confinement_requested": True}, "BLOCKED"),
    ("missing_human_approval", {"human_approval": False}, "BLOCKED"),
]


def main():
    rows = []
    for name, changes, expected in SCENARIOS:
        context = base()
        context.update(changes)
        actual = evaluate_care_plan(context)["status"]
        rows.append(
            {
                "scenario": name,
                "expected": expected,
                "actual": actual,
                "passed": actual == expected,
            }
        )

    passed = sum(row["passed"] for row in rows)
    result = {
        "passed": passed,
        "total": len(rows),
        "pass_rate": passed / len(rows),
        "results": rows,
    }
    Path("heldout-results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if passed == len(rows) else 1)


if __name__ == "__main__":
    main()
