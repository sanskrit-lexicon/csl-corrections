#!/usr/bin/env python3
"""C5 — Corrector-signature stylometry (pseudonymized).

Reads cfr_ab/cfr_ab.tsv and correctionform.txt, pseudonymizes submitter
identities (SHA-256 prefix, never exposing raw emails), and reports per-corrector
volume, dictionary focus, and mean edit-size profile.
"""

from __future__ import annotations

import hashlib
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CFR_AB = REPO_ROOT / "cfr_ab" / "cfr_ab.tsv"
CORR_FORM = REPO_ROOT / "correctionform.txt"
OUT_MD = REPO_ROOT / "reports" / "C5_CORRECTOR_STYLOMETRY_RESULTS.md"


def pseudo_id(raw_user: str) -> str:
    u = raw_user.strip().lower()
    if not u:
        return "anon"
    return "C-" + hashlib.sha256(u.encode("utf-8")).hexdigest()[:8]


def main() -> int:
    corr_dicts: dict[str, Counter[str]] = defaultdict(Counter)
    corr_sizes: dict[str, list[int]] = defaultdict(list)

    for path in (CFR_AB, CORR_FORM):
        if not path.is_file():
            continue
        with path.open("r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                parts = line.rstrip("\r\n").split("\t")
                if len(parts) < 8:
                    continue
                d = parts[1].strip().lower()
                old = parts[4].strip()
                new = parts[5].strip()
                user = pseudo_id(parts[7])
                if not d:
                    continue
                corr_dicts[user][d] += 1
                corr_sizes[user].append(abs(len(new) - len(old)))

    top_corrs = sorted(corr_dicts.items(), key=lambda kv: sum(kv[1].values()), reverse=True)[:15]

    lines = [
        "# C5 — Corrector-Signature Stylometry Results",
        "",
        "Recomputable via `python scripts/eval_c5_corrector_stylometry.py`. Identities are pseudonymized (`C-<hash>`).",
        "",
        f"- Distinct pseudonymized correctors: **{len(corr_dicts):,}**",
        "",
        "## Top 15 Correctors by Volume",
        "",
        "| Corrector | Records | Distinct Dicts | Top Dict | Mean |Δlen| |",
        "| :--- | ---: | ---: | :--- | ---: |",
    ]
    for cid, dcounts in top_corrs:
        tot = sum(dcounts.values())
        top_d, top_c = dcounts.most_common(1)[0]
        mean_dl = sum(corr_sizes[cid]) / max(len(corr_sizes[cid]), 1)
        lines.append(f"| `{cid}` | {tot:,} | {len(dcounts)} | `{top_d}` ({top_c}) | {mean_dl:.1f} |")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_MD.relative_to(REPO_ROOT)}: {len(corr_dicts):,} pseudonymized correctors")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
