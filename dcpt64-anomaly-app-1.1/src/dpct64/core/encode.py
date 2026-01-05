"""
dpct64.core.encode

Encode periodic signals into discrete Z64 phase states.

Input:
- timestamps: pandas DatetimeIndex
- periods_seconds: dict[str, float] mapping oscillator name -> period in seconds

Output:
- DataFrame indexed by timestamps with integer states in [0..63]
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

import numpy as np
import pandas as pd

from .phase import PHASE_STATES, mod64


@dataclass(frozen=True)
class OscillatorSpec:
    name: str
    period_seconds: float


def _to_epoch_seconds(index: pd.DatetimeIndex) -> np.ndarray:
    # pandas stores ns since epoch; convert to seconds
    return (index.view("int64") / 1e9).astype(float)


def encode_oscillators(
    timestamps: pd.DatetimeIndex,
    periods_seconds: Dict[str, float],
) -> pd.DataFrame:
    """
    Phase-normalize each oscillator and quantize into Z64.

    Phase = ((t - t0) mod period) / period  in [0,1)
    State = floor(phase * 64)  in {0..63}
    """
    if not isinstance(timestamps, pd.DatetimeIndex):
        raise TypeError("timestamps must be a pandas DatetimeIndex")

    if len(timestamps) == 0:
        raise ValueError("timestamps is empty")

    if any(p <= 0 for p in periods_seconds.values()):
        raise ValueError("All oscillator periods must be positive seconds")

    t = _to_epoch_seconds(timestamps)
    t0 = t[0]

    data = {}
    for name, period in periods_seconds.items():
        phase = ((t - t0) % float(period)) / float(period)  # [0,1)
        state = np.floor(phase * PHASE_STATES).astype(int)
        data[name] = np.vectorize(mod64)(state)

    return pd.DataFrame(data, index=timestamps)
