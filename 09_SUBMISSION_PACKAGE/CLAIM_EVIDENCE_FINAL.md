# CLAIM ↔ EVIDENCE MATRIX (final)

| # | Claim (manuscript wording strength) | Evidence (exact artifact) | Strength |
|---|--------------------------------------|---------------------------|----------|
| C1 | Objects declare L0–L4 enforced by machine-verifiable contracts | `01_SPECIFICATION/RECOVERY_LEVELS.md`, `VALIDATION_CONTRACTS.md`; enforced in `02_SOFTWARE/summarycodec/validators/__init__.py` | Strong — spec + code + tests |
| C2 | "84/84 encodings verified" | `03_PHASE1/object_class_tests/results.csv` (84 rows, all VALID); `E2E_TEST_RESULTS.md` T2 | Verified frozen |
| C3 | "168 manipulated containers, zero silent VALID" | `03_PHASE1/corruption_tests/results.csv` (168 rows: VALID 42 / PAYLOAD_MISSING 56 / PARTIALLY_VERIFIABLE 55 / CORRUPT 15); T3 | Verified frozen |
| C4 | "101/101 tests pass" | `pytest tests` output; E2E T5 | Verified frozen |
| C5 | "15/15 insider forgeries → SEMANTIC_MISMATCH" | `03_PHASE1/adversarial/adversarial_results.csv`; `semantic_validation/results.csv`; T6 | Verified frozen |
| C6 | "12/12 forged level claims → LEVEL_NOT_SATISFIED" | `adversarial_results.csv` T7 rows; T7 | Verified frozen |
| C7 | "24/24 objects VALID + reproduced + reanalysis_ok" | `04_PHASE2/independent_reproduction/reproduction_results.csv`; T4 | Verified frozen |
| C8 | Reanalysis numbers (χ²=8.565, P=0.0034; RMST 1108.0/1216.8; S(1000) 0.621/0.723; SMDs 0.574/−0.057/0.034) | `04_PHASE2/reanalysis_demo/reanalysis_results.json` | Verified frozen |
| C9 | "one architecture across SVG/PNG/TIFF" | code: shared core + 3 thin adapters; pixel-identity test (14/14); T2 | Strong |
| C10 | "naive re-saves strip raster envelopes → PAYLOAD_MISSING (detected, not silent)" | corruption_tests resave rows; disclosed in GATE2 and manuscript | Honest limitation |
| C11 | "signatures are demonstration-grade; prove possession+integrity, not identity or truth" | `08_GATE3/KEY_MANAGEMENT_DESIGN_NOTE.md`; stated scope | Scoped correctly |
| C12 | C2PA boundary: complementary, boundary defined (not "integrated") | `08_GATE3/C2PA_BOUNDARY_AND_INTEROPERABILITY.md` + manuscript wording "interoperability path defined" | Correctly hedged |
| C13 | "first recoverability framework with machine-verifiable level guarantees" — *framed as belief* | `05_NOVELTY_AUDIT/`; cover letter uses "I believe" | Appropriately hedged |
| C14 | Format independence (transport-agnostic core) | `formats/` = 3 adapters; `docs/ADDING_NEW_OBJECT_CLASS.md` | Verified |

**Unchecked/over-stated claims removed or hedged:** "prevents
fabrication" (removed — pre-signing fabrication out of scope); "proves
the science" (removed — semantics check consistency, not truth);
"always recoverable" (removed — only what the declared level covers);
"C2PA integrated" (worded as boundary + path); "all fraud detected"
(removed; see OVERCLAIM_AUDIT.md).
