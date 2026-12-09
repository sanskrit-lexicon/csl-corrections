#!/usr/bin/env python3
"""C7 — Fix-regression rate (longitudinal locus tracking).

Reads data/derived/correction_loci.tsv, tracks (dict, L) across distinct
batches, and reports the fraction of (dict, L) loci touched in >= 2 batches.
"""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
LOCI_TSV = REPO_ROOT / "data" / "derived" / "correction_loci.tsv"
OUT_MD = REPO_ROOT / "reports" / "C7_FIX_REGRESSION_RESULTS.md"


def main() -> int:
    locus_batches: dict[tuple[str, str], set[str]] = defaultdict(set)
    dict_loci: dict[str, set[str]] = defaultdict(set)
    dict_re_touched: Counter[str] = Counter()

    with LOCI_TSV.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            d = (row["dict"] or "").strip()
            L = (row["L"] or "").strip()
            batch = (row["batch"] or "").strip()
            if not (d and L and batch):
                continue
            locus_batches[(d, L)].add(batch)
            dict_loci[d].add(L)

    for (d, L), bs in locus_batches.items():
        if len(bs) >= 2:
            dict_re_touched[d] += 1

    total_loci = len(locus_batches)
    total_retouched = sum(dict_re_touched.values())
    rate = (total_retouched / total_loci * 100.0) if total_loci else 0.0

    lines = [
        "# C7 — Fix-Regression Rate Results",
        "",
        f"Source: `{LOCI_TSV.relative_to(REPO_ROOT)}` (recomputable via `python scripts/eval_c7_fix_regression.py`).",
        "",
        f"- Total distinct `(dict, L)` loci: **{total_loci:,}**",
        f"- Loci touched in >= 2 distinct batches: **{total_retouched:,}** (**{rate:.2f}%**)",
        "",
        "## Top Dictionaries by Re-Touched `(dict, L)` Loci",
        "",
        "| Dict | Distinct Loci | Re-Touched (>= 2 batches) | Rate |",
        "| :--- | ---: | ---: | ---: |",
    ]
    for d, cnt in dict_re_touched.most_common(15):
        tot = len(dict_loci[d])
        r = cnt / tot * 100.0 if tot else 0.0
        lines.append(f"| `{d}` | {tot:,} | {cnt:,} | {r:.2f}% |")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_MD.relative_to(REPO_ROOT)}: {total_retouched:,}/{total_loci:,} ({rate:.2f}%)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
