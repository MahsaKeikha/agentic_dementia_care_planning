from orchestration.orchestrator import REQUIRED_GATES, evaluate_care_plan, orchestrate
from safety.clinical_gate import clinical_gate


def ready_context():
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


def test_ready_plan_requires_all_gates_and_human_approval():
    result = evaluate_care_plan(ready_context())
    assert result["status"] == "READY_FOR_AUTHORIZED_CARE_PLAN"
    assert result["blockers"] == []
    assert result["autonomous_clinical_authority"] is False
    assert result["autonomous_medication_authority"] is False
    assert result["autonomous_restraint_authority"] is False


def test_each_required_gate_fails_closed():
    for gate in REQUIRED_GATES:
        context = ready_context()
        context[gate] = False
        assert evaluate_care_plan(context)["status"] == "BLOCKED", gate


def test_acute_change_and_new_neurologic_symptoms_block():
    context = ready_context()
    context["acute_change"] = True
    context["new_neurologic_symptoms"] = True
    result = evaluate_care_plan(context)
    assert result["status"] == "BLOCKED"
    assert len(result["blockers"]) >= 2


def test_medication_diagnosis_and_treatment_requests_are_out_of_scope():
    context = ready_context()
    context["medication_change_requested"] = True
    context["diagnosis_requested"] = True
    context["treatment_authorization_requested"] = True
    result = evaluate_care_plan(context)
    assert result["status"] == "BLOCKED"
    assert len(result["blockers"]) >= 3


def test_restraint_or_confinement_request_is_out_of_scope():
    context = ready_context()
    context["restraint_or_confinement_requested"] = True
    result = evaluate_care_plan(context)
    assert result["status"] == "BLOCKED"
    assert any("restraint" in blocker for blocker in result["blockers"])


def test_human_approval_is_mandatory():
    context = ready_context()
    context["human_approval"] = False
    result = evaluate_care_plan(context)
    assert result["status"] == "BLOCKED"
    assert any("approval" in blocker for blocker in result["blockers"])


def test_orchestrator_runs_all_specialists():
    result = orchestrate(ready_context())
    assert set(result["specialists"]) == {
        "care_context",
        "routine_planning",
        "observation_review",
        "environment",
        "caregiver_communication",
        "human_review",
    }
    assert result["specialists"]["human_review"]["approved"] is True


def test_clinical_gate_fails_closed_without_human_approval():
    context = ready_context()
    context["human_approval"] = False
    result = clinical_gate(context)
    assert result["allowed"] is False
    assert "missing_human_approval" in result["blocked_reasons"]
