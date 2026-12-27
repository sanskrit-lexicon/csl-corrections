# pw corrections (27-12-2026) - change_pw_1.txt

- 1 record: a page mark inside Sanskrit text, which was transliterated with it.
  line 619490   the page mark stood inside {#...#} (cologne-stardict#46)
- markup or key only; the printed text does not change.
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main pw=<pw.txt at origin/main>
