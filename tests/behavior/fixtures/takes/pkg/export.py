from pathlib import Path

from pkg.take import load_frames


def export_count(path: Path) -> int:
    """Number of frames an export of this take will contain."""
    return load_frames(path).frame_count
