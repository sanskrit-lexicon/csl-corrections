# C1 — Locus-Resolved Error Typology Results

Source: `data/derived/correction_loci.tsv` (recomputable via `python scripts/eval_c1_locus_typology.py`).

## Process Split

| Process | Records |
| :--- | ---: |
| `human` | 33,597 |
| `bulk` | 30,053 |

## Human-Process Tag-Context Contingency (dicts with >= 50 human records)

- Dictionaries tested: 9
- Tag contexts: `text`, `div`, `k2`, `ls`, `k1`, `pc`
- Pearson $\chi^2$ = **36,335.85** (df = 40), Cramér's $V$ = **0.4698**

| Dict | Total | text | div | k2 | ls | k1 | pc |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `mw` | 23,004 | 22608 | 0 | 26 | 16 | 28 | 3 |
| `shs` | 3,455 | 3347 | 0 | 0 | 0 | 108 | 0 |
| `ap` | 2,299 | 2249 | 0 | 1 | 6 | 43 | 0 |
| `lrv` | 2,235 | 1834 | 0 | 5 | 36 | 21 | 160 |
| `pwg` | 2,080 | 0 | 1 | 0 | 2079 | 0 | 0 |
| `pw` | 159 | 6 | 9 | 0 | 142 | 2 | 0 |
| `ap90` | 157 | 154 | 0 | 0 | 1 | 2 | 0 |
| `mw72` | 78 | 36 | 0 | 0 | 0 | 0 | 0 |
| `gra` | 60 | 0 | 0 | 0 | 0 | 0 | 0 |
