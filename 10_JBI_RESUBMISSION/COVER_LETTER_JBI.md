Date: 17 December 2026

Editor-in-Chief
Journal of Biomedical Informatics

Dear Editor-in-Chief,

I am pleased to submit the Research Paper entitled "Summary Codec enables machine-verifiable recoverability of biomedical research figures and tables" for consideration in the *Journal of Biomedical Informatics*.

Clinical and translational research communicates quantitative evidence primarily through compact result artifacts—Kaplan–Meier survival curves, baseline characteristic tables (Table 1), 2×2 contingency tables, distributions, and group summaries. Once published, these objects routinely outlive the original analysis environment and serve as the practical interface for evidence synthesis, peer review, and secondary reuse. Yet current biomedical publication artifacts leave the relationship among visible output, underlying structured inputs, analysis semantics, provenance, and recoverability implicit or externally fragmented. As a physician and biomedical data-science researcher working with clinical research outputs, I was motivated by a concrete clinical-research informatics gap: a reader cannot mechanically verify what scientific information remains recoverable from a published figure or table, nor confirm that the visible numbers remain semantically consistent with their underlying payload.

Summary Codec introduces a formal, generalizable representation methodology implementing the Scientific Traceability and Usability Protocol (STUP). Rather than proposing a new file format or generic metadata wrapper, STUP binds each published result object *O* = (*V*, *P*, *M*, *C*, Σ) to a declared cumulative recoverability level (L0–L4) and a mandatory machine-verifiable validation contract carried inside standard SVG, PNG, or TIFF files without altering visible pixels. Crucially, STUP separates cryptographic authenticity from scientific semantic consistency: an object whose hashes and Ed25519 signature are completely intact is still rejected as `SEMANTIC_MISMATCH` if recomputing the declared analysis from embedded inputs does not match the displayed values.

The methodology is validated through controlled, adversarial, and independent biomedical evaluations. Across five common biomedical object classes and three file formats, 84/84 synthetic encodings verified as valid and 113/113 automated tests passed. Across 168 post-signing manipulation stress tests covering eight failure conditions, zero manipulations resulted in silent acceptance. All 15/15 validly re-signed insider forgeries were caught as `SEMANTIC_MISMATCH`, and all 12/12 forged level claims were rejected as `LEVEL_NOT_SATISFIED`. On a clean machine without author contact or external datasets, 24/24 result objects across three public biomedical cohorts (GBSG2 breast cancer, Wisconsin Diagnostic Breast Cancer, and Efron diabetes) were independently reproduced and reanalyzed directly from the published files, recovering post-publication estimands including log-rank comparison (χ² = 8.565, *P* = 0.0034), 1500-day restricted mean survival time, landmark survival, and subgroup standardized mean differences.

This work aligns directly with the *Journal of Biomedical Informatics* as a methodology journal in clinical research informatics and biomedical knowledge representation. It addresses a real-world biomedical research problem, introduces a formal, format-agnostic representation and validation method, demonstrates generalizability across five core clinical reporting object classes, and provides an explicit state-of-the-art comparison against FAIR repositories, RO-Crate research objects, embedded-data figures, and C2PA Content Credentials.

I explicitly bound the claims: Summary Codec/STUP verifies declared recoverability and post-signing semantic consistency, not pre-signing scientific truth or downstream clinical-decision impact; signing is demonstration-grade, naive image re-saves strip raster envelopes (detected as `PAYLOAD_MISSING`, never silent), and privacy-sensitive individual-level data remain governed by external repositories. Within those clearly defined boundaries, Summary Codec turns "data available on request" into an explicit, machine-testable property of biomedical research outputs. I look forward to your editorial assessment.

Sincerely,

Tatsuki Onishi
[Affiliation placeholder — to be inserted by author before submission]
[Email placeholder — to be inserted by author before submission]
