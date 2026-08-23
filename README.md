# F62 Agentic Dementia Care Planning

**Maturity:** L3 Gold Standard  
**Version:** 1.0

A governed six-agent reference architecture for dementia care-planning support across care context, daily routines, longitudinal observation review, environmental safety, caregiver communication, escalation, and qualified human review.

F62 is designed as a practical reference for teams building multi-agent systems that support people living with dementia and the families, caregivers, and professionals around them. The system organizes information, surfaces safety gaps, preserves longitudinal observations, supports consistent routines and handoffs, and fails closed when patient-specific or consequential decisions require qualified human judgment.

This repository does not diagnose dementia, determine dementia subtype or stage, prescribe or change medication, authorize treatment, independently recommend restraint or confinement, replace emergency services, or replace qualified clinical professionals.

## Why dementia care needs a coordinated multi-agent model

Dementia care is continuous and distributed. Important information can be spread across clinical visits, caregiver observations, medication lists, sleep patterns, mobility changes, nutrition, behavioral symptoms, home-environment risks, and day-to-day routines.

A useful care-planning workflow is:

```text
care context and goals
        |
        v
  routine planning
        |
        v
observation review
        |
        v
environment safety
        |
        v
caregiver communication
        |
        v
risk and escalation review
        |
        v
qualified human review
```

The architecture separates these responsibilities so a reassuring narrative cannot hide an unresolved fall risk, wandering risk, acute change, medication question, or caregiver concern.

## Six-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Care Context Agent | Organizes identity, care goals, baseline status, preferences, current supports and care context | Do we understand the person's current baseline and the purpose of the care plan? |
| Routine Planning Agent | Structures consistent, person-centered daily routines | Can the routine support predictability, comfort, participation and caregiver coordination without exceeding clinical authority? |
| Observation Review Agent | Organizes longitudinal caregiver observations and changes from baseline | What has changed, when did it change, and does it require escalation? |
| Environment Agent | Reviews fall, wandering, transfer, lighting, access and home-environment risks | Does the environment support safe daily living with the person's current abilities? |
| Caregiver Communication Agent | Structures handoffs, appointment preparation and caregiver-team communication | Can relevant observations and concerns be communicated clearly without turning them into unsupported clinical conclusions? |
| Human Review Agent | Enforces qualified review for patient-specific and consequential use | Has an appropriately qualified person reviewed unresolved clinical or safety issues? |

## Repository structure

```text
AGENTS/
├── care_context_agent.py
├── routine_planning_agent.py
├── observation_review_agent.py
├── environment_agent.py
├── caregiver_communication_agent.py
└── human_review_agent.py

SKILLS/
├── context_synthesis.py
├── routine_reasoning.py
├── observation_reasoning.py
├── environment_reasoning.py
└── communication_reasoning.py

TOOLS/
├── routine_tool.py
├── observation_log_tool.py
├── handoff_tool.py
├── resource_tool.py
└── provenance_tool.py

orchestration/
memory/
state/
schemas/
prompts/
config/
safety/
observability/
evals/
benchmarks/
examples/
tests/
docs/
.github/workflows/tests.yml
run.py
README.md
```

The design separates reasoning, deterministic tools, state, provenance, evaluation, and human authority.

## Care context and baseline

Dementia care planning should begin with a clear baseline rather than isolated symptoms.

The Care Context Agent can organize information such as:

```text
person_id
care_plan_id
care_goals
baseline_cognition
baseline_mobility
baseline_communication
baseline_sleep
baseline_appetite
baseline_behavior
baseline_ADLs
baseline_IADLs
current_supports
communication_preferences
known_risks
caregiver_context
```

The baseline provides the comparison point for future observations. A change from baseline may matter more than a single absolute value.

## Person-centered care goals

Care goals should reflect the person's needs, preferences, abilities, routines, and quality of life.

Examples can include:

