"""
dpct64.app.cli

Simple CLI smoke runner.
Run:
  python -m dpct64.app.cli
"""

from __future__ import annotations

import pandas as pd

from dpct64.app.pipeline import run_pipeline


def main():
    timestamps = pd.date_range(
        start="2026-01-01",
        end="2026-01-07 23:00",
        freq="h",
        tz="America/Chicago"
    )

    periods = {
        "day": 24 * 3600,
        "week": 7 * 24 * 3600,
    }

    result = run_pipeline(timestamps, periods, window_size=24, stride=1)

    print("states shape:", result.states.shape)
    print("deltas shape:", result.deltas.shape)
    print("coherence shape:", result.coherence.shape)
    print(result.coherence.head())


if __name__ == "__main__":
    main()
