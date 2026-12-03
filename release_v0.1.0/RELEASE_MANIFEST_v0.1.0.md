# RELEASE MANIFEST v0.1.0 — human-readable freeze record

- Release commit (wip): `cdf64838d1856aa06a81906b6734bbaa86a25d81`
  (plus this release-docs commit, recorded at push)
- Public release commit: `4f00ca7ef888aa81ca604a5200154eb1741065cd`
  (https://github.com/bougtoir/summary-codec)
- Tag: `v0.1.0` (annotated, → `4f00ca7`); GitHub Release published
  2026-12-03; PyPI: https://pypi.org/project/summarycodec/0.1.0/
- Package version: `0.1.0` (`pyproject.toml`,
  `summarycodec.__version__`)
- Supported formats: SVG, PNG, TIFF
- Supported object classes: `mean_sd`, `contingency`, `histogram`,
  `survival` (Kaplan–Meier), `table1`
- STUP levels: L0–L4 (contracts in
  `01_SPECIFICATION/VALIDATION_CONTRACTS.md`)
- Test totals: 113/113 pytest; 84/84 matrix; 168/168 manipulation;
  15/15 T6; 12/12 T7; 24/24 Phase-2 reproduction
- License: MIT
- Archive files: source (`02_SOFTWARE/`), tests, examples, docs,
  `01_SPECIFICATION/` (spec, levels, contracts, manifest schema,
  threat model), `03_PHASE1/` + `04_PHASE2/` frozen evidence,
  `07_REPRODUCIBILITY_BUNDLE/`, release notes, LICENSE, CITATION.cff,
  `.zenodo.json`, `codemeta.json`
- Known limitations: see `RELEASE_NOTES_v0.1.0.md` §Known limitations
- DOI status: minted — version DOI 10.5281/zenodo.24773589; concept DOI
  10.5281/zenodo.24773588
- Frozen-evidence integrity: no Phase-1/2 file modified by the
  release pass (see `RELEASE_AUDIT_v0.1.0.md`)
