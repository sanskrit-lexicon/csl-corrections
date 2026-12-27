#!/usr/bin/env python3
"""check_liquid_literals.py — fail when a Jekyll-processed file carries an
unescaped Liquid tag opener.

Why: GitHub Pages builds this repository with Jekyll (Liquid 4.0.x). A literal
``{%`` in any ``.md`` / ``.html`` file is parsed as a Liquid tag; when no
``%}`` follows, the whole site build dies ("Tag '{%' was not properly
terminated"). That happened on main in #525: the August disposition packet
quotes a Cologne pwg line that begins with a tag opener followed by
"das Zeichen", and pages-build-deployment stayed red until this guard's fix.
The Cologne dictionaries use that markup on every other line, so any evidence
quote can reintroduce it.

Rule (it mirrors Liquid): outside a ``{% raw %}`` … ``{% endraw %}`` block a
``{%`` fails the check. There is no line-level exemption on purpose: a marker
that silences this check would not silence Liquid, so the first version of
this fix shipped a "liquid-ok" marker, passed its own scan and still broke
the Liquid 4.0.4 parse. Write the opener as the HTML entity ``&#123;%`` or
put the passage inside a raw block. ``{{`` is counted but never fails: Liquid
only warns on a malformed output tag, it does not stop the build.

Usage:
    python scripts/check_liquid_literals.py            # scan tracked files
    python scripts/check_liquid_literals.py --selftest # hermetic controls

Exit 0 = clean, 1 = at least one unescaped tag opener, 2 = cannot list files.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

# Extensions Jekyll converts (and therefore renders through Liquid).
JEKYLL_EXTENSIONS = (".md", ".markdown", ".html", ".htm", ".xhtml", ".xml",
                     ".textile")
RAW_OPEN = re.compile(r"\{%\s*raw\s*%\}")
RAW_CLOSE = re.compile(r"\{%\s*endraw\s*%\}")
TAG_OPEN = "{%"
SNIPPET = 100


def violations_in_text(text):
    """(findings, warnings) for one file.

    findings = [(line_number, snippet)] for every unescaped tag opener plus an
    unterminated raw block; warnings = number of output-tag openers, which
    Liquid reports without failing the build.
    """
    in_raw = False
    findings = []
    warnings = 0
    lines = text.split("\n")
    for number, line in enumerate(lines, 1):
        warnings += line.count("{{")
        rest = line
        while rest:
            if in_raw:
                close = RAW_CLOSE.search(rest)
                if not close:
                    break
                rest = rest[close.end():]
                in_raw = False
                continue
            open_ = RAW_OPEN.search(rest)
            tag = rest.find(TAG_OPEN)
            if open_ is not None and open_.start() == tag:
                rest = rest[open_.end():]
                in_raw = True
                continue
            if tag == -1:
                break
            findings.append((number, line.strip()[:SNIPPET]))
            rest = rest[tag + len(TAG_OPEN):]
    if in_raw:
        findings.append((len(lines), "unterminated raw block"))
    return findings, warnings


def tracked_files(root):
    """Tracked files Jekyll would convert, or None when git cannot list them.

    Jekyll skips dot- and underscore-prefixed directories (``.github/`` and
    the like), so the scan skips them too.
    """
    listing = subprocess.run(["git", "ls-files", "-z"], cwd=str(root),
                             capture_output=True, check=False)
    if listing.returncode != 0:
        return None
    names = listing.stdout.decode("utf-8", "surrogateescape").split("\0")
    files = []
    for name in names:
        if not name or not name.lower().endswith(JEKYLL_EXTENSIONS):
            continue
        if any(part.startswith((".", "_")) for part in Path(name).parts[:-1]):
            continue
        files.append(name)
    return files


def scan(root):
    files = tracked_files(root)
    if files is None:
        print("FAIL liquid-literal: cannot list tracked files (git ls-files)",
              file=sys.stderr)
        return 2
    unescaped = 0
    warnings = 0
    for name in files:
        try:
            text = (root / name).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        findings, found_warnings = violations_in_text(text)
        warnings += found_warnings
        for number, snippet in findings:
            unescaped += 1
            print(f"FAIL liquid-literal: {name}:{number}: unescaped tag opener"
                  f" — {snippet}")
    if unescaped:
        print(f"FAIL — {unescaped} unescaped Liquid tag opener(s) in "
              f"{len(files)} Jekyll-processed files; wrap the literal in "
              f"{{% raw %}}…{{% endraw %}} or write it as &#123;%")
        return 1
    print(f"OK — no unescaped Liquid tag openers in {len(files)} "
          f"Jekyll-processed files; {warnings} output-tag opener(s) that "
          f"Liquid reports as warnings only")
    return 0


CASES = [
    ("bare tag opener", "a {%das Zeichen b", 1, 0),
    ("raw block", "a {% raw %} {%das {% endraw %} b", 0, 0),
    ("no marker exempts", "a {%das b <!-- liquid-ok -->", 1, 0),
    ("output tag", "x {{Lbody=39526}} y", 0, 1),
    ("stray endraw", "a {% endraw %} b", 1, 0),
    ("entity form", "a &#123;%das b", 0, 0),
    ("unterminated raw", "{% raw %}abc", 1, 0),
    ("two on one line", "{%a {%b", 2, 0),
]


def selftest():
    failed = 0
    for name, text, want_findings, want_warnings in CASES:
        findings, warnings = violations_in_text(text)
        holds = (len(findings) == want_findings
                 and warnings == want_warnings)
        failed += 0 if holds else 1
        print(f"{'ok  ' if holds else 'FAIL'} {name}: findings="
              f"{len(findings)} (want {want_findings}), warnings={warnings} "
              f"(want {want_warnings})")
    if failed:
        print(f"SELFTEST FAIL — {failed} control(s) off")
        return 1
    print(f"SELFTEST OK — {len(CASES)} controls hold")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Refuse an unescaped Liquid tag opener in a "
                    "Jekyll-processed file.")
    parser.add_argument("--selftest", action="store_true",
                        help="run the hermetic controls and exit")
    args = parser.parse_args(argv)
    if args.selftest:
        return selftest()
    return scan(Path.cwd())


if __name__ == "__main__":
    sys.exit(main())
