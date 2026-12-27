# lrv corrections from Daily Corrections (27-12-2026) - change_lrv_1.txt

- 7 records.
- in each entry the printed page has the corrected reading, so the error is in the
  digitization, not in the book:
  L09611      p. 192-31    9. insincere -> 3. insincere (csl-corrections#361)
  L09617      p. 193-02    caturviDA b hikzavaste … paramahaMSaSca -> caturviDA Bikzavaste … paramahaMsaSca (csl-corrections#361)
  L09700      p. 194-23    inseet -> insect (csl-corrections#368)
  L09811      p. 196-31    same as {#kurdana#} -> same as {#kUrdana#} (csl-corrections#382)
  L09893      p. 197-05    batching -> hatching (csl-corrections#388)
  L09952      p. 198-34    segment of oil -> sediment of oil (csl-corrections#412)
  L09990      p. 199-14    a rosegay -> a nosegay (csl-corrections#422)
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main lrv=<lrv.txt at origin/main>
