# pwkvn corrections (27-12-2026) - change_pwkvn_1.txt

- 2 records: page marks inside Sanskrit text, which were transliterated with it.
  line 11273    the page mark stood inside {#...#}
  line 51680    the page mark stood inside {#...#} (cologne-stardict#46)
- markup or key only; the printed text does not change.
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main pwkvn=<pwkvn.txt at origin/main>
