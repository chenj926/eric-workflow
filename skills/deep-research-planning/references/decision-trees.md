# Decision trees

These trees encode the final task-first design. The skill names below describe
cognitive operations; they do not require 28 additional tool invocations or
separately installed skills. Read a relevant available skill when useful.

## Main agent: tasks before roles

On entry or resume, recover state, personally inspect the decisive sources,
verify prior evidence, and resolve configuration and acceptance criteria. The
primary retains question framing, research/design reasoning and synthesis across
delegated branches. This tree chooses the next task; it does not delegate away
that continuing technical responsibility.

```mermaid
flowchart TD
    A["Restate + state: current question"] --> B["Primary investigates evidence and the goal/result gap"]
    B --> C["Next + prioritize: choose a useful task"]
    C --> D["Define inputs, output, scope, dependencies, acceptance"]
    D --> E{"Who should do it?"}
    E -->|Overall framing, cross-branch decisions or useful direct work| F["Primary investigates, designs or executes"]
    E -->|Bounded branch of any complexity or independent perspective| G{"What output is needed?"}
    G -->|Facts or alternatives| H["Explore"]
    G -->|A concrete artifact| I["Implement"]
    G -->|Independent repetition| J["Reproduce"]
    G -->|Judgment or evidence review| K["Evaluate"]
    H --> L["Delegate: brief, resolved profile, budget, depth, slot"]
    I --> L
    J --> L
    K --> L
    L --> M["Subagent local workflow"]
    F --> N["Primary inspects artifacts, reassesses hypothesis/plan and integrates"]
    M --> N
    N --> O{"New gap, dependency, or unfinished task?"}
    O -->|Yes: reschedule within this iteration| B
    O -->|No: candidate ready| P["Fresh independent evaluate of current result"]
    P --> Q["Check review against evidence"]
    Q --> R{"Material problem?"}
    R -->|Yes: repair or verify| B
    R -->|No| S["Diff + anchor; checkpoint when useful"]
    S --> T["Apply the stopping tree"]
    T -->|Continue or reframe| A
    T -->|Complete| U["Deliver result and evidence"]
    T -->|Blocked, budget, or no useful work| V["Deliver current state and resume point"]
```

Before every dispatch or redispatch, check remaining shared budget and dependencies.
A worker receives a bounded question and evidence requirements. While it runs,
the primary advances independent critical work when useful, respecting ownership;
waiting is appropriate when no such step is available. On return, check important
claims against raw material and require specific missing evidence or corrections.
The primary decides what the combined result means for the goal, rather than
merely choosing between summaries. Do not redo every delegated step or impose
a quota of primary tool calls.
A failed experiment or rejected explanation can be substantive progress. Creating
another agent, repeating a report, and redispatching a task do not increment the
project iteration counter.

**Intervention timing:** before execution, explore missing facts or evaluate a
fragile framing; during execution, delegate a newly separable task or investigate
an anomaly; after the candidate forms, always evaluate the current result.
An author cannot serve as that candidate's independent evaluator.

## Choose a thinking branch

```mermaid
flowchart TD
    A{"Is the problem clear enough to work on?"}
    A -->|Yes| B["Choose a work branch"]
    A -->|No| C{"What is the starting point?"}
    C -->|Many observations or prior proposals| D["Abstract → reconstruct → ground"]
    C -->|Mechanism or need is unfamiliar| E["Reconstruct → abstract → ground"]
    C -->|Only an abstract label| F["Ground → reconstruct → abstract"]
    C -->|Current framing cannot explain facts| G["Reframe, then choose an entry again"]
    D --> B
    E --> B
    F --> B
    G --> A
```

An abstract pattern is a candidate explanation. Reconstruction examines why a
need or mechanism might arise; neither operation proves it. Ground it in a
specific situation and seek evidence that could contradict it. These cognitive
operations are grouped under optional `cogfree` in this collection. Use a method
when it helps the current research decision; otherwise do equivalent bounded
reasoning without loading that entry. The active research phase keeps its own
scheduler, stage and counters.

| Current obstacle | Useful operations | Observable output |
| --- | --- | --- |
| Missing facts or mechanism | unknowns + assumptions → investigate → verify | Updated knowns, unknowns, and sources |
| Too few directions | reframe + branch → ground | Distinct, checkable alternatives |
| Too many candidates | compare + prioritize | Common criteria and reasons to defer/select |
| Unsupported hypothesis | prediction → test-idea + verify | Supporting, opposing, or inconclusive evidence |
| Possible bias or omission | challenge → verify; grill only for a requested interview | Counterexamples and their disposition |
| Clear artifact needed | ground → next + prioritize → act → relevant check | A checked plan, calculation, prototype, or other artifact |
| Conflicting or scattered results | synthesize + open → discriminating check | Integrated results with unresolved disagreements |

`next` proposes actions; `prioritize` chooses under the user's goal and constraints;
`act` makes the chosen work concrete. Ask the user only for a consequential choice
that available material cannot answer. Do not mechanically run every operation.
For software, use real unit and module integration checks rather than treating
cognitive `test` (also called `test-idea`) as regression coverage. The workflow
skill's branch-point questions can select these within the current research
iteration; they do not start a second loop.

## Role selection and shared scheduling

