# C3 — Shared-Error Copy Detection Results

Recomputable via `python scripts/eval_c3_shared_errors.py`.

## Summary

- Headword-anchored `(k1_norm, old_word, new_word)` shared across >= 2 dicts: **331** (across **73** dict pairs)
- Headword-free `(old_word, new_word)` (len >= 3) shared across >= 2 dicts: **164** (across **77** dict pairs)

## Top Dictionary Pairs (Headword-Anchored)

| Dict A | Dict B | Shared Loci |
| :--- | :--- | ---: |
| `lrv` | `shs` | 165 |
| `cae` | `ccs` | 52 |
| `mw` | `shs` | 29 |
| `lrv` | `mw` | 28 |
| `shs` | `wil` | 16 |
| `wil` | `yat` | 9 |
| `pw` | `pwg2013` | 7 |
| `ap` | `ap90` | 6 |
| `ap90` | `shs` | 5 |
| `ccs` | `wil` | 5 |
| `ap` | `lrv` | 4 |
| `cae` | `pwg2013` | 4 |
| `cae` | `pw` | 3 |
| `cae` | `vcp` | 3 |
| `cae` | `shs` | 3 |

## Top Dictionary Pairs (Headword-Free Word Edits)

| Dict A | Dict B | Shared Word Edits |
| :--- | :--- | ---: |
| `cae` | `ccs` | 52 |
| `lrv` | `shs` | 14 |
| `shs` | `wil` | 14 |
| `mw` | `shs` | 13 |
| `lrv` | `mw` | 10 |
| `wil` | `yat` | 9 |
| `ap` | `mw` | 8 |
| `ap` | `shs` | 7 |
| `pw` | `pwg2013` | 7 |
| `ap` | `lrv` | 6 |
| `ap` | `ap90` | 6 |
| `ccs` | `wil` | 5 |
| `cae` | `pwg2013` | 4 |
| `ap90` | `shs` | 3 |
| `cae` | `pw` | 3 |
