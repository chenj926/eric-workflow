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
- **Give the reason.** A rule with its reason lets the model handle cases the text
  doesn't name.
- **Match the form to the failure.** A discipline failure (the agent knows the rule
  and skips it under pressure) gets a firm rule plus the red flags that precede the
  slip. A shape failure (wrong structure of output) gets a positive recipe of what
  the output is. An omission gets a required slot in a template. A conditional rule is
  keyed to an observable condition. Avoid "do X unless Y" nuance clauses; write the
  exception as its own condition.
- **Match freedom to fragility.** Exact commands where a step is fragile; principles
  and examples where several approaches are valid.
- **One home per rule.** Shared material lives inside the skill that owns it; other
  skills reach it by calling the Skill tool with that skill's name, never by a file
  path outside their own folder. Model routing lives in `model-routing`.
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

## Lessons

Record a verified big success or edge failure here: date · success or failure · what
happened · the rule or path it implies · evidence. When a lesson recurs, move it into a
test, a check in `scripts/check_package.py`, or a rule above, and delete the entry.

- 2026-11-03 · failure · Deduplicated model routing by pointing every skill at the
  user's global AGENTS.md, which other installs don't have. Shared material now lives
  in `model-routing` and is reached through the Skill tool. Evidence: `lean-redesign`.
