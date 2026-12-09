#!/usr/bin/env python3
"""C1 — Locus-resolved error typology per dictionary (ACL uplift).

Reads data/derived/correction_loci.tsv, splits by process in {bulk, human},
computes tag_context distributions per dictionary, and runs a chi-square +
Cramer's V test on the human-process subset to test whether per-dict
tag-context fingerprints differ significantly after removing bulk skew.
"""

from __future__ import annotations

import csv
import math
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
LOCI_TSV = REPO_ROOT / "data" / "derived" / "correction_loci.tsv"
OUT_MD = REPO_ROOT / "reports" / "C1_LOCUS_TYPOLOGY_RESULTS.md"


def chi2_cramers_v(table: list[list[int]]) -> tuple[float, int, float]:
    """Compute Pearson chi-square, df, and Cramer's V without external deps."""
    n = sum(sum(r) for r in table)
    if n == 0:
        return 0.0, 0, 0.0
    row_sums = [sum(r) for r in table]
    col_sums = [sum(table[r][c] for r in range(len(table))) for c in range(len(table[0]))]
    chi2 = 0.0
    for r in range(len(table)):
        for c in range(len(table[0])):
            exp = row_sums[r] * col_sums[c] / n
            if exp > 0:
                chi2 += (table[r][c] - exp) ** 2 / exp
    df = (len(table) - 1) * (len(table[0]) - 1)
    k = min(len(table), len(table[0])) - 1
    v = math.sqrt(chi2 / (n * k)) if (n * k) > 0 else 0.0
    return chi2, df, v


def main() -> int:
    by_proc: dict[str, dict[str, Counter[str]]] = defaultdict(lambda: defaultdict(Counter))
    proc_totals: Counter[str] = Counter()
    tag_totals: Counter[str] = Counter()

    with LOCI_TSV.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for row in reader:
            d = row["dict"]
            proc = row["process"] or "unknown"
            tag = row["tag_context"] or "plain"
            by_proc[proc][d][tag] += 1
            proc_totals[proc] += 1
            tag_totals[tag] += 1

    top_tags = [t for t, _ in tag_totals.most_common(6)]
    human_dicts = [d for d, c in by_proc["human"].items() if sum(c.values()) >= 50]
    human_dicts.sort(key=lambda d: sum(by_proc["human"][d].values()), reverse=True)

    table = [[by_proc["human"][d][t] for t in top_tags] for d in human_dicts]
    chi2, df, v = chi2_cramers_v(table) if len(human_dicts) >= 2 else (0.0, 0, 0.0)

    lines = [
        "# C1 — Locus-Resolved Error Typology Results",
        "",
        f"Source: `{LOCI_TSV.relative_to(REPO_ROOT)}` (recomputable via `python scripts/eval_c1_locus_typology.py`).",
        "",
        "## Process Split",
        "",
        "| Process | Records |",
        "| :--- | ---: |",
    ]
    for proc, cnt in proc_totals.most_common():
        lines.append(f"| `{proc}` | {cnt:,} |")

    lines.extend([
        "",
        "## Human-Process Tag-Context Contingency (dicts with >= 50 human records)",
        "",
        f"- Dictionaries tested: {len(human_dicts)}",
        f"- Tag contexts: {', '.join(f'`{t}`' for t in top_tags)}",
        f"- Pearson $\\chi^2$ = **{chi2:,.2f}** (df = {df}), Cramér's $V$ = **{v:.4f}**",
        "",
        "| Dict | Total | " + " | ".join(top_tags) + " |",
        "| :--- | ---: | " + " | ".join(["---:"] * len(top_tags)) + " |",
    ])
    for d in human_dicts[:15]:
        tot = sum(by_proc["human"][d].values())
        vals = " | ".join(str(by_proc["human"][d][t]) for t in top_tags)
        lines.append(f"| `{d}` | {tot:,} | {vals} |")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_MD.relative_to(REPO_ROOT)}: chi2={chi2:,.2f}, df={df}, V={v:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
