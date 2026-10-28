# EXTENDED DATA (4 items; ≤10 permitted)

Online-only display items providing essential background; no core
novelty is relegated here (novelty lives in Figs. 1–3 and 6 of the main
text).

**Extended Data Table 1 | Recovery levels: guarantees, content
requirements and appropriate use.**
Per-level specification of what the verifier may do, mandatory payload
content, and guidance on when a higher level is *not* appropriate —
e.g., privacy-bound cohorts should stop at L2/L3; L4 demands the
canonical dataset, which may be undesirable for licensed data. (See
`01_SPECIFICATION/RECOVERY_LEVELS.md`, reproduced below.)

**Extended Data Fig. 1 | Performance benchmarks.**
Encode/decode/verify times across the full object-class × level ×
format matrix (median 2 ms encode for SVG, 70 ms PNG, 61 ms TIFF;
decode <1 ms; verify 2–5 ms). Source: `03_PHASE1/benchmarks/performance.csv`
(medians across 28 runs per format: 7 objects × 4 levels).

**Extended Data Fig. 2 | Editor re-save behaviour of raster
containers.** Naive re-save drops PNG ancillary chunks and TIFF private
tags → envelope loss → detected as PAYLOAD_MISSING. Comparative note:
equivalent behaviour for C2PA manifests and ExifTool-cleaned metadata.
Mitigation paths: re-encoding, detached-manifest mode, publisher-side
pipeline hooks. (Disclosed limitation; documented in
`08_GATE3/` and GATE2 weakness #3.)

**Extended Data Fig. 3 | C2PA complementarity schematic.** Where the
codec envelope sits relative to C2PA claims/ingredients/assertions:
C2PA answers "what happened to this file"; the codec contract answers
"what can be recomputed from it". Composition paths: (a) codec envelope
as a C2PA assertion; (b) `object_hash` bound into a C2PA ingredient;
(c) codec payload deposited as a repository companion.
Source: `08_GATE3/C2PA_BOUNDARY_AND_INTEROPERABILITY.md` and
`C2PA_COMPLEMENTARITY_FIGURE.svg` (reproduced here).
