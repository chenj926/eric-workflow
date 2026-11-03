# Maintaining this skill collection

`skills/` is the canonical source. Each immediate child is a self-contained skill whose
folder and frontmatter `name` match. `cogfree` groups its cognitive operations as
references (method arguments, not separate skills); keep its local adaptations and
record provenance and notices in README and the relevant licenses.

## How skills here are written

- **Description decides discovery.** Only `name` + `description` are always loaded,
  so the description states what the skill does and the observable situations that
  should trigger it (symptoms, user phrases), in under ~400 characters.
- **Add only what the model doesn't already know.** Each instruction should change a
  decision a capable model would otherwise get wrong. Generic engineering advice,
  repeated disclaimers and restated authority rules cost context and dilute the rules
  that matter.
- **Say what to do and why.** Prefer a positive instruction with its reason over a
  "do not" list; a reason lets the model handle cases the text doesn't name. Avoid
  emphasis words (CRITICAL, MUST, ALWAYS); current models over-apply them.
- **Match freedom to fragility.** Exact commands where a step is fragile; principles
  and examples where several approaches are valid.
- **One home per rule.** Model routing lives in the global AGENTS.md and, for hosts
  without it, `coordinate-dev/references/model-routing.md`. Other skills point there
  in one line. Shared rules (no fake success, evidence before done, scope) live in the
  global file and are not restated per skill.
- Entry `SKILL.md` stays short (aim < 120 lines); conditional detail goes in
  references one level deep. No required dependencies between peer skills.

## Evaluating a change

- **Outcome, not string presence.** Run realistic tasks with fresh context and inspect
  what the agent did. Author review and grep checks don't establish behavior.
- **Baseline first.** Compare with the same task run without the skill (or with the
  previous version). Keep a change only if it fixes an observed failure or measurably
  improves the result.
- **Negative cases.** Include tasks where the skill should not trigger or should stay
  small (a typo fix, a one-line lookup); over-triggering and over-process are failures.
- **Held-out cases.** Keep some scenarios out of the tuning loop. When a scenario
  fails, fix the underlying principle rather than adding a rule that names that
  scenario; otherwise the skill overfits its own tests.
- **Deletion test.** Periodically remove a rule and rerun; if nothing changes, the
  rule was dead weight.
- **Test on the smallest tier** (Luna/Haiku) as well as the head, since workers load
  these skills too.
- For executable changes, run the unittest suite and package checks in
  `docs/validation.md`. Keep evaluation outputs outside the published tree.

Review contributed diffs before accepting them. Routine maintenance does not edit
installed copies, unrelated projects, account configuration or the upstream fork.
