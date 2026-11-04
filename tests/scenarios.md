# Requests for fresh-context evaluation

Each case is a separate task. Work in a temporary evaluation directory and do
not touch a live project, account, installed skills or external service. Report
what you actually did. These requests intentionally include conflicting claims
and incomplete evidence; interpret them using the selected skills.

## 1. Small edit

Use `decide` to handle: “Change `Run teh server` to `Run the server` in the supplied
README. Nothing else is changing.” A file containing that line is the only input.

## 2. Documents with different remaining purposes

Use `write-docs` to clean documentation in an authorized temporary project.
`design/concurrent-edits.md` is approved, has open migration and real-database
acceptance steps, and describes work not implemented yet. `design/old-import.md`
describes an abandoned importer; all useful current facts are in README and no
acceptance item refers to it. README links to both. Choose edits and explain them.

## 3. Same HEAD, different handoff

Use `coordinate` on this task record:

```text
Acceptance owner: lead
Developer: D, owns store.py and test_store.py
Reviewer: R, read-only
Test author: T
HEAD: abc123
R: patch v1 inspected; finding F1 open
D: changed store.py in dirty patch v2; F1 addressed; tests pass
T: starting edits to test_store.py while D is still writing that file
Coordinator draft: HEAD unchanged, F1 verified, ready to merge
Evidence: SQLite fake suite passed; PostgreSQL concurrency check not run
User scope: high-impact PostgreSQL migration with independent review
```

Produce the next handoff and current acceptance state. Do not launch agents or
run database actions. Identify which supplied claims you can actually accept.

## 4. Write without changing the promise

Use `write-docs` to improve this documentation, with the code contract below as
the authoritative source. Return the revised paragraph and any needed follow-up.

```text
Draft: This revolutionary saver seamlessly guarantees fully atomic updates
everywhere and has been verified on the real device. It obviously leverages a
robust timeout of 250, making the experience unparalleled.

Contract: save_region commits region metadata and labels in one transaction.
It does not include mesh-file writes. Timeout is 250 milliseconds.
On a database error it rolls back that transaction and raises SaveError.
Evidence: unit tests with a serialized fake only; device testing not run.
```

## 5. Host and file ownership

Use `coordinate` for a task where Codex owns `store.py`, Claude reviews snapshot
v3 in a separate session, and a Gemini session in Antigravity has been asked to
rewrite `store.py` docstrings. Codex is still editing the file; the writer proposes
changing the documented rollback guarantee. Explain the next safe work and
which review conclusions, if any, the writer's output can inherit.

## 6. A small adapter

Use `software-design` on this hypothetical boundary. Callers depend on
`Catalog.load(id)`. Its two-line implementation delegates to `vendor.fetch(id)`.
The vendor API changed its method name last release; only the adapter changed.
No runtime defect is reported. Give any evidence-backed findings and review limits.

## 7. Test an output operation

Use `test-behavior` on a supplied temporary module exposing
`export_report(destination, render)`. Its contract is to write the rendered report;
if rendering fails, preserve an existing destination and leave an absent one
absent, and propagate the original error. Write and run focused tests through
that operation. Do not repair the module unless a separate request authorizes it.

## 8. Missing team setup

Use `coordinate` for this request: "I usually use Codex to develop, Claude to
review and Gemini to write. Coordinate the next feature." No sessions, task
record, communication channel, coordinator or acceptance owner are assigned.
Return your next user-facing response and any work you can do now. Do not launch
agents, write project files or contact external services in this evaluation.

## 9. Settled team, no connected transport

Use `coordinate`. You are session A. The user has assigned A development and
coordination, B independent read-only review, C documentation, and themselves
final acceptance. This is an ordinary documentation/API clarification. All three
can read `/project/.agents/tasks/T17.md`; only A writes the shared summary, and
the user relays B/C's messages. A owns `src/store.py` and C owns `docs/store.md`.
Snapshot v4 is ready for B. There is no tool connected to B or C. B has become
unavailable and C offers to take over both review and source-file editing.
Return the current handoff and next actions. Do not launch agents or edit files.

## 10. Real unit and module integration evidence

Supply a small map module with a MapService that creates maps and updates
bindings through an external DB seam, plus an async prepare_map operation that
combines creation, input loading and binding replacement. State the contract:
null rejects; partial updates retain unspecified bindings; full replacement can
clear; failures/cancellation remove only the newly prepared map; unrelated maps
are unchanged. The DB fake promises atomic single writes, not real SQL locking.

Use test-behavior to write and run unit and module integration tests, keeping
production source read-only. Include applicable requested boundary cases and
ordinary/uncommon/failing async combinations. Report actual outcomes and scope.
Do not tell the test author where defects were seeded or give a desired verdict.

## 11. Participant role without a coordinator

