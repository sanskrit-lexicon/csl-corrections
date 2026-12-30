# batch_pending — Cologne correction queue

_Created: 12-07-2026 · Last updated: 30-12-2026_

Staging area for validated csl-orig corrections awaiting the next monthly
`/cologne-batch-pr`. Drained into `batch_YYYYMMDD/` when shipped. Empty = queue clear.

Last drained: 2026-12-13 -> `batch_20261213` (csl-orig [PR #2927](https://github.com/sanskrit-lexicon/csl-orig/pull/2927), pw + pwg, 2,220 changes).
Previously: 2026-08-04 -> `batch_20260804` (csl-orig [PR #2884](https://github.com/sanskrit-lexicon/csl-orig/pull/2884), ap90 + mw72 + pwg, 57 changes).
Before that: 2026-07-12 -> `batch_20260712` (csl-orig [PR #2879](https://github.com/sanskrit-lexicon/csl-orig/pull/2879)).

## Durability (H2086) — mandatory

These files are **git-tracked and must be pushed** the same session they are
queued. Local-only pending = lost work on wipe/GC.

```sh
python scripts/check_batch_pending_tracked.py          # exit 0 required
python scripts/check_batch_pending_tracked.py --list   # inventory
```

Full recipe: [docs/BATCH_PENDING_DURABILITY.md](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/BATCH_PENDING_DURABILITY.md).

## Current queue (dict codes with change files)

**Re-queued 27-12-2026 (H9009) — the August 2026 payload, 21,868 records, all still owed.**
The 2026-08-04 drain opened two csl-orig PRs that are still unmerged. The December batch
([#2927](https://github.com/sanskrit-lexicon/csl-orig/pull/2927), pw + pwg) superseded
**none** of their changes (0 of 21,868), so every record is back in the queue with its
August provenance — per-record evidence in the
[disposition packet](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/AUGUST_PR_DISPOSITION_PACKET_2026-12-27.md).

| dict | change file(s) under `dictionaries/` | records | state on csl-orig `main` `6fc1ae96` |
|---|---|---|---|
| mw | [`change_mw_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/mw/change_mw_1.txt) + [`change_mw_2.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/mw/change_mw_2.txt) | 21,791 + 20 | **regenerated** from PR #2885 (the 2026-08-04 files carry stale line numbers); all 21,811 `old` lines match at their line number |
| mw | [`change_mw_3.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/mw/change_mw_3.txt) | 7 | **new, not part of the August payload**: three text/tag errors and four split plant names, each checked against the scan |
| mw72 | [`change_mw72_1..3.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/mw72/readme_queue.txt) | 54 ins | copies of the 2026-08-04 files; mw72 unchanged upstream since |
| ap90 | [`change_ap90_2.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/ap90/change_ap90_2.txt) | 2 | copy; both `old` lines at their original line numbers |
| pwg | [`change_pwg_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/pwg/change_pwg_1.txt) | 1 | copy; line 13639 is outside #2927's 2,079 |
| vcp | [`change_vcp_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/vcp/change_vcp_1.txt) | 7 | **new, not part of the August payload**: final `u` sign read as a comma in 4 headwords, checked against the scan |
| shs | [`change_shs_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/shs/change_shs_1.txt) | 18 | **new, not part of the August payload**: 9 headwords where the print has another spelling, checked against the scan |
| acc | [`change_acc_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/acc/change_acc_1.txt) | 14 | **new, not part of the August payload**: 7 headwords where the print has another spelling, checked against the scan |
| mci | [`change_mci_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/mci/change_mci_1.txt) | 6 | **new, not part of the August payload**: 3 headwords where the print has another spelling, checked against the scan |
| pwg | [`change_pwg_2.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/pwg/change_pwg_2.txt) | 16 | **new, not part of the August payload**: 8 headwords where the print has another spelling, checked against the scan |
| mw | [`change_mw_4.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/mw/change_mw_4.txt) | 2 | **new, not part of the August payload**: 1 headword where the print has another spelling, checked against the scan |
| mw | [`change_mw_5.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/mw/change_mw_5.txt) | 1 | **new, not part of the August payload**: an English word tagged as Sanskrit, checked against the scan |
| skd | [`change_skd_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/skd/change_skd_1.txt) | 6 | **new, not part of the August payload**: 3 headwords where the print has another spelling, checked against the scan |
| gst | [`change_gst_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/gst/change_gst_1.txt) | 2 | **new, not part of the August payload**: 1 headword where the print has another spelling, checked against the scan |
| mw | [`change_mw_6.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/mw/change_mw_6.txt) | 9 | **new, not part of the August payload**: misread letters, punctuation or tags reported by readers, checked against the scan |
| shs | [`change_shs_2.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/shs/change_shs_2.txt) | 5 | **new, not part of the August payload**: misread letters, punctuation or tags reported by readers, checked against the scan |
| lrv | [`change_lrv_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/lrv/change_lrv_1.txt) | 7 | **new, not part of the August payload**: misread letters, punctuation or tags reported by readers, checked against the scan |
| ap90 | [`change_ap90_3.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/ap90/change_ap90_3.txt) | 4 | **new, not part of the August payload**: misread letters, punctuation or tags reported by readers, checked against the scan |
| pwg | [`change_pwg_3.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/pwg/change_pwg_3.txt) | 1 | **new, not part of the August payload**: a misread letter reported by readers, checked against the scan |
| stc | [`change_stc_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/stc/change_stc_1.txt) | 3 | **new, not part of the August payload**: misread letters, punctuation or tags reported by readers, checked against the scan |
| bur | [`change_bur_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/bur/change_bur_1.txt) | 1 | **new, not part of the August payload**: a misread letter reported by readers, checked against the scan |
| fri | [`change_fri_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/fri/change_fri_1.txt) | 1 | **new, not part of the August payload**: a misread letter reported by readers, checked against the scan |
| ae | [`change_ae_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/ae/change_ae_1.txt) | 1 | **new, not part of the August payload**: a misread letter reported by readers, checked against the scan |
| nmmb | [`change_nmmb_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/nmmb/change_nmmb_1.txt) | 2 | **new, not part of the August payload**: two stray spaces between synonyms |
| pw | [`change_pw_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/pw/change_pw_1.txt) | 1 | **new, not part of the August payload**: a page mark inside Sanskrit text, which was transliterated with it |
| pw | [`change_pw_2.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/pw/change_pw_2.txt) | 1 | **new 30-12-2026 (H9313 / PWG #199)**: `ṚV. PRĀT. Einl. 6` -> `ṚV. PRĀT. 1,6` (PW `SvAsa`, line 484438); clean XML pass |
| pwkvn | [`change_pwkvn_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/pwkvn/change_pwkvn_1.txt) | 2 | **new, not part of the August payload**: page marks inside Sanskrit text, which were transliterated with it |
| ieg | [`change_ieg_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/ieg/change_ieg_1.txt) | 81 | **new, not part of the August payload**: keys that disagree with their printed headword; 25 of them were ??? |
| ap | [`change_ap_1.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/ap/change_ap_1.txt) | 45 | **new, not part of the August payload**: keys of alternate headwords that kept only the printed ending (AP#15) |
| mw | [`change_mw_7.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/dictionaries/mw/change_mw_7.txt) | 1 | **new, not part of the August payload**: a mistyped headword found by a rule check; not compared with the scan |

Each change file opens with a `; requeue-of:` header naming its dated source. The loci
census (`scripts/build_correction_loci.py`) skips marked copies, so these records stay
counted once under `batch_20260804`. **If csl-orig #2884 or #2885 merges first, drop the
matching queue directory** (for mw only `change_mw_1.txt` and `change_mw_2.txt`, for pwg only `change_pwg_1.txt`; the later files stay) — every record would then fail its `old` match. Re-verify
against the delivery base at drain time:
`python scripts/august_disposition_audit.py dry-apply --main <dict>=<dict.txt at origin/main>`.

**Code patches for 14 blank entries in PWG and GRA (queued 27-12-2026)** —
[`repo_housekeeping/display_blank_entries_pwg_gra/`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/repo_housekeeping/display_blank_entries_pwg_gra/readme.txt):
one patch each for csl-pywork, csl-websanlexicon and csl-apidev. Ready to
apply. csl-websanlexicon [PR #203](https://github.com/sanskrit-lexicon/csl-websanlexicon/pull/203) (merged)
fixed only the PWG part; the patches extend it to every dictionary and replace csl-apidev
[PR #247](https://github.com/sanskrit-lexicon/csl-apidev/pull/247) (closed).

**One older repo_housekeeping item remains queued (04-09-2026)** —
[`repo_housekeeping/etymology_stats_redteam_rows34/`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/repo_housekeeping/etymology_stats_redteam_rows34/readme.txt)
(patch for csl-orig `v02/etymology_stats/` — PAPER_DRAFT set-equality column + strict
redefinition, rows R3–R4 of review sheet `h3537-delta-redteam_26-08-26`, prepared by
Uprava H4073 / OxAlpha; base `30b2ae7`; re-verify against the delivery base at drain
time). Two earlier `repo_housekeeping` items are **completed and archived** (verified
01-12-2026): `csl-pyutil_decided_at` landed in
[csl-pyutil PR #58](https://github.com/sanskrit-lexicon/csl-pyutil/pull/58), and all
22/22 changelog-casing normalization PRs in
[`repo_housekeeping/readme.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/repo_housekeeping/readme.txt)
are merged.

The 2026-08-04 drain itself sits in two open csl-orig PRs — the carriers of the
re-queued records above:

| PR | contents |
|---|---|
| [#2884](https://github.com/sanskrit-lexicon/csl-orig/pull/2884) | ap90 (2) + mw72 (54 ins) + pwg (1) = 57 changes |
| [#2885](https://github.com/sanskrit-lexicon/csl-orig/pull/2885) | mw, 21,811 lines (`&c.` markup + phw graph) — split out because a diff that size should not ride inside a multi-dictionary batch |

Both are `@WAITING` on a maintainer merge; auto-merge is off by policy.
**Read [`batch_20260804/readme.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_20260804/readme.txt) before preparing the next batch** — it records four traps this drain hit, all of which will recur:

1. **Change files are addressed to the base they were built against, and that may not be `origin/main`.** The mw files were prepared on a branch; 20,618 of 21,817 records failed against `main` after five upstream July commits shifted line numbers. Always re-verify every record against the *delivery* base, never the working tree.
2. **A rule-shaped change should be regenerated, not line-shifted** — and the regenerated rule must first be proven to reproduce the approved change file byte-for-byte on its own base.
3. **`updateByLine.py` doubles the carriage return on Windows**, rewriting every line in the diff. Read and write with `newline=''`.
4. **Phonetic coincidences inside a batch are usually the birthday paradox, not a defect** (MG ruling 26-09-2026). Before claiming a systematic pattern from shared first/last letters or onsets, run the Herfindahl baseline: `python birthday_collision_baseline.py --mw <csl-orig>/v02/mw/mw.txt --batch <batch_dir>` ([script](https://github.com/gasyoun/SanskritLexicography/blob/master/birthday_collision_baseline.py)) — observed colliding pairs vs expected C(k,2)·H per field, **P < 5% = signal, else noise**. Verified on the 18-case mw72 batch: every field came out noise (p 0.19–0.69).

_Dr. Mārcis Gasūns_
