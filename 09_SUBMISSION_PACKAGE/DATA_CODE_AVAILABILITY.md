# DATA & CODE AVAILABILITY (submission copy)

## Data availability
All datasets are public third-party cohorts: GBSG2 is bundled with the
lifelines package (original publication: Schumacher et al., J. Clin.
Oncol. 12, 2086–2093, 1994); the Wisconsin Diagnostic Breast Cancer
(WDBC) set is distributed by the UCI Machine Learning Repository
(doi:10.24432/C5DW2B, CC BY 4.0); the Efron diabetes cohort is bundled
with scikit-learn (Efron et al., Ann. Statist. 32, 407–499, 2004).
Raw snapshots plus a machine-readable acquisition ledger (URLs, UTC
timestamps, SHA-256 checksums, sizes, licenses) are preserved in the
project's `04_PHASE2/datasets/` directory. The 24 encoded biomedical
objects in `04_PHASE2/biomedical_objects/` are self-describing and
sufficient for all reproduction and reanalysis reported.

## Code availability
Complete implementation, test suite, frozen evidence and the
reproducibility bundle are at https://github.com/bougtoir/summary-codec
(release v0.1.0, MIT license; evidence commit `9b65862e`, submission
package commit reported in FINAL_QC_REPORT.md). Exact entry points:
`summarycodec encode|inspect|verify|decode|reanalyze`;
`python3 03_PHASE1/run_phase1.py`; `python3 03_PHASE1/adversarial/run_adversarial.py`;
`python3 04_PHASE2/independent_reproduction/reproduce.py`;
`pytest 02_SOFTWARE/tests -q`. Environment: Python ≥3.10, pinned
dependencies in `02_SOFTWARE/requirements.txt`. A Zenodo archival DOI is
planned at release; if not yet minted at submission this is a pending
mechanical step, not a content gap. No usage restrictions beyond the MIT
license apply.
