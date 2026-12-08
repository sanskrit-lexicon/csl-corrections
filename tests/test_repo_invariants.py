"""Mechanical invariants for csl-corrections (extracted from CLAUDE.md)."""

from pathlib import Path
import re
import subprocess

REPO_ROOT = Path(__file__).resolve().parent.parent

TEXT_EXTENSIONS = {".py", ".md", ".tsv", ".txt", ".yml", ".yaml", ".sh"}
UTF8_SIG_RE = re.compile(r"""encoding\s*=\s*['"]utf-8-sig['"]""")


def _tracked_files() -> list[Path]:
    out = subprocess.check_output(
        ["git", "ls-files", "-z"],
        cwd=REPO_ROOT,
    )
    return [REPO_ROOT / p for p in out.decode("utf-8").split("\0") if p]


def test_no_utf8_bom_in_tracked_text_files() -> None:
    """Tracked text files must use UTF-8 without BOM."""
    offenders: list[str] = []
    for path in _tracked_files():
        if path.suffix.lower() not in TEXT_EXTENSIONS or not path.is_file():
            continue
        if path.read_bytes().startswith(b"\xef\xbb\xbf"):
            offenders.append(str(path.relative_to(REPO_ROOT)))
    assert not offenders, f"Files with UTF-8 BOM: {offenders}"


def test_no_utf8_sig_in_python_files() -> None:
    """Python scripts must use encoding='utf-8', never 'utf-8-sig'."""
    offenders: list[str] = []
    for path in _tracked_files():
        if path.suffix != ".py" or not path.is_file():
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if UTF8_SIG_RE.search(text):
            offenders.append(str(path.relative_to(REPO_ROOT)))
    assert not offenders, f"Python files using utf-8-sig: {offenders}"


def test_correction_loci_selftest() -> None:
    """scripts/build_correction_loci.py --selftest must pass."""
    res = subprocess.run(
        ["python", "scripts/build_correction_loci.py", "--selftest"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert res.returncode == 0, f"selftest failed:\n{res.stdout}\n{res.stderr}"
