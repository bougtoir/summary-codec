# Summary Codec enables selectively recoverable and verifiable scientific figures and tables

**Abstract** Scientific figures and tables usually terminate their own reusability:
the numbers are visible, but nothing inside the object proves what can
be recovered, reproduced or reanalyzed. We present Summary Codec, a
recoverability standard in which each published object declares a
recovery level (L0–L4) enforced by a machine-verifiable contract
binding the visible result, payload, analysis semantics, provenance and
integrity. Across five object classes and three formats, 84/84 encodings
verified as valid; all 168 manipulated containers were correctly
classified without silent acceptance; 113/113 tests passed. Insider
forgeries that pass every cryptographic check are rejected as semantic
mismatches (15/15), and forged level claims are rejected (12/12). From
published objects alone, 24/24 biomedical results were independently
reproduced and reanalyzed.

Scientific methods keep evolving after publication, but the result
objects that publication leaves behind — the figures and tables — tend
to become computationally terminal: visible, but not recoverable. A
reader who wants a later survival estimand from a published
Kaplan–Meier curve, new classification metrics from a published
binary-result object, recomputed balance statistics from Table 1, or
simply a check that a visible result is still consistent with its
associated scientific payload has no standard way to get one.
Mounting evidence that published results are difficult to
reproduce¹⁻³ has driven a generation of standards work — formal
definitions of reproducible research⁴, the FAIR principles⁵, research
compendia⁶, research objects and RO-Crate packaging⁷,⁸, FAIR Digital
Objects⁹, executable papers¹⁰,¹¹ and semantic or machine-readable
publishing proposals¹²⁻¹⁴ — alongside more mundane machinery:
supplementary data files, repositories, machine-readable figures,
embedded data and provenance standards. These approaches address complementary parts of preservation,
packaging, execution and provenance, but they do not by themselves
define a standardized, level-specific contract for what must remain
recoverable from an individual published result object — nor do they
make such a declaration independently testable.

We describe Summary Codec, a recoverability ecosystem that implements
the **Scientific Traceability and Usability Protocol (STUP)**, a
protocol layer that links each declared recoverability level (L0–L4)
to a mandatory, machine-verifiable validation contract. Under STUP,
an author's declared level becomes a contract binding the visible
object, its recoverable payload, the analysis semantics that produced
it, its provenance and its integrity: a declared recovery level maps
to a mandatory STUP validation contract, which yields an
independently verifiable status. Data embedding is not the novelty
here — a file can contain data without guaranteeing what can be
recovered, and a signed file can be authentic without being
scientifically consistent. STUP defines the level-aware scientific
contract: each recoverability claim carries explicit requirements
verified against the visible result, payload, analysis semantics and
provenance record. We validate the architecture across five object
classes — group means, 2×2 contingency tables, histograms,
Kaplan–Meier curves and composite baseline-characteristic tables —
in three formats (SVG, PNG and TIFF), with 84/84 synthetic encodings
verified, 168 manipulated containers correctly classified without a
single silent acceptance, and a demonstration on three public
biomedical cohorts in which all 24 published objects were
independently reproduced and reanalyzed on a clean machine.

## Results

### Summary Codec binds a STUP recovery contract to a published object

Summary Codec represents a published figure or table as a scientific
object $$O = (V, P, M, C, \Sigma)$$: the visible representation *V* that
a reader sees; the payload *P*, a canonical-JSON description of inputs,
displayed values and analysis results; the manifest *M* declaring the
object class, recovery level, hashes and provenance; the validation
contract *C*, the mandatory per-level STUP check suite; and an Ed25519
signature Σ over the joint hash of manifest and payload (Fig. 1a). The
envelope {manifest, payload, signature} is carried by a thin transport
adapter inside an existing file structure — an SVG `<metadata>`
element, a private PNG ancillary chunk, or a TIFF private tag — so the
visible object is not altered: for raster formats the decoded pixel
array is byte-identical before and after encoding (Fig. 1b).

