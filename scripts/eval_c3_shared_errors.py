#!/usr/bin/env python3
"""C3 — Shared-error copy detection via correction loci (ACL uplift).

Reads data/derived/correction_loci.tsv plus cfr_ab/cfr_ab.tsv and
correctionform.txt (when present), strips XML/markup and punctuation,
normalizes k1 (using sanskrit_util.slp1_form_key when available), decomposes
aligned multi-word replacements into single-word pairs, and reports both
headword-anchored (k1, old, new) and headword-free (old, new) shared errors.
"""

from __future__ import annotations

import csv
import difflib
import re
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

try:
    from sanskrit_util import slp1_form_key  # type: ignore
except ImportError:
    slp1_form_key = None

REPO_ROOT = Path(__file__).resolve().parent.parent
LOCI_TSV = REPO_ROOT / "data" / "derived" / "correction_loci.tsv"
CFR_AB = REPO_ROOT / "cfr_ab" / "cfr_ab.tsv"
CORR_FORM = REPO_ROOT / "correctionform.txt"
OUT_MD = REPO_ROOT / "reports" / "C3_SHARED_ERRORS_RESULTS.md"

TAG_RE = re.compile(r"<[^>]+>")
PUNCT_RE = re.compile(r"[^\w\s'-]+", re.UNICODE)


def clean_tokens(text: str) -> list[str]:
    """Strip XML tags and punctuation, returning clean word tokens."""
    no_tags = TAG_RE.sub(" ", text).replace("¦", " ")
    no_punct = PUNCT_RE.sub(" ", no_tags)
    return [t.lower() for t in no_punct.split() if t]


def norm_k1(k1: str) -> str:
    """Normalize headword k1 using slp1_form_key if available."""
    k = k1.strip()
    if slp1_form_key is not None:
        return slp1_form_key(k)
    return k.lower()


def extract_word_edits(old: str, new: str) -> list[tuple[str, str]]:
    """Extract minimal single-word (or short-span) edit pairs."""
    old_toks = clean_tokens(old)
    new_toks = clean_tokens(new)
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
            else:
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
    """Yield (dict, k1, old, new) from correction_loci.tsv, cfr_ab, correctionform."""
    if LOCI_TSV.is_file():
        with LOCI_TSV.open("r", encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                yield row["dict"], row["k1"], row["old"], row["new"]

    for path in (CFR_AB, CORR_FORM):
        if not path.is_file():
            continue
        with path.open("r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                parts = line.rstrip("\r\n").split("\t")
                if len(parts) >= 6:
                    # Typical CFR layout: ts, dict, L, k1, old, new, ...
                    yield parts[1], parts[3], parts[4], parts[5]


def main() -> int:
    k1_locus_dicts: dict[tuple[str, str, str], set[str]] = defaultdict(set)
    word_edit_dicts: dict[tuple[str, str], set[str]] = defaultdict(set)

    for d_raw, k1_raw, old_raw, new_raw in iter_records():
        k1 = norm_k1(k1_raw or "")
        old = (old_raw or "").strip()
        new = (new_raw or "").strip()
        d = (d_raw or "").strip().lower()
        if not (k1 and old and new and d) or old == new:
            continue
        for o_span, n_span in extract_word_edits(old, new):
            k1_locus_dicts[(k1, o_span, n_span)].add(d)
            if len(o_span) >= 3 and len(n_span) >= 3 and "<" not in o_span and "<" not in n_span:
                word_edit_dicts[(o_span, n_span)].add(d)

    shared_k1 = {k: sorted(ds) for k, ds in k1_locus_dicts.items() if len(ds) >= 2}
    pair_k1: Counter[tuple[str, str]] = Counter()
    for ds in shared_k1.values():
        for a, b in combinations(ds, 2):
            pair_k1[(a, b)] += 1

    shared_word = {k: sorted(ds) for k, ds in word_edit_dicts.items() if len(ds) >= 2}
    pair_word: Counter[tuple[str, str]] = Counter()
    for ds in shared_word.values():
        for a, b in combinations(ds, 2):
            pair_word[(a, b)] += 1

    lines = [
        "# C3 — Shared-Error Copy Detection Results",
        "",
        "Recomputable via `python scripts/eval_c3_shared_errors.py`.",
        "",
        "## Summary",
        "",
        f"- Headword-anchored `(k1_norm, old_word, new_word)` shared across >= 2 dicts: **{len(shared_k1):,}** (across **{len(pair_k1):,}** dict pairs)",
        f"- Headword-free `(old_word, new_word)` (len >= 3) shared across >= 2 dicts: **{len(shared_word):,}** (across **{len(pair_word):,}** dict pairs)",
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

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(
        f"Wrote {OUT_MD.relative_to(REPO_ROOT)}: "
        f"k1-anchored={len(shared_k1):,} ({len(pair_k1):,} pairs), "
        f"word-edits={len(shared_word):,} ({len(pair_word):,} pairs)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
