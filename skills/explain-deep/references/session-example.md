# A worked session

A fictional, condensed session showing the whole loop. In real use, verify the
sensor's depth convention in its documentation or in the project code first.

## Request

> Why does our back-projection use Z = depth directly? I thought depth was how far
> the point is from the camera.

## Targets (step 1)

The user is debugging reconstruction error. Targets for that purpose:

1. Say what a depth-image value measures.
2. Back-project a pixel correctly.
3. Predict how a flat wall deforms under each wrong interpretation.
4. Judge when the confusion matters for a 4 cm acceptance gate.

Out of scope: lens distortion, which must already be removed for these formulas.
For this fictional exercise, the 4 cm gate measures Euclidean displacement of a
reconstructed point from its true point. A project's point-to-surface or axial
error gate needs its own calculation; do not substitute this metric silently.

## Own model (step 2)

For pixel (u, v) with intrinsics fx, fy, cx, cy, write x = (u − cx)/fx and
y = (v − cy)/fy. In this fictional source contract, this sensor stores d = Z, the
coordinate along the optical axis. A real session must check that contract in
the capture code or sensor documentation. The point is
(x·Z, y·Z, Z). Its distance along the ray is r = Z·√(1 + x² + y²), so r and Z agree
only at the image centre.

## Diagnosis (step 3)

The user's wording suggests the range model. One discriminating probe:

> A flat wall stands 2 m in front of the camera, parallel to the image plane. Would
> the depth image read the same at the centre and at the left edge?

User: "No, the edge is farther away, so it should read more."

This answer supports the range-model hypothesis. Check the user's reason; one
answer alone does not rule out misunderstanding the question or a source error.

## Explanation at the gap (step 4)

The wrong model, stated fairly: "depth" sounds like distance, and many lidar
sensors do report range, so the expectation is reasonable. Follow it on the wall,
at an off-axis pixel with x = 0.5 and y = 0:

| Interpretation | Value stored at the edge pixel | Reconstructed point | Wall shape |
| --- | --- | --- | --- |
| Z-depth, used as Z (correct) | 2.00 | (1.00, 0, 2.00) | flat |
| Z-depth, mistaken for range and converted | 2.00 | (0.8944, 0, 1.7889) | axial error 21.1 cm toward the camera; Euclidean displacement 23.6 cm |

The sensor reads 2.00 at every pixel of the wall. Similar triangles need Z: the
point at normalized x lies at X = x·Z, so the stored value can be used directly.
Converting it as if it were range bends a flat wall into a bowl.

## Follow-up questions (step 5)

1. **Predict.** A sensor that really reports range is fed into our Z-based code.
   Which way does the wall bend?
2. **Transfer.** Return to our Z-depth sensor and a wall at true Z = 2 m, y = 0.
   Beyond what abs(x) does reading Z as range exceed the 4 cm Euclidean gate?

Prepared model answers: (1) the edge value 2.24 is used as Z, so edges move away
and the wall bulges away from the camera. "Toward the camera" suggests reusing
the earlier picture; inspect the reasoning. (2) abs(x) > 0.2009975, about 11.4°.

## Responding (step 6)

User on question 1: "Also toward the camera."

This may be pattern matching. Use a new example rather than a repeat of the old
one: "The sensor stores the ray length 2.24 at that pixel, and our code takes it
as Z. Is 2.24 in front of or behind the true wall at 2.00?" Then a question with
the same structure and new numbers: wall at 3 m, x = 0.3, range sensor read as Z.

User: "3·√1.09 ≈ 3.13, so 13 cm behind the wall. The edges bulge away."

Correct, after a hint. User on question 2: "2(√(1 + x²) − 1) > 0.04, so abs(x) >
√(1.02² − 1) ≈ 0.201, about 11.4° off-axis." This checks a calculation for the
specified direction and Euclidean metric; the image's field of view is not given.

For a true wall at Z = 2, let s = √(1+x²+y²). The two mistakes have different
errors because the stored readings differ:

| Mistake | Stored reading d | Axial error magnitude | Euclidean displacement |
| --- | --- | --- | --- |
| Z read as range | 2 | 2(1−1/s) | 2(s−1) |
| Range read as Z | 2s | 2(s−1) | 2s(s−1) |

Both Euclidean expressions equal d(s−1) when d means that sensor's stored
reading. They are not the same at fixed true Z. At x = 0.2, y = 0, the errors are
3.9608 cm and 4.0392 cm, respectively, on opposite sides of the 4 cm gate.

## Cross-check (step 7)

The depth convention is supplied by the fictional source contract; no real
capture was inspected in this example. The arithmetic was recomputed. The
fictional teaching session has no independent reviewer.

Record only what the transcript supports. Target 3 has an initially wrong answer
and a correct new-number answer after a hint. Target 4 has one correct threshold
calculation in the supplied setting. Targets 1 and 2 have no separate unaided
attempt. This does not establish durable retention, new-setting transfer or
mastery of all four targets.

## Finish

> This sensor's depth image stores Z along the optical axis.
> Back-project with Z = d and X = x·d. Mixing the two bends flat surfaces: reading
> Z as range pulls the edges in; reading range as Z pushes them out. The error is
> d(√(1 + x² + y²) − 1) in Euclidean point displacement, with d the stored
> reading. For this Z sensor and a wall at Z = 2 m, y = 0, the 4 cm threshold is
> abs(x) ≈ 0.201. A range sensor or a different error metric needs its own threshold.
>
> You corrected the range-as-Z prediction after a hint and computed one threshold.
> We have not checked unaided back-projection or longer-term retention. Lens
> distortion is outside this example.

The session did not open with the history of the pinhole model, did not ask
"does that make sense?", and did not repeat the first explanation when the user
answered wrongly.