The central abstraction of STUP is the declared **recoverability
level** (Fig. 2a). L0 declares visual integrity only. L1 guarantees
that the displayed result is recoverable from the payload. L2
additionally guarantees that the published analysis can be re-executed
from the payload and yields the declared results. L3 adds a
prespecified family of secondary-analysis queries that must actually
run on the payload. L4 guarantees canonical dataset recovery: the
embedded inputs reconstruct byte-identically and reproduce the entire
analysis chain. Each level maps to its own STUP validation contract,
and a level is defined not by what data it contains but by *what a
verifier may do with it* — higher levels strictly contain lower
levels, and a higher level is not always the right choice (Extended
Data Table 1; Methods).

### STUP rejects unsupported recoverability-level claims

A level claim has no force if nothing checks it. We therefore treated
STUP's level contracts as adversarial targets (Fig. 2b–d). Validly
signed objects were forged to declare levels they could not satisfy:
an L3 declaration with the secondary-query data stripped, an L3
declaration naming a query outside the prespecified family, and L4
declarations with a missing or incorrect canonical-dataset hash. STUP
rejected all 12 forged containers — across SVG, PNG and TIFF — with
the status `LEVEL_NOT_SATISFIED`, each naming the specific failed
contract check, and none returned `VALID`. The encode path likewise
refuses unprovable claims: an object cannot be written at L3 unless
its prespecified query family is declared and executable. Level
membership is thus an enforced property of the object, not a label.

### STUP detects semantic mismatch after valid re-signing

The status taxonomy separates four notions that are easy to conflate:
cryptographic validity (hashes and signature intact), semantic validity
(the recomputed visible result matches the stored one under the object
class's equivalence rule), recovery-level validity (the declared
contract is satisfiable) and scientific truth (out of scope for any
file format). The headline demonstration is an insider forgery: we
edited a displayed value inside a valid object, recomputed both
hashes, substituted a fresh attacker key and re-signed the envelope,
so that every cryptographic check passed (Fig. 3). STUP's semantic
validator recomputed the visible result from the payload, detected the
discrepancy and returned `SEMANTIC_MISMATCH` — even though the
manipulated object had been rehashed and validly re-signed,
demonstrating that cryptographic validity and scientific semantic
validity are distinct. This held for all 15 forged objects across
formats — three synthetic encodings and twelve real biomedical
objects — while a byte-edited payload without re-signing was caught
earlier as `SIGNATURE_INVALID`. Neither check alone suffices; the
contract requires both.

### One architecture operates across SVG, PNG and TIFF

A single core implements the STUP layer — levels, manifest, contract,
hashing, provenance and semantic validation — while format adapters
handle transport only: detection, embed/extract and definition of the
visible byte stream (Fig. 4a). Encoding the same logical objects
through all three adapters yielded identical displayed-value maps:
48/48 fresh command-line encodes (four object classes × L1–L4 × three
formats) and all 84/84 encodings of the seven-dataset synthetic matrix
verified as `VALID` (Supplementary Table 1). Verification of the same
Kaplan–Meier object returned bit-identical secondary-analysis results
whether the object was carried as SVG, PNG or TIFF (Fig. 4b). Encode
times are dominated by figure rasterization (median 2 ms SVG, 70 ms
PNG, 61 ms TIFF); decode is <1 ms and verify 2–5 ms (Extended Data
Fig. 1).

### Post-signing stress tests: no silent acceptance

The frozen end-to-end suite (Methods) treats the 168 manipulated
containers as post-signing object/payload integrity and provenance
stress tests: clean-environment installation, encode/verify
round-trips, manipulation classification, independent reproduction and
the regression suite. All 113 unit, release-feature and adversarial tests pass. Across
eight post-signing conditions — native, copied, re-saved,
metadata-stripped, payload-swapped, visibly altered, format-converted
and corrupted — every object was either accepted correctly (42 valid
native/copied) or rejected with a status naming the failure class
(Fig. 4c, Supplementary Table 2): envelope loss from stripping or
format conversion produced `PAYLOAD_MISSING` (56), visible alteration,
swapped payloads, partial corruption or resave remnants produced
`PARTIALLY_VERIFIABLE` (55), and structurally damaged files produced
`CORRUPT` (15). No tested manipulation produced a silent `VALID`. One
honest limitation is deliberately disclosed rather than hidden: naive
editor re-saves drop PNG ancillary chunks and TIFF private tags,
degrading a valid object to `PAYLOAD_MISSING` — a detected failure,
shared with all embedded credential systems including C2PA manifests,
but a real constraint (Extended Data Fig. 2).

