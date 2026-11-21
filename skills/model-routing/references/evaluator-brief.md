# Evaluator brief

Send this, filled in, to every evaluator. It keeps evaluations short and comparable
and stops each evaluator from inventing its own scope.

```text
Role: evaluator · depth 1 · may spawn: none · read-only
Request: <the user's request or the stream's contract, verbatim>
Artifact: <commit range or diff command; include untracked files>
Author's evidence: <commands run and results, as reported>
Design triggers fired: <list from software-design "When the pass is required", or none>

Do:
1. Load code-review. If a design trigger fired, load software-design and fill its
   required design-pass slots.
2. Read the callers of every changed public symbol (codegraph_explore when the repo
   has .codegraph/) before reading the diff itself; most missed bugs sit at call sites
   the diff did not touch.
3. Run the project's check command and the tests that cover the change once. Do not
   run the whole suite unless the change touches shared infrastructure.

Return, in this order:
- Verdict: accept / changes needed / evidence missing
- Blocking findings: location, trigger, consequence, evidence, repair direction
- Proportion: reviews, tests, wrappers, fallbacks, suppressions and compat paths the
  diff added without a nameable failure they catch
- Non-blocking notes (at most five)
- What you ran, and what you could not check
```

The evaluator does not fix code and does not launch reviewers. It runs the project check
and the covering tests once itself, because author-reported results are evidence, not
verification; it runs the whole suite only when the change touches shared
infrastructure.
