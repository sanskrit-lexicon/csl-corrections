# pw corrections (27-12-2026) - change_pw_1.txt

- 1 record: a page mark inside Sanskrit text, which was transliterated with it.
  line 619490   the page mark stood inside {#...#} (cologne-stardict#46)
- markup or key only; the printed text does not change.
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main pw=<pw.txt at origin/main>

# pw corrections (30-12-2026) - change_pw_2.txt (H9313)

- 1 record: ṚV. PRĀT. Einl. 6 -> ṚV. PRĀT. 1,6 (PWG issue #199, PW SvAsa
  L=115862, `v02/pw/pw.txt:484438`).
- Andhrabharati 12-07-2026 established that `Einl.` in ṚV. PRĀT. citations means
  the Einleitende Ślokas 1-8 of paṭala 1, and `śvāsa` occurs at verse 1,6;
  `1,6` links via `rvps/app1?1,6` where the neighbouring 13,2 / 14,8 already link
  to `rvps/app1`.
- CFR preflight (`scripts/preflight_old_issue.py pw SvAsa Einl.`): case 15580
  (01/19/2016, ejf) cleaned SLP1 encoding only, no 'No change'/rejection ruling.
- 🔵 clean pass 30-12-2026, validated: All records parsed by ET + xmllint --noout
  (isolated tempparent tree), 1 line diff, -4 bytes, no BOM.
  base: 4bd5ec4139625b120f806316061833b1cde9be31 (`origin/main:v02/pw/pw.txt`)
  prepared by: OxAlpha (zai-coding-plan/glm-5.4)
