# CLAUDE.md

`csl-corrections` is the CDSL **correction staging ground and audit trail**: validated change-files are parked in dated batch folders here, then shipped into [`csl-orig`](https://github.com/sanskrit-lexicon/csl-orig) as **one consolidated pull request about once a month**. Change-files are the durable record; they are not applied at dictionary-generation time.

## Core pointers

- Org conventions: [`../CLAUDE.md`](https://github.com/gasyoun/github-spine/blob/main/CLAUDE.md) · Sanskrit encodings/traps: [Sanskrit context primer](https://github.com/gasyoun/github-spine/blob/main/SANSKRIT_CONTEXT_PRIMER.md)
- Gotchas: infra/process → [Uprava/FINDINGS.md](https://github.com/gasyoun/Uprava/blob/main/FINDINGS.md) · Sanskrit data → [SanskritLexicography/FINDINGS.md](https://github.com/gasyoun/SanskritLexicography/blob/master/FINDINGS.md)
- Danger facts: [Uprava DANGER_FACTS.md](https://github.com/gasyoun/Uprava/blob/main/DANGER_FACTS.md) and [AGENTS.md](AGENTS.md)
- Workflow & runbooks: [docs/correction-workflow.md](docs/correction-workflow.md) · [docs/BATCH_RUNBOOK.md](docs/BATCH_RUNBOOK.md) · [`/cologne-correction-queue`](https://github.com/gasyoun/claude-config/blob/main/commands/cologne-correction-queue.md) · [`/cologne-batch-pr`](https://github.com/gasyoun/claude-config/blob/main/commands/cologne-batch-pr.md) · [`/cologne-issue-runbook`](https://github.com/gasyoun/claude-config/blob/main/commands/cologne-issue-runbook.md)
- No local registries (ruling F1); queue-to-batch-PR bridge is [SHARED_CODE.md](https://github.com/gasyoun/github-spine/blob/main/SHARED_CODE.md) row 27 (ruling F8)
- Memory store: [`.claude/projects/csl-corrections/memory/`](.claude/projects/csl-corrections/memory/) (index in `MEMORY.md`, `/danger-memory`)

## Irreducible domain hazards

- **Never commit or push to `csl-orig`, and never edit `csl-orig/v02/<dict>/<dict>.txt` in place.** This repo only holds change-files; apply parked change-files via the batch-local `updateByLine.py` (canonical home: `csl-pywork`).
- **Preflight old issues:** before applying any old `csl-orig` text-correction issue, search CFR and batch history for the same dictionary, L number, headword, old text, and new text. If recorded as `No change`, rejected, or deferred, **stop** unless a maintainer reopens it.
- **Replacement vs inline layer:** decide `{{old->new||YYYYMMDD|author|issue|}}` *before* editing and record the decision in the batch readme.
- **`data/derived/*`:** do not hand-edit; regenerate with `scripts/build_correction_loci.py` and `scripts/build_correction_viz.py`.
