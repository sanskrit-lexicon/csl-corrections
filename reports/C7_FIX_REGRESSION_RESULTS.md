# C7 — Fix-Regression Rate Results

Recomputable via `python scripts/eval_c7_fix_regression.py` (deduplicated by `(dict, L, old, new)`).

- Total distinct `(dict, L)` loci: **51,836**
- Loci touched in >= 2 distinct batches/dates: **1,716** (**3.31%**, 95% Wilson CI [3.16%, 3.47%])
- Reverts vs refinements: **54** reverts / **1,662** refinements

## Re-Touch Rate by Process

| Process | Distinct Loci | Re-Touched | Rate |
| :--- | ---: | ---: | ---: |
| `human` | 31,722 | 1,683 | 5.31% |
| `bulk` | 20,114 | 33 | 0.16% |

## Re-Touch Rate by Tag Context (Top 6)

| Tag Context | Distinct Loci | Re-Touched | Rate |
| :--- | ---: | ---: | ---: |
| `plain` | 23,452 | 1,139 | 4.86% |
| `text` | 10,741 | 371 | 3.45% |
| `div` | 8,665 | 9 | 0.10% |
| `k2` | 7,650 | 23 | 0.30% |
| `k1` | 198 | 6 | 3.03% |
| `pc` | 174 | 2 | 1.15% |

## Top Dictionaries by Re-Touched `(dict, L)` Loci (n >= 30 loci)

| Dict | Distinct Loci | Re-Touched | Rate | 95% Wilson CI |
| :--- | ---: | ---: | ---: | :--- |
| `pw` | 9,886 | 1,064 | 10.76% | [10.17%, 11.39%] |
| `shs` | 3,167 | 198 | 6.25% | [5.46%, 7.15%] |
| `lrv` | 9,855 | 134 | 1.36% | [1.15%, 1.61%] |
| `mw` | 3,210 | 89 | 2.77% | [2.26%, 3.40%] |
| `ap` | 2,439 | 87 | 3.57% | [2.90%, 4.38%] |
| `ccs` | 2,208 | 46 | 2.08% | [1.57%, 2.77%] |
| `wil` | 1,133 | 15 | 1.32% | [0.80%, 2.17%] |
| `gra` | 316 | 11 | 3.48% | [1.95%, 6.12%] |
| `cae` | 1,282 | 11 | 0.86% | [0.48%, 1.53%] |
| `bur` | 788 | 11 | 1.40% | [0.78%, 2.48%] |
| `ap90` | 487 | 10 | 2.05% | [1.12%, 3.74%] |
| `bor` | 12,501 | 10 | 0.08% | [0.04%, 0.15%] |
| `pui` | 630 | 5 | 0.79% | [0.34%, 1.84%] |
| `ben` | 459 | 4 | 0.87% | [0.34%, 2.22%] |
| `stc` | 172 | 4 | 2.33% | [0.91%, 5.83%] |
