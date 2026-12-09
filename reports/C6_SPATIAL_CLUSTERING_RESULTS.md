# C6 — Intra-Edition Spatial Clustering Results

Source: `data\derived\correction_loci.tsv` (recomputable via `python scripts/eval_c6_spatial_clustering.py`).

## Lag-1 Page Autocorrelation (Human vs Bulk Control, dicts with >= 50 paged records)

| Process | Dict | Paged Records | Distinct Pages | Lag-1 Autocorr | Shuffled Null |
| :--- | :--- | ---: | ---: | ---: | ---: |
| `human` | `shs` | 3,455 | 714 | 0.470 | -0.035 |
| `human` | `ap` | 2,298 | 643 | 0.583 | -0.014 |
| `human` | `lrv` | 2,235 | 654 | 0.164 | -0.032 |
| `human` | `mw` | 1,187 | 597 | 0.220 | -0.025 |
| `human` | `ap90` | 139 | 94 | 0.176 | -0.027 |
| `human` | `gra` | 60 | 54 | -0.002 | 0.034 |
| `bulk` | `bor` | 21,990 | 772 | 0.189 | 0.074 |
| `bulk` | `lrv` | 8,063 | 794 | 0.020 | 0.007 |

## Column (`pc_col`) Distribution by Process

| Process | Column | Records |
| :--- | :--- | ---: |
| `human` | `none` | 22,105 |
| `human` | `b` | 1,814 |
| `human` | `a` | 1,781 |
| `human` | `2` | 1,554 |
| `human` | `1` | 1,542 |
| `bulk` | `none` | 21,990 |
| `bulk` | `01` | 402 |
| `bulk` | `08` | 396 |
| `bulk` | `09` | 388 |
| `bulk` | `07` | 380 |
