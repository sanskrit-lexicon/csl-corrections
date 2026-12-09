"""Smoke tests for preflight_old_issue.py and C1-C7 evaluation scripts."""

import importlib
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestEvalScripts(unittest.TestCase):
    def test_preflight_cli_help(self) -> None:
        res = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "preflight_old_issue.py"), "--help"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(res.returncode, 0)
        self.assertIn("Preflight an old correction issue", res.stdout)

    def test_eval_modules_importable(self) -> None:
        sys.path.insert(0, str(REPO_ROOT / "scripts"))
        modules = [
            "eval_c1_locus_typology",
            "eval_c2_dynamics",
            "eval_c3_shared_errors",
            "eval_c4_confusion_signatures",
            "eval_c5_corrector_stylometry",
            "eval_c6_spatial_clustering",
            "eval_c7_fix_regression",
        ]
        for mod_name in modules:
            mod = importlib.import_module(mod_name)
            self.assertTrue(hasattr(mod, "main"), f"{mod_name} missing main()")


if __name__ == "__main__":
    unittest.main()
