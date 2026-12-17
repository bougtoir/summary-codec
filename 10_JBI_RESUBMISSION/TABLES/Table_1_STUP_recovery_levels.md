# Table 1. STUP recoverability levels: guarantees, mandatory content, and appropriate use in biomedical research

| Level | Guarantee (what a verifier may do) | Mandatory payload/manifest content | Typical biomedical use | When not appropriate |
|---|---|---|---|---|
| L0 | Confirm the visible file has not changed (visual integrity only; no scientific recovery payload) | Visible-file hash, manifest hash chain, Ed25519 signature | Archival and visual-integrity tagging | When any quantitative recovery is expected |
| L1 | Recover the displayed values from the embedded payload | L0 plus `inputs` and `displayed` (recoverable displayed-value map) | Descriptive summary tables and static clinical charts | When analysis re-execution is promised |
| L2 | Re-run the declared analysis on embedded inputs and confirm equality with stored `analysis_results` | L1 plus `analysis_results` | Analytic figures (Kaplan-Meier curves, 2x2 tests, group comparisons) | When secondary queries are promised or inputs are sensitive |
| L3 | Execute the object's prespecified secondary-query family directly on the payload | L2 plus `secondary_queries` (names and parameters) and query runtime | Figures intended for post-publication reuse (log-rank, RMST, re-binning, subgroup balance) | When no stable query family exists or for ad-hoc objects |
| L4 | Reconstruct the canonical dataset byte-identically (hash-checked) and reproduce the full analysis chain | L3 plus `canonical_sha256` canonical-dataset contract | Flagship public-cohort results, benchmark datasets, teaching sets | Restricted, licensed, or privacy-sensitive data; very large datasets |

*Notes:* Levels are strictly cumulative (each level includes all guarantees of lower levels). Encoding refuses to emit any level whose mandatory contract content is absent; level membership is therefore machine-enforced rather than self-asserted. Selecting a level is an editorial and governance decision, and a higher level is not universally preferred (for example, where patient privacy or data-use agreements prohibit embedding individual-level records).
