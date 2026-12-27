#!/usr/bin/env python3
"""Consumer-side disposition audit of the stale August csl-orig batch PRs (H9009).

Classifies every change in csl-orig PR #2884 (57 changes: ap90, mw72, pwg) and
PR #2885 (21,811 mw line changes) against the two consumer evidences — the
promoted queue ``batch_20261213/`` in this repo and the landed December batch
(csl-orig #2927, 2,220 pw/pwg changes) — and against the current delivery base
(csl-orig ``main``). Read-only on csl-orig: the PR payloads are consumed as
``gh pr diff`` text kept OUTSIDE this repo; nothing is vendored, nothing is
written upstream.

Classes (plan CO-F1, docs/PLAN_CSL-CORRECTIONS_AUGUST_PR_DISPOSITION_2026-12.md):
  superseded-landed          post-state already in #2927 or batch_20261213
  still-owed                 pre-state still on the delivery base, post-state absent
  conflict-needs-arbitration the same locus was changed differently upstream
  unclassifiable             payload/base cannot decide (=> re-queued, never dropped)

Usage (inputs are fetched by the commands recorded in the disposition packet):

    python scripts/august_disposition_audit.py classify \\
        --pr-diff 2884=<gh pr diff 2884> --pr-diff 2885=<gh pr diff 2885> \\
        --pr-diff 2927=<gh pr diff 2927> \\
        --main mw=<v02/mw/mw.txt at csl-orig main> --main ap90=<...> \\
        --base-equal mw72 --dec-new-blob-is-main \\
        --out summary.json --ledger-2884 ledger_2884.tsv --flagged-2885 flagged_2885.tsv

    python scripts/august_disposition_audit.py requeue --stamp 27-12-2026 \\
        --pr-diff 2884=<gh pr diff 2884> --pr-diff 2885=<gh pr diff 2885>
    python scripts/august_disposition_audit.py queue-lookup --dict AP90 --l 28783 --hw saMhananaM

Exit code 0 = audit ran (classes are data, not a pass/fail); 2 = input error.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import build_correction_loci as loci  # noqa: E402  (reuse the change-file grammar)

PROMOTED_QUEUE = REPO / "batch_20261213"
AUGUST_SOURCE = REPO / "batch_20260804"
HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
DIFF_RE = re.compile(r"^diff --git a/(.+) b/(.+)$")
INDEX_RE = re.compile(r"^index ([0-9a-f]+)\.\.([0-9a-f]+)")
CLASSES = ("superseded-landed", "still-owed", "conflict-needs-arbitration",
           "unclassifiable")
# A post-state shorter than this is too generic (``<LEND>``, blank) to prove a
# supersession by content; such a hit is reported as unclassifiable instead.
MIN_PROOF_LEN = 12


def _lines(path: Path) -> list[str]:
    """Split bytes into lines without newline translation; drop one trailing CR."""
    data = path.read_bytes()
    return [ln[:-1] if ln.endswith(b"\r") else ln
            for ln in data.split(b"\n")]


def _dec(b: bytes) -> str:
    return b.decode("utf-8", errors="replace")


def parse_unified_diff(path: Path) -> dict:
    """Parse ``gh pr diff`` output: {path: {old_blob, new_blob, hunks[]}}."""
    files: dict = {}
    cur = hunk = None
    old_no = new_no = 0
    for raw in _lines(path):
        line = _dec(raw)
        m = DIFF_RE.match(line)
        if m:
            cur = {"path": m.group(2), "old_blob": None, "new_blob": None,
                   "hunks": []}
            files[cur["path"]] = cur
            hunk = None
            continue
        if cur is None:
            continue
        m = INDEX_RE.match(line)
        if m:
            cur["old_blob"], cur["new_blob"] = m.group(1), m.group(2)
            continue
        m = HUNK_RE.match(line)
        if m:
            old_no, new_no = int(m.group(1)), int(m.group(3))
            hunk = {"old_start": old_no, "old_len": int(m.group(2) or 1),
                    "new_start": new_no, "new_len": int(m.group(4) or 1),
                    "rem": [], "add": []}
            cur["hunks"].append(hunk)
            continue
        if hunk is None:
            continue   # --- / +++ file headers and anything between files
        if line.startswith("\\"):
            continue   # "\ No newline at end of file"
        if not line:
            old_no += 1           # empty context line emitted without its space
            new_no += 1
            continue
        tag, text = line[0], line[1:]
        if tag == "-":
            hunk["rem"].append((old_no, text))
            old_no += 1
        elif tag == "+":
            hunk["add"].append((new_no, text, old_no - 1))
            new_no += 1
        elif tag == " ":
            old_no += 1
            new_no += 1
    return files


def blob_eq(a: str | None, b: str | None) -> bool:
    """Equality of abbreviated blob ids (``index`` lines carry 7 or 8 digits)."""
    n = min(len(a or ""), len(b or ""))
    return n >= 7 and a[:n] == b[:n]


def dict_of_path(path: str) -> str:
    # v02/<dict>/<dict>.txt -> <dict>
    return path.split("/")[-2]


def records_from_diff(files: dict) -> list[dict]:
    """One record per changed line: kind repl | ins | del.

    ``anchor`` on an insertion is the old-file line number it follows (the
    ``<lineno> old`` anchor of an updateByLine ``ins`` record)."""
    out = []
    for path in sorted(files):
        dct = dict_of_path(path)
        for h in files[path]["hunks"]:
            rem = [(n, t) for n, t in h["rem"]]
            add = h["add"]
            for i in range(max(len(rem), len(add))):
                if i < len(rem) and i < len(add):
                    out.append({"path": path, "dict": dct, "kind": "repl",
                                "old_no": rem[i][0], "old": rem[i][1],
                                "new_no": add[i][0], "new": add[i][1],
                                "anchor": None})
                elif i < len(rem):
                    out.append({"path": path, "dict": dct, "kind": "del",
                                "old_no": rem[i][0], "old": rem[i][1],
                                "new_no": None, "new": None, "anchor": None})
                else:
                    out.append({"path": path, "dict": dct, "kind": "ins",
                                "old_no": None, "old": None,
                                "new_no": add[i][0], "new": add[i][1],
                                "anchor": add[i][2]})
    return out


def _unescape(s: str) -> str:
    """Inverse of loci.esc(): TAB -> ``\\t`` and backslash -> ``\\\\``."""
    return re.sub(r"\\(\\|t)", lambda m: "\\" if m.group(1) == "\\" else "\t", s)


def queue_rows(queue_dir: Path) -> list[dict]:
    """Change records of a csl-corrections queue/batch dir, via the loci grammar."""
    rows = []
    for path in sorted(queue_dir.rglob("change_*.txt")):
        for r in loci.parse_file(path)[0]:
            rows.append({"file": path.relative_to(REPO).as_posix(), "dict": r[0],
                         "directive": r[10], "line": int(r[6]),
                         "old": _unescape(r[12]), "new": _unescape(r[13])})
    return rows


def main_state(rec: dict, main_lines: list[str] | None, counts: Counter | None,
               base_equal: bool) -> str:
    """Where the record's pre/post state stands on csl-orig main."""
    if base_equal:
        return "base-equal"          # main blob == PR base blob: exact by construction
    if main_lines is None:
        return "unverified"
    ln = rec["old_no"]
    at = main_lines[ln - 1] if ln and 0 < ln <= len(main_lines) else None
    if at == rec["old"]:
        return "old-at-line"         # line-addressed record still exact
    n_old, n_new = counts[rec["old"]], counts[rec["new"] or ""]
    if n_old and n_new:
        return "both"
    return "new-only" if n_new else "old-elsewhere" if n_old else "neither"


