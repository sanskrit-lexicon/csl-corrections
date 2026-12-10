# C4 — Reported-Error Character Confusion Signatures

Source: `data\derived\correction_loci.tsv` (`tag_context == 's'`, recomputable via `python scripts/eval_c4_confusion_signatures.py`).

## Global Top 15 Confusion Pairs

| Old | New | Count |
| :--- | :--- | ---: |
| `PR` | `pr` | 2,069 |
| `b` | `v` | 1,265 |
| `sh` | `ṣ` | 845 |
| `A` | `Ā` | 617 |
| `a` | `A` | 582 |
| `na` | `ṇā` | 513 |
| `SH` | `Ṣ` | 463 |
| `S` | `Ś` | 322 |
| `m` | `M` | 280 |
| `A` | `a` | 272 |
| `k` | `t` | 248 |
| `a` | `ā` | 190 |
| `a` | `i` | 170 |
| `i` | `I` | 164 |
| `.` | `,` | 164 |

## Per-Dictionary Top Confusion Pairs (Top 10 Dicts)

| Dict | Total Subs | Split-Half Cosine | Top 3 Pairs |
| :--- | ---: | ---: | :--- |
| `pw` | 4,272 | 0.999 | `PR->pr` (2069), `a->A` (118), `r->R` (92) |
| `shs` | 2,920 | 0.992 | `na->ṇā` (513), `SH->Ṣ` (463), `S->Ś` (307) |
| `ap` | 2,106 | 0.999 | `b->v` (1040), `da->f` (154), `q->N` (134) |
| `lrv` | 1,724 | 0.999 | `sh->ṣ` (752), `A->Ā` (371), `n->ṅ` (60) |
| `ccs` | 1,693 | 0.973 | `k->t` (246), `a->A` (109), `i->I` (75) |
| `mw` | 1,519 | 0.919 | `a->A` (132), `S->s` (40), `s->S` (40) |
| `wil` | 951 | 0.951 | `b->v` (88), `G->D` (70), `w->d` (62) |
| `cae` | 619 | 0.932 | `n->N` (53), `a->A` (48), `n->Y` (45) |
| `pui` | 552 | 0.993 | `m->M` (234), `n->M` (129), `n->N` (67) |
| `pd` | 439 | 0.769 | `a->A` (37), `w->W` (35), `A->a` (27) |
