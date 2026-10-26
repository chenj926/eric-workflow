# Selecting models for delegated research

The primary keeps the model the user already chose and applies the routing
defaults automatically. The user need not choose each worker's model or effort.
Use the bounded task and observed host capabilities to resolve the default pair.
The task config may keep model and effort as `auto`; the dispatch uses the
concrete resolved values.

Under the current user policy, use the latest available Luna family at `max`
for the simplest, most direct delegated tasks. For complex tasks, choose either
the latest available Terra family at `max` or the latest available Sol family at
`xhigh`, according to fit and availability. These are permitted alternatives,
not a mandatory escalation ladder or a random choice. If one complex option is
unavailable, use the other supported option without seeking renewed permission;
respect any more specific task assignment. A simple task can remain with the
primary when no suitable worker is available and the scope permits it, but a
required independent evaluation cannot be replaced by the author's self-review.

Resolve each family's latest member from the host's observed catalog or a
verified explicit runtime alias. Do not sort model names as strings, invent a
provider or model, or treat today's concrete IDs as evergreen. Verify the
selected model supports the requested effort, then record the source/date and
pin that pair for the child invocation. The helper checks declared capabilities;
it neither discovers models nor proves the declaration or invocation is real.

The primary may override the next dispatch's model or effort and revise its own
inferred choices as evidence changes, without a new confirmation question.
Explicit user task pins, permissions, budgets and acceptance requirements still
apply. A one-call override leaves the task defaults intact; edit the task profile
only to persist a change. A running child's model does not change retroactively.
See [configuration.md](configuration.md) for automatic resolution and overrides.

For unusually demanding verification, the primary may use both complex options
in separate fresh independent contexts and then assign bounded adversarial
subagents to investigate consequential points. Reserve all calls, concurrency
slots, and logical depth against the same shared task budget; no child may make
hidden nested calls. The primary resolves disagreements against evidence, not
by vote. Independent evaluators must inspect the actual candidate and must not
review their own work. A different model label alone does not establish
independence.

Only request effort levels supported by the actual invocation. Never silently
lower an explicit effort or translate `max` or `xhigh` to `null`. `null` means
no effort control is requested and is permissible only for an explicitly
authorized native adaptation; record that authorization and the observed host
limitation. If a required pair cannot be satisfied and no permitted alternative
applies, report the conflict and seek a choice rather than claiming success.
A documented fixed model can satisfy only a matching profile.

Task configuration assigns a native model within one host. A foreign provider
ID in a Codex profile does not start Claude or Gemini. Preserve the user's
cross-host peer assignments and arrange actual separate sessions with the
relevant inputs, artifacts, provenance, and findings. Fresh context and
independent judgment must be evidenced separately from model selection. If
independent evaluation cannot be arranged, state that the full workflow's
completion gate remains unmet.
