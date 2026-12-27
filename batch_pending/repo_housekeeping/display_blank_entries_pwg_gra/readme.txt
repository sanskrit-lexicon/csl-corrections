# Blank entries in PWG and GRA: three patches for the next batch

_Queued: 27-12-2026 · Updated: 27-12-2026, after csl-websanlexicon PR #203 · Prepared by Claude Opus 5.6 (claude-opus-5-6)_
_Task: https://github.com/sanskrit-lexicon/csl-observatory/issues/407 , part 2_

Status: 🟡 validated, ready to apply. No open decision: see "Relation to PR #203 and #247" below.

Fourteen entries exist in the data, but their page says "could not be displayed
(malformed record data)". There are two separate causes.

## Patches

| File | Repository | Base commit | Fixes |
|---|---|---|---|
| csl-websanlexicon.patch | csl-websanlexicon | a56ff4ce2dee42a87f69d9128949b95ab8bbcb1a | GRA A, aBi, pari, pra, upa (PWG kim, tAra, vart: already in main) |
| csl-apidev.patch | csl-apidev | 1044f46ad1b809f1eb3312a3d3c9fe03b22b41aa | all eight entries in its copy of basicadjust.php |
| csl-pywork.patch | csl-pywork | e640b5614003a16527d6d3cb7ac6613b134ec469 | GRA Bf, Sri, mahAyia, mahAyya, praBu, vfD |

Each patch contains the code change and a changelog_queue note. The csl-pywork and
csl-websanlexicon patches also contain a test that fails on the old code.

## Cause 1: basicadjust.php (csl-websanlexicon and csl-apidev)

The step that removes <hom> from the head of an entry searched the whole record.
In long entries with <hom> in their text it exceeded PHP's backtracking limit,
and the text was lost. The search now stops at <body>. PR #203 already does this for PWG;
the patch does it for every dictionary.

## Cause 2: parse_print_changes in make_xml.py (csl-pywork)

{{{697,8->679,8||...}}} is a correction inside the verse reference {697,8}. The old
code left one brace open. Now both numbers keep their braces:
<old>{697,8}</old><new>{679,8}</new>. The older GRA corrections already have this form,
and both numbers become links. Eleven more GRA records change: they were shown, but
with a stray brace, an unlinked number and the note "}".

## Checks

- Full comparison of all 45 dictionaries with the first and third patch applied:
  https://github.com/sanskrit-lexicon/csl-observatory/actions/runs/52055485253
  Red, because it lists every difference. Changed: 17 GRA records, pages of GRA and of
  PWG kim and vart, and the file basicadjust.php itself. The four "missing" and four
  "new" GRA pages are a changed choice of samples, not lost entries.
  After that run the csl-websanlexicon patch was rebuilt on top of PR #203. It still gives
  the same basicadjust.php, byte for byte (blob 93da26b). Its test now covers GRA as well
  as PWG: the GRA case fails on csl-websanlexicon main and passes with the patch.
- Old and new parse_print_changes on all 50,134 lines with {{ in the 45 dictionaries:
  15 lines change, all in GRA.
- Entries with <hom>, rendered with old and new basicadjust.php (PHP 8.3, limit
  1,000,000, JIT off as on the site). No entry fails with the new code, and every
  other page is byte-identical:

  | Dictionary | Entries rendered | Blank with old code |
  |---|---|---|
  | PWG | the 371 heaviest | 3 |
  | GRA | the 202 heaviest | 5 |
  | PW | the 146 heaviest | 0 |
  | MW | the 44 heaviest | 0 |
  | MD | the 28 heaviest | 0 |

  Heavy means characters x (number of <hom> + 1). The lightest entry that fails has
  35,024 (GRA); in the dictionaries not rendered here no entry exceeds 20,160.
- The csl-pywork tests: 298 pass, 1 fails with and without the patch
  (test_empty_diff_produces_no_commits_and_does_not_push needs bash; run on Windows).

## Relation to PR #203 and #247

Decided on 27-12-2026: use the patches here.
- https://github.com/sanskrit-lexicon/csl-websanlexicon/pull/203 fixes PWG only. It was merged
  on 27-12-2026 at 04:33 UTC, before the decision. The patch here replaces its PWG condition.
- https://github.com/sanskrit-lexicon/csl-apidev/pull/247 is the same PWG-only change for
  csl-apidev. It is closed without a merge; csl-apidev.patch covers it.
- Until csl-apidev.patch is applied, basicadjust.php differs between the two repositories, so
  the "Twin drift guard" check of csl-apidev fails. That is expected.

## Apply

  git -C <repository> apply --check <path>/<repository>.patch
  git -C <repository> apply <path>/<repository>.patch

One pull request per repository, csl-websanlexicon before csl-apidev: the twin check of
csl-apidev compares its copy with csl-websanlexicon main. After the merge, regenerate
GRA from csl-pywork, and the web files of all dictionaries. Then accept the new recording:
https://github.com/sanskrit-lexicon/csl-observatory/blob/main/docs/REFERENCE_OUTPUT.md
