#!/usr/bin/env python3
"""C3 — Shared-error copy detection via correction loci (ACL uplift).

Reads data/derived/correction_loci.tsv, cfr_ab/cfr_ab.tsv, correctionform.txt,
and daily/*/*.tsv, strips XML/markup and punctuation, normalizes k1 with
sanskrit_util.slp1_form_key, extracts word-level edits (including 1<->2
splits/merges), and reports both headword-anchored and headword-free shared loci.
"""

from __future__ import annotations

import csv
import difflib
import random
import re
import warnings
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from _eval_common import trim_common

warnings.filterwarnings("ignore")

try:
    from sanskrit_util import slp1_form_key  # type: ignore
except ImportError:
    slp1_form_key = None

REPO_ROOT = Path(__file__).resolve().parent.parent
LOCI_TSV = REPO_ROOT / "data" / "derived" / "correction_loci.tsv"
CFR_AB = REPO_ROOT / "cfr_ab" / "cfr_ab.tsv"
CORR_FORM = REPO_ROOT / "correctionform.txt"
DAILY_DIR = REPO_ROOT / "daily"
ATLAS_SHARED = REPO_ROOT.parent / "csl-atlas" / "data" / "forensic" / "shared_corrections.csv"
ATLAS_TYPO_COUNTS = REPO_ROOT.parent / "csl-atlas" / "data" / "forensic" / "pair_shared_typo_counts.csv"
OUT_MD = REPO_ROOT / "reports" / "C3_SHARED_ERRORS_RESULTS.md"

TAG_RE = re.compile(r"<[^>]+>")
PUNCT_RE = re.compile(r"[^\w\s'-]+", re.UNICODE)


def clean_tokens(text: str) -> list[str]:
    """Strip XML tags and punctuation, returning clean word tokens (case-preserved for SLP1)."""
    no_tags = TAG_RE.sub(" ", text).replace("¦", " ")
    no_punct = PUNCT_RE.sub(" ", no_tags)
    return [t for t in no_punct.split() if t]


def norm_k1(k1: str) -> str:
    """Normalize headword k1 using slp1_form_key if available."""
    k = k1.strip()
    if slp1_form_key is not None:
        return slp1_form_key(k)
    return k.lower()


def extract_word_edits(old: str, new: str) -> list[tuple[str, str]]:
    """Extract minimal single-word and 1<->2 split/merge edit pairs."""
    old_t, new_t = trim_common(old, new)
    old_toks = clean_tokens(old_t)
    new_toks = clean_tokens(new_t)
    sm = difflib.SequenceMatcher(None, old_toks, new_toks, autojunk=False)
    edits: list[tuple[str, str]] = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "replace":
            o_seg = old_toks[i1:i2]
            n_seg = new_toks[j1:j2]
            if len(o_seg) == len(n_seg):
                for o_w, n_w in zip(o_seg, n_seg):
                    if o_w != n_w:
                        edits.append((o_w, n_w))
            elif max(len(o_seg), len(n_seg)) <= 3:
                o = " ".join(o_seg)
                n = " ".join(n_seg)
                if o and n and o != n:
                    edits.append((o, n))
        elif tag == "delete" and (i2 - i1) == 1:
            edits.append((old_toks[i1], "<DEL>"))
        elif tag == "insert" and (j2 - j1) == 1:
            edits.append(("<INS>", new_toks[j1]))
    return edits


