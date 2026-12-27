# bur corrections from Daily Corrections (27-12-2026) - change_bur_1.txt

- 1 records.
- in each entry the printed page has the corrected reading, so the error is in the
  digitization, not in the book:
  L10950      p. 406,1     pādvavika -> pādavika (csl-corrections#414)
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main bur=<bur.txt at origin/main>
