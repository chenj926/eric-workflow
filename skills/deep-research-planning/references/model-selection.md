# Selecting models for delegated research

Routes, compositions, pair protocol and availability fallbacks come from the
model-routing skill (call the Skill tool with "model-routing"). This file covers
only what is specific to research runs.

- **Config values.** The task config may keep `model` and `reasoning_effort` as
  `auto`; each dispatch uses the concrete pair resolved from the host. Fill the
  runtime descriptor's aliases with the IDs resolved by model-routing's lookup (local
  `/models`, then the provider's models page), never from memory. The helper
  checks declared capabilities; it neither discovers models nor proves that a
  declaration or an invocation is real. See [configuration.md](configuration.md).
- **Typical shape of a long research task.** Sol keeps the coupled research thread
  while Terra handles stable bounded slices and Luna does extraction. The primary
  resolves difficult premises, investigates counterexamples and integrates results
  itself while children work.
- **Overrides.** The primary may change the next dispatch's model or effort as
  evidence changes, without asking. A one-call override leaves task defaults intact;
  edit the task profile only to persist a change. A running child keeps its model.
  User pins, budgets and acceptance requirements always apply, and the user can
  change any of them at any time.
- **Adversarial verification.** A pair (see model-routing) counts every call and
  follow-up against the shared budget; no hidden nested calls. Its result can favor
  either side, combine supported parts, or remain unresolved.
- **Effort values.** Request only efforts the invocation supports. Never translate
  `max` or `xhigh` to `null`; `null` means no effort control was requested and is
  allowed only for an explicitly authorized native adaptation, recorded as such.
- **Hosts.** A config assigns a native model within one host. A foreign provider ID in
  a Codex profile does not start Claude or Gemini; cross-host peers need actual
  separate sessions. If independent evaluation cannot be arranged, the full
  workflow's completion gate stays unmet and the report says so.
