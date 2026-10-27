---
name: code-review
description: Independently review an implementation against its task, architecture, code quality and unit/integration evidence. Use for a complete code evaluation; deepen design or state analysis only where the actual change needs it.
---

# Review the whole change

Evaluate whether the change solves the requested problem with maintainable
architecture and clear code. Passing tests is one part of acceptance. This is
the broad review entry; design-review and state-review are optional deeper
lenses, not mandatory extra agents or approval rounds.

## Form criteria, then inspect the candidate

Read the user's goal, constraints, intended architecture, callers and relevant
contracts before the author's conclusions. For a consequential new design,
establish likely failure and maintenance risks before reading other reviews.
Then inspect the actual code, new files, tests and relevant connections. Include
dirty changes when reviewing a working checkout; a bare HEAD is insufficient.
Keep the artifact identifiable with a commit/diff or a named stable copy. Do not
require SHA-256 manifests, archives or provenance infrastructure for routine work.

Independent evaluation uses a non-author context. If you wrote the candidate,
label this a self-review and leave the independent gate to the assigned reviewer.
Stay read-only unless repair is assigned separately. If you author a repair, a
non-author must verify it when independent acceptance is required.

When authorized to delegate review, preserve the head's model/reasoning and peer
assignments. Use latest Luna/max for simplest direct extraction, Terra/max for
bounded moderately complex review, and Sol/xhigh for long-horizon coupled
judgment, with max for a concrete deeper reasoning need. Judge uncertainty,
coupling, consequences and verification before cost. Adversarial reviewers form
independent judgments, then bounded challenges to both sides' material claims;
the current primary inspects the
evidence without favoring Sol. The usual Astra head can investigate or adjudicate
directly without another Astra child. Its own candidate retains any required
non-author review. Resolve supported pairs and keep calls within the shared budget.
Apply routing defaults automatically; a primary-selected override affects only
that dispatch unless deliberately persisted, and must respect user constraints.

## Inspect the relevant contracts in one complete pass

| Dimension | What to establish |
| --- | --- |
| Task correctness | Actual inputs, outputs, allowed errors, compatibility and acceptance examples match the requested behavior; no unrelated scope expansion. |
| Architecture | Responsibilities, dependency direction and state ownership are clear. Interfaces hide meaningful knowledge. A realistic change does not require scattered policy edits or a maze of shallow helpers. |
| Code quality | Names distinguish domain concepts; types make contracts useful; functions are cohesive; control flow, error handling and comments are understandable; conventions fit the project. |
| Efficiency | Algorithms, repeated queries, copying, blocking work and retained resources are appropriate for the expected workload. Performance claims have evidence. |
| Tests | Real units are called with substituted dependencies where useful; real module components are composed. Success, edge, failure and relevant size/null cases have independent oracles. |
| State and boundaries | Ordering, asynchronous interleavings, cancellation, transactions, security and resource lifecycle are checked where the changed contract depends on them. |
| Documentation | Public promises, examples, types, units and failure semantics agree with the implementation and evidence. |

Apply Ousterhout's principles: reduce change amplification, cognitive load and
obscurity; build deep modules; hide design decisions; make code obvious. Seek
red flags such as leaked representation, temporal decomposition, repeated
knowledge, pass-through layers, vague names and hard-to-describe interfaces.
An architectural defect can block acceptance without a failing runtime test,
but the finding must explain concrete coupling, comprehension or change cost.

Avoid critique that increases complexity. Do not demand a class per function,
an interface for every dependency, tiny helpers, speculative extensibility,
duplicate validation, broad fallbacks or automatic retry. Validate real boundaries
and preserve necessary invariants. Hashes are justified by a real integrity or
content-identity requirement, not merely by the existence of a file or review.
Useful adapters, type hints and required checks remain legitimate.

Read [evaluation choices and examples](references/evaluation.md) when deciding
whether a concern is material, a test is false evidence, or a further review is
needed. If deeper design/state reasoning is necessary, do it or use an available
focused skill; this skill remains usable on its own.

## Return a decision the owner can act on

For a material finding report location, trigger or realistic change scenario,
consequence, supporting evidence, repair direction and closure check. Distinguish
blocking defects, useful nonblocking improvements and unresolved hypotheses.
Do not fill a quota, block on personal style preferences, or ask for a rewrite
when a simpler correction satisfies the same architecture and contract.

State reviewed scope, checks actually performed versus author-reported checks,
and remaining limits. Conclude whether the reviewed scope meets the criteria,
needs changes, or lacks required evidence; do not claim wider authority. The
user/designated acceptance owner makes the final decision where applicable.

The implementer responds with a fix or evidence-backed disagreement. Reinspect
the changed artifact and affected conclusions before closing a finding. Aim for
one broad initial pass; later passes follow actual changes or unresolved risks,
not a mandatory review cycle. A clean review with no material findings can end.
