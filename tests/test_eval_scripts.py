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

    def test_eval_common_helpers(self) -> None:
        sys.path.insert(0, str(REPO_ROOT / "scripts"))
        from _eval_common import trim_common, wilson_ci

        self.assertEqual(trim_common("abcXYZdef", "abcUVWdef"), ("XYZ", "UVW"))
        self.assertEqual(trim_common("same", "same"), ("", ""))
        lo, hi = wilson_ci(50, 100)
        self.assertGreater(lo, 0.39)
        self.assertLess(hi, 0.61)
        self.assertEqual(wilson_ci(0, 0), (0.0, 0.0))

    def test_chi2_and_lag1(self) -> None:
        sys.path.insert(0, str(REPO_ROOT / "scripts"))
        from eval_c1_locus_typology import chi2_cramers_v
        from eval_c6_spatial_clustering import lag1_autocorr
        from collections import Counter

        chi2, df, v = chi2_cramers_v([[30, 0], [0, 30]])
        self.assertAlmostEqual(chi2, 60.0, places=3)
        self.assertEqual(df, 1)
        self.assertAlmostEqual(v, 1.0, places=3)

        r = lag1_autocorr(Counter({1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6}))
        self.assertGreater(r, 0.9)


if __name__ == "__main__":
    unittest.main()
