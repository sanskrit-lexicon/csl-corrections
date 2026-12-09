#!/usr/bin/env python3
"""C3 — Shared-error copy detection via correction loci (ACL uplift).

Reads data/derived/correction_loci.tsv, extracts minimal token-level edit
spans (old_span -> new_span) using difflib.SequenceMatcher, normalizes k1,
and counts pairwise dictionary co-occurrences of identical edit spans at the
same headword.
"""

from __future__ import annotations

import csv
import difflib
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
LOCI_TSV = REPO_ROOT / "data" / "derived" / "correction_loci.tsv"
OUT_MD = REPO_ROOT / "reports" / "C3_SHARED_ERRORS_RESULTS.md"


def extract_edit_spans(old: str, new: str) -> list[tuple[str, str]]:
    """Extract minimal differing token spans between old and new lines."""
    old_toks = old.split()
    new_toks = new.split()
    sm = difflib.SequenceMatcher(None, old_toks, new_toks, autojunk=False)
    spans: list[tuple[str, str]] = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "replace":
            o = " ".join(old_toks[i1:i2])
            n = " ".join(new_toks[j1:j2])
            if o and n and o != n:
                spans.append((o, n))
    return spans


def main() -> int:
    locus_dicts: dict[tuple[str, str, str], set[str]] = defaultdict(set)

    with LOCI_TSV.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for row in reader:
            k1 = (row["k1"] or "").strip().lower()
            old = (row["old"] or "").strip()
            new = (row["new"] or "").strip()
            d = (row["dict"] or "").strip()
            if not (k1 and old and new and d) or old == new:
                continue
            for o_span, n_span in extract_edit_spans(old, new):
                locus_dicts[(k1, o_span, n_span)].add(d)

    shared = {k: sorted(ds) for k, ds in locus_dicts.items() if len(ds) >= 2}
    pair_counts: Counter[tuple[str, str]] = Counter()
    for ds in shared.values():
        for a, b in combinations(ds, 2):
            pair_counts[(a, b)] += 1

    lines = [
        "# C3 — Shared-Error Copy Detection Results",
        "",
        f"Source: `{LOCI_TSV.relative_to(REPO_ROOT)}` (recomputable via `python scripts/eval_c3_shared_errors.py`).",
        "",
        f"- Distinct `(k1, old_span, new_span)` edit loci: **{len(locus_dicts):,}**",
        f"- Shared across >= 2 dictionaries: **{len(shared):,}**",
        "",
        "## Top Dictionary Pairs by Shared-Error Loci",
        "",
        "| Dict A | Dict B | Shared Loci |",
        "| :--- | :--- | ---: |",
    ]
    for (a, b), cnt in pair_counts.most_common(20):
        lines.append(f"| `{a}` | `{b}` | {cnt:,} |")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_MD.relative_to(REPO_ROOT)}: {len(shared):,} shared loci across {len(pair_counts):,} pairs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
