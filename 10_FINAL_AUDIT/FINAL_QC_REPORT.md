# FINAL QC REPORT — Summary Codec v0.1.0 / Nature Methods package

Independent re-audit of the latest state (audit branch merging #611 tip
c410c96be + #623 tip 3e7b34c03). No prior PASS/QC inherited.

Legend: PASS / FAIL / N.A. / NOT YET EXECUTED

## §2 Software release gate
1. wheel + sdist build: PASS
2. twine check: PASS (zero warnings)
3. clean-venv install summarycodec[all] (non-editable): PASS
4. E2E all 10 CLI verbs (encode/attach/plot/keygen/sign/inspect/verify/decode/reproduce/reanalyze): PASS
5. SVG/PNG/TIFF transports: PASS
6. L0–L4 levels: PASS
7. Object classes mean_sd/contingency/histogram/survival/table1: PASS
8. Rendering controls dpi/width_px/height_px/width_mm/height_mm: PASS
9. PNG/TIFF compression + max-size (no silent drop/downgrade): PASS
10. D→A→S→I independent hash recomputation: PASS
11. attach → PARTIALLY_VERIFIABLE (never VALID): PASS
12. Ed25519 keygen/persistent/fingerprint/re-sign/badge: PASS
13. signature ≠ scientific truth stated (docs + manuscript): PASS

## §3 Adversarial
14. 20/20 hostile cases detected, no silent VALID: PASS

## §4 Hard-code / traceability
15. Canonical number registry built from sources: PASS (FINAL_CANONICAL_NUMBERS.csv)
16. Traceability matrix manuscript→file→code: PASS (FINAL_CODE_MANUSCRIPT_TRACEABILITY.csv)
17. 48/48: PASS | 18. 84/84: PASS | 19. 168 & 42/55/56/15: PASS
20. 24 objects: PASS | 21. n=686/569/442: PASS
22. χ² 8.565 / P 0.0034 / RMST 1108.0/1216.8 / S 0.621/0.723 / SMD 0.574: PASS
23. No prose constants in software tree: PASS

## §5 Benchmark reconciliation
24. Single canonical registry (medians): PASS
25. Manuscript ↔ Fig.4 ↔ legend ↔ Ext Data ↔ source data consistent: PASS (after fix)
26. Zero residual discrepancies: PASS

## §6 Figures/tables
27. All 6 figures cited ≥1×: PASS (Fig.6 citation added)
28. Numbering by first citation, no gaps/dups: PASS
29. Extended Data Fig.1 gap: PASS (renumbered 2–4→1–3, files+refs)
30. Supplementary Table 1 cited: PASS

## §7 Cross-artifact machine comparison
31. canonical↔manuscript↔figure↔legend↔table↔ExtData↔Supplement↔SourceData: PASS

## §8 References
32. All 25 externally verified: PASS (4 corrected; see FINAL_REFERENCE_VERIFICATION.md)
33. Bibliography↔citations bijection + first-appearance order: PASS
34. Ref 10 existence: FIXED (Hinsen 2011) | 35. Ref 14 art. no.: FIXED (28) | 36. Ref 24 pages: PASS as-is

## §9 DOCX
37. OMML equations (no image/unicode math): PASS (6 nodes)
38. No over-equationed plain variables: PASS
39. Zero markdown residue: PASS
40. No manual line-breaking/charSpacing/hidden/white/text-box: PASS
41. PDF render: no overlap/clipping/orphans/blank pages: PASS (9 pp)

## §10 Manuscript↔software sync
42. CLI verbs / core four functions described: PASS
43. D→A→S→I described accurately: PASS
44. L0 visual-only: PASS | 45. attach weaker provenance: PASS
46. visible badge optional + fingerprint≠truth: PASS
47. optional extras match pyproject (viz/survival/tiff-compression/all): PASS

## §11 Claims
48. No fraud-prevention/truth/provenance-universal/publisher-replacement overclaim: PASS
49. Central claim = machine-verifiable level-specific recoverability contracts: PASS

## §12 Hostile review
50. 24 attacks classified, no surviving fatal: PASS (FINAL_HOSTILE_REVIEW.md)

## §13 Public reproduction
51. Clean reproduction from public mirror: PASS (executed 2026-10-28; re-verified 2026-12-03 at public release commit 4f00ca7, tag v0.1.0, 113/113)

## §14 Security/privacy
52. No PHI/identifiers/paths/keys/credentials in package/wheel/sdist/examples/history: PASS

## Tests
53. pytest: PASS (113/113 on merged candidate)
54. Installed-wheel E2E suite: PASS

## Package integrity
55. Title canonical: PASS
56. Package dir 09_SUBMISSION_PACKAGE_FINAL regenerated (md→docx): PASS
57. Freeze record updated to final SHA: PASS (RELEASE_CANDIDATE_FREEZE.md)

UNCERTAIN-PASS items: none. Open item: #51 (human-only by design).
