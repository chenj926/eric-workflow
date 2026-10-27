# Configuration and host boundary

## Natural language to task JSON

The agent interprets the user's prompt and edits a **task copy** of
[workflow.default.json](../assets/workflow.default.json). The optional Python
helper owns configuration validation. The installed template stays read-only.

Use the latest explicit user choice, then previously explicit task settings,
then inferred task choices, then template defaults. Explicit per-role fields
override inherited evaluate fields. Keep a short table in the session record:
field, value, source (`user`, `existing`, `inferred`, `default`, `dispatch`), reason.
A new prompt may change any supported setting; show the consequential changes and
validate again before dispatch. Never lower a user-set model, effort, budget,
or acceptance criterion merely to bypass a failure. An inferred choice can be
revised transparently as evidence changes.

Examples:

- “Investigate competing explanations; at least 3 rounds, no more than 2 agents
  at once” → `workflow.min_iterations=3`, `agents.delegation.concurrency=2`.
- “Use this host's model X to evaluate at high; exploration at medium” → set
  both the model and effort for each selected role. Check both pairs against the
  real host first; model X is an example, not a literal default.
- “Independently reproduce the key result every round” → add `reproduce` to
  `required_roles_per_iteration`; select its model and effort, while an unset
  local attempt limit still inherits from evaluate.
- “I don't know which settings to use” → apply the routing defaults automatically.
  Ask a single material first-round question if needed, such as whether
  the goal is a quick feasibility decision or a deeper evidence-backed plan.

Defaults: minimum 5 valid project iterations; evaluate required; optional
explore/implement/reproduce; automatic bounded-role routing; at most 2 local
attempts; delegation depth 2; shared budget; runtime-bounded concurrency.
The template uses `model: auto` and `reasoning_effort: auto`. The primary applies
[model-selection.md](model-selection.md) without asking the user to select every
worker. The helper's `auto`/`auto` is a bounded-work default: `latest_terra/max`,
or supported `latest_sol/xhigh` when Terra is unavailable. Before resolving, the
primary judges the actual task. For long-horizon coupled work, it selects
`latest_sol` with `xhigh`, or explicit `max` for a concrete deeper reasoning need;
for simplest direct work it selects `latest_luna`. Those selections can be task
profiles or one-dispatch overrides. Leaving every role on `auto` does not perform
task-based routing and must not become a cheapness-driven Terra default. The
helper has no task, cost or quality classifier. `reasoning_effort: auto` supplies
the chosen family's default (Sol uses xhigh); max must be selected explicitly by
the primary when justified. This is automatic agent setup, not a user form.
Aliases come from observed host capabilities; legacy `recommended_evaluator`
aliases with explicit effort still work. The head's model and reasoning remain
the user's current selection. Direct head work needs no child profile.

`auto` values must become concrete before work is dispatched: acceptance criteria,
maximum attempted iterations, and maximum agent calls. Model and effort may stay
`auto` in the task config; resolution supplies concrete dispatch parameters.
An explicitly authorized native no-control adaptation selects
`null` for effort. Choose finite limits from the task, explain the choice briefly,
and reserve capacity for evaluation and repairs. If extreme verification uses
two independent contexts and adversarial follow-ups, reserve their calls, slots,
and depth in the same shared budget. For a medium research task, 5 minimum /
8 maximum iterations / 20 agent calls is an example, not an extra default or
promise of sufficient budget.
Time, cost, data-access, and other user constraints belong in the same task brief;
do not claim automated token or cost enforcement.

Only `model`, `reasoning_effort`, and `local_max_iterations` inherit by field;
roles, write permissions, independence, and responsibilities do not. The helper
retains field inheritance for existing configs and validates every effective pair
against the host descriptor. For an explicit model with `effort: auto`, its
canonical family alias determines the default. An unknown family needs a
canonical alias or explicit supported effort; conflicting canonical aliases must
be corrected in the runtime mapping, regardless of the requested effort. `null`
means do not request an effort control and is allowed only for an explicitly
authorized native adaptation, recorded with its host evidence. It is not a silent
replacement for an explicit `max` or `xhigh`. Do not map another vendor's
settings to OpenAI labels without documented support. Required independent
evaluation and shared budgeting are workflow invariants; removing them defines
a different, explicitly limited mode.

## Task defaults and one-dispatch overrides

The primary may change an inferred choice for the next dispatch as the task or
evidence changes. No routine user confirmation is needed. Explicit user pins,
budgets, permissions and acceptance requirements still constrain that choice.
Within those constraints, a dispatch override takes precedence over the task
profile, which takes precedence over the routing default. An override is local
to that call; change the task profile only when the new choice should persist.

Use `dispatch_overrides` in the Python API or `--overrides <path>` in the CLI.
The JSON maps selected roles to profile fields, for example:

```json
{
  "evaluate": {"model": "latest_sol", "reasoning_effort": "max"},
  "explore": {"model": "latest_luna"}
}
```

Here max represents a task-specific deeper evaluation need, not a blanket review
default. A model-only override resets that role's effort to `auto`, so it gets the chosen
family's default. Include `reasoning_effort` when explicitly overriding it, or
when an existing user constraint requires retaining it. Overrides never mutate
the task config or runtime descriptor, and an evaluate override does not flow
into other roles. Unknown/unselected roles and unsupported pairs fail visibly.
Without overrides, the next resolution returns to the task defaults. Record
consequential overrides and their reason in the existing session record.

Each started child uses its resolved pair for that invocation. Changing the next
dispatch does not switch a running child's model; replacing it requires another
call and consumes the same shared budget.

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
acceptance, resolves automatic model/effort defaults, checks supported pairs,
and prints concrete profiles, dispatch overrides and effective limits.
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
    {"id": "observed-terra-id", "reasoning_efforts": ["max"]},
    {"id": "observed-sol-id", "reasoning_efforts": ["xhigh"]},
    {"id": "observed-luna-id", "reasoning_efforts": ["max"]}
  ],
  "aliases": {
    "latest_terra": "observed-terra-id",
    "latest_sol": "observed-sol-id",
    "latest_luna": "observed-luna-id"
  },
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
is pinned for that invocation; resolve again for a changed dispatch, task profile,
runtime or selected role, not for every tool call. Nested work also consumes that
allowance and the applicable slots and logical depth; no child makes hidden calls or receives unassigned
orchestration authority.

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
