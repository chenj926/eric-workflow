# Example insight note

A recording pipeline on a standalone headset could not exceed about 25 fps.

```text
Symptom      RGB-D recording capped near 25 fps; RGB/depth pairing latency grew
             from ~10 ms to 150+ ms over a 5-minute session.
Root cause   Each frame allocated a fresh, empty buffer and then called resize()
             to make room before writing: ~27 ms per frame, every frame. 27 ms
             alone limits the loop to ~37 fps before any real work. Separately,
             depth was polled only after an RGB frame arrived, so each pair
             started late, and latest-only matching let the lag accumulate.
Fix          Allocate a pool of ~9 buffers once at startup (~300 ms one-time)
             and reuse them. Capture streams independently.
Result       Per-frame buffer cost drops to sub-millisecond; 60 fps RGB and
             30 fps depth are sustainable. Measured with frame timestamps over
             a multi-minute session.
Side effects The complex RGB/depth matching logic is mostly unnecessary; a
             nearest-timestamp rule within a ±20 ms window is enough.
Lesson       On constrained hardware, look at what happens per frame. The
             per-frame buffer (one commit) and the resize() (a later commit)
             each looked harmless and survived for weeks together.
```

What makes it a good note: the user-visible symptom comes first, the cost is shown
as arithmetic someone can check, the fix has its one-time price, the result is a
measured end-to-end metric, and the lesson generalizes beyond this bug.
