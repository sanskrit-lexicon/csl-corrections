# csl-orig August batch PRs — draft comments (27-12-2026)

_Created: 27-12-2026 · Last updated: 27-12-2026_

Drafts only. Nothing here has been posted, and no `csl-orig` pull request or issue has
been closed or commented on by this wave: posting and closing are human/host acts on
`sanskrit-lexicon` repositories. Evidence for every statement below is in the
[disposition packet](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/AUGUST_PR_DISPOSITION_PACKET_2026-12-27.md).

One automatic trace exists, disclosed 27-12-2026: because csl-corrections PR #525 links
csl-orig #2884 and #2885 by URL, GitHub added a `cross-referenced` timeline entry to
each of them (packet §8). It is not a post, and nothing from this file has been
published.

## 1. What the drafts say, and what they deliberately do not say

The audit found **nothing superseded**: 0 of 21,868 August changes are in
`batch_20261213` or in the landed December batch (#2927). So there is **no
close-as-superseded draft** for either PR — closing either one as "superseded" would
drop changes that are not on `main`. What is drafted instead:

| draft | for | purpose |
|---|---|---|
| A1 | [csl-orig #2884](https://github.com/sanskrit-lexicon/csl-orig/pull/2884) | status comment: verified still owed, re-queued, cleanly mergeable |
| A2 | [csl-orig #2885](https://github.com/sanskrit-lexicon/csl-orig/pull/2885) | status comment: verified still owed, re-queued, cleanly mergeable |
| B1 | #2884 | close comment — **only if** the hosts prefer the monthly-cadence route over merging |
| B2 | #2885 | close comment — **only if** the hosts prefer the monthly-cadence route over merging |
| CC-F2 | November daily issues #470–#477 | **none** — 0 of 6 verified as batched (packet §6) |

Either route is safe once the packet lands, because all 21,868 records are re-queued in
`csl-corrections/batch_pending/dictionaries/`. If a PR is merged, its queue directory
must be dropped; if it is closed, the queue carries the records.

## 2. Draft A1 — status comment on csl-orig #2884

```markdown
**Disposition audit, 27-12-2026** (csl-corrections H9009) — still owed; nothing superseded.

Checked against the December batch (#2927, merged 2026-12-13) and the promoted queue `batch_20261213`:

| dictionary | changes | superseded | still owed |
|---|---|---|---|
| ap90 | 2 | 0 | 2 |
| mw72 | 54 insertions | 0 | 54 |
| pwg | 1 | 0 | 1 |

- #2927 changed only `pw.txt` and `pwg.txt`. Its 2,079 pwg replacements and this PR's single pwg change (line 13639) sit on the same base blob `c82bdaf8` and do not overlap.
- All 57 records were re-checked line for line against `main` @ `6fc1ae96`: every `old` line is still present at its line number (ap90 182439 and 270173; the 54 mw72 anchors; pwg 13639). GitHub reports the PR `mergeable_state=clean`, 98 commits behind `main`.
- The 57 records are now also queued in `csl-corrections/batch_pending/dictionaries/{ap90,mw72,pwg}/` with their August provenance, so this PR is no longer the only carrier.

This PR can be merged as it stands (it applies cleanly on current `main`); the records will otherwise ride the next monthly batch. Per-record evidence: https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/AUGUST_PR_DISPOSITION_PACKET_2026-12-27.md
```

## 3. Draft A2 — status comment on csl-orig #2885

```markdown
**Disposition audit, 27-12-2026** (csl-corrections H9009) — still owed; nothing superseded.

- 21,811 line changes (`&c.` markup, MWS#86, + the phw cross-reference fixes, H1500). The December batch (#2927) touched only `pw.txt` and `pwg.txt`, so 0 of these lines are superseded.
- `mw.txt` has moved on `main` since this PR was cut (five upstream DC commits, 08-04 to 10-18-2026). All 21,811 `old` lines were re-checked against `main` @ `6fc1ae96` (mw blob `e72bbf56`): every one is still present at its line number, and none overlaps an upstream edit. GitHub reports the PR `mergeable_state=clean`.
- The payload is now also queued in `csl-corrections/batch_pending/dictionaries/mw/` — regenerated from this PR's diff against the current base (the change files committed on 2026-08-04 carried pre-relocation line numbers). A dry apply against `main` gives 877,235 → 877,235 lines and 21,791 → 0 lines with an unwrapped `&c.`.

This PR can be merged as it stands; the records will otherwise ride the next monthly batch. Evidence: https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/AUGUST_PR_DISPOSITION_PACKET_2026-12-27.md
```

## 4. Draft B1 — close comment for #2884 (only on the monthly-cadence route)

```markdown
Closing as **re-queued**, not as superseded. The 57 changes (ap90 2, mw72 54 insertions, pwg 1) are unlanded and verified still owed against `main` @ `6fc1ae96`; they are queued in `csl-corrections/batch_pending/dictionaries/{ap90,mw72,pwg}/` and will ride the next monthly batch PR. Evidence: https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/AUGUST_PR_DISPOSITION_PACKET_2026-12-27.md
```

## 5. Draft B2 — close comment for #2885 (only on the monthly-cadence route)

```markdown
Closing as **re-queued**, not as superseded. The 21,811 line changes are unlanded and verified still owed against `main` @ `6fc1ae96`; they are queued (regenerated against the current base) in `csl-corrections/batch_pending/dictionaries/mw/` and will ride the next monthly batch PR. Evidence: https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/AUGUST_PR_DISPOSITION_PACKET_2026-12-27.md
```

## 6. CC-F2 — no close-as-batched drafts

`batch_20261213` contains no daily-correction record (it is the pw link-splitting and
pwg Vārttika-split batch), so none of the November daily issues #470, #471, #472, #473,
#474, #477 verifies as batched. No close is drafted; all six are listed as still-owed
intake in packet §6.

_Dr. Mārcis Gasūns_
