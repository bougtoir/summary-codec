# Summary Codec v0.1.0 — release notes

Date (UTC): 2026-10-06.
Software/method: **Summary Codec**; protocol layer: **STUP —
Scientific Traceability and Usability Protocol**.

## Highlights

- Format-independent architecture: one shared core
  (`summarycodec.core`) with transport-only adapters for SVG, PNG and
  TIFF.
- STUP recoverability levels L0–L4, each mapped to a mandatory
  validation contract — the declared level is enforced, not trusted.
- Level-aware validators with a nine-status taxonomy
  (VALID, PAYLOAD_MISSING, SIGNATURE_INVALID, SEMANTIC_MISMATCH,
  PARTIALLY_VERIFIABLE, LEVEL_NOT_SATISFIED, CORRUPT,
  FORMAT_UNSUPPORTED, INVALID).
- Semantic mismatch detection: the visible result is recomputed from
  the payload, so a cryptographically valid but scientifically
  inconsistent object is still rejected.
- Five biomedical object classes: `mean_sd`, `contingency`,
  `histogram`, `survival` (Kaplan–Meier), `table1`.
- Biomedical reproduction/reanalysis workflows on public datasets
  (GBSG2, WDBC, Efron diabetes).

## Validation (frozen evidence)

- T1 clean-install check: PASS.
- T2 encode/roundtrip: 48/48 fresh CLI encodes VALID (4 objects ×
  L1–L4 × 3 formats); 84/84 Phase-1 synthetic matrix VALID.
- T3 post-signing manipulation corpus: 168/168 containers correctly
  classified (VALID 42, PAYLOAD_MISSING 56, PARTIALLY_VERIFIABLE 55,
  CORRUPT 15) — zero silent acceptance.
- T4 independent reproduction: 24/24 biomedical objects VALID +
  reproduced + reanalysis-consistent on a clean machine.
- T5 pytest regression: 101/101 pass.
- T6 semantic-mismatch adversarial: 15/15 insider re-sign forgeries →
  SEMANTIC_MISMATCH.
- T7 level-contract violations: 12/12 forged L3/L4 claims →
  LEVEL_NOT_SATISFIED with the failed check named.

## Known limitations

- Key management is demonstration-grade (envelope keypair);
  production deployment needs publisher/institutional trust
  infrastructure (`08_GATE3/KEY_MANAGEMENT_DESIGN_NOTE.md`).
- No completed C2PA integration (complementarity documented, not
  implemented).
- Supported object classes are finite (five); new classes require
  registration (`02_SOFTWARE/docs/ADDING_NEW_OBJECT_CLASS.md`).
- Envelope metadata may be stripped by editor re-saves of PNG/TIFF →
  reported honestly as PAYLOAD_MISSING.
- STUP cannot establish that source data were truthful before signing
  and does not detect pre-signing fabrication.
- High recovery levels may be inappropriate for sensitive data —
  payloads are integrity-protected, not encrypted; authors choose the
  level.

## Reproducibility

```bash
cd 02_SOFTWARE
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt -e .
.venv/bin/python -m pytest tests -q        # 101 tests
.venv/bin/summarycodec verify <object>     # status taxonomy
```

- Release commit: `cdf64838d1856aa06a81906b6734bbaa86a25d81`
- Environment: Python ≥3.10, Linux; dependencies pinned via
  `requirements.txt` (numpy, pandas, matplotlib, pillow, tifffile,
  cryptography).
- Evidence directories: `03_PHASE1/`, `04_PHASE2/`,
  `07_REPRODUCIBILITY_BUNDLE/`.

License: MIT.
