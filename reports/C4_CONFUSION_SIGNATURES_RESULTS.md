# C4 — Reported-Error Character Confusion Signatures

Source: `data\derived\correction_loci.tsv` (`tag_context == 's'`, recomputable via `python scripts/eval_c4_confusion_signatures.py`).

## Global Top 15 Confusion Pairs

| Old | New | Count |
| :--- | :--- | ---: |
| `PR` | `pr` | 2,904 |
| `b` | `v` | 1,265 |
| `.` | `,` | 1,087 |
| `a` | `A` | 1,008 |
| `sh` | `ṣ` | 845 |
| `A` | `Ā` | 625 |
| `na` | `ṇā` | 538 |
| `SH` | `Ṣ` | 463 |
| `A` | `a` | 396 |
| `m` | `M` | 326 |
| `S` | `Ś` | 322 |
| `^2` | `²` | 284 |
| `g` | `G` | 272 |
| `r` | `R` | 259 |
| `k` | `t` | 250 |

## Per-Dictionary Top Confusion Pairs (Top 10 Dicts)

| Dict | Total `<s>` Subs | Top 3 Pairs |
| :--- | ---: | :--- |
| `pw` | 9,057 | `PR->pr` (2904), `.->,` (958), `a->A` (514) |
| `shs` | 2,951 | `na->ṇā` (538), `SH->Ṣ` (463), `S->Ś` (307) |
| `ap` | 2,147 | `b->v` (1040), `da->f` (154), `q->N` (134) |
| `lrv` | 1,727 | `sh->ṣ` (752), `A->Ā` (371), `n->ṅ` (60) |
| `ccs` | 1,700 | `k->t` (248), `a->A` (109), `i->I` (77) |
| `mw` | 1,616 | `a->A` (162), `s->S` (44), `S->s` (41) |
| `wil` | 952 | `b->v` (88), `G->D` (70), `w->d` (63) |
| `pui` | 630 | `m->M` (279), `n->M` (153), `n->N` (68) |
| `cae` | 624 | `n->N` (54), `a->A` (48), `n->Y` (46) |
| `pd` | 441 | `a->A` (37), `w->W` (35), `A->a` (27) |
