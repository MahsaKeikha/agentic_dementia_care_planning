from orchestration.orchestrator import REQUIRED_GATES, orchestrate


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


if __name__ == "__main__":
    print(orchestrate(ready_context()))
