# stc corrections from Daily Corrections (27-12-2026) - change_stc_1.txt

- 3 records.
- in each entry the printed page has the corrected reading, so the error is in the
  digitization, not in the book:
  L15795      p. 502,2     (<ab>fig.</ab> ; -> (<ab>fig.</ab>) ; (csl-corrections#398)
  L16609      p. 558,1     élément, élément. -> élément, élément (csl-corrections#361)
  L23994      p. 866,1     au point. -> au point (csl-corrections#516)
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main stc=<stc.txt at origin/main>
