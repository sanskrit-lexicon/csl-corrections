# skd headword corrections (27-12-2026) - change_skd_1.txt

- 6 records in 3 entries (meta line and headword in the text), from csl-corrections#527.
- in each entry the printed page has the corrected spelling, so the error is in the
  digitization, not in the book:
  L22262   p. 3-224-b   pUzaBAzA -> pUzaBAsA
  L33878   p. 4-489-a   vfzaBAzA -> vfzaBAsA
  L41790   p. 5-537-b   hitAbalI -> hitAvalI
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main skd=<skd.txt at origin/main>
