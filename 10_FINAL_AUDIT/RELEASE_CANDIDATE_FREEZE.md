# RELEASE CANDIDATE FREEZE — Summary Codec v0.1.0

- Canonical software SHA: `606baf9dd1b29033f1a2b29d5407cf988c4386a3`
  (branch `devin/1793150800-summary-codec-final-audit`; = merge of #611
  c410c96be + #623 3e7b34c03 + post-merge fixes + audit corrections)
- Package version: summarycodec 0.1.0 (pyproject)
- Python: 3.10.12
- Tests: 113/113 pass on frozen tree
- Wheel E2E: all 10 CLI verbs across SVG/PNG/TIFF, L0–L4, 5 object classes — PASS
- Adversarial: 20/20 detected
- Canonical manuscript: `summary_codec/09_SUBMISSION_PACKAGE_FINAL/MAIN_MANUSCRIPT_FINAL.md` + `.docx`
- Public mirror: `bougtoir/summary-codec` (sync via `devin/1791325011-summary-codec`; stale at freeze time)
- Freeze timestamp: 2026-10-28 UTC

Post-freeze rule: any further change to `02_SOFTWARE`, `09_SUBMISSION_PACKAGE*`,
`03_PHASE1`, `04_PHASE2` requires re-running `build_canonical_numbers.py`,
pytest, the wheel E2E scripts, and a SHA refresh here.
