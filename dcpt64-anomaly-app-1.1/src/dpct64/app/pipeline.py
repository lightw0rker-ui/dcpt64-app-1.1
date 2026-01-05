"""
dpct64.app.pipeline

End-to-end daily pipeline runner.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple

import pandas as pd

from dpct64.core.encode import encode_oscillators
from dpct64.core.differentials import compute_differentials
from dpct64.core.windows import sliding_windows
from dpct64.core.histograms import histogram_differentials
from dpct64.metrics.coherence import compute_pairwise_coherence


@dataclass
class PipelineResult:
    states: pd.DataFrame
    deltas: pd.DataFrame
    coherence: pd.DataFrame


def run_pipeline(
    timestamps: pd.DatetimeIndex,
    periods_seconds: Dict[str, float],
    window_size: int = 24,
    stride: int = 1,
) -> PipelineResult:
    states = encode_oscillators(timestamps, periods_seconds)
    deltas = compute_differentials(states)
    windows = sliding_windows(deltas, window_size=window_size, stride=stride)
    hists = [histogram_differentials(w) for w in windows]
    coherence = compute_pairwise_coherence(hists)
    return PipelineResult(states=states, deltas=deltas, coherence=coherence)
