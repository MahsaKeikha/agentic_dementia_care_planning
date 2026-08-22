from orchestration.orchestrator import REQUIRED_GATES, orchestrate


context = {gate: True for gate in REQUIRED_GATES}
context.update(
    care_goals=["support a predictable daily routine"],
    routines=[{"name": "morning routine"}],
    observations=[],
    caregiver_concerns=[],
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

print(orchestrate(context))
