# C1 — Locus-Resolved Error Typology Results

Source: `data\derived\correction_loci.tsv` (recomputable via `python scripts/eval_c1_locus_typology.py`).

## Process Split

| Process | Records |
| :--- | ---: |
| `human` | 31,518 |
| `bulk` | 30,053 |

## Human-Process Tag-Context Contingency (dicts with >= 50 human records)

- Dictionaries tested: 8
- Tag contexts: `text`, `div`, `k2`, `k1`, `ls`, `pc`
- Pearson $\chi^2$ = **23,940.10** (df = 35), Cramér's $V$ = **0.3940**

| Dict | Total | text | div | k2 | k1 | ls | pc |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `mw` | 23,004 | 22608 | 0 | 26 | 28 | 16 | 3 |
| `shs` | 3,455 | 3347 | 0 | 0 | 108 | 0 | 0 |
| `ap` | 2,299 | 2249 | 0 | 1 | 43 | 6 | 0 |
| `lrv` | 2,235 | 1834 | 0 | 5 | 21 | 36 | 160 |
| `pw` | 159 | 6 | 9 | 0 | 2 | 142 | 0 |
| `ap90` | 157 | 154 | 0 | 0 | 2 | 1 | 0 |
| `mw72` | 78 | 36 | 0 | 0 | 0 | 0 | 0 |
| `gra` | 60 | 0 | 0 | 0 | 0 | 0 | 0 |
