# Red flags as questions

Use these to notice symptoms. A flag becomes a finding only after you trace it to
its cause (dependency or obscurity) and the principle in
[principles.md](principles.md), and show a concrete cost.

Source: John Ousterhout, *A Philosophy of Software Design*, second edition,
book-end “Summary of Red Flags” and the sections below. These are original
paraphrases and operational questions, not copied definitions. The author's
introductory moderation principle matters: investigate the complexity signal
and compare designs in context. The counterexamples are our application guidance.

| Named flag | Question to investigate | Counterexample / caution | Book chapter |
| --- | --- | --- | --- |
| Shallow Module | Does the interface make the caller learn nearly as much as implementing the behavior would? | Short code can hide a consequential invariant or vendor mismatch. | 4, 13 |
| Information Leakage | Which design decision must several modules know and update together? | Sharing domain data does not itself duplicate responsibility for its policy. | 5 |
| Temporal Decomposition | Does an execution-phase split expose representation details across phases? | A pipeline stage can have its own coherent hidden representation and contract. | 5 |
| Overexposure | Must a common caller understand rare options or internal mechanisms? | Necessary explicit configuration can clarify a real domain choice. | 5 |
| Pass-Through Method | What abstraction or policy does this extra hop contribute? | An adapter that translates a vendor or protocol, or a facade at a boundary the project lists as external, may justify delegation. A facade kept only for internal callers is a shim: update the callers and delete it. | 7, 16 |
| Repetition | Is the same nontrivial knowledge maintained independently? | Similar syntax can implement intentionally distinct policies. | 9 |
| Special-General Mixture | Is reusable mechanism aware of a particular application's exceptions? | A correctly scoped application module is expected to know its domain. | 9 |
| Conjoined Methods | Must readers inspect both implementations to understand either? | A clear caller/callee contract can make decomposition useful. | 9 |
| Comment Repeats Code | Does the comment add a reason, invariant or assumption? | Explaining units or ownership can matter even beside simple code. | 13 |
| Implementation Documentation Contaminates Interface | Can callers find required behavior without reading implementation narration? | Observable lifetime, ordering or performance constraints belong in the contract. | 13 |
| Vague Name | Could a reader distinguish this entity's purpose from adjacent ones? | Domain-standard terms can be precise in their context. | 14 |
| Hard to Pick Name | Are several responsibilities being forced into one concept? | Unfamiliar domain vocabulary may need learning rather than restructuring. | 14 |
| Hard to Describe | Does the explanation expose mixed concepts or many special cases? | A genuinely complex mathematical contract may need substantial documentation. | 15 |
| Nonobvious Code | What fact must readers guess to understand the behavior? | A necessary algorithm can be made explicit through definitions and invariants. | 18 |

## Turn a signal into a finding

Weak: “This class is 600 lines; split it.”

Useful: “Both the editor and selection object mutate history. Adding another
gesture requires synchronizing two undo policies. Give history one owner and
verify grouped gestures, cancellation and undo/redo through actual operations.”

Weak: “This adapter only forwards; delete it.”

Useful check: identify whether it isolates a backend, translates semantics or
fulfills a caller contract. Only propose removal when its burden exceeds that
benefit and affected callers can migrate within the authorized scope.

## Historical counterexamples worth transferring

In one surface-editor review, a fake asserted a child control's visibility bit
must be false. The actual UI parent hid the child regardless; that assertion was
withdrawn. A separate 3D contour remained visible because it had no such parent,
so the actual presentation defect still needed a fix. Separate claims and test
them at the boundary capable of distinguishing them.

After selection/history gained one owner, a reviewer considered extracting all
remaining reset fields into a session container. With no demonstrated missed
reset and several distinct resource lifetimes, the extra extraction was deferred.
A red flag can justify investigation without establishing a worthwhile new class.

These examples motivate judgment, not framework-specific rules. Single-writer
ownership, excessive validation, test coupling and large classes are additional
review concerns; they are not extra named entries in the book's 14-flag summary.
