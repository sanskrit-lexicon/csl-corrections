# mw72 re-queued corrections (H9009, 27-12-2026 — promote via /cologne-batch-pr)

- status: re-verified against the DELIVERY BASE · 27-12-2026 · csl-orig main 6fc1ae96
  (v02/mw72/mw72.txt blob c3bce912 — unchanged upstream since 04-08-2026) · carrier
  csl-orig PR #2884 (batch/202608-corrections @ 33a2354f, open since 04-08-2026,
  mergeable_state=clean) · change_mw72_1/2/3.txt = 54 insertions ·
  GLM 5.4 (zai-coding-plan/glm-5.4) H9009
- copies of batch_20260804/dictionaries/mw72/change_mw72_*.txt (record bodies
  byte-identical; only the two '; requeue-of:' header lines are new). Each copy
  carries the original provenance and validation notes of the 2026-07 clean passes
  (COLOGNE#178, dual headwords; Grok H1523).
- apply all three files against ORIGINAL mw72 line numbers, in one pass, in file order
  (change_1, change_2, change_3) — never chained one after another without renumbering.
- validated 27-12-2026 against main 6fc1ae96: dry-apply 54 records checked, 0 failed;
  443,101 -> 443,155 lines; <LEND> 55,390 -> 55,408. The XML gate runs at drain time.
- if csl-orig PR #2884 has MERGED, delete this directory (the change is upstream).
  If this copy ships in a new batch, strip its '; requeue-of:' header line.
- disposition packet: docs/AUGUST_PR_DISPOSITION_PACKET_2026-12-27.md
