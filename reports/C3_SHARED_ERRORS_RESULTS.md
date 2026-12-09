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
