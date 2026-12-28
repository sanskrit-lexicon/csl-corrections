# C2 — Two-Process Correction Dynamics Results

Source: `data/derived/correction_loci.tsv` (recomputable via `python scripts/eval_c2_dynamics.py`).

## Two-Process Summary

| Process | Records | Distinct Batches |
| :--- | ---: | ---: |
| `human` | 33,840 | 12 |
| `bulk` | 30,053 | 2 |

## Human-Stream Per-Dict Velocity (dicts with >= 50 records and >= 2 active months)

| Dict | Total | Active Months | Early Rate (/mo) | Late Rate (/mo) | Late/Early | Regime |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `mw` | 23,024 | 8 | 294.2 | 5461.8 | 18.56x | churning |
| `shs` | 3,478 | 5 | 1448.5 | 193.7 | 0.13x | converging |
| `ap` | 2,344 | 4 | 1149.0 | 23.0 | 0.02x | converging |
| `lrv` | 2,242 | 5 | 1051.5 | 46.3 | 0.04x | converging |
| `pwg` | 2,097 | 3 | 1.0 | 1048.0 | 1048.00x | churning |
| `ap90` | 161 | 6 | 46.3 | 7.3 | 0.16x | converging |
| `pw` | 160 | 4 | 9.0 | 71.0 | 7.89x | churning |
| `mw72` | 78 | 2 | 24.0 | 54.0 | 2.25x | churning |
