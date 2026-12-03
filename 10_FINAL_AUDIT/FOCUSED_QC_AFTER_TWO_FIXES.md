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
3. Scope extension approved by the author after the first QC pass returned REVISE:
   `Extended Data Table 1` (`09_SUBMISSION_PACKAGE/EXTENDED_DATA/Extended_Data_Table_1_levels.md`,
   package `03_EXTENDED_DATA/`), L0 and L1 rows only, aligned with the implementation:
   - L0 guarantee `(integrity of V and P)` → `(visual integrity only; no scientific recovery payload)`;
     mandatory content `inputs, displayed, hashes, signature` → `visible-file hash, manifest hash chain, signature`.
   - L1 mandatory content `+ recoverable displayed map` → `+ inputs, displayed (recoverable displayed map)`
     (the table is cumulative, so inputs/displayed move from L0 to L1).
   Implementation basis: `core/codec.py` `build_payload` (rank 0 → `payload_scope: "none"`, no
   `inputs`/`displayed`/`analysis_results`), `_mandatory_checks` (rank 0 →
   `envelope_present, hash_chain, signature, visible_hash`; rank ≥ 1 adds displayed/semantic checks),
   `validators/__init__.py` (`visual_only_contract`: "L0 carries no scientific recovery payload").

DOCX regenerated with the existing `build_final_docx.py` (same builder as baseline).

## Diff audit

- Markdown: 2 hunks, exactly the two changes above (one hard-wrapped line became two).
- DOCX paragraph text (76 → 76 paragraphs): 2 paragraphs differ (p30 L0 definition, p40 log-rank); no other textual change.
- Extended Data Table 1: 2 rows differ (L0, L1), exactly change 3; L2–L4 rows and notes unchanged.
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
Extended Data Table 1: "visual integrity only; no scientific recovery payload"; mandatory content
visible-file hash, manifest hash chain, signature; inputs/displayed first required at L1.
Methods / Results / spec / Extended Data Table 1: consistent (visual-only, no scientific recovery
payload, distinct from L1+).

First pass: FAIL (Extended Data Table 1 L0 row still read "integrity of V and P" with payload
content). After change 3: PASS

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
First pass: 1 hit for `integrity of V and P` in `03_EXTENDED_DATA/Extended_Data_Table_1_levels.md`;
after change 3: 0 hits.
Note: "Wisconsin Diagnostic Breast Cancer cytology set" remains in Results prose as the dataset
description; the corrected Ref. 16 title is unaffected.

PASS

## Reused prior QC

Not rerun because the affected files are unchanged: hostile review; 20/20 adversarial tests;
113/113 pytest; wheel/sdist build; twine check; clean-wheel E2E; public clean-room reproduction;
hard-code audit; canonical number registry; figure numeric consistency; source-data numeric
consistency; benchmark regeneration; literature existence verification 1–26; GitHub release
validation; PyPI validation; Zenodo DOI resolution; cover-letter rendering.

## FINAL DECISION

READY FOR HUMAN PORTAL WORK
