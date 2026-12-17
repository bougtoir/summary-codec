# Claim–Evidence Audit (JBI Resubmission)

Every major JBI-facing claim in `MAIN_MANUSCRIPT_JBI.md` maps directly to frozen, unmodified scientific evidence from Summary Codec v0.1.0 (`bougtoir/summary-codec`, release `v0.1.0` commit `4f00ca7`, figure-QC merge `bf757ea`, Zenodo `10.5281/zenodo.24773589`).

| # | JBI Manuscript Claim | Exact Frozen Evidence Artifact | Verified Value | Calibration Verdict |
|---|---|---|---|---|
| C1 | Formal object model $O=(V,P,M,C,\Sigma)$ with cumulative L0–L4 STUP contracts | `01_SPECIFICATION/RECOVERY_LEVELS.md`, `VALIDATION_CONTRACTS.md`, `02_SOFTWARE/summarycodec/validators/__init__.py` | Spec + code + tests | Verified |
| C2 | Generalizability across 5 biomedical object classes and 3 formats (SVG/PNG/TIFF) | `03_PHASE1/object_class_tests/results.csv`; `02_SOFTWARE/summarycodec/objects/` & `formats/` | 84/84 synthetic `VALID`; 48/48 CLI round-trips; 14/14 pixel-identical | Verified |
| C3 | Machine-enforced recoverability levels (T7) | `03_PHASE1/adversarial/adversarial_results.csv` (T7a/T7b/T7c) | 12/12 `LEVEL_NOT_SATISFIED`, 0 `VALID` | Verified |
| C4 | Semantic mismatch detected despite valid cryptographic re-signing (T6) | `03_PHASE1/adversarial/adversarial_results.csv` (3) + `04_PHASE2/manipulation_tests/manipulation_results.csv` (12) | 15/15 `SEMANTIC_MISMATCH` | Verified |
| C5 | Post-signing stress tests without silent acceptance (T3) | `03_PHASE1/corruption_tests/results.csv` | 168 total: 42 `VALID`, 56 `PAYLOAD_MISSING`, 55 `PARTIALLY_VERIFIABLE`, 15 `CORRUPT`; 0 silent `VALID` | Verified |
| C6 | Automated regression, release-feature, and adversarial test suite (T5) | Live run `pytest 02_SOFTWARE/tests -q` on 2026-12-17 | **113/113 passed** (14.39 s) | Verified live |
| C7 | Independent biomedical reproduction & secondary reanalysis (T4) | `04_PHASE2/independent_reproduction/reproduction_results.csv` | 24/24 `VALID`, 24/24 reproduced, 24/24 `reanalysis_ok` | Verified frozen (Note: v0.1.0 later added `logrank`/`rmst` to `SurvivalObject.secondary_queries()`; frozen Phase 2 `gbsg2_km_horth.*` predate that addition and verify under the Phase 2 build; rebuilding via `build_objects.py` satisfies v0.1.0 L4. Frozen files were intentionally left untouched.) |
| C8 | GBSG2 secondary reanalysis estimates | `04_PHASE2/reanalysis_demo/reanalysis_results.json` | Log-rank $\chi^2 = 8.565, P = 0.0034$; RMST(1500 d) 1108.0 vs. 1216.8 d; $S(1000\text{ d})$ 0.621 vs. 0.723; SMDs age 0.574, tsize −0.057, pnodes 0.034 | Verified |
| C9 | Runtime overhead (decode <1 ms; verify 2–5 ms; encode 2/70/61 ms) | `03_PHASE1/benchmarks/` & `Supplementary_Fig_S1_benchmarks` | Median 2 ms SVG, 70 ms PNG, 61 ms TIFF; <1 ms decode; 2–5 ms verify | Verified |
| C10 | State-of-the-art comparison (Table 2) | Core specs of FAIR [6,7], RO-Crate [9,10], Machine-FAIR [11], C2PA v2.1 [18], PROV-O [22] | Fair, non-straw-man capability matrix; complementary positioning | Verified |
| C11 | Honest limitations (re-save stripping, demo-grade signing, no clinical-decision impact, no multi-clinician usability study) | Section 5.4, Fig. 6, Supplementary Fig. S2, `08_GATE3/` | Explicitly disclosed; zero overclaiming | Verified |

**Confirmation:** No frozen Phase 1, Phase 2, Gate 1 (GO), Gate 2 (29/32), or Gate 3 revised (35/40) scientific evidence was modified or regenerated.
