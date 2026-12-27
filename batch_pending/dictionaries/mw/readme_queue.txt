# mw re-queued corrections (H9009, 27-12-2026 — promote via /cologne-batch-pr)

- status: re-verified against the DELIVERY BASE · 27-12-2026 · csl-orig main 6fc1ae96
  (v02/mw/mw.txt blob e72bbf56, 877,235 lines, 50,163,993 B) · carrier csl-orig PR #2885
  (batch/202608-mw @ 8c0f434b, open since 04-08-2026, mergeable_state=clean) ·
  change_mw_1.txt 21,791 records + change_mw_2.txt 20 records = 21,811 line changes ·
  GLM 5.4 (zai-coding-plan/glm-5.4) H9009
- WHY REGENERATED, NOT COPIED: batch_20260804/dictionaries/mw/change_mw_1.txt and
  change_mw_2.txt keep the pre-relocation line numbers (off by one after line 59923:
  1,199 of 21,791 records sit at their own number, 20,584 at number+1). They record what
  was queued in July, not what PR #2885 carries. These two files are generated from the
  PR payload itself: python scripts/august_disposition_audit.py requeue
- one record per changed line. The 6 lines that carry BOTH the phw cross-reference fix
  (H1500, MWS/phw_graph) and the '&c.' wrap (MWS#86) keep their composed post-state in
  change_mw_1.txt; change_mw_2.txt holds only the 20 phw-only lines. A single-pass apply
  therefore never sees two records for one line.
- validated 27-12-2026 against main 6fc1ae96: all 21,811 'old' lines match at their line
  number and content (dry-apply: 0 failed; 877,235 -> 877,235 lines; <LEND> 286,525 ->
  286,525; lines with an unwrapped '&c.' 21,791 -> 0; exactly 21,811 lines differ).
  NOT re-run here: the XML gate ("All records parsed by ET", xmllint) — it runs at
  drain time under /cologne-batch-pr against the isolated build tree.
- drain-time rule: re-verify against the delivery base first —
      python scripts/august_disposition_audit.py dry-apply --main mw=<mw.txt at origin/main>
  If csl-orig PR #2885 has MERGED, delete this directory: every record would fail its
  old-match and the change is already upstream. If this copy ships in a new batch,
  strip its '; requeue-of:' header line (the loci census skips marked copies).
- disposition packet: docs/AUGUST_PR_DISPOSITION_PACKET_2026-12-27.md
