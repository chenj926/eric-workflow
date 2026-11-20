from bisect import bisect_left
from dataclasses import dataclass


@dataclass(frozen=True)
class Pose:
    t_ns: int
    x: float


class Track:
    """Poses sorted by time. pose_at raises ValueError outside the recorded span."""

    def __init__(self, poses: list[Pose]) -> None:
        self._poses = poses
        self._times = [p.t_ns for p in poses]

    def pose_at(self, t_ns: int) -> Pose:
        if not self._poses or t_ns < self._times[0] or t_ns > self._times[-1]:
            raise ValueError(f"t={t_ns} outside recorded span")
        return self._poses[bisect_left(self._times, t_ns)]