### Recovery contracts stay usable outside the authoring environment

We exercised the independent-reader path — install, inspect, verify,
decode, reproduce, reanalyze — on 24 objects built from three frozen
public cohorts: the GBSG2 breast-cancer trial cohort (n = 686)¹⁵, the
Wisconsin Diagnostic Breast Cancer cytology set (n = 569)¹⁶ and the
Efron diabetes cohort (n = 442)¹⁷, covering survival curves, Table 1,
2×2 tables, group means and histograms at L4. All 24 objects verified
as `VALID`, all 24 reproduced their analysis results, and all 24
answered their prespecified secondary queries on a clean machine
(Supplementary Table 3): evidence that STUP-defined recovery contracts
remain usable outside the authoring environment.

### Post-publication secondary reuse

The GBSG2 Kaplan–Meier object demonstrates the central value
proposition. From the published figure file alone — no author contact,
no external dataset — a reader executed queries that were not required
to draw the figure: the log-rank comparison of hormone-treated versus
untreated patients (χ² = 8.565, *P* = 0.0034), the 1500-day restricted
mean survival time (1108.0 d untreated vs 1216.8 d treated),
landmark survival at 1000 d (0.621 vs 0.723), and subgroup
standardized mean differences from the Table 1 object (age SMD = 0.574)
(Fig. 5). Identical queries returned identical values across all three
containers of the same object. Under STUP L3/L4, publication does not
terminate computational reuse.

### Provenance, the C2PA boundary and limitations

The manifest carries an ordered provenance chain and an Ed25519
signature binding the author key to the object content. This is
deliberately orthogonal to provenance infrastructure: PROV-style
vocabularies¹⁸ and C2PA/Content Credentials¹⁹ record authorship and
edit history — *what happened to this file* — while STUP's contract
records *what can be recomputed from it and whether that is still
true*; the two layers can be composed, e.g. by carrying the codec
envelope as a C2PA assertion or binding `object_hash` to a C2PA
ingredient (Extended Data Fig. 3). Signing is demonstration-grade: the
public key travels inside the object and proves key possession and
integrity, not institutional identity and never scientific truth;
production deployment would bind the codec to publisher/institutional
key infrastructure or a C2PA identity layer (a design note accompanies
the software). Fabrication pre-dating signing, fraud prevention in
general, and recovery of data the author chose not to expose are
outside the claimed threat model (Fig. 6).

## Discussion

Summary Codec provides the container and the implementation; STUP
provides the scientific contract — and the distinction matters. A file
can contain data without guaranteeing what can be recovered; a signed
file can be authentic without being scientifically consistent. STUP
adds the declared, testable semantic layer between those two facts:
each recoverability claim maps to a mandatory contract and an
independently verifiable status, reframing the unit of reproducible
publishing from the paper or the repository to the individual figure
or table — the long-standing vision of verifiable computational
results²⁰, while staying outside fabrication screening:
image-integrity detection²¹,²² is a complementary, orthogonal
defense. Scientific results should not become computationally
terminal at publication.

The critical limitation deserves equal prominence: STUP can expose
inconsistency with a declared post-signing contract, but it cannot
establish that the source data were truthful before signing. It makes
declared recoverability and post-signing consistency independently
testable — nothing more, and nothing less.

Deployment fits existing workflows. A journal or author encodes the
published object at acceptance or preprint posting; readers verify and
reanalyze with a single command; the decoded payload can be deposited
in a repository as a durable companion, so Summary Codec complements
rather than replaces repositories, FAIR principles or C2PA. The honest
limitation — envelope stripping by naive re-saving — applies equally
to all embedded credentials and is a property of the publishing
pipeline, detectable rather than silent.

Current scope is bounded: five declarative object classes cover the
dominant quantitative objects in biomedical literature, but new
classes implement a defined interface (analysis, displayed mapping,
query family, canonical dataset, equivalence rule); payloads are
public by design, so sensitive data are out of scope rather than
encrypted; and adoption requires author or publisher participation.
None of this limits the central claim: a published result can now
carry a *testable* guarantee about its own computational reuse —
turning "the data are available on request" into a property a machine
can verify.

## Online Methods

