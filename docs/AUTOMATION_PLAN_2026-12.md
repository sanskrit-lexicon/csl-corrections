# Automation Plan: Cron & Skill Jobs (`csl-corrections`)

_Created: 2026-12-09_

This document maps manual repeating sequences in `csl-corrections` to automated GitHub Actions workflows and reusable agent skills.

## 1. GitHub Actions Workflows (`.github/workflows/`)

| Sequence | Trigger | Workflow |
| :--- | :--- | :--- |
| Rebuild `correction_loci.tsv` + figures (`build_correction_loci.py --selftest`, `build_correction_viz.py`) | Push to `main` (`batches/**`, `batch_*/**`) + weekly cron (`0 2 * * 0`) + `workflow_dispatch` | `.github/workflows/rebuild-derived-loci-viz.yml` |
| Verify `batch_pending/` durability (`check_batch_pending_tracked.py`) | Pull requests & push to `main` (`batch_pending/**`) + `workflow_dispatch` | `.github/workflows/check-batch-pending.yml` |
| Issue-taxonomy verification & label count (`csl-corrections_verify.py`, `count_labels.py`) | Weekly cron (`0 3 * * 1`) + `workflow_dispatch` | `.github/workflows/issue-taxonomy-weekly.yml` |

## 2. Local Scripts & Agent Skills

| Sequence | Implementation | Purpose |
| :--- | :--- | :--- |
| Old-issue preflight against `cfr_ab.tsv`, `correctionform.txt`, and batch history | `scripts/preflight_old_issue.py` + skill `csl-corrections-preflight` | Replace manual `grep` preflight with a single repeatable command |
| Local dictionary regeneration & XML validation (`generate_dict.sh` + `xmlchk_xampp.sh`) | Skill `csl-local-validate` | Standardize local `csl-pywork` / `csl-orig` validation without committing to `csl-orig` |
