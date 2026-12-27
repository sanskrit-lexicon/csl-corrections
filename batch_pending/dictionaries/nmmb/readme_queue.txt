# nmmb corrections from Daily Corrections (27-12-2026) - change_nmmb_1.txt

- 2 records.
- a space before a synonym makes the list split wrongly; no text changes.
  line 286      <syns> vinetf -> <syns>vinetf
  line 1073     , apPala -> ,apPala
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main nmmb=<nmmb.txt at origin/main>
