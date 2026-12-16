# ROADMAP — csl-corrections (2026-12 window; csl-orig audit-only pair)

_Created: 14-12-2026 · Last updated: 16-12-2026_

_Dr. Mārcis Gasūns_

Programme view for the December 2026 `/ask-batch` tranche 2. Index:
[PLAN_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION_2026-12.md](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/PLAN_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION_2026-12.md).
Landing route: PR only to `sanskrit-lexicon/csl-corrections` — a human merges.
Nothing in this plan lands to `sanskrit-lexicon/csl-orig` directly.

| Wave | Content | Gate / trigger | State |
|---|---|---|---|
| W1 | Compare [#2885](https://github.com/sanskrit-lexicon/csl-orig/pull/2885) and [#2884](https://github.com/sanskrit-lexicon/csl-orig/pull/2884) against the merged December batch [#2927](https://github.com/sanskrit-lexicon/csl-orig/pull/2927) | Both August PRs are open. Prepare a per-PR disposition and re-queue only items still owed on the consumer side | 🟡 Consumer-side review pending; no direct csl-orig change |
| Batch | Next monthly batch PR carrying still-owed items + queued ZDP split | standing monthly cadence; hosts merge | ⏸ standing cadence |
| Lane | Eval-design continuation C3–C5 (CC-F1) | standing bounded lane | ⏸ standing |
| Human | Nearest-root audit sample review (CO-F2) | human reviewer marks the sample | ⏸ external-input |

Background facts the roadmap assumes (measured December 2026, see
[.ai_state.md](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/.ai_state.md)):
December batch promoted `batch_pending → batch_20261213` and landed on
`csl-orig` as [#2927](https://github.com/sanskrit-lexicon/csl-orig/pull/2927)
(2,220 changes pw/pwg); pwg Vārttika composite split queued (ZDP, #498);
eval gates hardened (#494–#497); August PRs #2885/#2884 still open on
`csl-orig`; November daily-corrections issues (#470–#477 range) still open here.
