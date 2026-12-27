# ap90 re-queued corrections (H9009, 27-12-2026 — promote via /cologne-batch-pr)

- status: re-verified against the DELIVERY BASE · 27-12-2026 · csl-orig main 6fc1ae96
  (v02/ap90/ap90.txt blob 3839545a) · carrier csl-orig PR #2884 (open since 04-08-2026,
  mergeable_state=clean) · change_ap90_2.txt = 2 replacements (lines 182439, 270173:
  bare --Comp./--COMP. -> {@--Comp.@}) · GLM 5.4 (zai-coding-plan/glm-5.4) H9009
- copy of batch_20260804/dictionaries/ap90/change_ap90_2.txt (record body
  byte-identical). change_ap90_1.txt is NOT re-queued: it was dropped before shipping
  as a duplicate of an edit in csl-orig #2879, which merged 15-11-2026 (cf53a424).
- ap90 moved upstream since 04-08-2026 (e9c2a8da "DC 02 August", and #2879), but only
  at 15+ other lines: validated 27-12-2026 — dry-apply 2 records checked, 0 failed,
  both 'old' lines at their original line numbers; 273,716 lines unchanged.
- if csl-orig PR #2884 has MERGED, delete this file (the change is upstream).
  If this copy ships in a new batch, strip its '; requeue-of:' header line.
- disposition packet: docs/AUGUST_PR_DISPOSITION_PACKET_2026-12-27.md

# ap90 corrections from Daily Corrections (27-12-2026) - change_ap90_3.txt

- 4 records.
- in each entry the printed page has the corrected reading, so the error is in the
  digitization, not in the book:
  L19325      p. 0720-a    pirpIMta -> piparti (csl-corrections#524)
  L28783      p. 1074-c    snigDasaMhatanasya -> snigDasaMhananasya (csl-corrections#472)
  L29765      p. 1106-b    saMpranyase'tiTiM -> saMmanyase'tiTiM (csl-corrections#518)
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main ap90=<ap90.txt at origin/main>
