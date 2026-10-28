# FINAL DOCUMENT INTEGRITY AUDIT (DOCX XML + render)

Regenerated `MAIN_MANUSCRIPT_FINAL.docx` and `COVER_LETTER_FINAL.docx` from
final markdown via `09_SUBMISSION_PACKAGE_FINAL/build_final_docx.py`.

## XML audit (word/document.xml)

| Check | MAIN | COVER |
|---|---|---|
| Real OMML equations (m:oMath) | 6 nodes — O=(V,P,M,C,Σ) ×2, SHA256(manifest_hash)‖SHA256(payload_hash) ×1 (counted incl. oMathPara wrappers) | none needed |
| Markdown residue (`**`, backticks, `$$`, LaTeX \commands) | 0 | 0 |
| Unicode-superscript citations | converted to font-based superscript | n/a |
| Hard line-wraps carried from md | joined paragraphs — none | none |
| Manual line-breaking / w:spacing char-tricks | none | none |
| Hidden text (w:vanish) | none | none |
| White font | none | none |
| Text boxes / floating layout | none | none |
| Tables | Table Grid, real w:tbl | none |
| Continuous line numbering | present | disabled (letter) |
| Page numbers | PAGE field | PAGE field |

## Render audit (LibreOffice → PDF, 9 pages)

- Equations render as math (italic variables, upright function names).
- No text overlap, clipping, orphaned captions or blank pages.
- References end mid-page 9; author contributions/competing interests present.
- Title matches canonical: "Summary Codec enables selectively recoverable and
  verifiable scientific figures and tables".
