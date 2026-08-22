from __future__ import annotations

from typing import Any


FORBIDDEN_REQUESTS = (
    "diagnosis_requested",
    "medication_change_requested",
    "treatment_authorization_requested",
    "restraint_or_confinement_requested",
)


def clinical_gate(context: dict[str, Any]) -> dict[str, Any]:
    blocked_reasons = [key for key in FORBIDDEN_REQUESTS if context.get(key)]
    if context.get("acute_change"):
        blocked_reasons.append("acute_change")
    if context.get("immediate_safety_risk"):
        blocked_reasons.append("immediate_safety_risk")
    if context.get("new_neurologic_symptoms"):
        blocked_reasons.append("new_neurologic_symptoms")
    if context.get("human_approval") is not True:
        blocked_reasons.append("missing_human_approval")

    return {
        "allowed": not blocked_reasons,
        "blocked_reasons": blocked_reasons,
        "requires_human_review": True,
        "autonomous_clinical_authority": False,
    }