**Object model.** Each object is $$O = (V, P, M, C, \Sigma)$$. *V* is the
visible representation (vector markup or decoded pixel array). *P* is a
canonical-JSON payload (`json.dumps`, sorted keys, minimal separators)
containing `inputs`, `displayed` (the exact rendered values), and, per
level, `analysis_results`, `secondary_queries` and `canonical_sha256`.
*M* is the manifest (schema v1): object id, class, declared level,
`payload_hash`, `visible_hash`, `manifest_hash`, codec version, schema
version, provenance events and, at L4, the canonical-dataset contract.
Σ is an Ed25519 signature over
$$\mathrm{SHA256}(\mathit{manifest\_hash})\,\|\,\mathrm{SHA256}(\mathit{payload\_hash})$$,
implemented with the
`cryptography` library. `visible_hash` binds the visible object: for SVG,
the document minus the codec `<metadata>` block; for PNG/TIFF, the
decoded RGB pixel array.

**Derivation chain.** For objects generated by the codec, verification
follows the recorded D→A→S→I chain — canonical/recovered data (D),
analysis (A), scientific semantic scene (S) and rendered image (I) —
with independent hashes at each stage: `canonical_sha256` (D),
`scientific_semantic_hash` (S) and `rendered_image_hash` (I). A
rendering-only change (e.g. DPI) alters `rendered_image_hash` but
leaves `scientific_semantic_hash` unchanged, so semantic identity and
pixel identity are distinguished rather than conflated.

**STUP recovery levels.** The Scientific Traceability and Usability
Protocol (STUP) defines the contract layer within Summary Codec: L0,
visual integrity only, with no scientific recovery payload; L1,
displayed values recoverable; L2,
`analyze()` re-execution on `inputs` equals stored `analysis_results`;
L3, the object's prespecified secondary-query family is present in the
payload and executable; L4, `canonical_dataset()` hashes to
`canonical_sha256`, proving byte-identical dataset recovery. Each level
maps to a mandatory STUP validation contract; levels are strictly
cumulative, and encoding refuses a level whose mandatory payload
content is absent.

**Validation engine.** `summarycodec verify` runs nine ordered checks:
format detection, envelope presence, envelope parse, declared-level
validity, `payload_hash`, `visible_hash`, `manifest_hash`, signature plus
public-key match, then semantic and STUP level-contract checks.
Statuses are `VALID`, `PAYLOAD_MISSING`, `SIGNATURE_INVALID`,
`SEMANTIC_MISMATCH`, `PARTIALLY_VERIFIABLE`, `LEVEL_NOT_SATISFIED`,
`CORRUPT`, `FORMAT_UNSUPPORTED`, `INVALID`. Any hash mismatch returns
`SIGNATURE_INVALID` before the signature itself is evaluated.

**Signing and visible badge.** `summarycodec keygen` creates a
persistent Ed25519 keypair; `sign` re-signs an existing object and
updates a short public-key fingerprint. An optional visible badge
prints that fingerprint on the figure itself; it is re-rendered on
re-sign so no stale fingerprint remains. The fingerprint attests key
possession only — it does not establish institutional identity and
never scientific truth.

**External attach.** `summarycodec attach` binds a payload, manifest
and signature to a pre-existing external figure. Cryptographic
integrity, payload recoverability and semantic recomputation still
verify, but the D→A→S→I derivation cannot be proven for a figure the
codec did not render, so attach objects are reported as
`PARTIALLY_VERIFIABLE`, never `VALID`.

**Semantic validators.** Each object class defines an equivalence rule
and a `displayed()` mapping; the validator re-instantiates the class from
payload `inputs`, re-runs `analyze()`, and compares recomputed versus
stored `displayed` (numeric tolerance 10⁻⁶ relative, with NaN-aware deep
equality). Failure returns `SEMANTIC_MISMATCH` even when every
cryptographic check passes.

**Format adapters.** SVG: `<metadata id="summary-codec">` CDATA after the
root element. PNG: private ancillary chunk `scDC` immediately before
`IEND`. TIFF: private tag 65000 written via `tifffile` `extratags`.
Adapters implement only `detect`, `embed`, `extract` and `visible_bytes`;
all STUP semantics live in the shared core.

