# C7 — Fix-Regression Rate Results

Recomputable via `python scripts/eval_c7_fix_regression.py`.

- Total distinct `(dict, L)` loci: **51,836**
- Loci touched in >= 2 distinct batches/dates: **1,735** (**3.35%**)
- Reverts vs refinements: **54** reverts / **1,681** refinements

## Re-Touch Rate by Process

| Process | Distinct Loci | Re-Touched | Rate |
| :--- | ---: | ---: | ---: |
| `human` | 31,722 | 1,702 | 5.37% |
| `bulk` | 20,114 | 33 | 0.16% |

## Re-Touch Rate by Tag Context (Top 6)

| Tag Context | Distinct Loci | Re-Touched | Rate |
| :--- | ---: | ---: | ---: |
| `plain` | 23,452 | 1,158 | 4.94% |
| `text` | 10,741 | 371 | 3.45% |
| `div` | 8,665 | 9 | 0.10% |
| `k2` | 7,650 | 23 | 0.30% |
| `k1` | 198 | 6 | 3.03% |
| `pc` | 174 | 2 | 1.15% |

## Top Dictionaries by Re-Touched `(dict, L)` Loci

| Dict | Distinct Loci | Re-Touched | Rate |
| :--- | ---: | ---: | ---: |
| `pw` | 9,886 | 1,064 | 10.76% |
| `shs` | 3,167 | 201 | 6.35% |
| `lrv` | 9,855 | 134 | 1.36% |
| `mw` | 3,210 | 96 | 2.99% |
| `ap` | 2,439 | 88 | 3.61% |
| `ccs` | 2,208 | 49 | 2.22% |
| `wil` | 1,133 | 15 | 1.32% |
| `gra` | 316 | 11 | 3.48% |
| `cae` | 1,282 | 11 | 0.86% |
| `bur` | 788 | 11 | 1.40% |
| `ap90` | 487 | 10 | 2.05% |
| `bor` | 12,501 | 10 | 0.08% |
| `pui` | 630 | 8 | 1.27% |
| `stc` | 172 | 5 | 2.91% |
| `ben` | 459 | 4 | 0.87% |
