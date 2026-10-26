# Diagnostic and follow-up questions

The examples use fictional systems. Verify the actual source before reusing
their claims about a particular sensor, database or codebase.

## What makes a question useful

A useful question:

- targets one diagnosed gap or one acceptance capability;
- has a model answer you can state, and likely wrong answers that each reveal a
  specific wrong model;
- needs reasoning from the explanation, not recall of its wording;
- is answerable in a few sentences or one calculation;
- is slightly harder than the last one the user answered well.

Ask one to three at a time. More questions at once split attention and make the
answers harder to diagnose.

## Weak questions and why

| Weak | Problem |
| --- | --- |
| "Does that make sense?" | Invites self-report, which overrates understanding. |
| "What is optimistic concurrency?" | Definition recall; a memorized sentence passes. |
| "The revision check prevents lost updates, right?" | Leading; the expected answer is in the question. |
| "Is this design good?" | No model answer, so a reply cannot be diagnosed. |
| "What did I say the third step was?" | Tests memory of the explanation, not the mechanism. |

## Question types with examples

| Type | Example | Model answer and what wrong answers reveal |
| --- | --- | --- |
| Predict | This sensor stores optical-axis Z. A flat wall stands 2 m away, parallel to the image plane. Does it read the same at the centre and edge? | Same value. "The edge reads more" suggests the range model; check the reason before diagnosing. |
| Discriminate | Case 1: A and B both start from revision 7 and A saves first. Case 2: A saves 7→8, then B loads 8 and saves. Which save is rejected? | B in case 1 only. "Both" reveals a locking model; "neither" reveals a merging model. |
| Explain why | Why must the revision comparison and increment happen in one transaction? | Otherwise two writers can both pass the comparison before either increments: a check-then-act race. |
| Boundary | When does a Z/range mix-up barely change a reconstructed point? | Near the optical axis. For a fixed stored reading d and s = √(1+x²+y²), the two reconstructed points differ by Euclidean distance d(s−1); this is not axial or point-to-surface error. |
| Transfer | This Z-depth sensor views a wall at true Z = 2 m; y = 0. The gate is 4 cm Euclidean point displacement. Beyond what x does mistakenly reading Z as range exceed it? | 2(√(1+x²)−1) > 0.04 gives abs(x) > 0.201, about 11.4° off-axis. For range read as Z on the same wall the formula is 2s(s−1), so the threshold differs. |
| Find the flaw | "Every test passes with the in-memory fake, which applies writes atomically, so concurrent PostgreSQL saves are safe." What is wrong? | The fake serializes writes, so it cannot exercise real interleavings or isolation behaviour; the claim exceeds the evidence. |
| Construct | Build an interleaving that loses an edit if the comparison and increment run in separate transactions. | A reads 7 and passes; B reads 7 and passes; A writes 8; B writes 8 over A's edit. |

Prefer the user's own system for transfer and construct questions; they show
whether the idea is usable where the user actually needs it.

## Hints before solutions

When an attempt stalls, narrow the search in steps and stop as soon as the user
moves forward:

1. Point at the relevant quantity: "What does the sensor measure for an edge
   pixel: distance along that pixel's ray, or along the optical axis?"
2. Give a sub-step: "Write the 3D point for normalized coordinate x = 0.5 on the
   wall first."
3. Do the first part of the step and let the user finish it.

Then give the full reasoning if needed. If practice is still wanted, offer a new
case and inspect the reasoning. A correct answer after a hint is evidence about
that attempted case, not proof the step was learned durably. Record the assistance;
a later unaided transfer question can check a different part of the capability.

## Reading an answer

| Answer | Likely state | Next move |
| --- | --- | --- |
| Right, with a sound reason | Capability shown for this case | Raise difficulty or move to the next gap. |
| Right, reason missing or wrong | Guess, surface pattern or partial model | Ask why; offer a case where the wrong reason gives a different answer. |
| Wrong, consistent with a known wrong model | Possible misconception | Check the reasoning and source, then contrast the models if warranted. |
| Wrong and inconsistent | Missing prerequisite or overloaded explanation | Step back to the prerequisite; shorten the segment. |
| The user disputes the model answer | Possible error in the explanation or ambiguous source | Check the source. If the user is right, say so and correct the explanation. |
| "Just tell me" | The user's call | Give the answer with reasoning; continue practice only if still wanted. |

## One-shot explanations

When the user wants a complete write-up, explain without waiting for answers.
State consequential assumptions about prior knowledge when useful. Self-checks
are optional and must be omitted when the user declines questions or exercises.
When requested, separate the questions from model answers so the user can try
first. Do not claim observed understanding from a one-shot explanation.
