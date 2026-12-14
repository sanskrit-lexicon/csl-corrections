# PLAN — csl-corrections August batch-PR disposition (2026-12)

_Created: 14-12-2026 · Last updated: 14-12-2026_

_Dr. Mārcis Gasūns_

Staged by `/ask-batch` (December 2026 window, tranche 2) — see the staging manifest
[ASK_BATCH_STAGING_2026-12.md](https://github.com/gasyoun/Uprava/blob/main/ASK_BATCH_STAGING_2026-12.md)
in Uprava. **Nothing in this plan executes until a queued handoff is launched.**
Prior-art consumed, not rebuilt: the December monthly batch landed
(`csl-orig` [#2927](https://github.com/sanskrit-lexicon/csl-orig/pull/2927),
2,220 changes across pw/pwg) with the queue promoted `batch_pending →
batch_20261213` here; the pwg Vārttika composite split is queued (ZDP);
eval-design gates C3–C5 were hardened in December (Wilson CIs, permutation /
split-half nulls, n≥30 gold gates, #494–#497). The August batch PRs
([#2885](https://github.com/sanskrit-lexicon/csl-orig/pull/2885) mw,
21,811 lines; [#2884](https://github.com/sanskrit-lexicon/csl-orig/pull/2884),
57 changes) still sit open. This is an audit-only pair plan: the suite lands
in `csl-corrections`; **nothing lands to `csl-orig` directly** — still-owed
changes route through the monthly batch flow only.

## Layer documents

- [ROADMAP_CSL-CORRECTIONS_2026-12.md](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/ROADMAP_CSL-CORRECTIONS_2026-12.md) — waves and gates
- [ARCHITECTURE_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION.md](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/ARCHITECTURE_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION.md) — queue/batch surface, disposition method
- [IMPLEMENTATION_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION.md](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/IMPLEMENTATION_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION.md) — wave steps per handoff
- [VERIFICATION_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION.md](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/VERIFICATION_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION.md) — packet evidence, queue checks, acceptance

## Decisions taken

| # | Decision | Source |
|---|---|---|
| CO-F1 | Stale August PRs are disposed consumer-side: verification in `csl-corrections` (diff August payloads vs the promoted queue `batch_20261213` and the landed December batch #2927), then a per-PR disposition packet — superseded → close recommendation, still-owed → queue entries for a future monthly batch. Nothing lands to `csl-orig` directly | MG ruling, interactive tranche-2 R2, 14-12-2026 |
| CO-F2 | Nearest-root audit sample (`csl-orig` `v02/etymology_stats/nearest_root_audit_sample.csv`, mark `audit_status`/`auditor_notes`) remains a human-reviewer step; the plan records it as a named external input and scopes no agent marking | `(external-input, not separately ruled)` |
| CC-F1 | Eval-design continues as the standing bounded lane (C3–C5 hardened December); the monthly queue cadence is unchanged. No eval scope is added by this plan | `(default, not separately ruled)` |
| CC-F2 | Still-open November daily-corrections issues (the #470–#477 range) get close-as-batched hygiene bundled into wave 1, each verified against `batch_20261213` before its close is drafted | `(default, not separately ruled)` |

## Wave 1 (queued handoffs)

| Handoff slug | Model tier | Deliverable |
|---|---|---|
| `csl-corrections-august-pr-disposition` | DeepSeek (medium, retiered from GLM at mint 14-12-2026 — GLM lane DEAD) | CO-F1 verification + disposition packet for #2885/#2884 with per-change evidence; still-owed items entered into the `csl-corrections` queue for the next monthly batch; CC-F2 close-as-batched drafts for verified November daily issues |

Later waves (not minted by this batch): the next monthly batch PR carrying
still-owed items (standing cadence, hosts merge); eval-design continuation
(CC-F1 standing lane); nearest-root sample human review (CO-F2 external).

## Autonomy contract

- Scope fence: audit-only pair. Wave 1 writes to `csl-corrections` (packet +
  queue entries) and drafts — never posts — dispositions for `csl-orig` PRs.
  Closing host PRs and landing batch PRs are human/host acts on
  `sanskrit-lexicon` repos.
- Stop policy: stop and report when an August change cannot be classified
  (payload unreadable, queue provenance missing), when still-owed items
  conflict with landed December changes in a way a human must arbitrate, or
  when a November daily issue cannot be verified as batched.
- Ambiguity policy: unclassifiable = still-owed (conservative: a correction
  is re-queued, never silently dropped); ambiguity never resolves toward
  closing unverified work.
- Every wave lands by PR to `sanskrit-lexicon/csl-corrections` with the repo
  queue checks green (`check-batch-pending.yml`, f821 gate); a human merges.

## Open @DECIDE

None.

_Dr. Mārcis Gasūns_
