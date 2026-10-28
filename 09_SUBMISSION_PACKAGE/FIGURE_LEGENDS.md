# FIGURE LEGENDS

**Fig. 1 | The Summary Codec object model and verification pipeline.**
**a**, A published figure or table is a scientific object *O* = (*V*, *P*,
*M*, *C*, Σ): the visible representation *V*; the canonical-JSON payload
*P* carrying inputs, displayed values and level-dependent analysis
content; the manifest *M* declaring object class, recovery level, hashes,
provenance and the per-level contract *C*; and an Ed25519 signature Σ
over the joint manifest–payload hash. The envelope is transported inside
existing containers (SVG metadata element, PNG ancillary chunk, TIFF
private tag). **b**, Verification recomputes hashes, checks the
signature, recomputes the visible result from the payload, runs the
declared-level contract and returns an explicit status.

**Fig. 2 | Recovery levels as enforceable contracts.**
**a**, Cumulative levels L0–L4, each defined by what a verifier may do
with the object; a higher level is not always the right choice.
**b**, Forged level claims constructed as adversarial objects: an L3
object stripped of secondary-query data, an L3 object naming a query
outside its prespecified family, and L4 objects with a missing or
incorrect canonical-dataset hash. **c**, All 12 forged containers across
SVG, PNG and TIFF were rejected with the status LEVEL_NOT_SATISFIED.

**Fig. 3 | Semantic validity is independent of cryptographic validity.**
An insider edits a displayed value, recomputes both hashes, substitutes a
fresh key and re-signs the envelope. Every cryptographic check passes,
but the semantic validator recomputes the visible result from the
payload, detects the discrepancy and returns SEMANTIC_MISMATCH. All 15
forged objects (three synthetic encodings and twelve biomedical objects)
were detected.

**Fig. 4 | One architecture across formats and manipulation classes.**
**a**, Encode–verify matrix: 4/4 level encodings per object class per
format, 48/48 overall (4 objects × L1–L4 × 3 formats); the full
seven-dataset matrix verified 84/84. **b**, Median encode time per
format (2 ms SVG, 70 ms PNG, 61 ms TIFF); decode <1 ms, verify 2–5 ms. **c**, Outcome distribution across
168 manipulated containers covering eight post-signing conditions:
42 correctly VALID, 55 PARTIALLY_VERIFIABLE, 56 PAYLOAD_MISSING and
15 CORRUPT — zero silent acceptance.

**Fig. 5 | Independent biomedical reproduction and post-publication
reanalysis from published objects alone.** Using only the published
GBSG2 objects (n = 686): **a**, landmark survival at 1000 days (0.621
untreated vs 0.723 treated); **b**, restricted mean survival time at
τ = 1500 days (1108.0 vs 1216.8 days); **c**, standardized mean
differences for Table 1 variables. The log-rank comparison recovered
χ² = 8.565, P = 0.0034 (two-sided log-rank test, n = 686, no
correction). All 24 biomedical objects across three cohorts verified as
VALID, reproduced, and answered their prespecified secondary queries.
Centre values are point estimates; no error bars apply because queries
are deterministic recomputations from embedded data.

**Fig. 6 | Claimed threat-model boundary.** Detection classes inside the
claimed model (left) versus explicitly excluded properties (right):
fabrication pre-dating signing, fraud prevention in general,
author-chosen non-disclosure, and the pipeline limitation that naive
editor re-saves strip raster envelopes — detected as PAYLOAD_MISSING,
never silent.