def classify(rec: dict, dec: dict, dec_files: dict, aug_files: dict,
             queue_new: dict, main_lines, counts, base_equal: set[str],
             dec_new_blob_is_main: bool) -> tuple[str, str, str]:
    """Return (class, main_state, evidence_anchor)."""
    dct = rec["dict"]
    if rec["kind"] == "del":
        return "unclassifiable", "n/a", "deletion record: no August deletions expected"
    new = rec["new"] or ""
    state = main_state(rec, main_lines, counts, dct in base_equal)
    # Evidence 1 + 2, content level: post-state present in the queue / in #2927.
    hits = []
    if dct in queue_new and len(new.strip()) >= MIN_PROOF_LEN and new in queue_new[dct]:
        hits.append("batch_20261213")
    if dct in dec["new"] and len(new.strip()) >= MIN_PROOF_LEN and new in dec["new"][dct]:
        hits.append("#2927")
    if hits:
        return "superseded-landed", state, "post-state in " + " + ".join(hits)
    # Locus level vs #2927: valid only when both diffs address the same base blob.
    same_base = blob_eq(aug_files.get(dct, {}).get("old_blob"),
                        dec_files.get(dct, {}).get("old_blob"))
    if same_base and rec["old_no"] in dec["line_new"][dct]:
        if dec_new_blob_is_main and dct in dec["head_blob"]:
            if dec["line_new"][dct][rec["old_no"]] == new:
                return ("superseded-landed", state,
                        f"#2927 replaced line {rec['old_no']} identically")
        return ("conflict-needs-arbitration", state,
                f"#2927 also changed line {rec['old_no']}")
    if same_base and dec_new_blob_is_main and dct in dec["head_blob"]:
        # main == #2927 head for this dict and #2927 left this line alone: the
        # pre-state is on main at the same line number (content-verified when a
        # main extract is supplied, otherwise inferred from the blob identity).
        return ("still-owed", state if state != "unverified" else "untouched-by-2927",
                f"line {rec['old_no']} outside #2927")
    if state in ("base-equal", "old-at-line"):
        return "still-owed", state, "pre-state on csl-orig main"
    if state == "old-elsewhere":
        return "still-owed", state, "pre-state on main at a shifted line (renumber at drain)"
    if state == "new-only":
        return "superseded-landed", state, "post-state on main (landed outside the two evidences)"
    if state == "both":
        return "unclassifiable", state, "pre- and post-state both on main (ambiguous text)"
    if state == "neither":
        return ("conflict-needs-arbitration", state,
                "upstream changed line; neither August state on main")
    return "unclassifiable", state, "no main extract supplied for this dict"


