# OVERCLAIM AUDIT

Purpose: verify the manuscript, cover letter, abstract and figures do
NOT assert any of the following; each is checked against the final text.

| # | Forbidden claim | Status in package | Notes |
|---|------------------|-------------------|-------|
| 1 | "detects all fraud / prevents fraud" | ABSENT | Threat model excludes fraud prevention; Fig. 6 lists it outside the boundary |
| 2 | "detects pre-signing fabrication" | ABSENT | Explicitly listed OUTSIDE the model (Fig. 6, Results §8, Discussion) |
| 3 | "signatures prove the result is true" | ABSENT | Text states signature proves key possession + integrity, "never scientific truth" |
| 4 | "metadata always survives the publishing pipeline" | ABSENT — opposite stated | Naive re-save stripping disclosed as honest limitation (PAYLOAD_MISSING) |
| 5 | "raw-data recovery is always desirable" | ABSENT | Fig. 2 caption + Results state higher level "is not always the right choice" |
| 6 | "replaces repositories / FAIR / C2PA" | ABSENT — opposite stated | Manuscript: "complements rather than replaces repositories, FAIR principles or C2PA" |
| 7 | "increases citations / impact" | ABSENT | No citation-impact claim anywhere |
| 8 | "all object types supported" | ABSENT | Scope stated as 5 object classes with a defined extension interface |
| 9 | "C2PA integration completed" | ABSENT | Wording is "boundary and interoperability path defined" |
| 10 | "novel embedding technique" | ABSENT | Paper explicitly disclaims: "does not introduce data embedding" |
| 11 | "semantic check = ground truth" | ABSENT | Manuscript: detects inconsistency between V and P, not truth |
| 12 | Unqualified "first" claim | HEDGED | Cover letter uses "I believe"; manuscript does not assert priority |
| 13 | Hardcoded numbers not traceable to frozen results | CLEAR | Every reported number maps to a frozen artifact (see CLAIM_EVIDENCE_FINAL) |
| 14 | Clinically actionable claims from GBSG2 reanalysis | ABSENT | Reanalysis framed as demonstration of reuse, not as a clinical finding |

Method: full-text scan of MAIN_MANUSCRIPT.md, COVER_LETTER.md,
TITLE_ABSTRACT_KEYWORDS.md, FIGURE_LEGENDS.md + manual read-through.
Result: **PASS — no forbidden claims present; two hedges documented
(C12, C13 above).**
