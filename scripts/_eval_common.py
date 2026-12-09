"""Shared helpers for C1-C7 evaluation scripts."""

from __future__ import annotations

from pathlib import Path
from typing import Iterator

REPO_ROOT = Path(__file__).resolve().parent.parent
LOCI_TSV = REPO_ROOT / "data" / "derived" / "correction_loci.tsv"
CFR_AB = REPO_ROOT / "cfr_ab" / "cfr_ab.tsv"
CORR_FORM = REPO_ROOT / "correctionform.txt"
DAILY_DIR = REPO_ROOT / "daily"


def trim_common(a: str, b: str) -> tuple[str, str]:
    """Strip common prefix and suffix from two strings before SequenceMatcher."""
    if a == b:
        return "", ""
    i = 0
    lim = min(len(a), len(b))
    while i < lim and a[i] == b[i]:
        i += 1
    j = 0
    while j < (lim - i) and a[len(a) - 1 - j] == b[len(b) - 1 - j]:
        j += 1
    return a[i : len(a) - j], b[i : len(b) - j]


def iter_cfr_daily_rows() -> Iterator[list[str]]:
    """Yield split TSV rows from cfr_ab.tsv, correctionform.txt, and daily/*/*.tsv."""
    paths = [p for p in (CFR_AB, CORR_FORM) if p.is_file()]
    if DAILY_DIR.is_dir():
        paths.extend(sorted(DAILY_DIR.rglob("*.tsv")))
    for path in paths:
        with path.open("r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                parts = line.rstrip("\r\n").split("\t")
                if len(parts) >= 6:
                    yield parts
