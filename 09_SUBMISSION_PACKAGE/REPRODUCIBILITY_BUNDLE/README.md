# REPRODUCIBILITY BUNDLE — Summary Codec (frozen)

Everything needed to re-derive every number in the manuscript. Evidence
is frozen (see `08_GATE3/PHASE1_2_EVIDENCE_FREEZE.md`); commits do not
alter results.

## Frozen evidence statement
All reported numbers were produced by the pipelines listed below and
recorded at freeze time; the manuscript quotes them verbatim. Any
re-run must reproduce them exactly; divergence means environment
drift or tampering, not updated results.

## Gate scores
- Gate 1: **GO** — `03_PHASE1/GATE1_SUMMARY_CODEC_TECHNICAL_FEASIBILITY.md`
- Gate 2: **29/32** — `04_PHASE2/GATE2_NATURE_METHODS_READINESS.md`
- Gate 3: initial **30/40** REVISE → revised **35/40** GO TO SUBMISSION
  PACKAGE — `08_GATE3/GATE3_..._READINESS.md` + `..._REVISED.md`
  (initial scorecard preserved, not overwritten)

## E2E results (frozen, T1–T7)
| test | scope | frozen result |
|---|---|---|
| T1 | clean-venv install, pinned requirements | PASS |
| T2 | encode→verify, 4 objects × L1–L4 × 3 formats (plus 84-cell object-class matrix) | 48/48 VALID; 84/84 VALID |
| T3 | 8 manipulation conditions, 168 containers | VALID 42, PAYLOAD_MISSING 56, PARTIALLY_VERIFIABLE 55, CORRUPT 15; zero silent VALID |
| T4 | independent reproduction, 24 biomedical objects | 24/24 VALID + reproduced + reanalysis_ok |
| T5 | regression suite | 113/113 pass |
| T6 | insider re-sign forgery | 15/15 SEMANTIC_MISMATCH |
| T7 | forged level claims | 12/12 LEVEL_NOT_SATISFIED |

Evidence files: `03_PHASE1/E2E_TEST_RESULTS.md`, `object_class_tests/results.csv`,
`corruption_tests/results.csv`, `adversarial/adversarial_results.csv`,
`semantic_validation/results.csv`, `benchmarks/{performance,negative_controls}.csv`,
`04_PHASE2/{manipulation_tests/manipulation_results.csv, independent_reproduction/reproduction_results.csv, reanalysis_demo/reanalysis_results.json, manifests/objects_index.csv}`.

## Dataset manifests
`04_PHASE2/datasets/manifests/` — acquisition ledger: source URL,
identifier/version, UTC timestamp, SHA-256, size, license for
gbsg2.csv (n=686), wdbc.csv (n=569), diabetes.csv (n=442).

## Environment
- Python ≥3.10; `02_SOFTWARE/requirements.txt` (pinned); editable
  install of `02_SOFTWARE`.
- Lockfile copy: `requirements.txt` *is* the lockfile (exact versions).

## Exact commands
```bash
pip install -r 02_SOFTWARE/requirements.txt -e 02_SOFTWARE
pytest 02_SOFTWARE/tests -q                                   # 101 pass
python3 03_PHASE1/run_phase1.py                               # object-class + format + corruption + benchmarks
python3 03_PHASE1/adversarial/run_adversarial.py              # T6/T7
python3 04_PHASE2/independent_reproduction/reproduce.py       # T4
summarycodec verify 04_PHASE2/biomedical_objects/gbsg2_km_horth.png
summarycodec reanalyze 04_PHASE2/biomedical_objects/gbsg2_km_horth.svg
```

## Versions & release
summarycodec v0.1.0, MIT license (`02_SOFTWARE/LICENSE`),
`02_SOFTWARE/RELEASE_NOTES_v0.1.0.md`; CI: pytest + CLI smoke on clean
checkout (`summary_codec/.github/workflows/ci.yml` in the public repo).

## Verification instructions for a reader
1. install per above; 2. `summarycodec inspect <object>` to read the
manifest; 3. `summarycodec verify <object>` for the full contract;
4. `summarycodec decode <object>` to extract the payload;
5. `summarycodec reanalyze <object>` to run the declared secondary
queries. Expected outputs are the frozen statuses/numbers above.

Excluded: development clutter, scratch pipelines, prior-project
references. Only frozen-evidence-producing code is listed.
