# C3 — Shared-Error Copy Detection Results

Recomputable via `python scripts/eval_c3_shared_errors.py`.

## Summary

- `slp1_form_key` active: **False**
- Headword-anchored `(k1_norm, old_word, new_word)` shared across >= 2 dicts: **346** (across **85** dict pairs; shuffled-dict null: **306**)
- Headword-free `(old_word, new_word)` (len >= 2) shared across >= 2 dicts: **67** (across **100** dict pairs)
- Character-level `(k1_norm, old_char, new_char)` shared across >= 2 dicts: **9** (across **3** dict pairs)
- Fuzzy `k1` (edit-dist <= 1) `(k1_fuzzy, old_word, new_word)`: **1,066** (across **114** dict pairs)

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

## csl-atlas Full-Dictionary Shared Typo Counts

| dict_a | dict_b | shared_anomalies | shared_doublets |
| --- | --- | --- | --- |
| MW | PW | 12113 | 11506 |
| PW | PWG | 9451 | 8685 |
| MW | PWG | 8195 | 7714 |
| MW | MW72 | 5335 | 4992 |
| MW72 | PWG | 2977 | 2647 |
| MW72 | PW | 2787 | 2485 |
| AP | MW | 3466 | 2302 |
| LRV | MW | 1595 | 1412 |
| MW | VCP | 1618 | 1365 |
| CAE | PW | 1674 | 1304 |
| SHS | WIL | 2169 | 1270 |
| MW | STC | 1809 | 1242 |
| CAE | MW | 1440 | 1133 |
| AP | AP90 | 6998 | 1119 |
| PWG | VCP | 1145 | 966 |
