# C2 — Two-Process Correction Dynamics Results

Source: `data/derived/correction_loci.tsv` (recomputable via `python scripts/eval_c2_dynamics.py`).

## Two-Process Summary

| Process | Records | Distinct Batches |
| :--- | ---: | ---: |
| `human` | 33,597 | 11 |
| `bulk` | 30,053 | 2 |

## Human-Stream Per-Dict Velocity (dicts with >= 50 records and >= 2 active months)

| Dict | Total | Active Months | Early Rate (/mo) | Late Rate (/mo) | Late/Early | Regime |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `mw` | 23,004 | 7 | 343.3 | 5493.5 | 16.00x | churning |
| `shs` | 3,455 | 4 | 1448.5 | 279.0 | 0.19x | converging |
| `ap` | 2,299 | 3 | 623.0 | 838.0 | 1.35x | churning |
| `lrv` | 2,235 | 4 | 1051.5 | 66.0 | 0.06x | converging |
| `pwg` | 2,080 | 2 | 1.0 | 2079.0 | 2079.00x | churning |
| `pw` | 159 | 3 | 12.0 | 73.5 | 6.12x | churning |
| `ap90` | 157 | 5 | 69.0 | 6.3 | 0.09x | converging |
| `mw72` | 78 | 2 | 24.0 | 54.0 | 2.25x | churning |
