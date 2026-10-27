---
name: develop
description: Carry a software task from requirements and architecture through implementation, unit and module integration tests, independent evaluation and documentation. Use as the single entry for complete feature, fix or refactor delivery, selecting smaller methods only when needed.
---

# Develop a complete software change

One invocation carries the authorized task to a reviewable result. The user
does not need to invoke implement, test-behavior, code-review and write-docs
separately. This workflow selects their methods when useful and can perform
bounded reasoning directly when a peer skill is unavailable. All peers remain
independently callable; no new runtime scheduler or hard dependency is required.

## Establish scope and responsibility

Recover the goal, existing code/feature/new-module context, user constraints,
current edits and your assigned role. A full-delivery assignment can own the
overall task. In a user-defined peer team, execute only your assigned part and
communicate at the chosen place; loading this workflow does not grant authority
over the other sessions. Use coordinate's role-participation protocol when useful.

For a full-delivery assignment, the primary actively owns technical progress from
requirements through acceptance. Read the core implementation and contracts,
identify consequential assumptions, and compare alternatives for consequential
design choices. Resolve module ownership, interfaces and invariants before
parallel work depends on them.
Keep the plan current as evidence changes. Delegate bounded implementation or
investigation, while retaining critical design, cross-module reasoning and
integration. Inspect actual diffs and test evidence; require specific repairs or
counterevidence where a contract is unmet. Judge the integrated result against
the original acceptance criteria within assigned authority. A green summary or
two agreeing children is insufficient, and primary-authored work retains required
non-author review. In a peer team, apply this responsibility only within your role.

When the task involves authorized subagents or several assigned peer hosts, use
coordinate-dev to connect this delivery flow to their work. It is the collaboration
branch inside develop, not a second workflow to restart. One user invocation is
enough. Each peer may delegate within its own role and actual host capabilities;
its children return to that peer for inspection and integration. Keep the user's
peer assignments, review ownership and communication location intact. If that
skill is unavailable, use the mode guidance below without inventing runtime tools.

Keep the user's head model and reasoning. The usual Astra primary can work
directly on a difficult contract, diagnosis or dispute; no extra Astra is implied.
Use latest Luna/max for simplest direct children, Terra/max for bounded
medium-horizon or moderately complex work, and Sol/xhigh for long-horizon coupled
work, with max for a concrete deeper reasoning need. Judge fit from coupling,
uncertainty, consequences and verification before cost; do not choose Terra merely
to save money or Sol/max for reassurance. The primary adjudicates adversarial findings against
actual evidence without favoring Sol; its own repairs retain required non-author review.
Resolve supported child pairs and preserve shared budgets and peer roles.
Apply these defaults automatically. The primary may override a future dispatch
within user constraints without persisting it to task defaults or asking the user
to select each worker.

For substantial work, keep a compact task contract: expected behavior, architecture
boundaries and reasons, important assumptions, required unit/integration evidence,
remaining external checks, ownership and acceptance. Reuse a current research
handoff. Small clear fixes need a correspondingly small plan.

## Follow the delivery tree

Read [decision trees and role modes](references/decision-trees.md) for the detailed
branches. This is a dependency flow, not a mandatory skill-call sequence:

```mermaid
flowchart TD
    A[Task, role and current evidence] --> B{Requirements and architecture adequate?}
    B -->|No, bounded gap| C[Inspect / assumptions / verify / compare]
    B -->|No, substantial open investigation| D[deep-research-planning phase]
    C --> B
    D --> E[Accepted design and implementation handoff]
    E --> B
    B -->|Yes| F[Implement coherent units and unit tests]
    F --> G[Compose real module components and integration tests]
    G --> H{Cross-module or real-system evidence required?}
    H -->|Yes| I[Run the relevant boundary checks]
    H -->|No| J[Independent evaluation of the current artifact]
    I --> J
    J --> K{Material issues or missing required evidence?}
    K -->|Yes| L[Resolve the specific gap; recheck affected conclusions]
    L --> J
    K -->|No| M[Finish docs and concise delivery; recheck changed promises]
```

When a gap has no useful authorized resolution or a finite budget is exhausted,
report the partial result and specific blocker; do not loop, fabricate progress
or silently extend the budget. A named required unavailable reviewer/check remains
incomplete. For small low-impact work, use direct acceptance when the user's
policy permits it; a diagram does not impose an extra reviewer on a typo fix.

## Architecture is part of the result

Apply *A Philosophy of Software Design*: reduce dependencies and obscurity, hide
design decisions behind deep modules, keep one owner for each policy/state, and
make common use and code intent clear. For a consequential new boundary compare
materially different designs before large implementation. Treat red flags as
evidence to investigate, with a concrete change/cognitive cost, not a violation
quota. Naming, useful types, efficiency and clear failures matter alongside tests.

Use the smallest coherent design that meets current requirements. Do not add
speculative abstractions, layers, repeated defensive checks, retries or SHA-256
manifests as a default workflow. Preserve mechanisms justified by actual contracts.
A strong first candidate reduces human review effort; it cannot guarantee no
defects or eliminate independent feedback.

## Select methods autonomously at branch points

Use decide or equivalent reasoning when the next action changes: uncertainty,
new evidence, a test failure, a handoff or a review finding. Use assumptions for
consequential premises, verify for claims, compare for real alternatives and
prioritize for competing gaps. These cognitive methods are grouped under optional
`cogfree` in this collection; if it is absent, reason directly. Use only the
method that matters to this branch. Do not ask the user to choose each skill, run
every method, or load a skill before every tool call.

Functional work normally establishes relevant unit behavior, then real module
composition with only external dependencies substituted. Add multi-module/system
checks for the affected claims and project requirements. Prose-only work and a
pure unit with no composition seam need no artificial integration fixture. A
fake-backed pass does not close a real-provider or device requirement.

Before claiming coverage, compare the actual tests with the requested behavior,
edge, failure and boundary cases. For collection updates, include meaningful
null/empty, one/two, large-batch, partial/full and invalid/failing cases according
to the contract, or state why a case does not apply or remains untested. A few
small examples do not establish large-input behavior. Use test-behavior's focused
case guidance when available; do not let a green aggregate hide omitted cases.

Use implement for a bounded artifact and code-review for broad independent
evaluation. Design-review/state-review deepen actual concerns; they do not each
need a worker. Target one complete initial review and affected rechecks. Evaluator
is a role, not another mandatory skill or a self-approval step. In peer teams,
keep the user's designated evaluator and let it write its own findings.
The adopted high-impact team workflow retains two distinct non-author broad
reviewers for that initial round unless explicit user/project requirements
override it; missing required roles remain a reported setup gap.

## Hand off and finish

During a deep research phase, its own configuration and primary own research
iterations and shared-call accounting. Resume this delivery flow from its accepted
design and open evidence; do not run competing schedulers or count test passes as
research iterations. Plain delivery has no minimum research-round quota.

Respect file ownership, preserve independent judgments, and identify the reviewed
artifact with a commit/diff or simple stable label. After repairs and writing,
recheck only invalidated conclusions. Report delivered behavior, the architecture
choice and reason, unit/integration results, independent review outcome and
remaining limits. Let the assigned acceptance owner record the final decision.
