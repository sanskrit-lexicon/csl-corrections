# ACL-Anthology Method Transfer: CDSL Correction-Loci Studies (`C1`–`C7`)

This companion note frames the seven empirical studies (`C1`–`C7`) in `csl-corrections` on the canonical computational-linguistics task spine, pairing each with its committed, recomputable script and persisted results report.

| Study | Canonical CL Framing | Key Anchor Citation | Committed Script & Results | Observed Headline |
| :--- | :--- | :--- | :--- | :--- |
| **C1** | Grammatical Error Detection / markup-context error typology | Bryant et al. (2017), [P17-1074](https://aclanthology.org/P17-1074/) | `scripts/eval_c1_locus_typology.py` → `reports/C1_LOCUS_TYPOLOGY_RESULTS.md` | Human-process $\chi^2 = 23,940.10$ ($\text{df}=35$), Cramér's $V = 0.3940$ |
| **C2** | Two-process arrival-rate & correction-dynamics analysis | — | `scripts/eval_c2_dynamics.py` → `reports/C2_DYNAMICS_RESULTS.md` | 7 active human-stream dicts classified (`converging` / `steady` / `churning`) |
| **C3** | Shared-error copy detection / lexical genealogy | — | `scripts/eval_c3_shared_errors.py` → `reports/C3_SHARED_ERRORS_RESULTS.md` | 329 exact `k1` loci (75 pairs); 512 fuzzy `k1` (78 pairs); 179 word edits (85 pairs) |
| **C4** | Post-OCR Sanskrit character confusion matrices | Maheshwari et al. (2022), [2022.findings-emnlp.466](https://aclanthology.org/2022.findings-emnlp.466/); Krishna et al. (2018), [K18-1034](https://aclanthology.org/K18-1034/) | `scripts/eval_c4_confusion_signatures.py` → `reports/C4_CONFUSION_SIGNATURES_RESULTS.md` | 24,290 character substitutions (reported-error sample) |
| **C5** | Corrector stylometry & inter-annotator framing | Artstein & Poesio (2008), [J08-4004](https://aclanthology.org/J08-4004/) | `scripts/eval_c5_corrector_stylometry.py` → `reports/C5_CORRECTOR_STYLOMETRY_RESULTS.md` | 2,021 pseudonymized correctors (`C-<hash>`) profiled |
| **C6** | Intra-edition spatial clustering (human vs. bulk control) | — | `scripts/eval_c6_spatial_clustering.py` → `reports/C6_SPATIAL_CLUSTERING_RESULTS.md` | Lag-1 page autocorrelation + `pc_col` split by `human` vs. `bulk` |
| **C7** | Longitudinal annotation-error detection (fix regression) | Klie et al. (2023), [2023.cl-1.4](https://aclanthology.org/2023.cl-1.4/) | `scripts/eval_c7_fix_regression.py` → `reports/C7_FIX_REGRESSION_RESULTS.md` | 1,735 / 51,836 (3.35%) `(dict, L)` loci re-touched (54 reverts / 1,681 refinements) |
