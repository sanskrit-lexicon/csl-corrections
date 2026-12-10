#!/usr/bin/env python3
"""C5 — Corrector-signature stylometry (pseudonymized).

Reads cfr_ab/cfr_ab.tsv, correctionform.txt, and daily/*/*.tsv, pseudonymizes
submitter identities (SHA-256 prefix, never exposing raw emails), and reports
per-corrector volume, dictionary focus, mean edit-size, and top tag context.
"""

from __future__ import annotations

import hashlib
import re
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CFR_AB = REPO_ROOT / "cfr_ab" / "cfr_ab.tsv"
CORR_FORM = REPO_ROOT / "correctionform.txt"
DAILY_DIR = REPO_ROOT / "daily"
OUT_MD = REPO_ROOT / "reports" / "C5_CORRECTOR_STYLOMETRY_RESULTS.md"

TAG_RE = re.compile(r"<([a-zA-Z0-9_]+)>")


def pseudo_id(raw_user: str) -> str:
    u = raw_user.strip().lower()
    if not u:
        return "anon"
    return "C-" + hashlib.sha256(u.encode("utf-8")).hexdigest()[:8]


def detect_tag_context(old: str) -> str:
    m = TAG_RE.search(old)
    return m.group(1).lower() if m else "plain"


def main() -> int:
    corr_dicts: dict[str, Counter[str]] = defaultdict(Counter)
    corr_tags: dict[str, Counter[str]] = defaultdict(Counter)
    corr_sizes: dict[str, list[int]] = defaultdict(list)

    paths = [p for p in (CFR_AB, CORR_FORM) if p.is_file()]
    if DAILY_DIR.is_dir():
        paths.extend(sorted(DAILY_DIR.rglob("*.tsv")))

    seen: set[tuple[str, str, str, str]] = set()
    for path in paths:
        with path.open("r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                parts = line.rstrip("\r\n").split("\t")
                if len(parts) < 8:
                    continue
                d = parts[1].strip().lower()
                L = parts[2].strip()
                old = parts[4].strip()
                new = parts[5].strip()
                user = pseudo_id(parts[7])
                if not d:
                    continue
                ev_key = (d, L, old, new)
                if ev_key in seen:
                    continue
                seen.add(ev_key)
                corr_dicts[user][d] += 1
                corr_tags[user][detect_tag_context(old)] += 1
                corr_sizes[user].append(abs(len(new) - len(old)))

    top_corrs = [
        (cid, dc) for cid, dc in sorted(corr_dicts.items(), key=lambda kv: sum(kv[1].values()), reverse=True)
        if sum(dc.values()) >= 30
    ][:15]

    lines = [
        "# C5 — Corrector-Signature Stylometry Results",
        "",
        "Recomputable via `python scripts/eval_c5_corrector_stylometry.py`. Identities are pseudonymized (`C-<hash>`).",
        "",
        f"- Distinct pseudonymized correctors: **{len(corr_dicts):,}**",
        "",
        "## Top 15 Correctors by Volume",
        "",
        "| Corrector | Records | Distinct Dicts | Top Dict | Top Tag | Mean |Δlen| |",
        "| :--- | ---: | ---: | :--- | :--- | ---: |",
    ]
    for cid, dcounts in top_corrs:
        tot = sum(dcounts.values())
        top_d, top_c = dcounts.most_common(1)[0]
        top_t, _ = corr_tags[cid].most_common(1)[0]
        mean_dl = sum(corr_sizes[cid]) / max(len(corr_sizes[cid]), 1)
        lines.append(f"| `{cid}` | {tot:,} | {len(dcounts)} | `{top_d}` ({top_c}) | `{top_t}` | {mean_dl:.1f} |")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_MD.relative_to(REPO_ROOT)}: {len(corr_dicts):,} pseudonymized correctors")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
