# csl-orig August batch PRs — disposition packet (27-12-2026)

_Created: 27-12-2026 · Last updated: 27-12-2026_

Decision CO-F1 of
[PLAN_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION_2026-12.md](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/PLAN_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION_2026-12.md),
wave 1, executed as handoff H9009 by GLM 5.4 (zai-coding-plan/glm-5.4). Audit-only:
**zero writes to `csl-orig`**, no PR payload vendored into this repository (the three
`gh pr diff` outputs were consumed from a scratch directory and are identified below
by SHA-256 only). Companion drafts:
[AUGUST_PR_DISPOSITION_DRAFTS_2026-12-27.md](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/AUGUST_PR_DISPOSITION_DRAFTS_2026-12-27.md).

**Correction (27-12-2026, verifier round):** read "zero writes" above as *no writes by
this wave* — commits, branches, comments, reviews, labels, closes, merges: zero — plus
one automatic GitHub cross-reference on csl-orig #2884 and #2885, disclosed in §8. The
sentence above is kept as first written so the correction stays visible.

## 1. Verdicts

| csl-orig PR | payload | superseded-landed | still-owed | conflict | unclassifiable | verdict |
|---|---|---|---|---|---|---|
| [#2885](https://github.com/sanskrit-lexicon/csl-orig/pull/2885) mw | 21,811 line changes | **0** | **21,811** | 0 | 0 | still-owed — re-queued, do **not** close as superseded |
| [#2884](https://github.com/sanskrit-lexicon/csl-orig/pull/2884) ap90 + mw72 + pwg | 57 changes | **0** | **57** | 0 | 0 | still-owed — re-queued, do **not** close as superseded |
| total | 21,868 changes | 0 | 21,868 | 0 | 0 | |

The December batch superseded **nothing** in the August payload. `batch_20261213`
holds pw (141) and pwg (2,079) records only, and #2927 touched only `v02/pw/pw.txt`
and `v02/pwg/pwg.txt`; mw, mw72 and ap90 appear in neither evidence, and the single
pwg record of #2884 (line 13639) is outside #2927's 2,079 changed lines. Every record
was additionally checked line-for-line against the current delivery base.

| PR #2884 by dictionary | records | class | main-state on `csl-orig` main `6fc1ae96` |
|---|---|---|---|
| ap90 | 2 | still-owed | `old` present at its line number (182439, 270173) |
| mw72 | 54 ins | still-owed | `old` present at its anchor line; mw72 blob unchanged upstream since 04-08-2026 |
| pwg | 1 | still-owed | `old` present at line 13639; #2927 left the line untouched |
| PR #2885 mw | 21,811 | still-owed | `old` present at its line number — 21,811/21,811 |

One item that never reached #2884 is superseded on `main`:
`batch_20260804/dictionaries/ap90/change_ap90_1.txt` (sarpis L=29859, line 257097) was
dropped before shipping as a duplicate of an edit in [#2879](https://github.com/sanskrit-lexicon/csl-orig/pull/2879); #2879
merged 15-11-2026 (merge commit `cf53a424`), and its diff carries the identical
`+` line. It is not re-queued.

## 2. Evidence anchors

- **Evidences compared:** promoted queue [`batch_20261213`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_20261213/readme.txt)
  (141 pw + 2,079 pwg records) and the landed December batch
  [#2927](https://github.com/sanskrit-lexicon/csl-orig/pull/2927) (merged 2026-12-13T09:12:17Z, merge commit `0a172202`,
  head `05025df1`, +2,220/−2,220).
- **August PR heads (live probe 27-12-2026):** #2884 `batch/202608-corrections` @
  `33a2354fd251`, #2885 `batch/202608-mw` @ `8c0f434bd954`; both `OPEN`,
  `mergeable=true`, `mergeable_state=clean`, 1 commit each, 98 commits behind `main`.
  Common merge base `cc2d1992` (04-08-2026).
- **Delivery base:** `csl-orig` main `6fc1ae9665fa` (14-12-2026). Blob ids probed with
  the contents API (`Accept: application/vnd.github.object+json`):

| file | PR base `cc2d1992` | main `6fc1ae96` | what moved it |
|---|---|---|---|
| `v02/mw/mw.txt` | `043356b1` (50,163,886 B) | `e72bbf56` (50,163,993 B) | five upstream DC commits: `eefd86e8`, `921c1c78` (08-04), `81c3efe1` (09-26), `7a43005d`, `5949ba16` (10-18) |
| `v02/ap90/ap90.txt` | `3a63b72e` (11,766,345 B) | `3839545a` (11,766,337 B) | `e9c2a8da` (DC 02 August) and #2879 (`cf53a424`) |
| `v02/mw72/mw72.txt` | `c3bce912` | `c3bce912` | nothing — identical |
| `v02/pwg/pwg.txt` | `c82bdaf8` | `361ec52a` | #2927 only; `c82bdaf8` is also #2927's base |

  None of the upstream edits overlaps an August record: all 21,868 `old` lines are on
  `main` at their recorded line number (the classification below measures it directly;
  GitHub's `mergeable_state=clean` agrees).
- **Ledger digests** (SHA-256 over `pr, path, dict, kind, old_no, new_no, class,
  main_state, evidence` for every record): #2884
  `7f81b58a4c72f07f2ebb6fa6ac88a76dcb4330a50f256fcc55587dbb4582b93b`, #2885 `51078c2a09d213dbefb37580621fbe8b6befba9828bd1884859a5febd3c9d4ec`.

## 3. Reproduce the counts

```sh
# inputs — fetched to a scratch dir, never committed:
gh pr diff 2884 --repo sanskrit-lexicon/csl-orig   > pr2884.diff
gh pr diff 2885 --repo sanskrit-lexicon/csl-orig   > pr2885.diff
gh pr diff 2927 --repo sanskrit-lexicon/csl-orig   > pr2927.diff
R=sanskrit-lexicon/csl-orig; REF=6fc1ae9665faeac7297a693c717f944a2e98217d
for d in mw ap90 mw72 pwg; do
  gh api -H "Accept: application/vnd.github.raw" "repos/$R/contents/v02/$d/$d.txt?ref=$REF" > main_$d.txt
done
# class counts (per PR, per dict, per class) + the #2884 ledger:
python scripts/august_disposition_audit.py classify \
  --pr-diff 2884=pr2884.diff --pr-diff 2885=pr2885.diff --pr-diff 2927=pr2927.diff \
  --main mw=main_mw.txt --main ap90=main_ap90.txt --main mw72=main_mw72.txt --main pwg=main_pwg.txt \
  --dec-new-blob-is-main --out summary.json --ledger-2884 ledger_2884.tsv --flagged-2885 flagged_2885.tsv
```

Input digests: `pr2884.diff` `09c88664d14b5954…`, `pr2885.diff` `a067a947c1f60d7c…`,
`pr2927.diff` `a718562a872ca992…`. Committed outputs in
[docs/evidence/august_disposition_2026-12-27/](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/evidence/august_disposition_2026-12-27):
[`summary.json`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/evidence/august_disposition_2026-12-27/summary.json),
[`ledger_2884.tsv`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/evidence/august_disposition_2026-12-27/ledger_2884.tsv)
(57 rows), [`flagged_2885.tsv`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/evidence/august_disposition_2026-12-27/flagged_2885.tsv)
(header only — zero non-trivial mw rows), [`dry_apply.txt`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/evidence/august_disposition_2026-12-27/dry_apply.txt).

Classification rule ([scripts/august_disposition_audit.py](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/scripts/august_disposition_audit.py)):
a record is *superseded-landed* only when its post-state is a `new` record of
`batch_20261213` or an added line of #2927 for the same dictionary (lines shorter than
12 characters cannot prove it), or when #2927 replaced the same line identically on the
same base blob; *conflict-needs-arbitration* when #2927 or an upstream edit changed the
same line differently; *unclassifiable* when neither state is decidable — and
unclassifiable always re-queues.

## 4. What was re-queued, and why the mw files are regenerated

Queue entries under [`batch_pending/dictionaries/`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/batch_pending/README.md)
21,868 records = 21,791 (`mw/change_mw_1.txt`) + 20
(`mw/change_mw_2.txt`) + 54 (`mw72/change_mw72_1..3.txt`) + 2 (`ap90/change_ap90_2.txt`)
+ 1 (`pwg/change_pwg_1.txt`). Each file opens with a `; requeue-of:` header naming its
dated source.

- **mw — regenerated from the PR payload, not copied.** The tracked
  `batch_20260804/dictionaries/mw/change_mw_1.txt` and `change_mw_2.txt` still carry
  the pre-relocation line numbers: of 21,791 `change_mw_1` records, 1,199 sit at their
  own number and 20,584 at number+1 (the July upstream deletion at line 59923 that the
  04-08-2026 readme describes). They record what was queued in July, not what #2885
  carries. Stale records 260749 and 373295 match no PR record line-for-line, and PR line
  373296 fires on text the stale file does not carry. The queue files are generated from
  `gh pr diff 2885` by `scripts/august_disposition_audit.py requeue`, one record per
  changed line; the 6 lines that carry both the phw fix and the `&c.` wrap keep their
  composed post-state in `change_mw_1.txt`, so `change_mw_2.txt` holds the 20 phw-only
  lines. Cross-check against the stale pair: `change_mw_1` — 1,199 records at their
  own number + 20,584 at number+1; `change_mw_2` — 20 at number+1; the 6 double-change
  lines are proven by composing the two minimal deltas.
- **mw72, ap90, pwg — copies** whose record bodies are byte-identical (SHA-256) to the
  2026-08-04 files; their line numbers match the PR records exactly
  (54/54, 2/2, 1/1).
- **Validation run here (27-12-2026):** `dry-apply` of the queue copies against the
  `main` extracts — mw 21,811 records, 0 failed, 877,235 → 877,235 lines, `<LEND>`
  286,525 → 286,525, lines with an unwrapped `&c.` 21,791 → 0, exactly 21,811 lines
  differ from `main`; mw72 54 records, 0 failed, 443,101 → 443,155 lines (`<LEND>`
  55,390 → 55,408); ap90 2 records, 0 failed, 273,716 lines unchanged; pwg 1 record,
  0 failed, 593,597 lines unchanged. **Not run here:** the XML gate ("All records
  parsed by ET", `xmllint --noout --valid`) — it needs the isolated `csl-orig` build
  tree and runs at drain time under `/cologne-batch-pr`.
- **Census rule.** `build_correction_loci.py` globs `batch_*`, which includes
  `batch_pending`, so a re-queued copy would have counted its records twice. The
  builder now skips any change file carrying a `; requeue-of:` header and pins the
  count in `--selftest` (`requeue_skipped: 7`): 47 files / 63,650 rows unchanged and
  the rebuilt `correction_loci.tsv` is byte-identical.

## 5. Drain-time rule for these entries

```sh
git show origin/main:v02/mw/mw.txt > main_mw.txt      # and mw72, ap90, pwg likewise
python scripts/august_disposition_audit.py dry-apply --main mw=main_mw.txt --main mw72=main_mw72.txt \
  --main ap90=main_ap90.txt --main pwg=main_pwg.txt
```

**If csl-orig #2884 or #2885 merges first, drop the matching queue directory** — every
record would fail its `old` match and the change is already upstream. When the re-queued
copy becomes the shipped record of a new batch, strip the `; requeue-of:` header so the
census counts it under the new batch.

## 6. CC-F2 — November daily issues (#470–#477)

**0 of 6 issues verified; no close-as-batched comment is drafted.** `batch_20261213`
contains no daily-correction record at all — it is the pw link-splitting and pwg
Vārttika-split batch — so none of these issues can be "batched" into it. They are
listed as **still-owed intake**:

| issue | for | records | dictionary content | in `batch_20261213`? |
|---|---|---|---|---|
| [#470](https://github.com/sanskrit-lexicon/csl-corrections/issues/470) | 2026-11-25 | 8 | form spam, no dictionary content | not a correction; nothing to close as batched |
| [#471](https://github.com/sanskrit-lexicon/csl-corrections/issues/471) | 2026-11-26 | 1 | blank record | no |
| [#472](https://github.com/sanskrit-lexicon/csl-corrections/issues/472) | 2026-11-27 | 1 | AP90 L=28783 `saMhananaM` | no — ap90 has 0 records there |
| [#473](https://github.com/sanskrit-lexicon/csl-corrections/issues/473) | 2026-11-28 | 2 | AP L=5709.002 `avyathaḥ`, + 1 blank | no — ap has 0 records there |
| [#474](https://github.com/sanskrit-lexicon/csl-corrections/issues/474) | 2026-11-29 | 1 | AP90 L=029a `अतंद्रित` | no — ap90 has 0 records there |
| [#477](https://github.com/sanskrit-lexicon/csl-corrections/issues/477) | 2026-11-30 | 1 | MW `इतिहासम्` | no — mw has 0 records there |

Per-record lookup: [`ccf2_november_dailies.tsv`](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/evidence/august_disposition_2026-12-27/ccf2_november_dailies.tsv).
#475 and #476 in the same number range are pull requests, not daily issues. Two
November dailies outside the ruled range, [#468](https://github.com/sanskrit-lexicon/csl-corrections/issues/468)
(ap) and [#469](https://github.com/sanskrit-lexicon/csl-corrections/issues/469) (MWE),
fail the same lookup and are recorded for completeness only.

## 7. External inputs (unchanged by this wave)

- **CO-F2** — nearest-root audit sample `csl-orig v02/etymology_stats/nearest_root_audit_sample.csv`
  (`audit_status` / `auditor_notes`): a human-reviewer step; no agent marking was done
  or scoped.
- **Host acts on `csl-lexicon/csl-orig`** — merging or closing #2884/#2885, posting the
  draft comments, and merging the next monthly batch PR.

## 8. Fence canary

- `csl-orig` writes: **0** (read-only `gh pr diff` / contents API calls; no clone
  written, no branch, no commit).
- **Scope of that "0", corrected 27-12-2026:** it counts acts by this wave — no comment,
  review, label, close or merge either (independent verifier: issue comments, review
  comments and reviews on #2884 and #2885 are 0/0/0; both still `OPEN` at `33a2354f` /
  `8c0f434b`). **One automatic side effect is disclosed:** the body of this repository's
  PR #525 links csl-orig #2884 and #2885 by URL, so GitHub added a `cross-referenced`
  timeline entry to each of them (2026-12-27T00:45:19Z) showing the #525 title. It is
  not a post, it cannot be removed, and none of the draft texts was published. The
  independent verifier flagged the unqualified wording; the bullet above is kept as
  written at `8f01459`.
- Payload vendored: **none** — the diff files and `main` extracts stayed in the scratch
  directory; this repository received the 8 MB queue files that *are* the changefiles
  (regenerated mw + 5 copies), the audit script, this packet and the evidence files.
- Stop conditions of the autonomy contract: none triggered — no unclassifiable record,
  no conflict, every November issue decided as "unverified → listed".

## 9. Independent verification (27-12-2026)

Verifier distinct from the executor: an OpenCode `general` subagent in a fresh session
(model GLM-5.4, `zai-coding-plan/glm-5.4` — the same model family as the executor in a
separate context), which re-ran every check itself in a fresh clone at `8f01459`.
**Verdict: pass** on all six claims — CI green; selftest 47 files / 63,650 rows / 7
re-queue copies skipped; ruff F821 clean; classification reproduced (#2884 57 and
#2885 21,811, all still-owed) with a `summary.json` byte-identical to the committed
one; dry-apply 0 failed for all four dictionaries; fence 25 files in the expected
paths; queue 21,868 records with the five copies byte-identical. It also found five
things:

| finding | what was done |
|---|---|
| "zero `csl-orig` writes" ignored the automatic cross-reference entries | correction bullets added here (§8) and in the drafts doc; the original lines are kept so the correction stays visible |
| the unpushed-commit test could be switched off by one exported variable | the skip now needs `GITHUB_ACTIONS=true` **and** `GITHUB_EVENT_NAME=pull_request` (runner only) |
| a comparison ref that cannot be resolved passed silently (pre-existing) | prints `WARN … NOT evaluated` on stderr instead (exit code unchanged) |
| `dry-apply --out-dir` crashed on a missing directory | the directory is created |
| `classify` prints ~1.1 MB of stale-record references to stdout (cosmetic; `summary.json` is unaffected) | not changed: that line is inside the stale-base guard's 3-day window, so a rewrite needs a human override — left for a later pass |

Unchanged, by design: in a clone whose branch tracks its already-pushed upstream the
local check exits 0 — nothing is unpushed there. "Still binding locally" means *with
unpushed commits*, which the verifier confirmed (exit 1).

_Dr. Mārcis Gasūns_

## Appendix — PR #2884, all 57 records

Full columns (old/new briefs, evidence text): `ledger_2884.tsv` in the evidence folder.

| PR | dict | kind | old line | new line | main-state | post-state (`new` line, or the inserted mw72 line), truncated |
|---|---|---|---|---|---|---|
| 2884 | ap90 | repl | 182439 | 182439 | old-at-line | `new` {@--2@} A frog. {@--Comp.@} {#--iMduH#} an <lb… |
| 2884 | ap90 | repl | 270173 | 270173 | old-at-line | `new` senses). {@--Comp.@} {#--aMtaH#} the end of th… |
| 2884 | mw72 | ins | — | 50841 | old-at-line | `new` <L>8066.1<pc>0113-c<k1>AgniveSyAyana<k2>Agnive… |
| 2884 | mw72 | ins | — | 50842 | old-at-line | `new` {{Lbody=8066}} |
| 2884 | mw72 | ins | — | 50843 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 77125 | old-at-line | `new` <L>12305.1<pc>0174-a<k1>uraNgama<k2>uraNgama |
| 2884 | mw72 | ins | — | 77126 | old-at-line | `new` {{Lbody=12305}} |
| 2884 | mw72 | ins | — | 77127 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 89999 | old-at-line | `new` <L>13915.1<pc>0209-a<k1>karvura<k2>karvura |
| 2884 | mw72 | ins | — | 90000 | old-at-line | `new` {{Lbody=13915}} |
| 2884 | mw72 | ins | — | 90001 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 103957 | old-at-line | `new` <L>15599.1<pc>0248-a<k1>kftena<k2>kftena |
| 2884 | mw72 | ins | — | 103958 | old-at-line | `new` {{Lbody=15599}} |
| 2884 | mw72 | ins | — | 103959 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 105931 | old-at-line | `new` <L>15793.1<pc>0254-a<k1>keSarin<k2>keSarin |
| 2884 | mw72 | ins | — | 105932 | old-at-line | `new` {{Lbody=15793}} |
| 2884 | mw72 | ins | — | 105933 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 125775 | old-at-line | `new` <L>18057.1<pc>0310-a<k1>GolikA<k2>GolikA |
| 2884 | mw72 | ins | — | 125776 | old-at-line | `new` {{Lbody=18057}} |
| 2884 | mw72 | ins | — | 125777 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 135446 | old-at-line | `new` <L>19231.1<pc>0336-b<k1>jawAyus<k2>jawAyus |
| 2884 | mw72 | ins | — | 135447 | old-at-line | `new` {{Lbody=19231}} |
| 2884 | mw72 | ins | — | 135448 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 135988 | old-at-line | `new` <L>19286.1<pc>0338-a<k1>janU<k2>janU |
| 2884 | mw72 | ins | — | 135989 | old-at-line | `new` {{Lbody=19286}} |
| 2884 | mw72 | ins | — | 135990 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 138590 | old-at-line | `new` <L>19564.1<pc>0345-b<k1>jAmadagneya<k2>jAmadag… |
| 2884 | mw72 | ins | — | 138591 | old-at-line | `new` {{Lbody=19564}} |
| 2884 | mw72 | ins | — | 138592 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 142443 | old-at-line | `new` <L>20077.1<pc>0355-b<k1>JIrukA<k2>JIrukA |
| 2884 | mw72 | ins | — | 142444 | old-at-line | `new` {{Lbody=20077}} |
| 2884 | mw72 | ins | — | 142445 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 153934 | old-at-line | `new` <L>21487.1<pc>0387-b<k1>tyAdfSa<k2>tyAdfSa |
| 2884 | mw72 | ins | — | 153935 | old-at-line | `new` {{Lbody=21487}} |
| 2884 | mw72 | ins | — | 153936 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 157953 | old-at-line | `new` <L>21818.1<pc>0399-c<k1>dattila<k2>dattila |
| 2884 | mw72 | ins | — | 157954 | old-at-line | `new` {{Lbody=21818}} |
| 2884 | mw72 | ins | — | 157955 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 157956 | old-at-line | `new` <L>21818.2<pc>0399-c<k1>dattiya<k2>dattiya |
| 2884 | mw72 | ins | — | 157957 | old-at-line | `new` {{Lbody=21818}} |
| 2884 | mw72 | ins | — | 157958 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 283067 | old-at-line | `new` <L>36454.1<pc>0746-c<k1>mandAru<k2>mandAru |
| 2884 | mw72 | ins | — | 283068 | old-at-line | `new` {{Lbody=36454}} |
| 2884 | mw72 | ins | — | 283069 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 299378 | old-at-line | `new` <L>37993.1<pc>0796-b<k1>meluda<k2>meluda |
| 2884 | mw72 | ins | — | 299379 | old-at-line | `new` {{Lbody=37993}} |
| 2884 | mw72 | ins | — | 299380 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 302327 | old-at-line | `new` <L>38331.1<pc>0804-b<k1>yaRvApatyottara<k2>yaR… |
| 2884 | mw72 | ins | — | 302328 | old-at-line | `new` {{Lbody=38331}} |
| 2884 | mw72 | ins | — | 302329 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 308743 | old-at-line | `new` <L>38895.1<pc>0824-a<k1>yOktASvottara<k2>yOktA… |
| 2884 | mw72 | ins | — | 308744 | old-at-line | `new` {{Lbody=38895}} |
| 2884 | mw72 | ins | — | 308745 | old-at-line | `new` <LEND> |
| 2884 | mw72 | ins | — | 316032 | old-at-line | `new` <L>39526.1<pc>0846-c<k1>reBilaka<k2>reBilaka |
| 2884 | mw72 | ins | — | 316033 | old-at-line | `new` {{Lbody=39526}} |
| 2884 | mw72 | ins | — | 316034 | old-at-line | `new` <LEND> |
| 2884 | pwg | repl | 13639 | 13639 | old-at-line | `new` &lt;div n="1">— 2〉 &#123;%das Zeichen für den nasalen … |

In the pwg row the leading `<` and the `{` before `%` are written as HTML entities, so the rendered text is unchanged while the GitHub Pages build stops reading a Liquid tag there. The literal form broke that build on `main` from #525 until this fix (the pages-build-deployment runs on `f3bdb6f` and `04a471c` both end with "Tag '&#123;%' was not properly terminated"); `scripts/check_liquid_literals.py` now refuses it at the pull request.