def iter_records():
    """Yield (dict, k1, old, new) from loci, cfr_ab, correctionform, and daily."""
    if LOCI_TSV.is_file():
        with LOCI_TSV.open("r", encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                yield row["dict"], row["k1"], row["old"], row["new"]

    tsv_paths = [p for p in (CFR_AB, CORR_FORM) if p.is_file()]
    if DAILY_DIR.is_dir():
        tsv_paths.extend(sorted(DAILY_DIR.rglob("*.tsv")))

    for path in tsv_paths:
        with path.open("r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                parts = line.rstrip("\r\n").split("\t")
                if len(parts) >= 6:
                    yield parts[1], parts[3], parts[4], parts[5]

    for pattern in ("batch_*", "batches/*"):
        for bdir in sorted(REPO_ROOT.glob(pattern)):
            if not bdir.is_dir():
                continue
            for cfile in sorted(bdir.rglob("change_*.txt")):
                dict_name = cfile.parent.name
                old_line = ""
                k1_val = ""
                with cfile.open("r", encoding="utf-8", errors="replace") as fh:
                    for raw in fh:
                        line = raw.rstrip("\r\n")
                        if line.startswith("; <L>"):
                            m = re.search(r"<k1>([^<]+)<", line)
                            k1_val = m.group(1) if m else ""
                        elif line.startswith("; old:"):
                            old_line = line[6:].strip()
                        elif line.startswith("; new:") and old_line:
                            new_line = line[6:].strip()
                            if k1_val and old_line != new_line:
                                yield dict_name, k1_val, old_line, new_line
                            old_line = ""

    if ATLAS_SHARED.is_file():
        with ATLAS_SHARED.open("r", encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                hw = row.get("headword", "")
                pdict = row.get("pet_dict", "")
                if pdict and row.get("pet_old") and row.get("pet_new"):
                    yield pdict, hw, row["pet_old"], row["pet_new"]
                if row.get("mw_old") and row.get("mw_new"):
                    yield "mw", hw, row["mw_old"], row["mw_new"]


def extract_char_edits(old_w: str, new_w: str) -> list[tuple[str, str]]:
    """Extract minimal character-level substitutions between two words."""
    sm = difflib.SequenceMatcher(None, old_w, new_w, autojunk=False)
    edits: list[tuple[str, str]] = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "replace" and (i2 - i1) <= 2 and (j2 - j1) <= 2:
            edits.append((old_w[i1:i2], new_w[j1:j2]))
    return edits


def is_edit_dist_le1(a: str, b: str) -> bool:
    """Return True if strings a and b are within Levenshtein distance 1."""
    if a == b:
        return True
    if abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) <= 1
    if len(a) < len(b):
        a, b = b, a
    for i in range(len(a)):
        if a[:i] + a[i + 1 :] == b:
            return True
    return False


def main() -> int:
    k1_locus_dicts: dict[tuple[str, str, str], set[str]] = defaultdict(set)
    word_edit_dicts: dict[tuple[str, str], set[str]] = defaultdict(set)
    char_locus_dicts: dict[tuple[str, str, str], set[str]] = defaultdict(set)
    edit_k1_dicts: dict[tuple[str, str], dict[str, set[str]]] = defaultdict(lambda: defaultdict(set))

    for d_raw, k1_raw, old_raw, new_raw in iter_records():
        k1 = norm_k1(k1_raw or "")
        old = (old_raw or "").strip()
        new = (new_raw or "").strip()
        d = (d_raw or "").strip().lower()
        if not (k1 and old and new and d) or old == new:
            continue
        for o_span, n_span in extract_word_edits(old, new):
            o_key = norm_k1(o_span) if "<" not in o_span else o_span
            n_key = norm_k1(n_span) if "<" not in n_span else n_span
            if o_key == n_key:
                continue
            k1_locus_dicts[(k1, o_key, n_key)].add(d)
            edit_k1_dicts[(o_key, n_key)][k1].add(d)
            if len(o_key) >= 2 and len(n_key) >= 2 and "<" not in o_key and "<" not in n_key:
                word_edit_dicts[(o_key, n_key)].add(d)
                for oc, nc in extract_char_edits(o_key, n_key):
                    char_locus_dicts[(k1, oc, nc)].add(d)

    shared_k1 = {k: sorted(ds) for k, ds in k1_locus_dicts.items() if len(ds) >= 2}
    pair_k1: Counter[tuple[str, str]] = Counter()
    for ds in shared_k1.values():
        for a, b in combinations(ds, 2):
            pair_k1[(a, b)] += 1

    # Permutation null: shuffle dict labels across all (k1, o_key, n_key) records
    all_keys = [k for k, ds in k1_locus_dicts.items() for _ in ds]
    all_dicts = [d for ds in k1_locus_dicts.values() for d in ds]
    random.Random(42).shuffle(all_dicts)
    null_map: dict[tuple[str, str, str], set[str]] = defaultdict(set)
    for k, d in zip(all_keys, all_dicts):
        null_map[k].add(d)
    null_shared_k1 = sum(1 for ds in null_map.values() if len(ds) >= 2)

    shared_word = {k: sorted(ds) for k, ds in word_edit_dicts.items() if len(ds) >= 2}
    pair_word: Counter[tuple[str, str]] = Counter()
    for ds in shared_word.values():
        for a, b in combinations(ds, 2):
            pair_word[(a, b)] += 1

    shared_char = {k: sorted(ds) for k, ds in char_locus_dicts.items() if len(ds) >= 2}
    pair_char: Counter[tuple[str, str]] = Counter()
    for ds in shared_char.values():
        for a, b in combinations(ds, 2):
            pair_char[(a, b)] += 1

    fuzzy_k1_pairs: Counter[tuple[str, str]] = Counter()
    fuzzy_k1_loci = 0
    for (o_key, n_key), k1_map in edit_k1_dicts.items():
        if len(k1_map) < 2:
            continue
        k1_list = sorted(k1_map.keys())
        for i in range(len(k1_list)):
            for j in range(i + 1, len(k1_list)):
                if is_edit_dist_le1(k1_list[i], k1_list[j]):
                    ds = sorted(k1_map[k1_list[i]] | k1_map[k1_list[j]])
                    if len(ds) >= 2:
                        fuzzy_k1_loci += 1
                        for a, b in combinations(ds, 2):
                            fuzzy_k1_pairs[(a, b)] += 1

    lines = [
        "# C3 — Shared-Error Copy Detection Results",
        "",
        "Recomputable via `python scripts/eval_c3_shared_errors.py`.",
        "",
        "## Summary",
        "",
        f"- `slp1_form_key` active: **{slp1_form_key is not None}**",
        f"- Headword-anchored `(k1_norm, old_word, new_word)` shared across >= 2 dicts: **{len(shared_k1):,}** (across **{len(pair_k1):,}** dict pairs; shuffled-dict null: **{null_shared_k1:,}**)",
        f"- Headword-free `(old_word, new_word)` (len >= 2) shared across >= 2 dicts: **{len(shared_word):,}** (across **{len(pair_word):,}** dict pairs)",
        f"- Character-level `(k1_norm, old_char, new_char)` shared across >= 2 dicts: **{len(shared_char):,}** (across **{len(pair_char):,}** dict pairs)",
        f"- Fuzzy `k1` (edit-dist <= 1) `(k1_fuzzy, old_word, new_word)`: **{len(shared_k1) + fuzzy_k1_loci:,}** (across **{len(pair_k1 | fuzzy_k1_pairs):,}** dict pairs)",
        "",
        "## Top Dictionary Pairs (Headword-Anchored)",
        "",
        "| Dict A | Dict B | Shared Loci |",
        "| :--- | :--- | ---: |",
    ]
    for (a, b), cnt in pair_k1.most_common(15):
        lines.append(f"| `{a}` | `{b}` | {cnt:,} |")

    lines.extend([
        "",
        "## Top Dictionary Pairs (Headword-Free Word Edits)",
        "",
        "| Dict A | Dict B | Shared Word Edits |",
        "| :--- | :--- | ---: |",
    ])
    for (a, b), cnt in pair_word.most_common(15):
        lines.append(f"| `{a}` | `{b}` | {cnt:,} |")

    if ATLAS_TYPO_COUNTS.is_file():
        with ATLAS_TYPO_COUNTS.open("r", encoding="utf-8", newline="") as fh:
            typo_rows = list(csv.DictReader(fh))
        if typo_rows:
            cols = list(typo_rows[0].keys())[:4]
            lines.extend([
                "",
                "## csl-atlas Full-Dictionary Shared Typo Counts",
                "",
                "| " + " | ".join(cols) + " |",
                "| " + " | ".join(["---"] * len(cols)) + " |",
            ])
            for r in typo_rows[:15]:
                lines.append("| " + " | ".join(str(r.get(c, "")) for c in cols) + " |")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(
        f"Wrote {OUT_MD.relative_to(REPO_ROOT)}: "
        f"k1-anchored={len(shared_k1):,} ({len(pair_k1):,} pairs), "
        f"fuzzy-k1={len(shared_k1) + fuzzy_k1_loci:,} ({len(pair_k1 | fuzzy_k1_pairs):,} pairs), "
        f"word-edits={len(shared_word):,} ({len(pair_word):,} pairs), "
        f"char-edits={len(shared_char):,} ({len(pair_char):,} pairs)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
