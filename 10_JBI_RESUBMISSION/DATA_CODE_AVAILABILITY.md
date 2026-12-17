# Data and Code Availability

## Public Biomedical Datasets
All empirical demonstrations use three public, third-party biomedical datasets frozen prior to analysis:
1. **GBSG2** (German Breast Cancer Study Group 2, $n = 686$ node-positive breast cancer patients; Schumacher et al., *J. Clin. Oncol.* 12 (1994) 2086–2093), bundled with the `lifelines` Python package.
2. **Wisconsin Diagnostic Breast Cancer (WDBC)** ($n = 569$ breast cytology specimens; Wolberg et al., UCI Machine Learning Repository, `https://doi.org/10.24432/C5DW2B`, CC BY 4.0).
3. **Efron diabetes cohort** ($n = 442$ diabetes patients; Efron et al., *Ann. Stat.* 32 (2004) 407–499), bundled with `scikit-learn`.

Raw acquisition records (source URLs, UTC timestamps, file sizes, SHA-256 checksums, and licenses) are persisted in `04_PHASE2/datasets/raw/acquisition_ledger.json`, and all 24 encoded biomedical result objects are preserved in `04_PHASE2/biomedical_objects/`.

## Software and Reproducibility Archive
- **Software package:** `summarycodec` v0.1.0 (Python >= 3.10, MIT License).
- **Public GitHub repository (JBI-accepted repository):** `https://github.com/bougtoir/summary-codec` (frozen release tag `v0.1.0`, commit `4f00ca7ef888aa81ca604a5200154eb1741065cd`; latest figure-QC merge `bf757ea`).
- **PyPI package:** `summarycodec==0.1.0` (`pip install summarycodec==0.1.0`).
- **Zenodo archival DOI:** Version DOI `https://doi.org/10.5281/zenodo.24773589` (Concept DOI `https://doi.org/10.5281/zenodo.24773588`).
- **Code Ocean:** Not created (not claimed in the manuscript).
- **Automated test suite:** 113/113 tests passing (`pytest 02_SOFTWARE/tests -q`).
