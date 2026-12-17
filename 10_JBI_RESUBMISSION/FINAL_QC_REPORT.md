# Final QC Report — Summary Codec JBI Resubmission Package

- **QC Date (UTC):** 2026-12-17
- **Base Frozen Release:** `bougtoir/summary-codec` v0.1.0 (`4f00ca7ef888aa81ca604a5200154eb1741065cd`), figure-QC main (`bf757ea`), PyPI `summarycodec==0.1.0`, Zenodo `10.5281/zenodo.24773589`.

## 1. Automated Code & Evidence Verification
- `pytest 02_SOFTWARE/tests -q` in clean Python 3.10 venv: **113/113 passed** (14.39 s).
- `03_PHASE1/object_class_tests/results.csv`: **84/84 `VALID`**.
- `03_PHASE1/corruption_tests/results.csv`: **168/168** (`VALID` 42, `PAYLOAD_MISSING` 56, `PARTIALLY_VERIFIABLE` 55, `CORRUPT` 15; **0 silent `VALID`**).
- `03_PHASE1/adversarial/adversarial_results.csv` + `04_PHASE2/manipulation_tests/manipulation_results.csv`: **15/15 `SEMANTIC_MISMATCH`** (T6), **12/12 `LEVEL_NOT_SATISFIED`** (T7).
- `04_PHASE2/independent_reproduction/reproduction_results.csv`: **24/24 `VALID`**, **24/24 reproduced**, **24/24 `reanalysis_ok`**.
- `04_PHASE2/reanalysis_demo/reanalysis_results.json`: log-rank $\chi^2 = 8.565, P = 0.0034$; RMST(1500 d) 1108.0 vs. 1216.8 d; $S(1000\text{ d})$ 0.621 vs. 0.723; Table 1 SMDs age 0.574, tsize −0.057, pnodes 0.034.
- Frozen evidence untouched: `git diff` confirms zero modifications to `01_SPECIFICATION/`, `02_SOFTWARE/`, `03_PHASE1/`, `04_PHASE2/`, `08_GATE3/`, `09_SUBMISSION_PACKAGE/`, or `09_SUBMISSION_PACKAGE_FINAL/`.
- Phase 3 / Phase 4 untouched; `survival_comb` / `prediction_comb` untouched.

## 2. Automated Manuscript & DOCX Format QC
- **Abstract word count:** 283 words (`<= 300` — PASS).
- **Body word count (Sections 1–6):** 4,661 words (`<= 6,000` — PASS).
- **Statement of Significance:** 124 body words (`<= 150` — PASS).
- **Keywords:** 6 English keywords, zero "and"/"of" phrases (`1–7` — PASS).
- **References:** 32 cited, 32 listed, **strict first-appearance order `[1]`–`[32]` = True**, all DOIs Crossref-verified — PASS.
- **Figure & Table Citations:** `Fig. 1`–`Fig. 6` (6) + `Table 1`–`Table 2` (2) = **8** (`<= 8` — PASS); `Supplementary Fig. S1`–`S3` and `Supplementary Table S1`–`S3` all cited — PASS.
- **Single-author first-person singular:** 0 hits of `we`/`our`/`us` — PASS.
- **Character encoding:** 0 CJK 2-byte characters — PASS.
- **DOCX XML QC (`MAIN_MANUSCRIPT_JBI.docx`):** 0 `\n`/`\r` inside runs; 8 native Word OMML equations; 0 theme-font/theme-color attributes; `theme1.xml` normalized to `Times New Roman`; editable fixed-width booktabs tables (no vertical rules, no shading); continuous line numbering and page numbers — PASS.
- **Graphical Abstract (`GRAPHICAL_ABSTRACT.{tiff,pdf,png,svg}`):** 3150 × 1260 px, horizontal (`>= 1328 px`), opaque white background, code-generated (0 GenAI imagery), visually inspected with zero text overlap — PASS.
- **Cover Letter Heat Audit:** 20/20 (`>= 18` — PASS).
