# C3 — Shared-Error Copy Detection Results

Recomputable via `python scripts/eval_c3_shared_errors.py`.

## Summary

- `slp1_form_key` active: **False**
- Headword-anchored `(k1_norm, old_word, new_word)` shared across >= 2 dicts: **329** (across **75** dict pairs)
- Headword-free `(old_word, new_word)` (len >= 2) shared across >= 2 dicts: **179** (across **85** dict pairs)
- Character-level `(k1_norm, old_char, new_char)` shared across >= 2 dicts: **266** (across **65** dict pairs)

## Top Dictionary Pairs (Headword-Anchored)

| Dict A | Dict B | Shared Loci |
| :--- | :--- | ---: |
| `lrv` | `shs` | 165 |
| `cae` | `ccs` | 52 |
| `mw` | `shs` | 29 |
| `lrv` | `mw` | 26 |
| `shs` | `wil` | 15 |
| `wil` | `yat` | 8 |
| `pw` | `pwg2013` | 7 |
| `ap90` | `shs` | 5 |
| `ccs` | `wil` | 5 |
| `ap` | `ap90` | 5 |
| `ap` | `lrv` | 4 |
| `cae` | `pwg2013` | 4 |
| `cae` | `pw` | 3 |
| `cae` | `vcp` | 3 |
| `cae` | `shs` | 3 |

## Top Dictionary Pairs (Headword-Free Word Edits)

| Dict A | Dict B | Shared Word Edits |
| :--- | :--- | ---: |
| `cae` | `ccs` | 52 |
| `mw` | `shs` | 15 |
| `lrv` | `shs` | 14 |
| `ap` | `lrv` | 13 |
| `shs` | `wil` | 13 |
| `lrv` | `mw` | 11 |
| `ap` | `shs` | 10 |
| `ap` | `mw` | 8 |
| `wil` | `yat` | 8 |
| `pw` | `pwg2013` | 7 |
| `ccs` | `wil` | 5 |
| `ap` | `ap90` | 5 |
| `cae` | `pwg2013` | 4 |
| `ap90` | `shs` | 3 |
| `cae` | `pw` | 3 |
