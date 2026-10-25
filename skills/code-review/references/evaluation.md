# Evaluation choices

Architecture guidance is paraphrased from John Ousterhout, *A Philosophy of
Software Design*, second edition: complexity (2), strategic design (3), deep
modules and information hiding (4–6), layers and decomposition (7–9), exceptions
(10), alternatives (11), comments/naming/obviousness (12–15, 18), tests (19) and
performance (20). Our review roles and four testing layers are workflow choices,
not a taxonomy prescribed by the book.

## Decide what kind of issue you found

```text
Can you identify a violated requirement or a concrete maintenance cost?
  no -> inspect a bounded example; otherwise label a preference/uncertainty
  yes -> locate the responsible boundary and affected callers
         -> test, trace or explain the concrete consequence
         -> suggest the smallest coherent correction, not just another guard

Does the evidence test the claimed behavior?
  operation under test mocked -> no evidence about that operation
  production unit + fake external dependency -> unit evidence
  real module components composed + fake external I/O -> module integration
  real cross-module/provider/system boundary -> only that exercised boundary

Must review continue?
  changed artifact / unresolved material concern / required check -> focused work
  criteria met and no material finding -> finish
```

## Distinguish useful findings from rituals

- A service creates one row and then updates bindings using real module code,
  but rollback tests replace the entire service with an AsyncMock. The claimed
  failure recovery has not been exercised. Test the real service with a failing
  external store and assert the agreed post-failure state.
- Two modules independently normalize the same binding policy. Adding one valid
  binding form would require coordinated changes. Give the policy one owner;
  an interface-only rename or an extra facade does not remove the leakage.
- A wrapper translates a vendor's representation into the domain contract.
  Its short body is not itself a defect. Inspect what knowledge it hides before
  recommending removal.
- A review handoff adds a cryptographic manifest service although all participants
  inspect the same stable diff. There is no demonstrated integrity threat or
  content-addressing need; a commit/diff or named copy is sufficient. Conversely,
  do not remove a protocol-required digest or a real content-addressed key.
- A public operation has ambiguous names, missing useful types and an avoidable
  repeated full-table scan. Explain the ambiguity and expected workload cost;
  use existing conventions and a simpler algorithm before proposing a framework.

## One strong first delivery

Review the requirement, boundary design, implementation and test matrix together.
If an early architectural uncertainty is costly, provide a brief design assessment
before large implementation work. That can prevent rework; it does not replace
reviewing the final code. Routine work needs no separate architecture ceremony.
Only substantial corrections invalidate affected conclusions. Do not ask the user
to reread an unchanged document or reapprove a settled design after each test fix.