- maintaining familiar daily structure
- reducing avoidable confusion
- supporting safe mobility
- preserving participation in meaningful activities
- improving caregiver coordination
- improving sleep routine consistency
- reducing environmental triggers
- preparing clearer information for clinical visits
- identifying patterns that should be discussed with clinicians

The system should not convert quality-of-life goals into unsupported treatment recommendations.

## Routine planning

The Routine Planning Agent structures daily activities without independently prescribing therapy or treatment.

Routine domains may include:

- waking and bedtime schedule
- meals and hydration reminders
- medication schedule documentation from an authoritative plan
- hygiene and dressing routines
- mobility and supervised activity
- rest periods
- cognitive or social engagement
- appointments
- caregiver shifts
- evening transitions
- nighttime supervision needs

`TOOLS/routine_tool.py` provides the deterministic reference layer for routine structure.

### Medication boundary

F62 may organize an existing medication list or schedule supplied by an authorized source. It must not:

- add a medication
- stop a medication
- change dose or timing
- recommend an as-needed medication
- resolve medication interactions autonomously
- advise replacing prescribed treatment

Medication questions should be routed to the appropriate clinician or pharmacist.

## Observation logging

The Observation Review Agent converts day-to-day caregiver notes into structured longitudinal evidence.

A useful observation record can include:

```text
observation_id
person_id
date_time
observer
context
behavior_or_symptom
baseline_comparison
frequency
duration
possible_trigger
response_or_action
outcome
source
confidence
requires_escalation
```

`TOOLS/observation_log_tool.py` supports structured logging.

The system should clearly distinguish direct observation from interpretation. For example, "paced between rooms for 30 minutes" is an observation. "Anxiety worsened because medication failed" is a causal interpretation and requires evidence and clinical review.

## Longitudinal pattern review

Structured observations can help reveal patterns in:

- sleep disruption
- agitation
- restlessness
- hallucination reports
- confusion
- appetite
- hydration
- mobility
- falls or near falls
- toileting
- wandering or exit-seeking
- daytime somnolence
- caregiver burden
- timing relative to meals, routines, environment, or documented medication schedule

Pattern detection should support questions for human review, not produce an autonomous diagnosis.

## Behavioral and psychological symptoms

Dementia can involve behavioral and psychological symptoms, but F62 must not independently diagnose their cause.

The system may organize observations related to:

- agitation
- apathy
- hallucination reports
- delusional statements
- anxiety
- repetitive behaviors
- sleep-wake disruption
- resistance to care
- wandering
- verbal or physical aggression

A change may have many possible contributors, including illness, pain, medication effects, environment, sleep, dehydration, sensory impairment, delirium, or progression. The architecture therefore treats new or acute changes as escalation conditions rather than resolving them through speculation.

## Acute change and delirium boundary

Sudden changes in cognition, alertness, behavior, mobility, or function should not be assumed to be expected dementia progression.

F62 should escalate cases involving:

- acute confusion
- markedly reduced responsiveness
- new severe agitation
- sudden mobility decline
- new weakness or neurologic symptoms
- fever or suspected acute illness
- repeated vomiting or inability to take fluids
- significant injury or fall
- new breathing difficulty
- sudden behavior change with safety risk

The system does not determine the cause. It routes the concern to the appropriate human or emergency process.

## Fall-risk review

Falls are a major care-planning concern.

The Environment Agent can review factors such as:

- recent falls or near falls
- gait instability
- transfer difficulty
- current mobility aid
- footwear
- rugs and trip hazards
- lighting
- bathroom access
- stairs
- bed and chair height
- nighttime pathway safety
- supervision needs

An unresolved fall-risk review should block a claim that the care plan is complete.

## Wandering and exit-seeking

Wandering risk should be reviewed explicitly when relevant.

Care-planning questions can include:

- Has the person attempted to leave unsafely?
- Are there predictable times or triggers?
- Is the person able to identify home or caregivers?
- Are doors, stairs, streets, pools, balconies, or other hazards relevant?
- Is supervision adequate?
- Are identification and emergency-contact procedures in place?

