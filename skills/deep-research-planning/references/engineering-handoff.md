# From research to software delivery

Read this when the research outcome is an implementation plan. Keep the existing
task record and record only what an implementer and independent evaluator need.

| Handoff item | What makes it usable |
| --- | --- |
| Behavior | Inputs/outputs, important error/null/empty/size semantics, examples and non-goals. |
| Architecture | Responsibilities, information each module hides, interfaces, dependency direction, state/lifecycle ownership and compatibility. |
| Alternatives | Meaningfully different options considered for consequential boundaries and why the selected one meets the goal with less complexity. |
| Assumptions | Supported premises, evidence, unresolved premises and what would change if they fail. |
| Implementation | Coherent bounded work, dependencies, affected callers, allowed paths and existing team assignments. |
| Tests | Real units to test, real module components to compose, external substitutes, expected outcomes, success/edge/failure/boundary cases and required higher-level evidence. |
| Evaluation | Architecture and coding-quality criteria alongside behavior, actual artifact to inspect, non-author reviewer and final acceptance owner when assigned. |

Apply Ousterhout's complexity, deep-module and information-hiding principles to
the actual task. Explain how the chosen boundary makes a realistic change easier;
do not justify architecture with a pattern name, class count or passing tests.
Substantial new abstractions benefit from an alternative sketch before coding.

```text
Research acceptance met and implementation authorized?
  no -> finish/checkpoint research with actual limits; do not imply authority
  yes -> hand contract to develop or assigned implementer
         -> unit behavior -> real module composition -> relevant higher levels
         -> non-author evaluates the actual implementation and evidence
         -> specific repair and affected recheck -> assigned acceptance

Implementation reveals a false premise?
  local defect -> focused repair/test
  foundational design decision affected -> investigate that decision with evidence
  substantial coupled unknowns -> bounded research phase, then a revised handoff
```

Do not restart a settled investigation for every test failure. If resuming an
existing research task, preserve its actual config/counters and remaining bounds;
a new investigation needs its own clear scope. Delivery tests are not research
iterations. During a research phase its primary owns that phase's accounting;
the delivery workflow resumes when the handoff is available.

Independent evaluation of the plan does not cover later code. Provide original
requirements, source evidence and known failures before the preferred conclusion;
then have the non-author inspect the actual result. Identify it by ordinary
version/diff references; no routine hash manifest or duplicate snapshot archive.
