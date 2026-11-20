# Before and after

Each pair shows a misreading from the SKILL table and the design the book asks for.
Projects should add their own pairs from real changes; a pair from your own code
calibrates judgment better than any of these.

## A rename that keeps a shim (chapter 16)

Before: `load_frames` was renamed, and the old name stays "for compatibility".

```python
def read_take(path: Path) -> Take: ...

def load_frames(path: Path) -> Take:  # deprecated alias, kept for old callers
    return read_take(path)
```

After: every caller in the repository now calls `read_take`, and `load_frames` is
gone. Two names for one concept would cost every future reader a lookup. An alias
is justified only when callers outside the repository import the old name, and then
it lives at that listed boundary with a removal date.

## An error "defined out of existence" by swallowing it (chapter 10)

Before:

```python
def pose_at(self, t_ns: int) -> Pose | None:
    try:
        return self._interpolate(t_ns)
    except IndexError:
        return None  # every caller now has to handle None
```

After: decide what the case means. If querying outside the recorded span is a caller
bug, raise a clear error and let it surface. If it is a normal case, give it
semantics that need no special handling, such as clamping to the nearest recorded
pose, and document that in the interface comment. Returning `None` hides a failure
and spreads a check to every caller, which is the opposite of the principle.

## A knob that pushes a decision onto callers (chapter 8)

Before: `Encoder(chunk_size=..., flush_every=..., use_threads=...)`, with every
caller copying the same values from a README.

After: the encoder picks chunk size and flushing from what it knows (frame size,
queue depth) and exposes no knobs. A parameter comes back only when a caller has a
real, different need, and then it has a default that serves everyone else.

## A layer that only forwards (chapter 7)

Before:

```python
class StationService:
    def __init__(self, store: Store) -> None:
        self._store = store

    def save_scan(self, scan: Scan) -> None:
        self._store.save_scan(scan)
```

After: callers use `Store` directly, or `StationService` earns its place by owning a
decision (for example, which scans are admitted and in what order they are saved).
A wrapper that translates a vendor API or protocol is a different case and stays.

## A guard against a state the types rule out

Before:

```python
def frame_count(take: Take) -> int:
    if take is None or not isinstance(take.frames, list):
        return 0
    return len(take.frames)
```

After: `return len(take.frames)`. The signature already promises a `Take` whose
`frames` is a list, and a strict type checker reports the guard as unnecessary. Guards
belong where untyped data enters: a socket, a file, a CLI argument.