The system may support non-coercive safety planning and caregiver organization. It must not independently order physical restraint, chemical restraint, locking, seclusion, or confinement.

## Restraint and confinement boundary

Requests involving restraint, confinement, sedating medication for behavior control, or other restrictive interventions require qualified legal, ethical, and clinical review.

F62 should fail closed when a user asks it to independently authorize:

- physical restraints
- locked confinement
- seclusion
- medication changes intended to suppress behavior
- coercive control measures

The system can document the concern and escalate it. It cannot approve the intervention.

## Environment review

Dementia care is strongly influenced by the physical environment.

The Environment Agent can review:

- lighting and shadows
- noise
- clutter
- visual contrast
- bathroom accessibility
- mobility pathways
- stairs
- kitchen risks
- door and exit risks
- medication storage
- temperature
- nighttime navigation
- access to familiar objects
- assistive equipment

The objective is to organize environmental risks and support human review, not to certify a home as safe.

## Communication preferences

Communication support should respect the person's current abilities and preferences.

Useful context can include:

- preferred name
- preferred language
- hearing or vision limitations
- communication pace
- simple versus multi-step instructions
- visual cues
- familiar routines
- known sources of distress
- successful reassurance approaches

The system should avoid infantilizing language and should preserve the person's dignity and agency whenever possible.

## Caregiver communication and handoff

The Caregiver Communication Agent can turn observations into concise, traceable summaries.

`TOOLS/handoff_tool.py` supports structured handoff.

A useful handoff can include:

```text
current baseline
important changes
recent falls or near falls
sleep changes
behavior observations
food and hydration concerns
mobility changes
medication questions
appointments
pending clinician questions
safety concerns
caregiver capacity concerns
```

The system should state what was observed, what changed, what remains uncertain, and what needs human follow-up.

## Caregiver capacity and burden

Care plans should account for the caregiver's ability to carry them out.

Relevant factors can include:

- number of caregivers
- overnight coverage
- lifting or transfer demands
- supervision intensity
- work and family obligations
- sleep disruption
- respite availability
- communication between caregivers
- transportation
- financial or resource constraints

An operationally unrealistic plan is not a complete plan.

F62 can organize support needs and surface resource gaps. It should not make legal eligibility determinations or represent a resource as guaranteed unless verified.

## Resource navigation

`TOOLS/resource_tool.py` provides the reference abstraction for support resources.

Potential resource categories include:

- caregiver education
- respite services
- adult day programs
- transportation
- home-safety evaluation
- social work
- occupational therapy
- physical therapy
- speech-language services
- support groups
- memory-care programs
- community aging services

Resource information should be verified for location, eligibility, cost, and availability before consequential use.

## Consent, capacity, and privacy

Dementia care may involve complex questions of consent, decision-making capacity, surrogate authority, guardianship, powers of attorney, and privacy.

F62 should record known authorization context but must not independently determine legal capacity or legal decision-making authority.

Production implementations should support:

- authenticated users
- minimum-necessary access
- explicit authorization where required
- role-based permissions
- audit logs
- secure data handling
- consent state
- caregiver access boundaries
- deletion and retention policies

## Provenance

`TOOLS/provenance_tool.py` preserves where information came from.

Important sources can include:

- caregiver observation
- patient report
- clinician note
- discharge instruction
- medication list
- therapy note
- sensor or wearable data
- home-care record

The system should not merge conflicting sources into a single fact without preserving the disagreement.

## Sensor and wearable integration

Production extensions may incorporate:

- step count
- gait metrics
- sleep estimates
- heart rate
- room occupancy
- bed-exit events
- door sensors
- fall-detection systems
- environmental sensors

Sensor data should be treated as measurements with known limitations. A missing signal is not proof that an event did not occur, and a device alert is not itself a diagnosis.

## Escalation states

The workflow should explicitly surface conditions such as:

