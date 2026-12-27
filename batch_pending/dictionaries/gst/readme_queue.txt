# gst headword corrections (27-12-2026) - change_gst_1.txt

- 2 records in 1 entry (meta line and headword in the text), from csl-corrections#527.
- in each entry the printed page has the corrected spelling, so the error is in the
  digitization, not in the book:
  L5597    p. 218-b     aprakaraRika -> aprAkaraRika
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main gst=<gst.txt at origin/main>
