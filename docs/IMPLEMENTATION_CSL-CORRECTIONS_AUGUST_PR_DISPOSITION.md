# IMPLEMENTATION — csl-corrections August PR disposition

_Created: 14-12-2026 · Last updated: 14-12-2026_

_Dr. Mārcis Gasūns_

Companion to
[PLAN_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION_2026-12.md](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/PLAN_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION_2026-12.md).

## W1 — verify, packet, re-queue, hygiene drafts (GLM, medium (glm-5.4) — re-tiered back 14-12-2026)

1. Extract both August payloads read-only (`csl-orig` PR #2885/#2884 diffs
   and branch trees) without checking them into this repo's history.
2. Classify every change against two evidences: presence in the promoted
   queue `batch_20261213`, and presence in the landed December batch (#2927,
   2,220 changes) on `csl-orig` `main`. Classes: superseded-landed,
   still-owed, conflict-needs-arbitration, unclassifiable (⇒ still-owed).
3. Write the dated disposition packet (`docs/`): per-PR verdict with counts
   and evidence anchors (queue path / landing commit per class), the
   arbitration list if any, and draft close comments for #2885/#2884 citing
   the packet — drafts only, posting is a human/host act.
4. Enter still-owed items into the `csl-corrections` queue (`batch_pending`)
   in runbook format with August provenance, so the next monthly batch
   carries them; never edit `csl-orig` directly.
5. CC-F2 hygiene: for each still-open November daily issue (#470–#477
   range), verify its corrections are inside `batch_20261213`; verified →
   draft close-as-batched comment with the batch pointer; unverified → list
   in the packet as still-owed intake, no close drafted.
6. Record CO-F2 (nearest-root sample) in the packet's external-inputs list
   unchanged — no agent marking of `audit_status`.

## Out of scope for wave 1

Landing anything to `csl-orig`; closing host PRs/issues; the next monthly
batch PR itself (standing cadence); eval-design scope (CC-F1 standing lane);
the `csl-orig` #2872 fix PR (not a batch PR — untouched by this wave).
