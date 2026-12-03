# PRE-ZENODO QC — v0.1.0

Date (UTC): 2026-10-06.

| # | Check | Result |
|---|-------|--------|
| 1 | Project identity correct (Summary Codec software; STUP = protocol layer; v0.1.0; MIT; NM target) | PASS |
| 2 | Version consistent (`0.1.0` in pyproject/`__version__`/CITATION.cff/.zenodo.json/codemeta; `v0.1.0` tag/release form) | PASS |
| 3 | License valid (MIT file present; pyproject `license` field added; README names MIT) | PASS |
| 4 | README accurate (18-section structure; every CLI command verified against argparse — encode/inspect/verify/decode/reanalyze; no untested commands) | PASS |
| 5 | CITATION.cff valid (CFF 1.2.0, type software, YAML parses; no DOI field) | PASS |
| 6 | Zenodo metadata valid (`.zenodo.json` parses; no invented IDs/communities/status) | PASS |
| 7 | Release notes accurate (all counts match frozen evidence) | PASS |
| 8 | No fake DOI (literal placeholder only; no record ID/badge/concept DOI) | PASS |
| 9 | No secrets/private keys (scan clean; only in-memory demo keypairs — see RELEASE_SECURITY_CHECK) | PASS |
| 10 | Tests still pass — 113/113 pytest (re-run in a clean venv on public main `36f901b`, 2026-12-03) | PASS |
| 11 | CLI smoke passes (`summarycodec --help` in clean venv; editable install verified) | PASS |
| 12 | Frozen evidence unchanged (no Phase-1/2/test/bundle files touched) | PASS |
| 13 | STUP terminology consistent (STUP = protocol layer everywhere; not the software name) | PASS |
| 14 | No C2PA overclaim ("no completed C2PA integration" stated; complementarity only) | PASS |
| 15 | No fraud-detection overclaim (threat-model boundary stated in README, Zenodo description, release notes) | PASS |
| 16 | Archive suitable for public release (no secrets, no venv/cache, raw data excluded from public sync per EXCLUDE_MAP) | PASS |

## Final decision: **READY FOR GITHUB RELEASE + ZENODO**

Human-side remainder is listed in `ZENODO_GITHUB_RELEASE_CHECKLIST.md`
(mirror merge, tag, GitHub release, Zenodo toggle, DOI minting and the
insertion pass).
