OVERVIEW

dpct64-anomaly-app is a structural anomaly detection engine for time-indexed systems.
It detects regime shifts, instability, and anomalous behavior by measuring loss of structural coherence in a fixed 64-state phase lattice.

The system does not rely on semantic labels, prediction heuristics, or learned embeddings.
All inputs are treated as cyclic or quasi-cyclic oscillators and evaluated purely through invariant relational structure.

CORE PRINCIPLES

• Finite closed state space: 64 discrete phase states (Z64)
• Dihedral invariance: no dependence on absolute phase origin or orientation
• Relational observables only: phase differentials δ in the range −32 to 32
• Coherence equals structural fidelity: persistence of differential structure over time
• Anomalies are structural events: entropy inflation, coherence collapse, or regime divergence

No meaning is assigned to states.
No causal claims are embedded.
Only structure is preserved.

WHAT THE APP DOES

Builds a time base, for example hourly sampling

Encodes multiple oscillators into Z64 phase states

Computes pairwise phase differentials

Segments time into sliding windows

Constructs differential histograms

Computes windowed coherence metrics

Outputs a coherence timeline suitable for persistence, comparison, and anomaly scoring

PROJECT STRUCTURE

dpct64-anomaly-app
│
├─ pyproject.toml
├─ README.md
├─ LICENSE
│
├─ src
│ └─ dpct64
│ │
│ ├─ init.py
│ │
│ ├─ core
│ │ ├─ init.py
│ │ ├─ phase.py → Z64 constants and phase delta
│ │ ├─ encode.py → timestamps → phase states
│ │ ├─ differentials.py → pairwise δ(si, sj)
│ │ ├─ windows.py → sliding window segmentation
│ │ └─ histograms.py → differential histograms
│ │
│ ├─ metrics
│ │ ├─ init.py
│ │ └─ coherence.py → resonance-band coherence metrics
│ │
│ ├─ storage
│ │ ├─ init.py
│ │ └─ (planned: persist, load)
│ │
│ ├─ compare
│ │ ├─ init.py
│ │ └─ (planned: distance, neighbors)
│ │
│ └─ app
│ ├─ init.py
│ ├─ pipeline.py → end-to-end DPCT-64 pipeline
│ └─ cli.py → runnable smoke test
│
└─ tests
└─ (planned: pipeline smoke + invariance tests)

Expected output includes:
• phase state shapes
• differential shapes
• coherence window shapes

This confirms structural integrity of the pipeline.

WHAT THIS IS NOT

This project is not astrology.
It is not symbolic interpretation.
It is not semantic AI.
It is not black-box forecasting.
It is not probabilistic pattern matching.

Any external labels or historical signals are used only as time-indexed oscillators, never as explanatory or causal variables.

STATUS

Core encoding: complete
Windowed coherence: complete
CLI smoke test: complete
Persistence: planned
Structural comparison: planned
Forecasting via nearest-neighbor recurrence: planned

PHILOSOPHY

Coherence precedes meaning.
Structure precedes interpretation.
Memory precedes foresight.

This version is copy-safe, agent-safe, and UI-safe.

@Copyrights 2026 Vincent Slade Bort 