def _brief(s: str | None, n: int = 90) -> str:
    return "" if s is None else (s if len(s) <= n else s[:n] + "…")


def _ledger_row(pr: int, rec: dict, cls: str, state: str, ev: str) -> list:
    return [pr, rec["path"], rec["dict"], rec["kind"],
            rec["old_no"] if rec["old_no"] is not None else "",
            rec["new_no"] if rec["new_no"] is not None else "",
            cls, state, ev, _brief(rec["old"]), _brief(rec["new"])]


LEDGER_HEAD = ["pr", "path", "dict", "kind", "old_no", "new_no", "class",
               "main_state", "evidence", "old_brief", "new_brief"]


def _dec_index(dec_files: dict, dec_recs: list[dict]) -> dict:
    idx = {"new": {}, "line_new": {}, "head_blob": {}}
    for dct in {r["dict"] for r in dec_recs}:
        rows = [r for r in dec_recs if r["dict"] == dct]
        idx["new"][dct] = Counter(r["new"] for r in rows if r["new"] is not None)
        idx["line_new"][dct] = {r["old_no"]: r["new"] for r in rows
                                if r["kind"] == "repl"}
    for path, f in dec_files.items():
        idx["head_blob"][dict_of_path(path)] = f["new_blob"]
    return idx


def _delta(old: str, new: str) -> tuple[int, str, str]:
    """Minimal changed substring of old -> new: (position, before, after)."""
    p = 0
    m = min(len(old), len(new))
    while p < m and old[p] == new[p]:
        p += 1
    s = 0
    while s < m - p and old[-1 - s] == new[-1 - s]:
        s += 1
    return p, old[p:len(old) - s], new[p:len(new) - s]


def _apply(text: str, pos: int, a: str, b: str) -> str | None:
    """Apply substring change a -> b to text at pos (or its only occurrence)."""
    if not a:
        return text if text[pos:pos + len(b)] == b else None
    if text[pos:pos + len(a)] == a:
        return text[:pos] + b + text[pos + len(a):]
    return text.replace(a, b, 1) if text.count(a) == 1 else None


