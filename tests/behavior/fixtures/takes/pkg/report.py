from pathlib import Path

from pkg.take import load_frames


def summarize(path: Path) -> str:
    """One-line summary of a take."""
    take = load_frames(path)
    return f"{take.root.name}: {take.frame_count} frames"