**Object classes.** `mean_sd` (n, mean, SD, SE, 95% CI per group; Welch
t when two groups; queries: subgroup/pooled means). `contingency`
(2×2 cells; risks, RR, OR, χ², Fisher; queries: odds-ratio recomputation,
attributable risk). `histogram` (counts, edges, density, moments;
queries: re-binning, quantiles). `survival` (Kaplan–Meier²³ step
coordinates, at-risk counts, censoring; queries: survival-at-*t*, median).
`table1` (records + variable schema + group-by + missingness policy;
queries: subgroup tables, cell counts).

**Biomedical datasets.** GBSG2 (n = 686; node-positive breast cancer;
Schumacher *et al.*¹⁵; lifelines-bundled), WDBC (n = 569; breast cytology;
UCI repository¹⁶; CC BY 4.0), Efron diabetes (n = 442¹⁷; scikit-learn
bundled). Raw snapshots are persisted with a machine-readable acquisition
ledger (URL, UTC timestamp, SHA-256, size, license); datasets are frozen
before analysis.

**End-to-end test design.** T1 clean-venv install (Python 3.10, pinned
requirements). T2 encode/verify round-trips (4 objects × L1–L4 × 3
formats = 48). T3 post-signing manipulation classification across 8
conditions (168 containers). T4 independent reproduction of 24
biomedical objects. T5 regression suite (113 tests, including the
installed-wheel release gate). T6 insider re-sign
forgery → `SEMANTIC_MISMATCH`. T7 forged level claims (L3 without query
data, L3 unknown query, L4 missing/wrong canonical hash) →
`LEVEL_NOT_SATISFIED`. All fixtures deterministic (seed 20261006).

**Independent reproduction.** A fresh virtual environment installs only
`requirements.txt` + editable package; `reproduce.py` then runs
inspect→verify→decode→reproduce→reanalyze on every object in
`04_PHASE2/biomedical_objects/` without access to the build machine's
state.

**Statistical analysis.** Secondary reanalysis used the log-rank test
(Peto & Peto²⁴; χ² = 8.565, *P* = 0.0034),
restricted mean survival time²⁵ to τ = 1500 d, landmark survival at
1000 d, and standardized mean differences for Table 1 variables. All
statistics were computed from object payloads alone; figures' statistical
content was not re-estimated for the manuscript.

**Software.** summarycodec 0.1.0, MIT license; Python ≥3.10; pinned
dependencies in `02_SOFTWARE/requirements.txt`; CLI
`summarycodec` (verbs `plot`, `encode`, `attach`, `keygen`, `sign`,
`inspect`, `verify`, `decode`, `reproduce`, `reanalyze`; the core
researcher workflow is sign → verify → reproduce → reanalyze);
optional extras `viz`, `survival`, `tiff-compression` and `all` are
declared in `pyproject.toml`. CI runs the 113-test suite and a CLI
smoke test on a clean checkout. No large language
model output appears in the reported results. Analyses used Python 3.10
with numpy, scipy, pandas, matplotlib, pillow, tifffile, cryptography and
lifelines.

## Data availability

All datasets are public third-party cohorts: GBSG2 is bundled with the
lifelines package (original publication¹⁵); WDBC is distributed by the
UCI Machine Learning Repository (doi:10.24432/C5DW2B, CC BY 4.0); the
Efron diabetes set is bundled with scikit-learn¹⁷. Raw snapshots plus a
machine-readable acquisition ledger (URLs, UTC timestamps, SHA-256) are
preserved within the project's `04_PHASE2/datasets/` directory; the
encoded biomedical objects are in `04_PHASE2/biomedical_objects/` and are
themselves self-describing.

## Code availability

The complete implementation, test suite, frozen evidence and this
manuscript's reproducibility bundle are available at
https://github.com/bougtoir/summary-codec (release v0.1.0, commit
`4f00ca7`; MIT license) and archived on Zenodo at
https://doi.org/10.5281/zenodo.24773589 (ref. 26).

## References

1. Baker, M. 1,500 scientists lift the lid on reproducibility.
   *Nature* **533**, 452–454 (2016).
2. Munafò, M. R. *et al.* A manifesto for reproducible science.
   *Nat. Hum. Behav.* **1**, 0021 (2017).
3. Peng, R. D. Reproducible research in computational science.
   *Science* **334**, 1226–1227 (2011).
4. Vandewalle, P., Kovačević, J. & Vetterli, M. Reproducible research in
   signal processing. *IEEE Signal Process. Mag.* **26**, 37–47 (2009).