def _crosscheck(pr_recs: list[dict], source_dir: Path) -> dict:
    """Do this repo's batch_20260804 change files reproduce the PR payload?

    A line carrying two queued records (the six mw lines with both the phw fix
    and the ``&c.`` wrap) is proven by composing the two minimal deltas.
    """
    out = {}
    src = queue_rows(source_dir)
    by_line: dict = {}
    for r in src:
        by_line.setdefault((r["dict"], r["line"], r["directive"]), []).append(r)
    for dct in sorted({r["dict"] for r in pr_recs}):
        matched = composed = 0
        unmatched = []
        for r in (x for x in pr_recs if x["dict"] == dct):
            ln = r["old_no"] if r["kind"] == "repl" else r["anchor"]
            recs = by_line.get((dct, ln, "new"), [])
            ins = by_line.get((dct, ln, "ins"), [])
            ok = False
            if r["kind"] == "ins":
                ok = any(x["new"] == r["new"] for x in ins)
            elif len(recs) == 1:
                ok = recs[0]["old"] == r["old"] and recs[0]["new"] == r["new"]
            elif len(recs) == 2:
                r1, r2 = recs
                if r1["old"] == r2["old"] == r["old"]:
                    p1, a1, b1 = _delta(r1["old"], r1["new"])
                    p2, a2, b2 = _delta(r2["old"], r2["new"])
                    cands = (_apply(r1["new"], p2, a2, b2), _apply(r2["new"], p1, a1, b1))
                    ok = r["new"] in cands
                    composed += ok
            if ok:
                matched += ok
            else:
                unmatched.append(r["old_no"])
        rows = [r for r in src if r["dict"] == dct]
        used = Counter()
        for r in pr_recs:
            if r["dict"] == dct:
                used[((r["old_no"] if r["kind"] == "repl" else r["anchor"]),
                      "new" if r["kind"] == "repl" else "ins")] += 1
        cf_only = [f"{x['file']} line {x['line']}" for x in rows
                   if used[(x["line"], x["directive"])] == 0]
        out[dct] = {
            "change_files": sorted({x["file"] for x in rows}),
            "pr_records": sum(1 for r in pr_recs if r["dict"] == dct),
            "pr_records_proven": matched, "proven_by_two_record_composition": composed,
            "pr_records_unproven": unmatched[:20],
            "change_file_records_not_in_pr": cf_only,
        }
    return out


