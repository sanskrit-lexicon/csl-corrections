#!/usr/bin/env python3
"""C6 — Intra-edition spatial clustering of errors.

Reads data/derived/correction_loci.tsv, computes per-dictionary column (pc_col)
distributions and lag-1 page autocorrelation of pc_page counts, split by
process in {bulk, human} to control for reader-order bias.
"""

from __future__ import annotations

import csv
import math
import random
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
LOCI_TSV = REPO_ROOT / "data" / "derived" / "correction_loci.tsv"
OUT_MD = REPO_ROOT / "reports" / "C6_SPATIAL_CLUSTERING_RESULTS.md"


def lag1_autocorr(page_counts: Counter[int]) -> float:
    if len(page_counts) < 5:
        return 0.0
    max_p = max(page_counts.keys())
    min_p = min(page_counts.keys())
    if max_p - min_p < 5:
        return 0.0
    xs = [page_counts.get(p, 0) for p in range(min_p, max_p)]
    ys = [page_counts.get(p + 1, 0) for p in range(min_p, max_p)]
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den > 0 else 0.0


def shuffled_lag1_null(page_counts: Counter[int], seed: int = 42) -> float:
    if len(page_counts) < 5:
        return 0.0
    max_p, min_p = max(page_counts.keys()), min(page_counts.keys())
    if max_p - min_p < 5:
        return 0.0
    seq = [page_counts.get(p, 0) for p in range(min_p, max_p + 1)]
    random.Random(seed).shuffle(seq)
    xs, ys = seq[:-1], seq[1:]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den > 0 else 0.0


def main() -> int:
    pages_by_proc: dict[str, dict[str, Counter[int]]] = defaultdict(lambda: defaultdict(Counter))
    cols_by_proc: dict[str, Counter[str]] = defaultdict(Counter)

    with LOCI_TSV.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            proc = row["process"] or "unknown"
            d = row["dict"]
            col = (row["pc_col"] or "").strip() or "none"
            cols_by_proc[proc][col] += 1
            try:
                pg = int(row["pc_page"])
                pages_by_proc[proc][d][pg] += 1
            except (ValueError, TypeError):
                pass

    lines = [
        "# C6 — Intra-Edition Spatial Clustering Results",
        "",
        f"Source: `{LOCI_TSV.relative_to(REPO_ROOT)}` (recomputable via `python scripts/eval_c6_spatial_clustering.py`).",
        "",
        "## Lag-1 Page Autocorrelation (Human vs Bulk Control, dicts with >= 50 paged records)",
        "",
        "| Process | Dict | Paged Records | Distinct Pages | Lag-1 Autocorr | Shuffled Null |",
        "| :--- | :--- | ---: | ---: | ---: | ---: |",
    ]
    for proc in ("human", "bulk"):
        eligible = [
            (d, cnts) for d, cnts in pages_by_proc[proc].items()
            if sum(cnts.values()) >= 50
        ]
        eligible.sort(key=lambda kv: sum(kv[1].values()), reverse=True)
        for d, cnts in eligible[:10]:
            r = lag1_autocorr(cnts)
            r_null = shuffled_lag1_null(cnts)
            lines.append(f"| `{proc}` | `{d}` | {sum(cnts.values()):,} | {len(cnts):,} | {r:.3f} | {r_null:.3f} |")

    lines.extend([
        "",
        "## Column (`pc_col`) Distribution by Process",
        "",
        "| Process | Column | Records |",
        "| :--- | :--- | ---: |",
    ])
    for proc in ("human", "bulk"):
        for col, cnt in cols_by_proc[proc].most_common(5):
            lines.append(f"| `{proc}` | `{col}` | {cnt:,} |")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_MD.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
