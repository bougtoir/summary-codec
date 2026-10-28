# Zenodo archive description — paste-ready

Summary Codec v0.1.0 is a Python implementation of format-independent
scientific objects `O = (V, P, M, C, Σ)` — a visible figure or table, a
recoverable payload, a manifest, a validation contract and an
integrity/provenance signature (Ed25519 over
`SHA256(manifest_hash || payload_hash)`). It implements the Scientific
Traceability and Usability Protocol (STUP), which maps each declared
recoverability level (L0–L4) to a mandatory, machine-verifiable
validation contract. Verification returns an explicit status from a
nine-state taxonomy (VALID through SEMANTIC_MISMATCH, LEVEL_NOT_SATISFIED,
CORRUPT, etc.) rather than collapsing failures into silent acceptance.

The release contains the `summarycodec` package (encode, inspect,
verify, decode, reanalyze CLI), three format adapters (SVG `<metadata>`
CDATA; PNG private ancillary chunk `scDC`; TIFF private tag 65000),
five biomedical object classes (mean/SD, 2×2 contingency, histogram,
Kaplan–Meier, Table 1), the level and contract specifications, the
test suite and the frozen evaluation evidence: 84/84 synthetic-matrix
encodings verified; 168 post-signing manipulated containers all
correctly classified with zero silent VALID; insider re-sign forgery
detected as SEMANTIC_MISMATCH (15/15); forged level declarations
rejected as LEVEL_NOT_SATISFIED (12/12); 24 biomedical objects from
GBSG2, WDBC and the Efron diabetes datasets independently reproduced
and reanalyzed (24/24); 101 unit/adversarial tests pass.

License: MIT. Reproducibility: full re-run scripts and the
reproducibility bundle are included in the repository.

Limitations: key management is demonstration-grade; payloads are
integrity-protected but public; envelope metadata may be stripped by
editor re-saves (reported as PAYLOAD_MISSING); verification cannot
establish that source data were truthful before signing, and STUP does
not detect pre-signing fabrication, prevent fraud or verify scientific
truth.
