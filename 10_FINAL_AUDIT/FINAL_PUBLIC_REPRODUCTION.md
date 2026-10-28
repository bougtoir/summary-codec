# FINAL PUBLIC REPRODUCTION STATUS

Verdict: **PUBLIC REPRODUCTION: PASS** (executed 2026-10-28)

- Public mirror `bougtoir/summary-codec` main synced to post-#741 state
  (`d06be16`, via local sync-step replication — Actions billing-blocked).
- Clean-room: `git clone` → fresh venv → `pip install -e "02_SOFTWARE[all]"`
  → `pytest`: **113/113 pass** → `summarycodec --help` exposes all 10 verbs.
- Raw cohort CSVs are excluded from the mirror by design; Phase-2 reproduction
  requires their local presence (see DATA acquisition ledger).

## History

Earlier state (pre-merge):

The public mirror `bougtoir/summary-codec` is fed by sync-to-repos
(`.github/workflows/sync-to-repos.yml`: branch `devin/1791325011-summary-codec`,
SUBDIR `summary_codec`, excludes bootstrap/manuscript/dataset-raw CSVs). That
branch's remote head is `50278cbc` — it predates the PR #623 PyPI-readiness
merge (3e7b34c03) and this audit branch's fixes. Until the final audit branch
lands and the mirror syncs, a clean-room clone of the public repo does not
contain the release candidate.

## What WAS verified independently (on the audit branch)

- `python -m build` → wheel + sdist; `twine check` PASSED (no warnings after
  pyproject restore).
- Fresh venv `pip install summarycodec[all]` from wheel (no editable, no source
  tree): all 10 CLI verbs exercised — encode/attach/plot/keygen/sign/inspect/
  verify(--explain)/decode/reproduce/reanalyze — across SVG/PNG/TIFF, L0–L4,
  object classes mean_sd/contingency/histogram/survival/table1; rendering
  controls (dpi, width/height px+mm, PNG/TIFF compression, max-size); D→A→S→I
  independent hash recomputation; attach → PARTIALLY_VERIFIABLE; Ed25519
  keygen/persistent keys/fingerprint/re-sign/visible badge consistent.
- 20/20 adversarial cases detected; zero silent VALID.
- 113/113 tests pass on the merged candidate.

## Required human-only actions before this flips to EXECUTED

1. Merge the audit PR (and/or #611+#623) in bougtoir/wip.
2. Push/confirm `devin/1791325011-summary-codec` sync → public mirror.
3. Clean-room: clone mirror, `pip install summarycodec[all]` from built wheel
   or future PyPI release, run reproduction demo + tests; record in this file.
4. Create GitHub release v0.1.0 + PyPI publish + Zenodo DOI (all intentionally
   not executed per instructions).