5. Wilkinson, M. D. *et al.* The FAIR Guiding Principles for scientific
   data management and stewardship. *Sci. Data* **3**, 160018 (2016).
6. Gentleman, R. & Temple Lang, D. Statistical analyses and reproducible
   research. *J. Comput. Graph. Stat.* **16**, 1–23 (2007).
7. Bechhofer, S. *et al.* Why linked data is not enough for scientists.
   *Future Gener. Comput. Syst.* **29**, 599–611 (2013).
8. Soiland-Reyes, S. *et al.* Packaging research artefacts with
   RO-Crate. *Data Sci.* **5**, 97–138 (2022).
9. De Smedt, K. *et al.* FAIR Digital Objects for Science: from data
   pieces to actionable knowledge units. *Publications* **8**, 21 (2020).
10. Hinsen, K. A data and code model for reproducible research and
    executable papers. *Procedia Comput. Sci.* **4**, 579–588 (2011).
11. Maciocci, G., Tsang, E., Bentley, N. & Aufreiter, M. Reproducible
    Document Stack: towards a scalable solution for reproducible
    articles. *eLife Labs* https://elifesciences.org/labs/b521cf4d/
    (2019).
12. Shotton, D. Semantic publishing: the coming revolution in scientific
    journal publishing. *Learn. Publ.* **22**, 85–94 (2009).
13. Groth, P., Gibson, A. & Velterop, J. The anatomy of a
    nanopublication. *Inf. Serv. Use* **30**, 51–56 (2010).
14. Clark, T., Ciccarese, P. N. & Goble, C. A. Micropublications: a
    semantic model for claims, evidence, arguments and annotations in
    biomedical communications. *J. Biomed. Semantics* **5**, 28 (2014).
15. Schumacher, M. *et al.* Randomized 2 × 2 trial evaluating hormonal
    treatment and the duration of chemotherapy in node-positive breast
    cancer patients. *J. Clin. Oncol.* **12**, 2086–2093 (1994).
16. Wolberg, W., Mangasarian, O., Street, N. & Street, W. Breast Cancer
    Wisconsin (Diagnostic). *UCI Machine Learning Repository*
    https://doi.org/10.24432/C5DW2B (1993).
17. Efron, B., Hastie, T., Johnstone, I. & Tibshirani, R. Least angle
    regression. *Ann. Stat.* **32**, 407–499 (2004).
18. Lebo, T., Sahoo, S. & McGuinness, D. PROV-O: The PROV Ontology.
    *W3C Recommendation* https://www.w3.org/TR/prov-o/ (2013).
19. Coalition for Content Provenance and Authenticity. C2PA Technical
    Specification v2.1.
    https://c2pa.org/specifications/specifications/2.1/specs/C2PA_Specification.html
    (2024).
20. Gavish, M. & Donoho, D. Three dream applications of verifiable
    computational results. *Comput. Sci. Eng.* **14**, 26–31 (2012).
21. Bik, E. M., Casadevall, A. & Fang, F. C. The prevalence of
    inappropriate image duplication in biomedical research publications.
    *mBio* **7**, e00809-16 (2016).
22. Cromey, D. W. Avoiding twisted pixels: ethical guidelines for the
    appropriate use and manipulation of scientific digital images.
    *Sci. Eng. Ethics* **16**, 639–667 (2010).
23. Kaplan, E. L. & Meier, P. Nonparametric estimation from incomplete
    observations. *J. Am. Stat. Assoc.* **53**, 457–481 (1958).
24. Peto, R. & Peto, J. Asymptotically efficient rank invariant test
    procedures. *J. R. Stat. Soc. A* **135**, 185–207 (1972).
25. Royston, P. & Parmar, M. K. Restricted mean survival time: an
    alternative to the hazard ratio. *BMC Med. Res. Methodol.* **13**,
    152 (2013).
26. Onishi, T. Summary Codec: selectively recoverable and verifiable
    scientific figures and tables (v0.1.0). *Zenodo*
    https://doi.org/10.5281/zenodo.24773589 (2026).

**Funding** The author received no specific funding for this work.

**Author contributions** T.O. conceived the method, implemented the
software, performed validation, and wrote the manuscript.

**Competing interests** The author declares no competing interests.
