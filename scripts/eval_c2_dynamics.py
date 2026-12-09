#!/usr/bin/env python3
"""C2 — Two-process correction dynamics (velocity & half-life proxy).

Reads data/derived/correction_loci.tsv, splits by process in {bulk, human},
computes per-dict monthly arrival rates in the human stream, and classifies
active dictionaries into converging (declining rate) vs churning (steady/rising)
by comparing the first half vs second half of their active window.
"""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
LOCI_TSV = REPO_ROOT / "data" / "derived" / "correction_loci.tsv"
OUT_MD = REPO_ROOT / "reports" / "C2_DYNAMICS_RESULTS.md"


def main() -> int:
    by_proc_month: dict[str, dict[str, Counter[str]]] = defaultdict(lambda: defaultdict(Counter))
    proc_batches: dict[str, set[str]] = defaultdict(set)
    proc_records: Counter[str] = Counter()

    with LOCI_TSV.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for row in reader:
            proc = row["process"] or "unknown"
            d = row["dict"]
            bdate = (row["batch_date"] or "")[:7]  # YYYY-MM
            batch = row["batch"] or ""
            proc_records[proc] += 1
            if batch:
                proc_batches[proc].add(batch)
            if len(bdate) == 7:
                by_proc_month[proc][d][bdate] += 1

    human_dicts = [
        d for d, mcounts in by_proc_month["human"].items()
        if sum(mcounts.values()) >= 50 and len(mcounts) >= 2
    ]
    human_dicts.sort(key=lambda d: sum(by_proc_month["human"][d].values()), reverse=True)

    rows = []
    for d in human_dicts:
        mcounts = by_proc_month["human"][d]
        months = sorted(mcounts.keys())
        mid = len(months) // 2
        early_months = months[:mid]
        late_months = months[mid:]
        early_rate = sum(mcounts[m] for m in early_months) / max(len(early_months), 1)
        late_rate = sum(mcounts[m] for m in late_months) / max(len(late_months), 1)
        ratio = late_rate / early_rate if early_rate > 0 else 0.0
        regime = "converging" if ratio < 0.75 else ("churning" if ratio > 1.25 else "steady")
        rows.append((d, sum(mcounts.values()), len(months), early_rate, late_rate, ratio, regime))

    lines = [
        "# C2 — Two-Process Correction Dynamics Results",
        "",
        f"Source: `{LOCI_TSV.relative_to(REPO_ROOT)}` (recomputable via `python scripts/eval_c2_dynamics.py`).",
        "",
        "## Two-Process Summary",
        "",
        "| Process | Records | Distinct Batches |",
        "| :--- | ---: | ---: |",
    ]
    for proc, cnt in proc_records.most_common():
        lines.append(f"| `{proc}` | {cnt:,} | {len(proc_batches[proc]):,} |")

    lines.extend([
        "",
        "## Human-Stream Per-Dict Velocity (dicts with >= 50 records and >= 2 active months)",
        "",
        "| Dict | Total | Active Months | Early Rate (/mo) | Late Rate (/mo) | Late/Early | Regime |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | :--- |",
    ])
    for d, tot, nm, er, lr, ratio, regime in rows[:20]:
        lines.append(f"| `{d}` | {tot:,} | {nm} | {er:.1f} | {lr:.1f} | {ratio:.2f}x | {regime} |")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_MD.relative_to(REPO_ROOT)} ({len(rows)} human-stream dicts classified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
