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
