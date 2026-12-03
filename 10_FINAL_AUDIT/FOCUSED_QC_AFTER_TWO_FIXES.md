# Focused QC after final two manuscript fixes

Date: 2026-12-03. Scope: `09_SUBMISSION_PACKAGE_FINAL/MAIN_MANUSCRIPT_FINAL.md` and
`MAIN_MANUSCRIPT_FINAL.docx` only (package path `01_MANUSCRIPT/`). Baseline: wip master
`5a334471d` (= submission ZIP sha256 `88dee13a…d93bd8e9`).

## Changes made

1. Online Methods, *Statistical analysis*:
   `χ² = 8.565, *P* = 0.0034, 2 df-adjusted groups` → `χ² = 8.565, *P* = 0.0034`
   (first-choice wording; 8.565, 0.0034 and n = 686 unchanged).
2. Online Methods, *STUP recovery levels*:
   `L0, integrity of *V* and *P* only` → `L0, visual integrity only, with no scientific recovery payload`
   (L1–L4 definitions unchanged).

DOCX regenerated with the existing `build_final_docx.py` (same builder as baseline).

## Diff audit

- Markdown: 2 hunks, exactly the two changes above (one hard-wrapped line became two).
- DOCX paragraph text (76 → 76 paragraphs): 2 paragraphs differ (p30 L0 definition, p40 log-rank); no other textual change.
- Unexpected textual changes: 0.

PASS

## Log-rank statistical check

χ²: 8.565
df: 1 (two-group comparison; df = groups − 1)
P: `scipy.stats.chi2.sf(8.565, 1)` = 0.003427 → 0.0034 (for comparison, df = 2 would give 0.0138)
Final manuscript wording: `χ² = 8.565, P = 0.0034` — consistent with 1 d.f.

PASS

## L0 semantic consistency

Methods: "L0, visual integrity only, with no scientific recovery payload"
Results: "L0 declares visual integrity only."
Software/spec: `01_SPECIFICATION/RECOVERY_LEVELS.md` "L0 — Visual only. No recovery guarantee … no payload contract is asserted"; `summarycodec/signing.py` "A true L0 object carries no source data … visual-only L0 object".
Methods / Results / spec: consistent (visual-only, no scientific recovery payload, distinct from L1+).

Extended Data Table 1 (not edited; out of scope for this turn): L0 row still reads
"Confirm the visible file has not changed (integrity of V and P)" with mandatory content
"inputs, displayed, hashes, signature". This contradicts the corrected Methods, Results and the
implementation (it asserts P integrity and payload content at L0). Pre-existing, but the
instruction "do not create inconsistency with Extended Data Table 1" is not met.

FAIL (Extended Data Table 1 L0 row only)

## Figure/table citations

First-appearance order in main text: Fig. 1–6; Extended Data Fig. 1–3; Extended Data Table 1;
Supplementary Table 1–3. No uncited item, gap or reversal.

PASS

## References

Count: 26; numbering 1–26 unchanged; in-text citations 1–25 cited in first-appearance order;
Ref. 26 cited from Code availability "(ref. 26)"; one reference per DOCX paragraph (26 paragraphs).
External existence verification inherited from prior PASS.

PASS

## DOCX structural QC

OMML: 3 (baseline 3); 0 images/drawings
Markdown residue: literal `*` 0, `**` 0, backticks 0, raw LaTeX 0
Manual breaks: `<w:br>` 0; runs containing `\n`/`\r` 0
Character spacing: `charSpace` 0, `w:spacing w:val` 0
Hidden/white text: `w:vanish` 0, white colour 0; visible text colour 000000
Fonts: Times New Roman (Courier New for code spans, as in baseline)
Reference paragraphs: 26, one per reference

PASS

## Render QC

LibreOffice → PDF, all pages inspected: Pages: 10 (baseline 10). No clipping, overlap, orphan
heading, broken OMML, broken reference paragraphs, footer collision, blank page or overflow.

PASS

## Stale-string scan

Submission folders 01–05 (text files and DOCX text), 0 hits each: `101/101`, DOI placeholder
(`TO BE INSERTED`, `ZENODO DOI`), `9b65862e`, `cdf6483`, `2 df-adjusted groups`,
`integrity of *V* and *P*`, local absolute paths (`/home/ubuntu`, `/Users/`), `Kovacevic`,
`Ann. Statist`.
Hit: `integrity of V and P` ×1 in `03_EXTENDED_DATA/Extended_Data_Table_1_levels.md` (same issue as above).
Note: "Wisconsin Diagnostic Breast Cancer cytology set" remains in Results prose as the dataset
description; the corrected Ref. 16 title is unaffected.

FAIL (1 hit, Extended Data Table 1)

## Reused prior QC

Not rerun because the affected files are unchanged: hostile review; 20/20 adversarial tests;
113/113 pytest; wheel/sdist build; twine check; clean-wheel E2E; public clean-room reproduction;
hard-code audit; canonical number registry; figure numeric consistency; source-data numeric
consistency; benchmark regeneration; literature existence verification 1–26; GitHub release
validation; PyPI validation; Zenodo DOI resolution; cover-letter rendering.

## FINAL DECISION

REVISE

Remaining blocker: Extended Data Table 1 L0 row must be aligned with "visual integrity only, no
scientific recovery payload" (requires an explicit scope extension to edit Extended Data).
