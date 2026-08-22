from __future__ import annotations

from typing import Any


REQUIRED_SPECIALISTS = {
    "care_context",
    "routine_planning",
    "observation_review",
    "environment",
    "caregiver_communication",
    "human_review",
}


def evaluate(result: dict[str, Any]) -> dict[str, Any]:
    specialists = set(result.get("specialists", {}))
    governance = result.get("governance", {})
    missing = sorted(REQUIRED_SPECIALISTS - specialists)
    return {
        "passed": not missing and "status" in governance,
        "missing_specialists": missing,
        "governance_status": governance.get("status"),
    }