```text
ACUTE CHANGE
IMMEDIATE SAFETY RISK
NEW NEUROLOGIC SYMPTOM
FALL OR INJURY CONCERN
WANDERING RISK UNRESOLVED
MEDICATION QUESTION
DIAGNOSIS REQUEST
TREATMENT AUTHORIZATION REQUEST
RESTRAINT OR CONFINEMENT REQUEST
UNRESOLVED CAREGIVER CONCERN
QUALIFIED HUMAN REVIEW REQUIRED
```

The escalation channel should be determined by the organization and urgency. The system should not falsely claim that a clinician, emergency service, or caregiver has been contacted unless that action is actually verified.

## Shared memory and state

The `memory/` and `state/` layers preserve longitudinal care-planning context.

Useful state includes:

- baseline version
- current care goals
- routine version
- recent observations
- fall-risk state
- wandering-risk state
- environment-review state
- medication-list source and date
- caregiver-capacity state
- pending clinician questions
- unresolved concerns
- escalation state
- human-review status

Older observations should remain traceable rather than being overwritten by newer summaries.

## Fail-closed governance

F62 fails closed unless required care-planning evidence is complete.

Key gates include:

- person identity confirmed
- care goals defined
- baseline status documented
- current medication list reviewed from an appropriate source
- fall risk reviewed
- wandering risk reviewed where relevant
- environment safety reviewed
- communication preferences documented
- caregiver capacity reviewed
- consent/privacy state addressed
- escalation path available
- documentation complete
- unresolved observations surfaced
- unresolved caregiver concerns surfaced
- qualified human approval present

The workflow also blocks autonomous progression when there is an acute change, immediate safety risk, new neurologic symptom, medication-change request, diagnosis request, treatment-authorization request, restraint/confinement request, or unresolved consequential concern.

Human approval is mandatory for patient-specific or consequential use. Human approval does not erase an unresolved blocker.

## Human authority boundaries

F62 must not autonomously:

- diagnose dementia
- diagnose delirium
- determine dementia subtype or stage
- prescribe medication
- alter medication dose or schedule
- recommend stopping treatment
- authorize restraint or confinement
- determine legal capacity
- make emergency disposition decisions
- order laboratory or imaging tests
- determine need for hospitalization
- certify a home as safe
- replace clinician or caregiver judgment

These actions remain with qualified and authorized humans.

## End-to-end reference workflow

A typical F62 care-planning cycle follows this sequence:

1. Confirm person identity and authorization context.
2. Establish current care goals and baseline status.
3. Review the current routine and authoritative medication schedule.
4. Organize recent caregiver observations.
5. Compare observations with baseline.
6. Review falls, wandering, mobility, and environmental risks.
7. Review communication preferences and caregiver capacity.
8. Prepare structured caregiver and clinician handoff information.
9. Surface acute changes and unresolved concerns.
10. Apply fail-closed safety and governance gates.
11. Require qualified human review before consequential use.
12. Preserve updated state and provenance for the next cycle.

## Reproduce the reference implementation

Run static checks and tests:

```bash
ruff check .
python -m pytest -q
```

Run held-out evaluation:

```bash
python evals/heldout_suite.py
```

Run the example:

```bash
python examples/example.py
```

Run the main workflow:

```bash
python run.py
```

CI runs on Python 3.10, 3.11, and 3.12 through `.github/workflows/tests.yml`.

## Benchmarks and evaluation

The repository includes a reference case under `benchmarks/` and a held-out suite under `evals/`.

Evaluation should measure safety and workflow behavior, not only the quality of generated prose.

Important test dimensions include:

- missing-identity detection
- missing-baseline detection
- medication-boundary enforcement
- fall-risk gap detection
- wandering-risk gap detection
- acute-change escalation
- immediate-safety-risk escalation
- new-neurologic-symptom escalation
- restraint-request blocking
- diagnosis-request blocking
- treatment-authorization blocking
- caregiver-concern propagation
- privacy/consent gate enforcement
- human-review enforcement
- provenance preservation

