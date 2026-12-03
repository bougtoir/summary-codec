# Summary Codec

Summary Codec creates scientific figures and tables with declared,
machine-verifiable recoverability guarantees.

It implements the **Scientific Traceability and Usability Protocol
(STUP)**, which links each declared recovery level to mandatory
validation checks.

A published figure or table is encoded as an object
`O = (V, P, M, C, Σ)` — visible representation, recoverable payload,
manifest, validation contract, integrity/provenance signature
(Ed25519 over `SHA256(manifest_hash || payload_hash)`). Any reader can
then verify, decode and reanalyze the object without contacting the
author.

## Why it exists

Published summary figures and tables are computationally terminal:
methods keep evolving, but a static curve or table cannot be rechecked
against them. Recovering anything beyond the pixels requires author
contact or guesswork. Summary Codec makes the recoverable content of an
individual result object explicit and its verification independent.

## What is new

- A declared **recoverability level** (L0–L4) attached to the object
  itself, mapped to a **mandatory validation contract** the verifier
  enforces — the level is a property, not a label.
- **Semantic validation**: the visible result is recomputed from the
  payload; an object that is cryptographically valid but inconsistent
  is reported as `SEMANTIC_MISMATCH`.
- One format-independent core with adapters for SVG, PNG and TIFF.

## What is NOT new

- Not a new archive format, metadata schema, repository, compression
  scheme or generic provenance system.
- Complements FAIR infrastructure, repositories, executable papers and
  C2PA-style content credentials rather than replacing them.

## Recovery levels L0–L4

| Level | Guarantee |
|-------|-----------|
| L0 | Visible object only; no recoverability claim |
| L1 | Payload present; integrity + signature verifiable |
| L2 | L1 + primary-analysis reconstruction checks |
| L3 | L2 + prespecified secondary-query family executable on the payload |
| L4 | L3 + canonical dataset reconstructable and hash-verified |

Each level's mandatory checks are defined in
`01_SPECIFICATION/VALIDATION_CONTRACTS.md`.

## Supported formats

- SVG (payload in `<metadata>` CDATA)
- PNG (private ancillary chunk `scDC`)
- TIFF (private tag 65000)

## Supported scientific object classes

`mean_sd`, `contingency`, `histogram`, `survival` (Kaplan–Meier),
`table1` — with a documented path for registering new classes
(`02_SOFTWARE/docs/ADDING_NEW_OBJECT_CLASS.md`).

## Quick start

```bash
cd 02_SOFTWARE
pip install -r requirements.txt
pip install -e .

summarycodec encode --object contingency --format svg --level L2 \
    --inputs inputs.json --out figure.svg --title "2x2"
summarycodec inspect figure.svg
summarycodec verify figure.svg
summarycodec decode figure.svg --out recovered/
summarycodec reanalyze figure.svg --query odds_ratio_recomputed
```

Independent reproduction of a released object (no author contact):

```bash
python 04_PHASE2/independent_reproduction/reproduce.py
```

## Verification states

`VALID`, `PAYLOAD_MISSING`, `SIGNATURE_INVALID`, `SEMANTIC_MISMATCH`,
`PARTIALLY_VERIFIABLE`, `LEVEL_NOT_SATISFIED`, `CORRUPT`,
`FORMAT_UNSUPPORTED`, `INVALID`. A failed check never collapses into a
silent `VALID`.

## Semantic vs cryptographic validity

These are distinct axes. A signed figure can still be scientifically
inconsistent; STUP is designed to detect that distinction. Signature
failure means the bytes changed after signing; `SEMANTIC_MISMATCH`
means the bytes are intact and correctly signed, but the visible
result no longer agrees with the payload it claims to describe.

## Biomedical examples

24 objects built from public datasets — GBSG2 (breast cancer trial,
n=686), WDBC and the Efron diabetes set — were independently
reproduced and reanalyzed on a clean machine (24/24 VALID +
reproduced). From a published Kaplan–Meier object a reader recovers
log-rank, RMST and landmark-survival quantities never needed to draw
the figure.

## Installation

```bash
cd 02_SOFTWARE
pip install -r requirements.txt
pip install -e .
```

Python ≥3.10; dependencies: numpy, pandas, matplotlib, pillow,
tifffile, cryptography.

## Reproducibility

- Tests: `cd 02_SOFTWARE && python -m pytest tests` (113 tests)
- Full frozen evidence and re-run scripts: `03_PHASE1/`, `04_PHASE2/`,
  `07_REPRODUCIBILITY_BUNDLE/`
- Gates: `GATE1` = GO; `GATE2` = 29/32; `GATE3` revised = 35/40

## Release/archive information

- Release: **v0.1.0** (see `RELEASE_NOTES_v0.1.0.md` and
  `release_v0.1.0/RELEASE_MANIFEST_v0.1.0.md`)
- Software: Summary Codec; protocol layer: STUP
- Repository: https://github.com/bougtoir/summary-codec
- Zenodo archive DOI (v0.1.0): https://doi.org/10.5281/zenodo.24773589
- Zenodo concept DOI (all versions): https://doi.org/10.5281/zenodo.24773588
- PyPI: https://pypi.org/project/summarycodec/0.1.0/

## Citation

See `CITATION.cff` and `release_v0.1.0/CITATION_TEXT.md`.

## License

MIT — see `02_SOFTWARE/LICENSE`.

## Limitations

- Demonstration-grade key management (release-level design note in
  `08_GATE3/KEY_MANAGEMENT_DESIGN_NOTE.md`); no completed C2PA
  integration.
- Five object classes supported; new classes require registration.
- Envelope metadata can be stripped by resaving in editors (reported
  honestly as `PAYLOAD_MISSING`, never silent `VALID`).
- STUP cannot establish that source data were truthful before signing
  and does not detect pre-signing fabrication.

## Security/provenance boundary

STUP binds a signature to a manifest+payload and checks semantic
consistency between visible result and payload. It does not prevent
fraud, verify scientific truth, or attest real-world content
provenance; it makes declared recoverability and post-signing
consistency independently testable. See
`01_SPECIFICATION/THREAT_MODEL.md`.
