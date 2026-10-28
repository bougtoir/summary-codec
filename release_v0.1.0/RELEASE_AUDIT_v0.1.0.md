# RELEASE AUDIT v0.1.0 — repository/root identity

Date (UTC): 2026-10-06. Branch: `devin/1791333727-summary-codec-submission`.

## Commands run (verbatim)

```
pwd                          → /home/ubuntu/repos/wip/summary_codec
git rev-parse --show-toplevel → /home/ubuntu/repos/wip
git status                   → clean (all committed)
git branch --show-current    → devin/1791333727-summary-codec-submission
git rev-parse HEAD           → cdf64838d1856aa06a81906b6734bbaa86a25d81
```

## Confirmations

- Project root is `summary_codec/` inside the `wip` monorepo; this is
  the Summary Codec working tree. PASS
- Survival Comb: not present in `wip`; zero files touched. PASS
- Prediction Comb: not present in `wip`; zero files touched. PASS
- `git status` clean before this audit's own additions; no unrelated
  generated artifacts staged. PASS
- Frozen evidence unchanged: no file under `03_PHASE1/`, `04_PHASE2/`,
  `02_SOFTWARE/tests/` or `07_REPRODUCIBILITY_BUNDLE/` modified by
  this pass (release docs and README/metadata only; the sole
  manuscript-side change is the cover-letter recovery-wording fix,
  recorded in `09_SUBMISSION_PACKAGE_FINAL/FINAL_MICRO_CHANGELOG.md`).
  PASS
- `git tag -l` shows no `v0.1.0` tag yet (unrelated historical tags
  only). Tag command documented in
  `ZENODO_GITHUB_RELEASE_CHECKLIST.md`, not executed remotely. PASS

## Release identity

- Software/method: **Summary Codec**
- Protocol layer: **STUP — Scientific Traceability and Usability
  Protocol**
- Version: `0.1.0` (package) / tag `v0.1.0`
- Release commit: `cdf64838d1856aa06a81906b6734bbaa86a25d81`
- License: MIT
- Manuscript target: Nature Methods (under preparation/submission;
  no acceptance claimed)
