# pwg re-queued corrections (H9009, 27-12-2026 — promote via /cologne-batch-pr)

- status: re-verified against the DELIVERY BASE · 27-12-2026 · csl-orig main 6fc1ae96
  (v02/pwg/pwg.txt blob 361ec52a) · carrier csl-orig PR #2884 (open since 04-08-2026,
  mergeable_state=clean) · change_pwg_1.txt = 1 replacement (line 13639: anunasika
  sign order {#\~#} -> {#~\#}, csl-devanagari#42) · GLM 5.4 (zai-coding-plan/glm-5.4) H9009
- copy of batch_20260804/dictionaries/pwg/change_pwg_1.txt (record body byte-identical).
- pwg moved upstream on 13-12-2026: csl-orig #2927 (the December batch) replaced
  2,079 Varttika-composite lines on the same base blob c82bdaf8. Line 13639 is outside
  that set, so the record is still exact: dry-apply 1 record checked, 0 failed,
  593,597 lines unchanged. The December batch therefore superseded nothing here.
- if csl-orig PR #2884 has MERGED, delete change_pwg_1.txt (NOT change_pwg_2.txt; the change is upstream).
  If this copy ships in a new batch, strip its '; requeue-of:' header line.
- disposition packet: docs/AUGUST_PR_DISPOSITION_PACKET_2026-12-27.md

# pwg headword corrections (27-12-2026) - change_pwg_2.txt

- 16 records in 8 entries (meta line and headword in the text), from csl-corrections#527.
- in each entry the printed page has the corrected spelling, so the error is in the
  digitization, not in the book:
  L36472   p. 3-0900    Dabalapakza -> Davalapakza
  L41732   p. 4-0389    paRavanDa -> paRabanDa
  L52706   p. 5-0087    biBedayisu -> biBedayizu
  L54718   p. 5-0263    BAvavanDana -> BAvabanDana
  L65124   p. 5-1046    arTavanDa -> arTabanDa
  L65329   p. 5-1056    avakaSa -> avakASa
  L74994   p. 5-1468    tarAvalI -> tArAvalI
  L80987   p. 6-0019    yajYamus -> yajYamuz
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main pwg=<pwg.txt at origin/main>
  This file is not part of csl-orig PR #2884 or #2885 and is still owed after they merge.

# pwg corrections from Daily Corrections (27-12-2026) - change_pwg_3.txt

- 1 records.
- in each entry the printed page has the corrected reading, so the error is in the
  digitization, not in the book:
  L52395      p. 5-0064    {#bIBatsata#} {%widerlich -> {#bIBatsita#} {%widerlich (csl-corrections#412)
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main pwg=<pwg.txt at origin/main>
