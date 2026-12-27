# mci headword corrections (27-12-2026) - change_mci_1.txt

- 6 records in 3 entries (meta line and headword in the text), from csl-corrections#527.
- in each entry the printed page has the corrected spelling, so the error is in the
  digitization, not in the book:
  L386     p. 072-a     supratika -> supratIka
  L749     p. 192-b     brahmopanisad -> brahmopanizad
  L998     p. 289-b     arunDatIvAwa -> arunDatIvawa
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main mci=<mci.txt at origin/main>
