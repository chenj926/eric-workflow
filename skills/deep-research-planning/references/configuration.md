# Configuration and host boundary

## Natural language to task JSON

The agent interprets the user's prompt and edits a **task copy** of
[workflow.default.json](../assets/workflow.default.json). The optional Python
helper owns configuration validation. The installed template stays read-only.

Use the latest explicit user choice, then previously explicit task settings,
then inferred task choices, then template defaults. Explicit per-role fields
override inherited evaluate fields. Keep a short table in the session record:
field, value, source (`user`, `existing`, `inferred`, `default`), reason. A new
prompt may change any supported setting; show the consequential changes and
validate again before dispatch. Never lower a user-set model, effort, budget,
or acceptance criterion merely to bypass a failure. An inferred choice can be
revised transparently as evidence changes.

Examples:

- “Investigate competing explanations; at least 3 rounds, no more than 2 agents
  at once” → `workflow.min_iterations=3`, `agents.delegation.concurrency=2`.
- “Use this host's model X to evaluate at high; exploration at medium” → set the
  evaluate model/effort, override only explore's effort. Check both against the
  real host first; model X is an example, not a literal default.
- “Independently reproduce the key result every round” → add `reproduce` to
  `required_roles_per_iteration`; other fields continue inheriting evaluate.
- “I don't know which settings to use” → recommend available choices in ordinary
  language. Ask a single material first-round question if needed, such as whether
  the goal is a quick feasibility decision or a deeper evidence-backed plan.

Defaults: minimum 5 valid project iterations; evaluate required; optional
explore/implement/reproduce; a host-appropriate evaluator; at most 2 local
attempts; delegation depth 2; shared budget; runtime-bounded concurrency.
`recommended_evaluator` is a selection policy, not a callable model ID. Use
[model-selection.md](model-selection.md) to choose an available native model:
follow the user's and host's routing policy, then select an appropriate available
evaluator for the task. Show and pin the actual selection. The template's `high` effort is the
Codex default; during setup adapt an unspecified effort to a documented native
setting, or `null` when no suitable control is exposed. Record this as an inferred
host choice. Explicit user model/effort settings remain unchanged; if unavailable,
report the conflict and ask for an alternative. Never relabel one provider's run as another provider's execution.

`auto` values must become concrete before work is dispatched: acceptance criteria,
maximum attempted iterations, and maximum agent calls. Choose finite limits from
the task, explain the choice briefly, and reserve capacity for evaluation and
repairs. For a medium research task, 5 minimum / 8 maximum iterations / 20 agent
calls is an example, not an extra default or promise of sufficient budget.
Time, cost, data-access, and other user constraints belong in the same task brief;
do not claim automated token or cost enforcement.

Only `model`, `reasoning_effort`, and `local_max_iterations` inherit by field.
Roles, write permissions, independence, and responsibilities do not inherit.
An absent optional field inherits; effort `null` explicitly means do not request
an effort control. Do not map another vendor's settings to OpenAI labels without
documented support. Required independent evaluation and shared budgeting are
workflow invariants; removing them defines a different, explicitly limited mode.

## Small optional helper

Python 3.12 is the supported target for the helper, not a requirement to read the workflow. From this
skill directory, after creating a writable task directory:

```text
python scripts/config.py init <task-dir>/config.json
python scripts/config.py validate <task-dir>/config.json
python scripts/config.py resolve <task-dir>/config.json --runtime <task-dir>/runtime.json
```

`init` refuses to overwrite. After initialization, the agent fills the config from
the prompt and records its sources. `validate` checks shape and invariants; it
allows unresolved `auto` placeholders. `resolve` requires concrete bounds and
acceptance, checks required roles, and prints pinned profiles and effective limits.
Add `--roles explore implement` when those additional roles are selected. Record
the chosen profiles and effective limits in the session; a separate resolved
JSON file is unnecessary.

The helper reads and checks data; it does not call a model, enforce a running
scheduler, or attest that declared capabilities are true. The primary agent owns
dispatch, counters, independence, and evidence. When Python is unavailable,
apply these same checks explicitly and record that helper validation did not run.
An actual validation error must be fixed, not bypassed through manual mode.

## Runtime descriptor

Build this from observed host tools, settings, or model discovery. This example
uses deliberately fictional model IDs and must not be copied as capability proof:

```json
{
  "host": "example-only",
  "models": [
    {"id": "observed-review-model-id", "reasoning_efforts": ["high", "max"]}
  ],
  "aliases": {"recommended_evaluator": "observed-review-model-id"},
  "capabilities": {
    "fresh_context": true,
    "independent_agents": true,
    "max_concurrent_agents": 2,
    "max_delegation_depth": 1
  }
}
```

The runtime JSON is temporary input for the optional helper. Keep only the task
config and concise session record for resuming work; delete temporary descriptors
when no longer needed. Record the source/date of observations in the session,
not credentials.
Aliases must point directly to observed concrete IDs. Resolve “latest” using the
host's actual catalog/order or a known explicit mapping, never string sorting or
guesswork. If the host offers only a fixed model, record that actual model rather
than claiming selectable models. Unknown model identity prevents claiming a
validated exact model configuration.

Concurrency is the number of child agents that may run simultaneously, excluding
the primary. Account for any other agents consuming the host's slots. Effective
depth is bounded by both config and host; depth 0 cannot satisfy evaluation.
No role may spend more than the remaining shared allowance. The resolved profile
is pinned for the run; resolve again only for a recorded config/runtime change or
a newly selected role.

## Host adaptation

Use the same skill files on every host. Translate only the invocation of native
tools: a fresh context means no inherited conversation; model/effort are the
actual supported parameters; allowed paths and actions belong in the brief.
If the API cannot choose a model, a documented fixed model may satisfy a matching
profile, but it cannot satisfy an arbitrary requested model. Passing text that
asks an agent to “be another model” is not model selection.

Do not assume a child inherits this skill. Give it the relevant local workflow
and role contract explicitly. If a host cannot stage an evaluator interaction,
the evaluator can first record criteria before inspecting the actual artifact in
one fresh session. Preserve known failures in either form.

Without native independent agents, report the unavailable evaluation capability.
A user may supply a real separate reviewer session and its provenance, or choose
a clearly labeled single-agent adaptation. Such an adaptation cannot count
independent rounds or pass this workflow's full completion gate. Never invent
tool calls, model selection, results, or fresh contexts.
