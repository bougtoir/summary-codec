# Extended Data Table 1 — Recovery levels: guarantees, mandatory content, appropriate use

| Level | Guarantee (what a verifier may do) | Mandatory payload/manifest content | Typical use | When NOT appropriate |
|-------|-------------------------------------|-------------------------------------|-------------|----------------------|
| L0 | Confirm the visible file has not changed (visual integrity only; no scientific recovery payload) | visible-file hash, manifest hash chain, signature | archival/integrity tagging | when any recovery is expected |
| L1 | Recover the displayed values from the payload | + inputs, displayed (recoverable displayed map) | tables of descriptive stats | when analysis re-execution is promised |
| L2 | Re-run the declared analysis on embedded inputs; results equal stored analysis_results | + analysis_results | analytic figures (KM curves, tests) | when secondary queries are promised; sensitive-input datasets (inputs are embedded) |
| L3 | Execute the object's prespecified secondary-query family on the payload | + secondary_queries (names + params), query runtime | figures intended for post-publication reuse (log-rank, RMST, re-binning) | when no stable query family exists; ad-hoc objects |
| L4 | Reconstruct the canonical dataset byte-identically (hash-checked) and reproduce the entire chain | + canonical_sha256 contract | flagship results; teaching sets; fully public data | licensed/sensitive data; raw recovery undesirable; very large datasets (object size vs benefit) |

Notes: levels are cumulative (Lk ⊃ guarantees of L0..Lk-1). Encoding
refuses a level whose mandatory content is absent — this is enforced in
the codec, not convention. Choosing a level is an editorial decision:
the highest level is not always the right one.
