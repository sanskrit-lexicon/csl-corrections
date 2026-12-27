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
  If csl-orig PR #2885 has MERGED, delete change_mw_1.txt and change_mw_2.txt (NOT
  change_mw_3.txt, which is not part of that PR): every record would fail its
  old-match and the change is already upstream. If this copy ships in a new batch,
  strip its '; requeue-of:' header line (the loci census skips marked copies).
- disposition packet: docs/AUGUST_PR_DISPOSITION_PACKET_2026-12-27.md

# mw text and tag corrections (27-12-2026) - change_mw_3.txt

- 7 records, not part of csl-orig PR #2885 and still owed after it merges. None of the
  7 lines occurs in change_mw_1.txt or change_mw_2.txt.
- found while answering open issues; every reading was checked against the scanned page:
  L47639  p. 270,1  Karka is a person: <bot> becomes <s1>
  L55183  p. 306,3  Sinapis ramosa: whole plant name inside <bot>
  L61009, L61020, L61058  p. 335,3  Scirpus maximus: whole plant name inside <bot>
  L96608  p. 496,3  "regarded <bot>asa</bot> suffix" is printed "regarded as a suffix"
  L127374 p. 641,1  "Areca-palin" is printed "Areca-palm"
- validated 27-12-2026 against csl-orig main 6fc1ae96 with the dry-apply command above.
  The XML gate was NOT run; it runs at drain time.
- NOT queued: line 83414 (L23432 Atura, p. 135,1) "AV. xi, 101, 2". The book prints xi,
  PWG gives 6,101,2, so this is a mistake in the printed MW, not in the digitization
  (COLOGNE#446). That line also has a record in change_mw_1.txt.

# mw headword corrections (27-12-2026) - change_mw_4.txt

- 2 records in 1 entry (meta line and headword in the text), from csl-corrections#527.
- in each entry the printed page has the corrected spelling, so the error is in the
  digitization, not in the book:
  L133060  p. 670,1     prativoDavya -> prativoQavya
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main mw=<mw.txt at origin/main>
  This file is not part of csl-orig PR #2884 or #2885 and is still owed after they merge.

# mw tag correction (27-12-2026) - change_mw_5.txt

- 1 record, from MWS#45: L254821.1 stumB, p. 1260,1. The English word "stump" was tagged as
  Sanskrit (<s>); it becomes <etym>, like "stop" before it. Checked against the scan. No other
  line of mw.txt has this pattern.
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- not part of csl-orig PR #2885 and still owed after it merges.
