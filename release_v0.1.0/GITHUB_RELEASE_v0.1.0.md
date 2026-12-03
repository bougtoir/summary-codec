# GitHub release text — v0.1.0 (paste-ready)

**Release title:**
Summary Codec v0.1.0 — STUP recoverability contracts for scientific figures and tables

**Body:**

Summary Codec creates scientific figures and tables with declared,
machine-verifiable recoverability guarantees. It implements the
Scientific Traceability and Usability Protocol (STUP): each declared
recoverability level (L0–L4) maps to a mandatory validation contract,
and verification returns an explicit status rather than silently
accepting a degraded object.

## Highlights

- Format-independent core with SVG, PNG and TIFF adapters
- Enforced level contracts (L0–L4) across five biomedical object
  classes (mean/SD, contingency, histogram, Kaplan–Meier, Table 1)
- Semantic validation: a validly signed but scientifically
  inconsistent object is reported as SEMANTIC_MISMATCH

## Install

```bash
pip install "summarycodec[all]==0.1.0"   # PNG/TIFF support needs the viz extras (included in all)
```

From source: `cd 02_SOFTWARE && pip install -r requirements.txt && pip install -e .`

## Verify

```bash
summarycodec verify <object>
summarycodec inspect <object>
summarycodec decode <object> --out recovered/
```

## Validation summary

84/84 synthetic-matrix encodings VALID; 168/168 manipulated containers
correctly classified (zero silent VALID); 15/15 insider re-sign
forgeries → SEMANTIC_MISMATCH; 12/12 forged level claims →
LEVEL_NOT_SATISFIED; 24/24 biomedical objects independently
reproduced; 113/113 tests pass.

## Known limitations

Demonstration-grade key management; no completed C2PA integration;
five object classes; editor re-saves may strip PNG/TIFF envelopes
(reported as PAYLOAD_MISSING); no detection of pre-signing
fabrication. See `RELEASE_NOTES_v0.1.0.md`.

## Citation / archive

See `CITATION.cff`. Zenodo DOI (v0.1.0): https://doi.org/10.5281/zenodo.24773589
(concept DOI for all versions: https://doi.org/10.5281/zenodo.24773588).

License: MIT.
