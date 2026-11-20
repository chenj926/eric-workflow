from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Take:
    """One recorded capture session: its directory and frame count."""

    root: Path
    frame_count: int


def load_frames(path: Path) -> Take:
    """Open the take stored at `path`."""
    return Take(root=path, frame_count=len(list(path.glob("*.png"))))
