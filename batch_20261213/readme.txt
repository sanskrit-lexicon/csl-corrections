=== 2026-12 BATCH — SHIPPED 13-12-2026 ===
Batch PR: https://github.com/sanskrit-lexicon/csl-orig/pull/2927 (@WAITING maintainer merge; auto-merge OFF)
Dicts: pw (141 replacements) + pwg (2,079 replacements) = 2,220 changes
  pw  - H3152 link-splitting: one <ls> with several addresses -> one element per
        address, n= continuation form (generator: RussianTranslation/src/ls_split_changefile.py)
  pwg - ZDP W4 Varttika composite split: <is n="Vārttika">Vārtt.</is> out of composite
        <ls>; PWG#160 (closed), PWG PRs #277 + #278 (merged); 2042 safe sites +
        44 adjudicated irreducibles in ONE pristine-base change file
Workflow: queued via /cologne-correction-queue, shipped via /cologne-batch-pr
  (opencode command cologne-batch-pr.md).
Shipped by: SubQ Savant 1.4 Free (opencode-go/subq-savant-1.4-free), 13-12-2026.
  pw change prepared under Opus 5 (claude-opus-5) H3152; pwg under SubQ Savant 1.4 Free.

--- validation ---
Re-validated against csl-orig origin/main at batch time (HEAD 978b756):
  pw.txt  base blob 985658de43bc09d4ebf639ba561979a24fc14f9e (sha256 399de2e2...)
  pwg.txt base blob c82bdaf875b273d2c70df5c55a1ae9c56cb4b2ff (sha256 430c910f...)
Both change files had been prepared against exactly these blobs.
  pw   643,112 -> 643,112 lines, 141 replacements,  141/141 records matched the base
  pwg  593,596 -> 593,596 lines, 2,079 replacements, 2079/2079 records matched the base
  XML: "All records parsed by ET" for both, xmllint --noout --valid rc=0.
BOM clean (pw 3c4c3e, pwg 3c483e). Line-by-line diff of base vs applied: exactly
141 / 2,079 lines changed and nothing else; git diff --stat 2220 insertions(+),
2220 deletions(-) - symmetric.

NO SWAP WINDOW was used; csl-orig was never written to during validation. The
isolated tree was built first and the corrected text staged into it:
  sh generate_orig.sh <dict> tempparent/<dict>      # pristine text from csl-orig
  cp <corrected>.txt tempparent/<dict>/orig/<dict>.txt
  sh generate_pywork.sh <dict> tempparent/<dict>
  (cd tempparent/<dict>/pywork && sh redo_hw.sh && sh redo_xml.sh)
The build was confirmed to have CONSUMED the corrected text (staged orig/ file
byte-compared; a split <ls n="P."> fragment checked present in the generated XML,
the pre-split form absent).

--- how the change files were applied ---
In ONE pass keyed to original line numbers (replacement by line), not by running
updateByLine.py once per file in sequence - the files are each addressed to the
pristine dictionary. Reads/writes used newline='' so no CR/LF byte rewriting
(pwg base is LF; updateByLine.py is byte-unsafe on CRLF input). Helper:
verify_apply.py (this session's scratchpad), refusing on any mismatch.

--- commit-time gate ---
csl-orig .githooks/pre-commit ran on the commit and passed both dicts:
encoding-guard OK (no BOM, valid UTF-8, balanced <L>/<LEND>) and
generate-dict-check OK for pw and pwg (full generate_dict.sh pipeline, exit 0,
no red lines). Commit 05025df on batch/202612-corrections.

--- still queued ---
repo_housekeeping/etymology_stats_redteam_rows34/ remains in batch_pending
(not part of this dictionary drain; re-verify against the delivery base at
drain time).
