"""Adapter over the vendor SDK: converts its microsecond timestamps and BGR buffers
into our nanosecond, RGB Frame so nothing else in the codebase imports the SDK."""

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Frame:
    t_ns: int
    rgb: np.ndarray


class Camera:
    def __init__(self, sdk_device) -> None:
        self._device = sdk_device

    def read(self) -> Frame:
        raw = self._device.grab()
        return Frame(t_ns=raw.timestamp_us * 1000, rgb=raw.buffer[..., ::-1])
