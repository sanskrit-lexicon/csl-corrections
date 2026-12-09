#!/usr/bin/env python3
"""Preflight check for old csl-orig / dictionary correction issues.

Searches cfr_ab/cfr_ab.tsv, correctionform.txt, and batch_* / batches/
change-files for a dictionary code, L-number, headword, or text snippet.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent


def iter_search_files(root: Path) -> list[Path]:
    """Return registry and batch files to search."""
    files: list[Path] = []
    for rel in ("cfr_ab/cfr_ab.tsv", "correctionform.txt"):
        p = root / rel
        if p.is_file():
            files.append(p)
    for pattern in ("batch_*", "batches/*"):
        for batch_dir in sorted(root.glob(pattern)):
            if not batch_dir.is_dir():
                continue
            for ext in ("*.txt", "*.tsv"):
                files.extend(sorted(batch_dir.rglob(ext)))
    return files


def search_file(path: Path, terms: list[str], max_hits: int) -> list[tuple[int, str]]:
    """Return (line_no, line) pairs matching all terms (case-insensitive)."""
    hits: list[tuple[int, str]] = []
    lower_terms = [t.lower() for t in terms]
    try:
        with path.open("r", encoding="utf-8", errors="replace") as fh:
            for idx, raw in enumerate(fh, 1):
                line = raw.rstrip("\r\n")
                low = line.lower()
                if all(t in low for t in lower_terms):
                    hits.append((idx, line))
                    if len(hits) >= max_hits:
                        break
    except OSError as exc:
        print(f"WARN: could not read {path}: {exc}", file=sys.stderr)
    return hits


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Preflight an old correction issue against CFR and batch history."
    )
    parser.add_argument(
        "terms",
        nargs="+",
        help="Search terms (e.g. dict code, L-number, headword, old/new text). All must match on a line.",
    )
    parser.add_argument(
        "--max-per-file",
        type=int,
        default=10,
        help="Maximum matching lines to show per file (default: 10).",
    )
    args = parser.parse_args()

    total_hits = 0
    for path in iter_search_files(REPO_ROOT):
        hits = search_file(path, args.terms, args.max_per_file)
        if not hits:
            continue
        rel = path.relative_to(REPO_ROOT)
        print(f"=== {rel} ({len(hits)} hit(s)) ===")
        for line_no, line in hits:
            print(f"  L{line_no}: {line[:200]}")
        total_hits += len(hits)

    if total_hits == 0:
        print("No matching records found in CFR or batch history.")
    else:
        print(f"\nTotal hits: {total_hits}. Review for 'No change', rejected, or already-applied status before editing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
