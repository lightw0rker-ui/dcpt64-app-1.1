"""
dpct64.core.differentials

Compute pairwise phase differentials δ(si, sj) for all oscillator pairs.
Output columns are tuple keys: (oscA, oscB)
"""

from __future__ import annotations

from itertools import combinations
from typing import Tuple, Dict

import numpy as np
import pandas as pd

from .phase import phase_delta


Pair = Tuple[str, str]


def compute_differentials(states: pd.DataFrame) -> pd.DataFrame:
    """
    Input:
      states: DataFrame columns are oscillator names, values are ints in [0..63]

    Output:
      DataFrame with MultiIndex-like tuple column keys (a,b),
      values are δ in [-32..32]
    """
    if not isinstance(states, pd.DataFrame):
        raise TypeError("states must be a pandas DataFrame")

    if states.shape[1] < 2:
        raise ValueError("Need at least 2 oscillators to compute differentials")

    diffs: Dict[Pair, np.ndarray] = {}
    cols = list(states.columns)

    for a, b in combinations(cols, 2):
        sa = states[a].to_numpy(dtype=int)
        sb = states[b].to_numpy(dtype=int)
        diffs[(str(a), str(b))] = np.array([phase_delta(x, y) for x, y in zip(sa, sb)], dtype=int)

    return pd.DataFrame(diffs, index=states.index)
