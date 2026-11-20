---
name: develop
description: Carry a software change from requirements or a given contract through design, implementation, tests, independent checks and docs. Use for a feature, fix or refactor delivered end to end, or for a bounded implementation handed over with an explicit contract (from the primary, a plan, or a research handoff).
---

# Deliver a software change

One invocation carries the change to a reviewable result. It selects the focused
skills it needs (software-design, test-behavior, code-review, writing, perf-insight)
by calling the Skill tool at the point they apply.

## Pick the entry

- **Full delivery**: starts from a goal or requirements. Recover the context (existing
  code, a feature in an existing system, or a new module), the constraints, current
  edits and your role.
- **Bounded mode**: starts from an explicit contract (behavior, interfaces, allowed
  paths, acceptance cases). Skip ahead to implementation; return a ruling or question
  only if the contract contradicts the code you find.

In a user-defined peer team, do only your assigned part and report where the team
reports (see `coordinate`).

As primary, stay technically engaged: read the core code and contracts yourself,
resolve module ownership, interfaces and invariants before parallel work depends on
them, and inspect actual diffs and test output from workers. Call the Skill tool
with "model-routing" to choose workers and compositions.

## Flow

```mermaid
flowchart TD
    A[Goal or contract, role, evidence] --> B{Requirements and design adequate?}
    B -->|bounded gap| C[cogfree: assumptions / verify / compare]
    B -->|coupled unknowns| D[deep-research-planning]
    C --> B
    D --> B
    B -->|new module, interface or cross-module change| S[software-design: before-code moment]
    S --> F
    B -->|yes| F[Implement coherent units with tests]
    F --> G[Compose real components; integration tests where risk lives]
    G --> K[Checks: run it, spec compliance, design and quality, audit if high-stakes]
    K -->|findings| L[Fix the specific gap; recheck what it affected]
    L --> K
    K -->|clean| M[Docs and delivery report]
```

For substantial work, keep a compact contract in the task record: expected behavior,
design boundaries and why, important assumptions, acceptance cases, owners. A small
clear fix needs a correspondingly small plan.

If a finding refutes the chosen design's core premise, name the premise, the evidence
and the viable alternatives, and investigate that decision; keep unrelated accepted
work. A failing unit test calls for focused diagnosis, not a new research program.

## Write code the next reader can change

- Intention-revealing domain names; types that state contracts; parsing, policy,
  storage and presentation kept apart. Comments give reasons, units and invariants.
- Validate at the boundary that owns the data; trust internal contracts already
  established there. Real boundary failures raise actionable errors and keep the
  specified rollback or cleanup.
- Add a wrapper, knob, retry, registry or abstraction only for a demonstrated need.
  Checksums and manifests only for a real integrity requirement; existing required
  checks stay.
- Before writing a new function, class or helper, look for one that already owns
  that job (`codegraph_explore` when the repo has `.codegraph/`, otherwise search),
  plus the standard library and existing dependencies. Reuse or extend it.
- Replacing something means deleting it. Update every caller in the same change and
  remove the old function, flag, alias or branch. Compatibility code stays only at the
  external boundaries the project's AGENTS.md lists (wire protocols, stored formats,
  published APIs).
- Numeric and array work runs in NumPy, PyTorch or another compiled library; a Python
  loop over elements of numeric data is a defect to fix, not a style choice.
- UI work: if a UI design skill such as taste-skill is installed, use it. If not, tell
  the user once per session that installing one is strongly recommended
  (`https://github.com/Leonxlnx/taste-skill`), then use the project's design tokens
  and check the result in screenshots at phone, tablet and desktop widths.
- Consider algorithmic cost, repeated queries, copying and resource growth at the
  expected sizes; on a hot path call the Skill tool with "perf-insight".
- You share the checkout: preserve others' edits and arrange file transfers before
  touching a file someone else owns, docstrings included.

## Tests and checks

Call the Skill tool with "test-behavior" to choose tests. Then run the four kinds of
check, each catching different failures: run it fresh; check spec compliance against
the request line by line; the design and quality pass (`code-review` with
`software-design`); and an independent audit for high-stakes or primary-authored work.
Repeat a check after a change, not as a ritual.

| Stage | Implementer | Independent evaluator |
| --- | --- | --- |
| Before substantial code | Requirement, module responsibilities, alternatives considered, acceptance cases | If assigned early, probe costly design uncertainty from the requirements |
| Candidate ready | Actual diff and new files, test evidence, negative results, limitations | One broad pass: task fit, design, code quality, tests, state and failure behavior |
| Findings | A fix, or counterevidence | Owns findings and their closing checks; accepts any fix meeting the same contract |
| Recheck | Re-run what the fix affects | Re-inspect corrected parts and conclusions the fix invalidated |

How many evaluators and when follows the tier in `model-routing` (one per
deliverable; two only for the high-impact cases it lists). A missing required
evaluator is reported as an open gate.

## Finish

Identify the reviewed artifact by commit or diff. Report delivered behavior, the
design choice and its reason (the software-design Design note when a trigger fired),
test and check results, rulings, review outcome and remaining limits. Add one
Proportion line with counts: evaluators launched, tests added, new public symbols,
lint or type suppressions added, lines deleted. Extra reviews, tests, wrappers and
fallbacks that catch no nameable failure are defects, the same as missing ones. When budget runs out or a gap has no useful resolution, report the
partial result and the specific blocker with a resume point. The assigned acceptance
owner records the final decision.
