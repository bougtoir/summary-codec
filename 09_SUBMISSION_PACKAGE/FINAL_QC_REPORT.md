# FINAL QC REPORT — Summary Codec submission package

## Scientific QC
- Every quantitative claim traces to a frozen artifact
  (CLAIM_EVIDENCE_FINAL.md, C1–C14): PASS.
- Central claim wording correct: "a format-independent recoverability
  standard in which each declared recovery level carries explicit,
  machine-verifiable scientific guarantees": PASS — verbatim in
  manuscript; compression/embedding framing absent.
- Threat-model boundary explicit (Fig. 6 + Results §8 + Discussion):
  PASS — pre-signing fabrication, fraud prevention, author
  non-disclosure excluded.
- Semantic-vs-cryptographic independence demonstrated and not
  conflated: PASS (15/15 SEMANTIC_MISMATCH + level-enforcement).
- Benchmark numbers in text corrected to frozen medians (svg 2 ms,
  png 70 ms, tiff 61 ms; verify 2–5 ms): PASS — earlier draft's
  approximations replaced.

## Statistical QC
- Frozen values used verbatim: χ²=8.565, P=0.0034; RMST 1108.0/1216.8;
  S(1000) 0.621/0.723; SMD 0.574/−0.057/0.034; n=686/569/442: PASS.
- Statistical context stated (two-sided log-rank, deterministic
  recomputation; no error bars where not applicable): PASS.
- No new statistics introduced outside frozen evidence: PASS.

## Figure QC
- 6 main figures, PNG ≥300 dpi + SVG sources, all ≤180 mm, sans-serif
  5–7 pt labels: PASS.
- All six cited in text in sequence ("Fig. 1a/b", "Fig. 2a–d",
  "Fig. 3", "Fig. 4a–c", "Fig. 5", "Fig. 6"): PASS.
- Legends: title + per-panel + statistics/n where applicable: PASS.
- Source data supplied per quantitative figure: PASS (SOURCE_DATA/).
- Extended Data: 4 items ≤10; no core novelty in ED: PASS.

## References QC
- 25 refs, numbered, order-of-appearance verified: PASS.
- Titles present (long-form rule): PASS. Self-citations: 0: PASS.
- Datasets cited with DOI/primary publication: PASS.

## Software QC
- Public repo `bougtoir/summary-codec`, MIT LICENSE, v0.1.0 release
  notes, CI (pytest + CLI smoke), pinned lockfile: PASS.
- Exact reproduce commands documented: PASS.
- Zenodo DOI: PENDING (flagged as mechanical to-do, not content gap).

## Submission-format QC
- docx builds clean: TNR, 12pt body / 10pt legends, black text, font-
  based superscript citations (30 sup runs), no markdown artifacts,
  continuous line numbering in manuscript, page numbers: PASS.
- Abstract 149 words unreferenced: PASS.
- Running head 39 chars; keywords: PASS.
- Cover letter 1 page-ish, "I" voice, required disclosures included:
  PASS.
- Affiliation block: intentionally blank (per convention).

## Known non-blocking notes
- Main text ≈1,790 words — well under the 3,000 limit; tight by design.
- URL-bearing refs (PROV-O, C2PA spec, eLife Labs) kept in list with
  identifiers — acceptable for standards; editor may request reformat.
- Reporting Summary form itself to be filled from Methods at submission.

## Verdict
Package is submission-ready pending the two mechanical to-dos
(Zenodo DOI, affiliation block). No scientific or evidentiary defects.
