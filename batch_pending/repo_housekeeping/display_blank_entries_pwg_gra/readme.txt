# Blank entries in PWG and GRA: three patches for the next batch

_Queued: 27-12-2026 · Prepared by Claude Opus 5.6 (claude-opus-5-6)_
_Task: https://github.com/sanskrit-lexicon/csl-observatory/issues/407 , part 2_

Status: 🟡 validated. One decision at batch time: see "Overlap" below.

Fourteen entries exist in the data, but their page says "could not be displayed
(malformed record data)". There are two separate causes.

## Patches

| File | Repository | Base commit | Fixes |
|---|---|---|---|
| csl-websanlexicon.patch | csl-websanlexicon | d08bc642e9e5416f9fd6f3b10f6779ef76bd7bd0 | PWG kim, tAra, vart; GRA A, aBi, pari, pra, upa |
| csl-apidev.patch | csl-apidev | 1044f46ad1b809f1eb3312a3d3c9fe03b22b41aa | the same change in its copy of basicadjust.php |
| csl-pywork.patch | csl-pywork | e640b5614003a16527d6d3cb7ac6613b134ec469 | GRA Bf, Sri, mahAyia, mahAyya, praBu, vfD |

Each patch contains the code change and a changelog_queue note. The csl-pywork and
csl-websanlexicon patches also contain a test that fails on the old code.

## Cause 1: basicadjust.php (csl-websanlexicon and csl-apidev)

The step that removes <hom> from the head of an entry searched the whole record.
In long entries with <hom> in their text it exceeded PHP's backtracking limit,
and the text was lost. The search now stops at <body>.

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
  After that run only a comment and the changelog notes in the patches were reworded.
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

## Overlap: decide before applying

https://github.com/sanskrit-lexicon/csl-websanlexicon/pull/203 and
https://github.com/sanskrit-lexicon/csl-apidev/pull/247 fix cause 1 for PWG only.
With them, GRA A, aBi, pari, pra and upa stay blank. They were limited to PWG because
the pages of GRA A and pra also changed; that change is the repair.
- Recommended: apply the patches here and close both pull requests.
- If they are merged first, csl-websanlexicon.patch and csl-apidev.patch no longer
  apply. Then remove the PWG condition, so that every dictionary uses the new pattern.

## Apply

  git -C <repository> apply --check <path>/<repository>.patch
  git -C <repository> apply <path>/<repository>.patch

One pull request per repository, csl-websanlexicon before csl-apidev: the twin check of
csl-apidev compares its copy with csl-websanlexicon main. After the merge, regenerate
GRA from csl-pywork, and the web files of all dictionaries. Then accept the new recording:
https://github.com/sanskrit-lexicon/csl-observatory/blob/main/docs/REFERENCE_OUTPUT.md
