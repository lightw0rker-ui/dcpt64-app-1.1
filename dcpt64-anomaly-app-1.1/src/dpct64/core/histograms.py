"""
dpct64.core.histograms

Differential histogram construction over k in [-32..32].
"""

from __future__ import annotations

from typing import Dict, Tuple

import numpy as np
import pandas as pd


Pair = Tuple[str, str]

K_MIN, K_MAX = -32, 32
BINS = np.arange(K_MIN, K_MAX + 2)  # edges => 65 bins


def histogram_differentials(window_df: pd.DataFrame) -> Dict[Pair, np.ndarray]:
    """
    Input:
      window_df: DataFrame with pair columns, δ values in [-32..32]

    Output:
      dict[pair] -> normalized histogram array length 65 (for k=-32..32)
    """
    H: Dict[Pair, np.ndarray] = {}
    for pair in window_df.columns:
        values = window_df[pair].to_numpy(dtype=int)
        hist, _ = np.histogram(values, bins=BINS, density=True)
        H[pair] = hist.astype(float)
    return H
