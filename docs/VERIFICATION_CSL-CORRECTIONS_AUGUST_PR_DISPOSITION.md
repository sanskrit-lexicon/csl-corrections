# VERIFICATION — csl-corrections August PR disposition

_Created: 14-12-2026 · Last updated: 14-12-2026_

_Dr. Mārcis Gasūns_

Companion to
[PLAN_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION_2026-12.md](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/PLAN_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION_2026-12.md).

## Automated checks

- Repo CI gates green on the wave PR: `check-batch-pending.yml` (queue
  durability/format) and `f821-gate.yml`; queue entries added in runbook
  format pass the same validation the promoted `batch_20261213` passed.
- Packet evidence reproducibility: counts per class derivable from the
  recorded diff commands (August payloads vs `batch_20261213` vs landed
  #2927); every superseded claim anchors to a queue path or landing commit.
- Fence check: diff touches only this repo (packet doc + queue entries +
  draft comments file); zero `csl-orig` writes; no August payload vendored
  into history.
- CC-F2: each drafted close cites its `batch_20261213` verification; issues
  failing verification appear in the packet as still-owed, with no draft.

## Acceptance

- Both August PRs carry a packet verdict (close-superseded with evidence, or
  still-owed re-queued with provenance); zero changes silently dropped —
  unclassifiable items are re-queued by the conservative rule.
- November daily hygiene: verified closes drafted, unverified listed.
- PR-only landing: a human merges to `sanskrit-lexicon/csl-corrections`;
  host acts on `csl-orig` stay human.
- Any stop condition from the autonomy contract produces a report naming the
  blocking evidence, and the wave halts there.
