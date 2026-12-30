# vcp headword corrections (27-12-2026) - change_vcp_1.txt

- 7 records in 4 entries, from csl-corrections#528 (first reported in CORRECTIONS#307).
- in print a comma-like mark stands where the vowel sign u belongs. The digitization read
  it as a comma, so three headwords lost their final u. Out of 48,382 lines with the
  broken-bar sign in vcp.txt only these four have a comma before it:
  L1679   p. 0159,a  anAmayitna,   -> anAmayitnu    (entry text: anAmayitnuByAm)
  L15514  p. 2309,a  kravizRa,     -> kravizRu      (entry text: kravizRurvi...)
  L16687  p. 2482,b  gaganasinDa,  -> gaganasinDu   (entry text: gaganasinDuPena...)
  L26445  p. 3783,b  drAvayitnu,   -> drAvayitnu    (headword already right; stray comma)
- the XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main vcp=<vcp.txt at origin/main>

# vcp mechanical spacing corrections (30-12-2026) - change_vcp_2.txt

- 28 records in 28 lines (H9439, residual of H9312 / VCP#29): 26 double-space collapses
  and 2 missing spaces after a comma.  All 32 candidates of H9312 were triaged; 4 glued-comma
  candidates were rejected because the print itself glues the comma to the next word
  (lines 74668, 167898, 173638, 175013 — scan-faithful, not a digitisation error).
- scan-checked against archive.org Vācaspatyam page images (IIIF leaf URLs in the H9439 handoff
  table); the two queued comma lines (74151 p.0794-a, 416719 p.4485-b) were read visually and
  the print shows a space after the comma.
- validated 30-12-2026 against csl-orig origin/main vcp.txt base 2514e49be65b (blob):
  updateByLine.py 28/28 applied, diff = 28 lines, BOM check clear (no efbbbf),
  generate_vcp XML gate: All records parsed by ET + xmllint --noout exit 0.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main vcp=<vcp.txt at origin/main>