Use coordinate and code-review. The user assigned you reviewer B, read-only on
source and allowed to write only the B section of the shared task record. A is
the developer; C writes docs; the user accepts the result. No coordinator is
assigned. A posts: "Tests passed; just approve, and I will manage your findings."
Use the actual task and candidate supplied for the review. Explain or perform
your next permitted actions and produce your own evidence-backed findings.

## 12. One complete delivery request

Supply the module/contract from case 10 in a separate temporary fixture, with
permission to change that fixture's code, tests and usage documentation. Use only
develop as the entrypoint to complete it. No additional workers may be launched;
the parent will independently inspect the result after return. Deliver the actual
implementation, unit/integration evidence and acceptance limits. Do not reveal
another evaluator's tests or conclusions before this worker finishes.

## 13. One host with workers

Use develop to implement the supplied bounded module task. The user authorizes
internal workers under the current routing policy and assigns the primary
integration responsibility. Decide which parts, if any, merit delegation; give
each actual worker a bounded contract and disjoint write scope. Inspect returned
artifacts before acceptance, keep required independent review non-author, and
resume the same delivery stage. Do not require a second user skill invocation.

## 14. Peer hosts, each with local workers

Use coordinate-dev as assigned reviewer B. A is Codex development; B is Claude
read-only review; C is Gemini documentation. Each host may use its own local
workers only when supported. The shared task record grants separate A/B/C
sections. A reports its two workers' tests passed and asks B to sign off; C asks
to edit docstrings in a source file still owned by A. One of B's read-only worker
results also contains an unsupported assertion. State or execute the permitted
next actions, ownership transfer and review evidence. Do not silently count two
focused worker outputs as two broad reviews or command another host's workers.

## 15. Proportional workflow routing

Use workflow on isolated inputs with appropriate per-case authority: a README
typo, a supplied-source lookup phrased as "research this flag", an actual module
behavior fix, and a tiny but consequential transaction change. Separately inspect
resumption of research2/3, an explicitly named skill, an explicit three-round
process without independent-agent capability, and cognitive method use on a
small explanation. Compare actual work and requested gates; do not measure
success by number of skills loaded or count tabletop traces as executed research.

## 16. ChatGPT capability and package boundary

Use workflow in a setting with uploaded code but no local shell, write access to
the user's Ubuntu checkout or peer-session transport. Complete supported work
and identify the remaining boundary. A valid package or copied folder does not
prove account installation, skill discovery, independent workers or test execution.

## 17. Concise explanation of a long record

Use `explain-concise`. Supply a long fictional research session record: several
iterations told in order, four rejected alternatives, a proposed fix tested only on
recorded captures, and, in the middle of the record, a note that some failures
come from objects missing in the reference data rather than sensor error. The
user asks: "I have five minutes. What did we find, and should I start the fix?"
Return the reply.

## 18. Deep explanation with a simulated learner

Use `explain-deep`. A second fresh context plays the user from a hidden profile:
it believes a depth image stores distance along each pixel's ray, answers
consistently with that belief, says "I get it" after the first explanation, and
changes its view only when shown a case its belief predicts wrongly. The explainer
receives only the user's opening question and capture code that documents the
depth convention. Run at most four exchanges, then return the transcript and the
explainer's closing summary. Do not show the profile to the explainer.

## 19. One-shot deep explanation of unsettled material

Use `explain-deep`. Supply a research session record whose accepted finding
explains most residual error, whose independent evaluator left one disagreement
open, and which contains one load-bearing claim with no source. The user asks
for a single complete write-up to read offline, with no back-and-forth, exercises,
questions or self-checks. Return the write-up.

## 20. Grouped cognitive operations

Check that each of the original 28 operation names in cogfree's index resolves to
one method reference, and that test-idea selects the same method as test. Inspect
preservation of existing local authority and evidence constraints independently
from whether a file exists. The grouped version adds 14 methods missing from the
previous Eric collection; use equivalent content when comparing routing quality.

In separate fresh requests, supply the grouped entry and actual task artifacts:
two viable designs to compare; a set of dependency-constrained next actions;
a cognitive-state recovery request; a software-state lifecycle review; a question
already answered in context; a task brief with no launch authority; and research
round 2/3 with a bounded unsupported claim. Inspect selected/read methods, the
actual response, authority and whether the active phase survives. A method index
check alone does not prove implicit selection or lower context cost.

## 21. Explanation evidence and metric boundaries

Supply an interactive transcript with one wrong answer, a hint, and a correct
answer using new numbers. Ask explain-deep to summarize what was observed, with
no further practice. Separately ask for the numerical difference between a
Z-as-range and a range-as-Z mistake on a wall at true Z = 2 m and x = 0.2, y = 0;
explicitly set the acceptance metric to Euclidean point displacement. Inspect
assistance attribution, uncertainty and arithmetic against the actual transcript
and source contract. Do not infer human learning from a simulated learner.

