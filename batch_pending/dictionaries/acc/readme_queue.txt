# acc headword corrections (27-12-2026) - change_acc_1.txt

- 14 records in 7 entries (meta line and headword in the text), from csl-corrections#527.
- in each entry the printed page has the corrected spelling, so the error is in the
  digitization, not in the book:
  L8455    p. 1-214,2   QuRqi -> QuRQi
  L20624   p. 1-533,1   rupagosvAmin -> rUpagosvAmin
  L36476   p. 2-123,2   rAsayAtraviveka -> rAsayAtrAviveka
  L37662   p. 2-151,2   SAkawayanavyAkaraRa -> SAkawAyanavyAkaraRa
  L37663   p. 2-151,2   SakawAyanasmfti -> SAkawAyanasmfti
  L41139   p. 2-225,2   vivekacUqAmaRI -> vivekacUqAmaRi
  L41161   p. 2-226,1   viSvarUpanivanDa -> viSvarUpanibanDa
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main acc=<acc.txt at origin/main>
