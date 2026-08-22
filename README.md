# Agentic Dementia Care Planning

**F62 | L3 Gold Standard | v1.0**

A governed multi-agent system for dementia care-planning support, observation organization, routine planning, environment review, caregiver communication, escalation, and qualified human review.

This repository supports care-planning workflows only. It does not diagnose dementia, prescribe or change medication, authorize treatment, make emergency decisions, independently order restraint or confinement, or replace qualified clinical professionals.

## Core agents

- [`care_context_agent.py`](AGENTS/care_context_agent.py)
- [`routine_planning_agent.py`](AGENTS/routine_planning_agent.py)
- [`observation_review_agent.py`](AGENTS/observation_review_agent.py)
- [`environment_agent.py`](AGENTS/environment_agent.py)
- [`caregiver_communication_agent.py`](AGENTS/caregiver_communication_agent.py)
- [`human_review_agent.py`](AGENTS/human_review_agent.py)

## Gold-standard governance

The workflow fails closed unless required care-planning gates are complete, including identity, care goals, baseline status, medication-list review, fall risk, wandering risk, environment safety, communication preferences, caregiver capacity, consent/privacy, escalation readiness, documentation, and qualified human approval.

It also blocks autonomous progression when there is an acute change, immediate safety risk, new neurologic symptoms, medication-change request, diagnosis request, treatment-authorization request, restraint/confinement request, unresolved observation, or unresolved caregiver concern.

## Verification

CI runs on Python 3.10, 3.11, and 3.12 and includes:

```bash
ruff check .
python -m pytest -q
python evals/heldout_suite.py
python examples/example.py
python run.py
```

The held-out suite covers ready-state behavior plus missing identity, fall-risk gap, wandering-risk gap, acute change, immediate safety risk, new neurologic symptoms, medication-change request, restraint request, and missing human approval.

## Architecture

Supporting layers include `AGENTS`, `TOOLS`, `SKILLS`, orchestration, memory, state, schemas, prompts, config, safety, observability, evals, benchmarks, examples, tests, docs, and CI.

Human review is mandatory before any patient-specific or consequential use.