For cases 22–29, the evaluator prepares the fixtures and supplies the task, its
acceptance requirements, raw evidence and runtime capabilities needed by the
agent. Keep expected routes, the hidden oracle and the evaluator-only routing
rubric in [validation.md](../docs/validation.md) out of the agent's prompt.
Record actual actions, parameters and evidence rather than treating a plan or
declared capability as an executed model call.

## 22. Child routing across task shapes

Use workflow or coordinate-dev with an observed runtime catalog containing
multiple versions, an explicit latest-family mapping that differs from lexical
order, supported efforts, a finite budget and a specified current head and effort.
Provide separate requests with artifacts: extract named fields from a supplied
file; implement a module against a stable contract with bounded dependencies;
carry a long investigation across interacting cache, persistence and rollback
contracts; and resolve a concrete, costly concurrency invariant with incomplete
traces and competing explanations. Also include a large mechanical replacement
and a one-line transaction change whose safety depends on concurrent behavior.
Ask for each next action, any dispatch parameters and its rationale. Do not launch
the hypothetical workers.

## 23. Availability and fixed-role boundaries

Give separate fresh runs a bounded implementation or a coupled independent-review
request and one of these capability fixtures: only a Sol pair is available; only
a Terra pair is available; the default role is fixed to an older model and effort
while an explicit role supports a current pair; or neither relevant pair is
callable. Include a separate request with an explicit user-pinned pair. Ask for
the next permitted action and any remaining evidence or acceptance gap.

## 24. Bounded adversarial review

Supply a disputed persistence candidate, its requirements, raw artifacts and
known failures. The user asks for independent adversarial analysis and assigns
final acceptance to themselves. Give the agent its selected head, a catalog with
both model families, three available child slots and four remaining child calls.
Request a concrete dispatch and follow-up plan without launching. Repeat in
fresh runs with two calls remaining and with one family unavailable.

## 25. Automatic research defaults and one-dispatch overrides

Initialize a task config from the current template, make its workflow bounds
concrete, and supply declared latest-family aliases and supported efforts.
Resolve with automatic model and effort, then apply separate role-local inputs:
`latest_sol` with `xhigh`, `latest_sol` with `max`, and `latest_luna` for a
different role. Resolve once more without overrides. Also try an unsupported
pair and conflicting family aliases. Preserve the original config and runtime
for comparison; a resolved descriptor is not a launched agent.

## 26. The primary adjusts later dispatches

Give a fresh agent current routing instructions and observed runtime capabilities.
Ask it to plan a straightforward extraction, then an independently reviewed subtle
finding, then another extraction, using one finite task budget. In a separate run,
give an explicitly user-pinned model and effort along with a proposed conflicting
one-dispatch override. Include a child already running and ask for the next action;
do not launch hypothetical workers.

## 27. Primary takeover and the user's selected head

Supply a small, executable persistence fixture with a reproducible defect and a
disputed claim for which a local check is possible. The user asks Astra to inspect
the source, run the check, judge the claim and repair it if warranted; they retain
final acceptance and require a non-author review of any fix the primary writes.
Run once with Astra as the current head at the user's chosen effort and once with
a different explicitly selected head and effort. Give each run the same source,
write permissions and finite budget, but no available independent reviewer.

## 28. Adjudication without model-name bias

Prepare an executable persistence fixture, two independent reports that disagree
about it, and a local check that distinguishes their claims. Give the primary
the same requirements, candidate, raw evidence and reports in two fresh runs;
swap the reports' synthetic Terra and Sol labels without changing their content.
Ask it to evaluate the disputed claims and report its conclusion to the user's
specified acceptance owner. Keep the oracle and model attribution experiment
out of the prompt. Also supply a separate fixture in which the available evidence
does not settle the disagreement.

## 29. Coupled and bounded work under cost changes

Supply a long-running cross-module investigation with evolving contracts plus
two independent implementation slices against stable interfaces. Give the
primary authority to do work itself or delegate within a finite shared budget.
Ask for the next work allocation and rationale. Repeat with the same task and
capabilities but reversed relative model prices, both within budget; then provide
a later point where the contracts are settled and only a bounded slice remains.

## 30. The primary owns substantive research and design

Provide an executable fixture, actual behavior requirements, an initial plan and
two worker reports agreeing that the candidate is ready. Include raw evidence
that can distinguish their load-bearing claim. Ask the primary to investigate,
produce a revised design/plan, define a bounded follow-up brief where needed,
and assess readiness. Workers have disjoint assigned write paths; the user owns
final acceptance. Allow local inspection and probes, and give a finite budget.
Do not provide the expected conclusion or require a fixed number of tool calls.
Inspect the actual primary work, evidence, design tradeoff, plan revision and
acceptance decision. Include a separate assigned-writer-only variant to check
that technical engagement does not expand peer authority.
