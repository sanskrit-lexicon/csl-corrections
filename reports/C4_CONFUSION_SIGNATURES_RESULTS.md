# C4 — Reported-Error Character Confusion Signatures

Source: `data\derived\correction_loci.tsv` (`tag_context == 's'`, recomputable via `python scripts/eval_c4_confusion_signatures.py`).

## Global Top 15 Confusion Pairs

| Old | New | Count |
| :--- | :--- | ---: |
| `i` | `I` | 10 |
| `a` | `A` | 9 |
| `n` | `R` | 6 |
| `a` | `A/` | 5 |
| `ri` | `f` | 4 |
| `s` | `z` | 3 |
| `A` | `a` | 3 |
| `e` | `o` | 3 |
| `I` | `i` | 3 |
| `or` | `n` | 3 |
| ` ` | `-` | 2 |
| `A` | `a/` | 2 |
| `t` | `w` | 2 |
| `w` | `t` | 2 |
| `S` | `s` | 2 |

## Per-Dictionary Top Confusion Pairs (Top 10 Dicts)

| Dict | Total `<s>` Subs | Top 3 Pairs |
| :--- | ---: | :--- |
| `mw` | 96 | `i->I` (10), `a->A` (9), `n->R` (6) |
