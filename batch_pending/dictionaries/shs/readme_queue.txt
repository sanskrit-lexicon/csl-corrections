# shs headword corrections (27-12-2026) - change_shs_1.txt

- 18 records in 9 entries (meta line and headword in the text), from csl-corrections#527.
- in each entry the printed page has the corrected spelling, so the error is in the
  digitization, not in the book:
  L16026   p. 285-a     jalarupa -> jalarUpa
  L18947   p. 340-a     diDizupati -> diDizUpati
  L21772   p. 392-a     ninittakAla -> nimittakAla
  L22657   p. 409-a     nyaNkuBUrUha -> nyaNkuBUruha
  L29099   p. 525-a     BadraballI -> BadravallI
  L29667   p. 535-a     BUnaya -> BUmaya
  L36103   p. 646-b     vArttayana -> vArttAyana
  L40234   p. 719-b     SilAbalkA -> SilAvalkA
  L46268   p. 823-a     svarRabalkala -> svarRavalkala
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main shs=<shs.txt at origin/main>

# shs corrections from Daily Corrections (27-12-2026) - change_shs_2.txt

- 5 records.
- in each entry the printed page has the corrected reading, so the error is in the
  digitization, not in the book:
  L10943      p. 192-a     Bosterity -> Posterity (csl-corrections#403)
  L11006      p. 193-a     kulmAzABimuta -> kulmAzABisuta (csl-corrections#405)
  L11113      p. 195-a     kumumADipa -> kusumADipa (csl-corrections#420)
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main shs=<shs.txt at origin/main>
