"""
dpct64.core.windows

Sliding window segmentation for time-indexed DataFrames.
"""

from __future__ import annotations

from typing import List

import pandas as pd


def sliding_windows(df: pd.DataFrame, window_size: int, stride: int) -> List[pd.DataFrame]:
    """
    Return list of DataFrame slices with fixed window size and stride.

    window_size, stride are in number of rows (samples).
    """
    if window_size <= 0:
        raise ValueError("window_size must be > 0")
    if stride <= 0:
        raise ValueError("stride must be > 0")
    if len(df) < window_size:
        return []

    out = []
    for start in range(0, len(df) - window_size + 1, stride):
        out.append(df.iloc[start:start + window_size])
    return out
