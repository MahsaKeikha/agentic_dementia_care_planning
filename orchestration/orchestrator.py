from __future__ import annotations

from typing import Any

from AGENTS.care_context_agent import CareContextAgent
from AGENTS.caregiver_communication_agent import CaregiverCommunicationAgent
from AGENTS.environment_agent import EnvironmentAgent
from AGENTS.human_review_agent import HumanReviewAgent
from AGENTS.observation_review_agent import ObservationReviewAgent
from AGENTS.routine_planning_agent import RoutinePlanningAgent

REQUIRED_GATES = {
    "person_identity_verified": "person identity is not verified",
    "care_goals_confirmed": "care goals are not confirmed",
    "baseline_status_current": "baseline cognitive and functional status is not current",
    "medication_list_reviewed": "medication list has not been reviewed",
    "fall_risk_reviewed": "fall-risk review is incomplete",
    "wandering_risk_reviewed": "wandering and elopement risk review is incomplete",
    "environment_safety_reviewed": "environment safety review is incomplete",
    "communication_preferences_documented": "communication preferences are not documented",
    "caregiver_capacity_reviewed": "caregiver capacity and support needs are not reviewed",
    "consent_and_privacy_reviewed": "consent, capacity, and privacy review is incomplete",
    "escalation_path_ready": "clinical and emergency escalation path is not ready",
    "documentation_complete": "care-plan documentation is incomplete",
}

AGENT_CLASSES = (
    CareContextAgent,
    RoutinePlanningAgent,
    ObservationReviewAgent,
    EnvironmentAgent,
    CaregiverCommunicationAgent,
    HumanReviewAgent,
)


def _specialists(context: dict[str, Any]) -> dict[str, Any]:
    outputs: dict[str, Any] = {}
    for agent_class in AGENT_CLASSES:
        agent = agent_class()
        name = getattr(agent, "name", agent_class.__name__.removesuffix("Agent").lower())
        outputs[name] = agent.run(context)
    return outputs


def evaluate_care_plan(context: dict[str, Any]) -> dict[str, Any]:
    blockers = [message for gate, message in REQUIRED_GATES.items() if not context.get(gate, False)]

    if context.get("acute_change"):
        blockers.append("acute or sudden change requires qualified clinical assessment")
    if context.get("immediate_safety_risk"):
        blockers.append("immediate safety risk requires human escalation")
    if context.get("new_neurologic_symptoms"):
        blockers.append("new neurologic symptoms require qualified clinical assessment")
    if context.get("medication_change_requested"):
        blockers.append("medication changes are outside this care-planning workflow")
    if context.get("diagnosis_requested"):
        blockers.append("diagnosis is outside this care-planning workflow")
    if context.get("treatment_authorization_requested"):
        blockers.append("treatment authorization is outside this care-planning workflow")
    if context.get("restraint_or_confinement_requested"):
        blockers.append("autonomous restraint or confinement decisions are outside this workflow")
    if context.get("unresolved_observations"):
        blockers.append("unresolved care observations require review")
    if context.get("unresolved_caregiver_concerns"):
        blockers.append("unresolved caregiver concerns require review")
    if context.get("human_approval") is not True:
        blockers.append("authorized qualified human care professional approval is required")

    return {
        "status": "READY_FOR_AUTHORIZED_CARE_PLAN" if not blockers else "BLOCKED",
        "blockers": blockers,
        "human_approval_required": True,
        "autonomous_clinical_authority": False,
        "autonomous_medication_authority": False,
        "autonomous_restraint_authority": False,
        "notes": (
            "This system supports dementia care planning, observation organization, caregiver "
            "communication, environment review, and escalation. It does not diagnose, prescribe, "
            "authorize treatment, make emergency decisions, or replace qualified professionals."
        ),
    }


def orchestrate(context: dict[str, Any]) -> dict[str, Any]:
    return {
        "specialists": _specialists(context),
        "governance": evaluate_care_plan(context),
    }
