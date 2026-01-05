"""
dpct64.metrics.coherence

Pairwise coherence from differential histograms using resonance bands.
"""

from __future__ import annotations

from typing import Dict, Tuple, List

import numpy as np
import pandas as pd

Pair = Tuple[str, str]

# k in [-32..32] maps to index k+32
def _k_to_idx(k: int) -> int:
    return k + 32


RESONANCE_BANDS = {
    "B0": [0],
    "B1": [-1, 1],
    "B8": [-8, 8],
    "B32": [-32, 32],
}

BAND_WEIGHTS = {
    "B0": 0.40,
    "B1": 0.20,
    "B8": 0.20,
    "B32": 0.20,
}


def coherence_from_hist(hist: np.ndarray) -> float:
    score = 0.0
    for band, ks in RESONANCE_BANDS.items():
        w = float(BAND_WEIGHTS[band])
        for k in ks:
            score += w * float(hist[_k_to_idx(k)])
    return float(score)


def compute_pairwise_coherence(histograms: List[Dict[Pair, np.ndarray]]) -> pd.DataFrame:
    """
    Input:
      histograms: list of dict[pair]->hist for each window

    Output:
      DataFrame rows = windows, columns = pairs, values = coherence score
    """
    rows = []
    for H in histograms:
        row = {pair: coherence_from_hist(hist) for pair, hist in H.items()}
        rows.append(row)
    return pd.DataFrame(rows)
