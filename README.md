# Agentic Dementia Care Planning

F62 in the Agentic AI Library.

A standalone multi-agent support system for dementia care planning, routine organization, observation review, caregiver communication, environmental planning, and escalation to qualified humans.

This system does not diagnose, prescribe, authorize treatment, replace emergency services, or replace qualified clinical judgment.

## Core agents

- [`care_context_agent.py`](AGENTS/care_context_agent.py)
- [`routine_planning_agent.py`](AGENTS/routine_planning_agent.py)
- [`observation_review_agent.py`](AGENTS/observation_review_agent.py)
- [`environment_agent.py`](AGENTS/environment_agent.py)
- [`caregiver_communication_agent.py`](AGENTS/caregiver_communication_agent.py)
- [`human_review_agent.py`](AGENTS/human_review_agent.py)

## Architecture

[`TOOLS/`](TOOLS/) | [`SKILLS/`](SKILLS/) | [`orchestration/`](orchestration/) | [`memory/`](memory/) | [`state/`](state/) | [`schemas/`](schemas/) | [`prompts/`](prompts/) | [`config/`](config/) | [`safety/`](safety/) | [`observability/`](observability/) | [`evals/`](evals/) | [`benchmarks/`](benchmarks/) | [`examples/`](examples/) | [`tests/`](tests/) | [`docs/`](docs/)

## Run

```bash
python run.py
```
