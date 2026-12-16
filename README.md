# Maximum Contiguous Gain Analyzer (DSA II — Case Study No. 1)

**Author:** Mohammed Saad Mulla (Roll No: 150096725112)  
**Programme:** B.Tech CSE 2025–29 | Semester III, Sprint II  
**Institution:** ITM Skills University, School of Future Tech  

## Overview

This repository contains the source code, test suite, benchmark outputs, presentation, and technical documentation comparing three approaches to finding the non-empty contiguous subarray with maximum sum (with zero-based inclusive `(sum, start, end)` reporting and earliest-interval tie-breaking):

1. **Exhaustive Enumeration** — $O(n^3)$ time, $O(1)$ extra space
2. **Prefix Sums** — $O(n^2)$ time, $O(n)$ extra space
3. **Kadane's Algorithm** — $O(n)$ time, $O(1)$ extra space

## Repository Contents

- `Code/algorithms.py` — Implementations of `validate`, `exhaustive`, `prefix_sums`, and `kadane`
- `Code/tests.py` — 12 hand-checked cases, invalid-input checks, and 2,000 randomized cross-checks
- `Code/benchmark.py` — Runtime benchmark generating `results.csv` and `runtime_graph.png`
- `Code/results.csv` — Recorded benchmark timings (`time_ms` across input sizes `n`)
- `Code/runtime_graph.png` — Linear and log-log runtime comparison plots
- `Saad_DSA_2_Major.pdf` — Algorithm Design Document
- `ifinal_report_Dsa2.pdf` — Final Analytical Report
- `DSA_2_ppt.pptx` — Case Study Presentation

## How to Run

From the `Code/` directory:

```bash
python3 tests.py
python3 benchmark.py
```

(`benchmark.py` requires `matplotlib`.)