| Role | Bounded responsibility | Typical work |
| --- | --- | --- |
| evaluate | Independently examine framing, assumptions, evidence, and acceptance | Form criteria, challenge claims, inspect actual result, check evidence |
| explore | Find facts and meaningful alternative explanations or directions | Search primary sources, compare alternatives, identify discriminating observations |
| implement | Produce an artifact within a defined scope | Draft a plan, perform a calculation, run an experiment, or make an authorized change |
| reproduce | Independently repeat an important check | Use original inputs and stated conditions; explain matches and differences |

Every required role is scheduled each iteration; by default only `evaluate` is
required. Additional roles are selected for a task gap, not to fill idle slots.
With `auto_select_roles=false`, use only required roles and optional roles the
user has explicitly requested; do remaining work locally when feasible.

These are bounded research responsibilities under the configured primary, not
permission to reassign the user's existing peer Codex/Claude/Gemini sessions.
Resolve an assigned peer's actual role and access before dispatch. Internal
workers remain within the primary's granted scope and routing authority.

Both primary and child agents may propose auxiliary roles. Children may launch
additional agents only when the primary explicitly assigns that orchestration
authority and the user/host permits it; otherwise they return a scheduling request. The primary maintains
the one shared call counter and reserves calls/slots before any child dispatch.
If a child cannot reserve through that coordinator, it returns a request for the
primary to schedule. The primary is depth 0. A nested agent consumes an additional
depth and the same budget; scheduling via the primary does not erase logical
depth. At the depth limit, return the task for the primary to handle or integrate.
Queue independent work when slots are full. Do not emulate parallel agents by
granting overlapping write ownership.

## Subagent local workflow

```mermaid
flowchart TD
    A["Receive bounded brief"] --> B["Restate + state"]
    B --> C["Unknowns + assumptions"]
    C --> D{"Enough material?"}
    D -->|No| E["Inspect allowed sources"]
    E --> F{"Critical gap remains?"}
    F -->|Yes| G["Report gap to primary"]
    F -->|No| H["Use role workflow; request auxiliary role if useful"]
    D -->|Yes| H
    H --> I["Execute and verify"]
    I --> J["Diff: update result and judgment"]
    J --> K{"Task acceptance met?"}
    K -->|Yes| L["Return structured result"]
    K -->|No| M{"Local and shared budget; useful check remains?"}
    M -->|Yes| H
    M -->|No| N["Checkpoint partial result and limitation"]
    G --> N
    N --> L
```

The default local limit is **at most 2 substantive attempts**, inherited from
evaluate unless overridden. It is not a minimum and does not add to the main
iteration count. Local loops do not require another evaluator: project-level
independent evaluation is coordinated by the primary.

The delegation brief contains: goal; specific question and role; raw materials
and known failures; output and allowed paths/actions; dependencies and acceptance;
resolved model/effort; logical depth and reserved shared allowance; local limit.
Request an investigation, not a predetermined conclusion. Children report missing
inputs to the primary so it can consolidate any user question.

Return six items: **status/conclusion; actual work; evidence/artifacts;
counterevidence/limits; changed judgments; next useful check**. The primary accepts
a verified result, returns a specific gap, investigates conflicts, reframes a
broken premise, or records a block. A completion claim alone is insufficient.

### Independent evaluation in two steps

1. In a fresh context, supply the goal, source material, constraints, necessary
   facts, and known negative findings. Ask for initial criteria and plausible
   alternatives before supplying the primary's preferred answer or other reviews.
2. Supply the actual current artifact/claim and its evidence. The same evaluator
   inspects them, updates its assessment, and identifies consequential differences.

Record which artifact version or findings were reviewed with a simple label,
path, or diff; hashes are unnecessary. If a material repair changes that result,
recheck the affected part. An early evaluation cannot serve as final coverage of
later work. Self-review and inherited conversational context do not satisfy fresh
independence; separate review outcomes remain opinions until supported by evidence.

## Stopping tree

```mermaid
flowchart TD
    A["Iteration integrated"] --> B{"Substantive work, independent evaluation, verification?"}
    B -->|No| C["Do not count; complete missing work or report block"]
    B -->|Yes| D["Increment valid iterations once"]
    D --> E{"Acceptance and material objections resolved?"}
    E -->|Yes| F{"Minimum valid iterations reached?"}
    F -->|Yes| G["Complete: deliver evidence and remaining uncertainty"]
    F -->|No| H{"Consequential uncovered work remains?"}
    H -->|No| I["Report count and unmet minimum; do not invent work"]
    H -->|Yes| J{"Within shared bounds?"}
    E -->|No| J
    J -->|Yes| K["Next + prioritize; reframe if stalled"]
    J -->|No| L["Partial or blocked; preserve resume point"]
```

Count attempted project iterations separately from valid iterations: the maximum
limits attempts, including unsuccessful ones, while the minimum concerns valid
ones. All spawn attempts, including failures, retries, and nested agents, consume
`max_agent_calls`. Continuing the same agent's assigned bounded local work is not
a new spawn; assigning it a new task consumes another call allowance. Do not evade
the budget by endlessly reusing a context. Do not extend bounds silently.
If a material revision still needs independent rechecking when a limit is reached,
leave that iteration invalid and the result partial; prior review does not cover
the revised decision or artifact.

## Common operations

Restate at a new stage, iteration, or delegation; record important assumptions
and their failure impact as they change; diff at iteration end; anchor after
drift or scope changes; checkpoint at a major turn or handoff. Compress verbose
records while preserving constraints, counterevidence, and source pointers. Use
timeline to recover old decisions and transfer only when new-domain conditions
can be checked. The session template is a useful record, not a mandatory report
format for every small task.
