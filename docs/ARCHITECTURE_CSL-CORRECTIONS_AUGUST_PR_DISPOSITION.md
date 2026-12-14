# ARCHITECTURE — csl-corrections August PR disposition

_Created: 14-12-2026 · Last updated: 14-12-2026_

_Dr. Mārcis Gasūns_

Companion to
[PLAN_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION_2026-12.md](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/PLAN_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION_2026-12.md).

## Surfaces in scope

- August payloads on `csl-orig` (read-only from this plan):
  [#2885](https://github.com/sanskrit-lexicon/csl-orig/pull/2885) — mw 2026-08
  batch, 21,811 lines (&c. markup + phw graph);
  [#2884](https://github.com/sanskrit-lexicon/csl-orig/pull/2884) — 2026-08
  batch, 57 changes across ap90/mw72/pwg. Both predate the December batch and
  have been stale since August.
- Consumer truth in this repo: the promoted queue `batch_20261213` (promoted
  13-12-2026 from `batch_pending`), the batch runbook
  (`docs/BATCH_RUNBOOK.md`, `docs/BATCH_PENDING_DURABILITY.md`), and the
  landed December changes on `csl-orig` `main` via
  [#2927](https://github.com/sanskrit-lexicon/csl-orig/pull/2927). A change
  is superseded only when its landing is evidenced in one of those two.
- November daily-corrections issues here (#470–#477 range): daily intake
  issues whose corrections ride the monthly batches; close-as-batched only
  after per-issue verification against `batch_20261213` (CC-F2).

## Invariants

- Audit-only pair rule: this plan never writes to `csl-orig`. Still-owed
  corrections enter the `csl-corrections` queue (`batch_pending`) and reach
  `csl-orig` only through the standing monthly batch PR that hosts merge.
- Conservative classification: unclassifiable ⇒ still-owed (re-queued with a
  provenance note), never silently dropped; conflicts with landed December
  changes go to the packet's human-arbitration list.
- Disposition posts/closes on `csl-orig` PRs are drafted by wave 1 and
  executed by humans/hosts — evidence first, closure second.
- The nearest-root sample (CO-F2) is untouched by agent marking: it is a
  named human-reviewer input, recorded in the packet's external-inputs list.