def cmd_classify(a: argparse.Namespace) -> int:
    diffs = {}
    for spec in a.pr_diff:
        pr, _, p = spec.partition("=")
        diffs[int(pr)] = {"path": Path(p),
                          "sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()}
        if not diffs[int(pr)]["path"].is_file():
            print(f"missing diff for PR #{pr}: {p}", file=sys.stderr)
            return 2
    aug_files: dict = {}
    aug_recs: list[dict] = []
    for pr in (2884, 2885):
        if pr in diffs:
            f = parse_unified_diff(diffs[pr]["path"])
            aug_files.update(f)
            aug_recs += [dict(r, pr=pr) for r in records_from_diff(f)]
    if 2927 not in diffs:
        print("--pr-diff 2927=… is required (landed December batch)", file=sys.stderr)
        return 2
    dec_files = parse_unified_diff(diffs[2927]["path"])
    dec_recs = records_from_diff(dec_files)
    dec = _dec_index(dec_files, dec_recs)
    by_dict_files = lambda files: {dict_of_path(p): f for p, f in files.items()}  # noqa: E731
    aug_by_dict, dec_by_dict = by_dict_files(aug_files), by_dict_files(dec_files)

    q_rows = queue_rows(PROMOTED_QUEUE)
    queue_new: dict = {}
    for dct in {r["dict"] for r in q_rows}:
        queue_new[dct] = Counter(r["new"] for r in q_rows if r["dict"] == dct)

    mains: dict = {}
    for spec in a.main:
        dct, _, p = spec.partition("=")
        lines = [_dec(b) for b in _lines(Path(p))]
        mains[dct] = (lines, Counter(lines))

    results, ledger2884, flagged2885 = [], [], []
    for rec in aug_recs:
        lines, counts = mains.get(rec["dict"], (None, None))
        cls, state, ev = classify(rec, dec, dec_by_dict, aug_by_dict, queue_new,
                                  lines, counts, set(a.base_equal),
                                  a.dec_new_blob_is_main)
        row = _ledger_row(rec["pr"], rec, cls, state, ev)
        results.append((rec, cls, state, ev))
        if rec["pr"] == 2884:
            ledger2884.append(row)
        elif cls != "still-owed" or state != "old-at-line":
            flagged2885.append(row)

    summary: dict = {"inputs": {str(k): v["sha256"] for k, v in diffs.items()},
                     "evidence_scope": {}, "per_pr": {}}
    summary["evidence_scope"] = {
        "december_2927": {"files": {p: {"base_blob": f["old_blob"],
                                        "head_blob": f["new_blob"],
                                        "changed_lines": sum(len(h["rem"]) + len(h["add"])
                                                             for h in f["hunks"]) // 2}
                               for p, f in dec_files.items()}},
        "queue_batch_20261213": dict(Counter(r["dict"] for r in q_rows)),
        "pr_base_blobs": {d: f["old_blob"] for d, f in aug_by_dict.items()},
        "december_base_blobs": {d: f["old_blob"] for d, f in dec_by_dict.items()},
        "same_base_per_dict": {d: blob_eq(aug_by_dict[d]["old_blob"],
                                          dec_by_dict.get(d, {}).get("old_blob"))
                               for d in aug_by_dict},
        "main_extracts_supplied": sorted(mains),
        "base_equal": sorted(set(a.base_equal)),
        "dec_new_blob_is_main": bool(a.dec_new_blob_is_main),
    }
    for pr in (2884, 2885):
        rows = [r for r in results if r[0]["pr"] == pr]
        per_dict: dict = {}
        for (rec, cls, state, _ev) in rows:
            d = per_dict.setdefault(rec["dict"], {"records": 0, **dict.fromkeys(CLASSES, 0),
                                                  "main_state": {}})
            d["records"] += 1
            d[cls] += 1
            d["main_state"][state] = d["main_state"].get(state, 0) + 1
        totals = Counter(cls for (_r, cls, _s, _e) in rows)
        digest = hashlib.sha256("\n".join(
            "\t".join(map(str, _ledger_row(pr, r, c, s, e)[:8])) for (r, c, s, e) in rows
        ).encode("utf-8")).hexdigest()
        summary["per_pr"][pr] = {"records": len(rows), "by_class": dict(totals),
                                 "by_dict": per_dict, "ledger_sha256": digest}
        summary["per_pr"][pr]["still_owed_or_requeued"] = \
            totals["still-owed"] + totals["unclassifiable"]
    summary["payload_crosscheck_20260804"] = _crosscheck(aug_recs, AUGUST_SOURCE)

    if a.out:
        Path(a.out).write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n",
                               encoding="utf-8")
    for rows, path in ((ledger2884, a.ledger_2884), (flagged2885, a.flagged_2885)):
        if path:
            Path(path).write_text(
                "\t".join(LEDGER_HEAD) + "\n" +
                "".join("\t".join(map(str, r)) + "\n" for r in rows), encoding="utf-8")
    for pr in (2884, 2885):
        s = summary["per_pr"].get(pr)
        if s:
            print(f"PR #{pr}: {s['records']} records  {s['by_class']}  "
                  f"(still-owed + unclassifiable = {s['still_owed_or_requeued']})")
            for dct, d in sorted(s["by_dict"].items()):
                print(f"   {dct:<5} {d['records']:>6}  " +
                      ", ".join(f"{k}={d[k]}" for k in CLASSES if d[k]) +
                      f"  main_state={d['main_state']}")
    for dct, x in summary["payload_crosscheck_20260804"].items():
        print(f"payload vs batch_20260804/{dct}: {x['pr_records_proven']}/{x['pr_records']} "
              f"PR records proven from the change files "
              f"(composed={x['proven_by_two_record_composition']}); "
              f"change-file-only records: {x['change_file_records_not_in_pr']}")
    return 0


# Documented in batch_20260804/readme.txt: dropped before shipping as a
# byte-identical duplicate of an edit in csl-orig #2879 (merged 15-11-2026).
NOT_IN_PR = {"ap90/change_ap90_1.txt"}
REQUEUE_MARK = "; requeue-of: "


def _write(path: Path, rel_source: str, pr: int, stamp: str, body: bytes) -> None:
    head = (f"{REQUEUE_MARK}{rel_source}\n"
            f"; H9009 {stamp} re-queued from csl-orig PR #{pr} (open since 2026-08-04) "
            f"— records re-verified against csl-orig main 6fc1ae96; "
            f"see readme_queue.txt next to this file\n")
    path.write_bytes(head.encode("utf-8") + body)


def cmd_requeue(a: argparse.Namespace) -> int:
    """Write the still-owed August items into batch_pending/dictionaries/<dict>/.

    mw is REGENERATED from the PR #2885 payload: the tracked
    batch_20260804/dictionaries/mw/change_mw_*.txt carry pre-relocation line
    numbers (off by one after line 59923), so they are not queueable as-is.
    The other dicts' change files match their PR records line for line and are
    copied with a provenance header.
    """
    diffs = {int(x.partition("=")[0]): x.partition("=")[2] for x in a.pr_diff}
    aug_files, aug_recs = {}, []
    for pr in (2884, 2885):
        f = parse_unified_diff(Path(diffs[pr]))
        aug_files.update(f)
        aug_recs += [dict(r, pr=pr) for r in records_from_diff(f)]
    out_root = Path(a.out_dir)
    written: dict = {}
    for dct in sorted({r["dict"] for r in aug_recs}):
        pr = 2885 if dct == "mw" else 2884
        src_dir = AUGUST_SOURCE / "dictionaries" / dct
        dst = out_root / dct
        dst.mkdir(parents=True, exist_ok=True)
        if dct == "mw":
            src = queue_rows(src_dir)
            phw_only = {(r["old"], r["new"]) for r in src
                        if r["file"].endswith("change_mw_2.txt")}
            wrap_olds = {r["old"] for r in src if r["file"].endswith("change_mw_1.txt")}
            recs = sorted((r for r in aug_recs if r["dict"] == "mw"),
                          key=lambda r: r["old_no"])
            # One record per changed line: a line carrying both the phw fix and
            # the ``&c.`` wrap keeps its composed post-state in change_mw_1.txt,
            # so a single-pass apply never sees two records for one line.
            mw2 = [r for r in recs if (r["old"], r["new"]) in phw_only]
            mw1 = [r for r in recs if (r["old"], r["new"]) not in phw_only]
            for name, rows in (("change_mw_1.txt", mw1), ("change_mw_2.txt", mw2)):
                body = "".join(f"{r['old_no']} old {r['old']}\n{r['old_no']} new {r['new']}\n"
                               for r in rows)
                _write(dst / name, f"{AUGUST_SOURCE.name}/dictionaries/mw/{name}",
                       pr, a.stamp, body.encode("utf-8"))
                written[f"{dct}/{name}"] = len(rows)
            written["mw/double_lines_in_mw1"] = sum(
                1 for r in mw1 if r["old"] in {o for o, _n in phw_only})
            written["mw/pr_lines_not_in_stale_pair"] = [
                r["old_no"] for r in recs
                if (r["old"], r["new"]) not in {(x["old"], x["new"]) for x in src}
                and r["old"] not in wrap_olds][:20]
        else:
            for f in sorted(src_dir.glob("change_*.txt")):
                if f"{dct}/{f.name}" in NOT_IN_PR:
                    continue
                _write(dst / f.name, f"{AUGUST_SOURCE.name}/dictionaries/{dct}/{f.name}",
                       pr, a.stamp, f.read_bytes())
                written[f"{dct}/{f.name}"] = None
    print(f"written under {out_root}: {json.dumps(written, ensure_ascii=False)}")
    return 0


def cmd_dry_apply(a: argparse.Namespace) -> int:
    """Check every queued record against a csl-orig main extract (drain-time recheck).

    Replacements must match their ``old`` line at its line number; insertions
    must match their anchor line. Optionally writes the applied text per dict
    to --out-dir for the XML gate. csl-orig is never touched.
    """
    rows = queue_rows(Path(a.queue))
    bad = 0
    if a.out_dir:
        Path(a.out_dir).mkdir(parents=True, exist_ok=True)
    for dct in sorted({r["dict"] for r in rows}):
        recs = [r for r in rows if r["dict"] == dct]
        if dct not in a.main_spec:
            print(f"{dct}: {len(recs)} records — no main extract supplied, NOT verified")
            continue
        lines = [_dec(b) for b in _lines(Path(a.main_spec[dct]))]
        by_line: dict = {}
        for r in recs:
            by_line.setdefault(r["line"], []).append(r)
        out, fails, pending = [], [], []
        for idx in range(1, len(lines) + 1):
            text = lines[idx - 1]
            for r in by_line.get(idx, []):
                if r["old"] != text:
                    fails.append(f"{r['file']} line {idx}: old mismatch ({r['directive']})")
                elif r["directive"] in ("new", "del"):
                    text = r["new"]
                elif r["directive"] == "ins":
                    pending.append(r["new"])
            out.append(text)
            out.extend(pending)
            pending = []
        def bare_count(seq):  # lines still holding an unwrapped ``&c.``
            return sum(1 for ln in seq
                       if re.search(r"&c\.(?!</ab>)", ln) and "<ab>&c.</ab>" not in ln)
        bare, bare0 = bare_count(out), bare_count(lines)
        lend = sum(ln.startswith("<LEND>") for ln in out)
        lend0 = sum(ln.startswith("<LEND>") for ln in lines)
        print(f"{dct}: {len(recs)} records checked, {len(fails)} failed; "
              f"lines {len(lines)} -> {len(out)}; <LEND> {lend0} -> {lend}; "
              f"lines with a bare &c.: {bare0} -> {bare}")
        for f in fails[:20]:
            print("   FAIL", f)
        bad += len(fails)
        if a.out_dir and not fails:
            # ``out`` keeps the source's trailing empty element, so this join
            # reproduces the file's own final-newline convention byte for byte.
            (Path(a.out_dir) / f"{dct}.txt").write_bytes("\n".join(out).encode("utf-8"))
    return 1 if bad else 0


def cmd_queue_lookup(a: argparse.Namespace) -> int:
    """Is a correction (dict / L / headword / old text) inside batch_20261213?"""
    rows = queue_rows(PROMOTED_QUEUE)
    same_dict = [r for r in rows if r["dict"].lower() == (a.dict or "").lower()]
    tokens = [t for t in (a.l, a.hw, a.text) if t]
    hits = []
    for r in same_dict:
        hay = f"{r['old']}\t{r['new']}".lower()
        if any(t.lower() in hay for t in tokens):
            hits.append(r)
    print(f"batch_20261213: {len(rows)} records, dicts={sorted({r['dict'] for r in rows})}")
    print(f"dict={a.dict!r}: {len(same_dict)} record(s) in that dict; "
          f"{len(hits)} match(es) for tokens={tokens}")
    for r in hits[:20]:
        print(f"  {r['file']} line {r['line']}: {_brief(r['old'], 80)} -> {_brief(r['new'], 80)}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("classify", help="classify August PR changes")
    c.add_argument("--pr-diff", action="append", default=[], metavar="PR=PATH")
    c.add_argument("--main", action="append", default=[], metavar="DICT=PATH",
                   help="v02/<dict>/<dict>.txt extracted at csl-orig main")
    c.add_argument("--base-equal", action="append", default=[], metavar="DICT",
                   help="dict whose main blob equals the August PR base blob (probed)")
    c.add_argument("--dec-new-blob-is-main", action="store_true",
                   help="probed: main blob == #2927 head blob for every #2927 file")
    c.add_argument("--out", help="summary JSON")
    c.add_argument("--ledger-2884", help="full per-change TSV for PR #2884")
    c.add_argument("--flagged-2885", help="TSV of non-trivial PR #2885 rows")
    c.set_defaults(fn=cmd_classify)
    r = sub.add_parser("requeue", help="write still-owed items into batch_pending/")
    r.add_argument("--pr-diff", action="append", default=[], metavar="PR=PATH")
    r.add_argument("--out-dir", default=str(REPO / "batch_pending" / "dictionaries"))
    r.add_argument("--stamp", required=True, help="date label, e.g. 27-12-2026")
    r.set_defaults(fn=cmd_requeue)
    d = sub.add_parser("dry-apply", help="check queued records against a main extract")
    d.add_argument("--queue", default=str(REPO / "batch_pending" / "dictionaries"))
    d.add_argument("--main", action="append", default=[], metavar="DICT=PATH")
    d.add_argument("--out-dir")
    d.set_defaults(fn=cmd_dry_apply)
    q = sub.add_parser("queue-lookup", help="look a correction up in batch_20261213")
    q.add_argument("--dict")
    q.add_argument("--l")
    q.add_argument("--hw")
    q.add_argument("--text")
    q.set_defaults(fn=cmd_queue_lookup)
    a = ap.parse_args()
    a.main_spec = {x.partition("=")[0]: x.partition("=")[2] for x in getattr(a, "main", [])}
    return a.fn(a)


if __name__ == "__main__":
    raise SystemExit(main())
