#!/usr/bin/env python3
"""C3 — Shared-error copy detection via correction loci (ACL uplift).

Reads data/derived/correction_loci.tsv, groups corrections by (k1, old, new),
and counts pairwise dictionary co-occurrences of identical corrections at the
same headword.
"""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
LOCI_TSV = REPO_ROOT / "data" / "derived" / "correction_loci.tsv"
OUT_MD = REPO_ROOT / "reports" / "C3_SHARED_ERRORS_RESULTS.md"


def main() -> int:
    locus_dicts: dict[tuple[str, str, str], set[str]] = defaultdict(set)

    with LOCI_TSV.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for row in reader:
            k1 = (row["k1"] or "").strip()
            old = (row["old"] or "").strip()
            new = (row["new"] or "").strip()
            d = (row["dict"] or "").strip()
            if not (k1 and old and new and d) or old == new:
                continue
            locus_dicts[(k1, old, new)].add(d)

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
        f"- Distinct `(k1, old, new)` loci: **{len(locus_dicts):,}**",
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
