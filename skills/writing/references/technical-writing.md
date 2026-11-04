# Technical writing examples

These are fictional contracts used to illustrate editing. Verify the actual
source before applying their claims to a project.

## Docstrings

Weak: `Processes the array and returns the results.`

Useful when supported by the implementation:

```python
def world_points(depth_m, intrinsics):
    """Project an H×W depth image into camera-space points, in metres.

    Zero depth denotes a missing sample and produces no point. The returned
    array has shape (N, 3), in row-major sample order. Inputs are not modified.
    Raise ValueError if intrinsics are singular or depth contains negative values.
    """
```

The function name here conflicts with the described coordinate frame. A writing
pass should flag that discrepancy for the API owner; it should not rename the
function or silently call the results world coordinates.

Weak: `Save the region atomically and ensure everything is robust.`

Useful if a single database transaction is the actual contract:

> Save the region and its labels in one transaction. On a database error, neither
> change is committed. This operation does not write the exported mesh file.

The last sentence matters when a caller might infer a wider atomic operation.
Check the transaction boundary before keeping the claim.

## Comments

Weak: `# Increment generation.`

Useful: `# Ignore results from workers started before this reset.`

Comments explain a reason the code cannot state by itself. They should not
substitute for a missing invariant in the implementation.

## Current behavior and proposals

Weak: `The new database supports concurrent editors.`

Useful when only a proposal and host tests exist:

> Proposed: reject an edit when its region revision is stale. Host tests exercise
> conflict handling with a serialized fake. Concurrent PostgreSQL transactions
> remain to be tested before the migration is accepted.

Do not erase those limitations to make the paragraph more reassuring.

## Reader check

For a substantial operational or design document, ask a reader to locate the
entry command, inputs, expected result, failure recovery and current limitations.
An API reader should be able to explain what they must provide, what changes,
what they own afterwards, and what an error means. Fix the specific gap found;
do not mandate a longer document or a questionnaire for every writing task.
