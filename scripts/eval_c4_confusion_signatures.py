#!/usr/bin/env python3
"""C4 — OCR/print-vs-digital character confusion signatures per dictionary.

Reads data/derived/correction_loci.tsv, extracts character-level substitutions
inside <s>...</s> (tag_context == 's') per dictionary, and reports top
reported-error confusion pairs.
"""

from __future__ import annotations

import csv
import difflib
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

from _eval_common import trim_common

REPO_ROOT = Path(__file__).resolve().parent.parent
LOCI_TSV = REPO_ROOT / "data" / "derived" / "correction_loci.tsv"
CFR_AB = REPO_ROOT / "cfr_ab" / "cfr_ab.tsv"
CORR_FORM = REPO_ROOT / "correctionform.txt"
OUT_MD = REPO_ROOT / "reports" / "C4_CONFUSION_SIGNATURES_RESULTS.md"

S_SPAN_RE = re.compile(r"<s>(.*?)</s>", re.DOTALL)
TAG_RE = re.compile(r"<[^>]+>")


def char_subs(old_s: str, new_s: str) -> list[tuple[str, str]]:
    o_t, n_t = trim_common(old_s, new_s)
    if not o_t or not n_t:
        return []
    sm = difflib.SequenceMatcher(None, o_t, n_t, autojunk=False)
    subs: list[tuple[str, str]] = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "replace" and (i2 - i1) <= 2 and (j2 - j1) <= 2:
            subs.append((o_t[i1:i2], n_t[j1:j2]))
    return subs


def iter_rows():
    if LOCI_TSV.is_file():
        with LOCI_TSV.open("r", encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                yield row["dict"], row["old"] or "", row["new"] or ""
    for path in (CFR_AB, CORR_FORM):
        if not path.is_file():
            continue
        with path.open("r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                parts = line.rstrip("\r\n").split("\t")
                if len(parts) >= 6:
                    yield parts[1].strip().lower(), parts[4], parts[5]


def cosine_sim(a: Counter[tuple[str, str]], b: Counter[tuple[str, str]]) -> float:
    keys = set(a.keys()) & set(b.keys())
    num = sum(a[k] * b[k] for k in keys)
    da = math.sqrt(sum(v * v for v in a.values()))
    db = math.sqrt(sum(v * v for v in b.values()))
    return num / (da * db) if (da > 0 and db > 0) else 0.0


def main() -> int:
    dict_pairs: dict[str, Counter[tuple[str, str]]] = defaultdict(Counter)
    dict_even: dict[str, Counter[tuple[str, str]]] = defaultdict(Counter)
    dict_odd: dict[str, Counter[tuple[str, str]]] = defaultdict(Counter)
    global_pairs: Counter[tuple[str, str]] = Counter()
    seen: set[tuple[str, str, str]] = set()

    for idx, (d, old, new) in enumerate(iter_rows()):
        if not d or old == new:
            continue
        key = (d, old, new)
        if key in seen:
            continue
        seen.add(key)
        o_clean = TAG_RE.sub(" ", old).strip()
        n_clean = TAG_RE.sub(" ", new).strip()
        if not o_clean or not n_clean or o_clean == n_clean:
            continue
        for oc, nc in char_subs(o_clean, n_clean):
            if oc.strip() and nc.strip():
                dict_pairs[d][(oc, nc)] += 1
                global_pairs[(oc, nc)] += 1
                if idx % 2 == 0:
                    dict_even[d][(oc, nc)] += 1
                else:
                    dict_odd[d][(oc, nc)] += 1

    lines = [
        "# C4 — Reported-Error Character Confusion Signatures",
        "",
        f"Source: `{LOCI_TSV.relative_to(REPO_ROOT)}` (`tag_context == 's'`, recomputable via `python scripts/eval_c4_confusion_signatures.py`).",
        "",
        "## Global Top 15 Confusion Pairs",
        "",
        "| Old | New | Count |",
        "| :--- | :--- | ---: |",
    ]
    for (oc, nc), cnt in global_pairs.most_common(15):
        lines.append(f"| `{oc}` | `{nc}` | {cnt:,} |")

    lines.extend([
        "",
        "## Per-Dictionary Top Confusion Pairs (Top 10 Dicts)",
        "",
        "| Dict | Total Subs | Split-Half Cosine | Top 3 Pairs |",
        "| :--- | ---: | ---: | :--- |",
    ])
    top_dicts = [
        (d, cnts) for d, cnts in sorted(dict_pairs.items(), key=lambda kv: sum(kv[1].values()), reverse=True)
        if sum(cnts.values()) >= 30
    ][:10]
    for d, cnts in top_dicts:
        top3 = ", ".join(f"`{o}->{n}` ({c})" for (o, n), c in cnts.most_common(3))
        sim = cosine_sim(dict_even[d], dict_odd[d])
        lines.append(f"| `{d}` | {sum(cnts.values()):,} | {sim:.3f} | {top3} |")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_MD.relative_to(REPO_ROOT)}: {sum(global_pairs.values()):,} <s> substitutions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
