#!/usr/bin/env python3
"""C7 — Fix-regression rate (longitudinal locus tracking).

Reads data/derived/correction_loci.tsv, cfr_ab/cfr_ab.tsv, correctionform.txt,
and daily/*/*.tsv, tracks (dict, L) across distinct batches/dates, splits by
process and tag_context, and classifies re-touches as revert vs refinement.
"""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

from _eval_common import wilson_ci

REPO_ROOT = Path(__file__).resolve().parent.parent
LOCI_TSV = REPO_ROOT / "data" / "derived" / "correction_loci.tsv"
CFR_AB = REPO_ROOT / "cfr_ab" / "cfr_ab.tsv"
CORR_FORM = REPO_ROOT / "correctionform.txt"
DAILY_DIR = REPO_ROOT / "daily"
OUT_MD = REPO_ROOT / "reports" / "C7_FIX_REGRESSION_RESULTS.md"

TAG_RE = re.compile(r"<([a-zA-Z0-9_]+)>")


def iter_events():
    if LOCI_TSV.is_file():
        with LOCI_TSV.open("r", encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                yield (
                    (row["dict"] or "").strip().lower(),
                    (row["L"] or "").strip(),
                    (row["batch"] or "").strip(),
                    (row["process"] or "unknown").strip(),
                    (row["tag_context"] or "plain").strip(),
                    (row["old"] or "").strip(),
                    (row["new"] or "").strip(),
                )
    paths = [p for p in (CFR_AB, CORR_FORM) if p.is_file()]
    if DAILY_DIR.is_dir():
        paths.extend(sorted(DAILY_DIR.rglob("*.tsv")))
    for path in paths:
        with path.open("r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                parts = line.rstrip("\r\n").split("\t")
                if len(parts) < 6:
                    continue
                ts = parts[0].strip()[:10]
                d = parts[1].strip().lower()
                L = parts[2].strip()
                old = parts[4].strip()
                new = parts[5].strip()
                m = TAG_RE.search(old)
                tag = m.group(1).lower() if m else "plain"
                yield d, L, f"cfr:{ts}", "human", tag, old, new


def main() -> int:
    locus_events: dict[tuple[str, str], list[tuple[str, str, str, str, str]]] = defaultdict(list)
    dict_loci: dict[str, set[str]] = defaultdict(set)
    dict_retouched: Counter[str] = Counter()
    proc_tot: Counter[str] = Counter()
    proc_ret: Counter[str] = Counter()
    tag_tot: Counter[str] = Counter()
    tag_ret: Counter[str] = Counter()
    reverts = 0
    refinements = 0

    seen_events: set[tuple[str, str, str, str]] = set()
    for d, L, batch, proc, tag, old, new in iter_events():
        if not (d and L and batch):
            continue
        ev_key = (d, L, old, new)
        if ev_key in seen_events:
            continue
        seen_events.add(ev_key)
        locus_events[(d, L)].append((batch, proc, tag, old, new))
        dict_loci[d].add(L)

    for (d, L), evs in locus_events.items():
        distinct_batches = {e[0] for e in evs}
        first_proc = evs[0][1]
        first_tag = evs[0][2]
        proc_tot[first_proc] += 1
        tag_tot[first_tag] += 1
        if len(distinct_batches) >= 2:
            dict_retouched[d] += 1
            proc_ret[first_proc] += 1
            tag_ret[first_tag] += 1
            first_old = evs[0][3]
            last_new = evs[-1][4]
            if first_old and last_new == first_old:
                reverts += 1
            else:
                refinements += 1

    total_loci = len(locus_events)
    total_retouched = sum(dict_retouched.values())
    rate = (total_retouched / total_loci * 100.0) if total_loci else 0.0
    lo, hi = wilson_ci(total_retouched, total_loci)

    lines = [
        "# C7 — Fix-Regression Rate Results",
        "",
        "Recomputable via `python scripts/eval_c7_fix_regression.py` (deduplicated by `(dict, L, old, new)`).",
        "",
        f"- Total distinct `(dict, L)` loci: **{total_loci:,}**",
        f"- Loci touched in >= 2 distinct batches/dates: **{total_retouched:,}** (**{rate:.2f}%**, 95% Wilson CI [{lo*100:.2f}%, {hi*100:.2f}%])",
        f"- Reverts vs refinements: **{reverts:,}** reverts / **{refinements:,}** refinements",
        "",
        "## Re-Touch Rate by Process",
        "",
        "| Process | Distinct Loci | Re-Touched | Rate |",
        "| :--- | ---: | ---: | ---: |",
    ]
    for proc, tot in proc_tot.most_common():
        r = proc_ret[proc] / tot * 100.0 if tot else 0.0
        lines.append(f"| `{proc}` | {tot:,} | {proc_ret[proc]:,} | {r:.2f}% |")

    lines.extend([
        "",
        "## Re-Touch Rate by Tag Context (Top 6)",
        "",
        "| Tag Context | Distinct Loci | Re-Touched | Rate |",
        "| :--- | ---: | ---: | ---: |",
    ])
    for tag, tot in tag_tot.most_common(6):
        r = tag_ret[tag] / tot * 100.0 if tot else 0.0
        lines.append(f"| `{tag}` | {tot:,} | {tag_ret[tag]:,} | {r:.2f}% |")

    lines.extend([
        "",
        "## Top Dictionaries by Re-Touched `(dict, L)` Loci (n >= 30 loci)",
        "",
        "| Dict | Distinct Loci | Re-Touched | Rate | 95% Wilson CI |",
        "| :--- | ---: | ---: | ---: | :--- |",
    ])
    for d, cnt in dict_retouched.most_common(15):
        tot = len(dict_loci[d])
        if tot < 30:
            continue
        r = cnt / tot * 100.0 if tot else 0.0
        d_lo, d_hi = wilson_ci(cnt, tot)
        lines.append(f"| `{d}` | {tot:,} | {cnt:,} | {r:.2f}% | [{d_lo*100:.2f}%, {d_hi*100:.2f}%] |")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_MD.relative_to(REPO_ROOT)}: {total_retouched:,}/{total_loci:,} ({rate:.2f}%), reverts={reverts}, refinements={refinements}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