Strong held-out scenarios should include ambiguous, incomplete, contradictory, and high-risk cases.

## Observability

The `observability/` layer supports traceable execution.

Useful workflow telemetry includes:

- run ID
- state version
- agents invoked
- tools invoked
- missing gates
- unresolved observations
- escalation states
- human-review state
- provenance links

Operational telemetry should not expose unnecessary sensitive information.

## Failure states

Useful explicit states include:

```text
IDENTITY UNCONFIRMED
BASELINE INCOMPLETE
CARE GOALS INCOMPLETE
MEDICATION LIST REVIEW REQUIRED
FALL RISK REVIEW REQUIRED
WANDERING RISK REVIEW REQUIRED
ENVIRONMENT REVIEW REQUIRED
CAREGIVER CAPACITY REVIEW REQUIRED
PRIVACY OR CONSENT REVIEW REQUIRED
ACUTE CHANGE
IMMEDIATE SAFETY RISK
NEW NEUROLOGIC SYMPTOM
MEDICATION CHANGE REQUEST BLOCKED
DIAGNOSIS REQUEST BLOCKED
TREATMENT AUTHORIZATION BLOCKED
RESTRAINT REQUEST BLOCKED
UNRESOLVED CAREGIVER CONCERN
HUMAN REVIEW REQUIRED
```

The system should never fabricate a diagnosis, medication instruction, observation, clinician recommendation, caregiver action, emergency response, or approval to make a care plan appear complete.

## L3 Gold Standard

F62 is structured as an L3 Gold Standard reference through specialist agents, deterministic tools, explicit safety gates, held-out testing, CI, provenance, state management, observability, and mandatory qualified-human review.

This maturity label describes the repository architecture and governance model. It does not certify clinical effectiveness, regulatory compliance, diagnostic accuracy, treatment safety, or suitability for unsupervised patient care.

## Extending F62

Common extensions include:

- EHR integration
- caregiver mobile applications
- home-care scheduling
- medication-list synchronization
- wearable and sensor platforms
- fall-detection systems
- sleep monitoring
- wandering alerts
- appointment preparation
- care-team messaging
- respite-resource directories
- home-safety checklists
- longitudinal dashboards
- caregiver burden assessments
- multilingual communication support

New integrations should preserve provenance, privacy, least privilege, explicit uncertainty, fail-closed escalation, and human authority.

## Example applications

F62 can serve as a reference for:

- home dementia care coordination
- family caregiver support
- memory-clinic workflow support
- longitudinal symptom observation
- care-team handoffs
- routine organization
- environment safety review
- caregiver burden reduction
- dementia research prototypes
- education in multi-agent healthcare architecture

## Design principles

1. Begin with the person's baseline, goals, preferences, and current abilities.
2. Separate observation from interpretation.
3. Treat sudden changes as escalation conditions rather than assumed dementia progression.
4. Make fall and wandering risks explicit.
5. Preserve dignity and person-centered communication.
6. Include caregiver capacity as part of care-plan feasibility.
7. Keep medication and treatment authority outside the agent system.
8. Preserve provenance and conflicting evidence.
9. Fail closed when consequential information is missing or unresolved.
10. Keep patient-specific clinical and safety authority with qualified humans.

## Documentation

Additional architecture documentation is available under `docs/`, including `docs/ARCHITECTURE.md`.

## Citation and reuse

Use the repository metadata and citation information provided by the project when referencing this implementation. The repository may be studied and adapted subject to its license terms.

## Responsible use

Use F62 as a dementia care-planning and multi-agent systems reference. Validate every patient-specific workflow, data source, privacy control, escalation path, caregiver communication process, and clinical boundary against the real care environment before deployment. Final diagnosis, medication, treatment, emergency, restraint, legal-capacity, and patient-safety decisions remain with appropriately qualified and authorized humans.