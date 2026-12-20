# C3 — Shared-Error Copy Detection Results

Recomputable via `python scripts/eval_c3_shared_errors.py`.

## Summary

- `slp1_form_key` active: **False**
- Headword-anchored `(k1_norm, old_word, new_word)` shared across >= 2 dicts: **344** (across **81** dict pairs; shuffled-dict null: **289**)
- Headword-free `(old_word, new_word)` (len >= 2) shared across >= 2 dicts: **66** (across **99** dict pairs)
- Character-level `(k1_norm, old_char, new_char)` shared across >= 2 dicts: **9** (across **3** dict pairs)
- Fuzzy `k1` (edit-dist <= 1) `(k1_fuzzy, old_word, new_word)`: **1,049** (across **110** dict pairs)

## Top Dictionary Pairs (Headword-Anchored)

| Dict A | Dict B | Shared Loci |
| :--- | :--- | ---: |
| `lrv` | `shs` | 148 |
| `cae` | `ccs` | 58 |
| `mw` | `shs` | 30 |
| `lrv` | `mw` | 27 |
| `shs` | `wil` | 12 |
| `bur` | `lrv` | 9 |
| `wil` | `yat` | 8 |
| `ap` | `lrv` | 7 |
| `pw` | `pwg2013` | 7 |
| `ap` | `ap90` | 6 |
| `lrv` | `pw` | 6 |
| `ap90` | `shs` | 5 |
| `ccs` | `wil` | 5 |
| `ben` | `lrv` | 4 |
| `cae` | `pwg2013` | 4 |

## Top Dictionary Pairs (Headword-Free Word Edits)

| Dict A | Dict B | Shared Word Edits |
| :--- | :--- | ---: |
| `cae` | `ccs` | 11 |
| `ccs` | `pd` | 6 |
| `cae` | `shs` | 5 |
| `ap` | `shs` | 5 |
| `lrv` | `shs` | 5 |
| `mw` | `shs` | 4 |
| `cae` | `pd` | 4 |
| `pd` | `pw` | 4 |
| `ccs` | `gra` | 3 |
| `ccs` | `shs` | 3 |
| `ccs` | `pw` | 3 |
| `shs` | `vcp` | 3 |
| `skd` | `yat` | 3 |
| `bur` | `pd` | 3 |
| `bur` | `ccs` | 3 |
