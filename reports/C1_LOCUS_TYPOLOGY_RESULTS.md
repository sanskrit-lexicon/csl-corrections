# C1 — Locus-Resolved Error Typology Results

Source: `data/derived/correction_loci.tsv` (recomputable via `python scripts/eval_c1_locus_typology.py`).

## Process Split

| Process | Records |
| :--- | ---: |
| `human` | 33,841 |
| `bulk` | 30,053 |

## Human-Process Tag-Context Contingency (dicts with >= 50 human records)

- Dictionaries tested: 10
- Tag contexts: `text`, `div`, `k2`, `ls`, `k1`, `pc`
- Pearson $\chi^2$ = **43,696.00** (df = 45), Cramér's $V$ = **0.5137**

| Dict | Total | text | div | k2 | ls | k1 | pc |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `mw` | 23,025 | 22619 | 0 | 26 | 16 | 30 | 3 |
| `shs` | 3,478 | 3359 | 0 | 0 | 0 | 119 | 0 |
| `ap` | 2,344 | 2249 | 0 | 1 | 6 | 88 | 0 |
| `lrv` | 2,242 | 1841 | 0 | 5 | 36 | 21 | 160 |
| `pwg` | 2,097 | 8 | 2 | 0 | 2079 | 8 | 0 |
| `ap90` | 161 | 158 | 0 | 0 | 1 | 2 | 0 |
| `pw` | 160 | 7 | 9 | 0 | 142 | 2 | 0 |
| `ieg` | 81 | 0 | 0 | 0 | 0 | 81 | 0 |
| `mw72` | 78 | 36 | 0 | 0 | 0 | 0 | 0 |
| `gra` | 60 | 0 | 0 | 0 | 0 | 0 | 0 |
