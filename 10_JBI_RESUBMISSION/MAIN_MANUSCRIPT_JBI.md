# Summary Codec enables machine-verifiable recoverability of biomedical research figures and tables

Tatsuki Onishiᵃ,*

ᵃ [Affiliation and full postal address placeholder — to be inserted by author before submission]

* Corresponding author. E-mail address: [corresponding email placeholder — to be inserted by author before submission]

## Abstract

**Objective:** Published biomedical figures and tables—including Kaplan–Meier survival curves, baseline characteristic tables (Table 1), and 2×2 contingency tables—are human-readable but computationally terminal: no standardized, machine-verifiable contract inside the object specifies what data, analyses, or secondary queries remain recoverable. I present Summary Codec, a biomedical informatics methodology that binds published result objects to executable recoverability and semantic-consistency contracts.

**Methods:** Summary Codec implements the Scientific Traceability and Usability Protocol (STUP), modeling each result as $$O = (V, P, M, C, \Sigma)$$—visible representation (*V*), canonical-JSON payload (*P*), manifest (*M*), cumulative recoverability contract (*C*, levels L0–L4), and Ed25519 signature (Σ)—embedded in standard SVG, PNG, or TIFF files without altering visible pixels. Verification checks cryptographic integrity, recomputes displayed values from embedded inputs to enforce semantic equivalence, and executes level-specific contracts. I evaluated the method across five biomedical object classes, three formats, synthetic and adversarial stress tests, and three public clinical cohorts (GBSG2 breast cancer, Wisconsin Diagnostic Breast Cancer, and Efron diabetes).

**Results:** All 84/84 synthetic encodings verified as valid (median decode <1 ms; verify 2–5 ms) and 113/113 automated tests passed. Across 168 post-signing manipulation stress tests spanning eight conditions, zero manipulations caused silent valid acceptance (42 valid, 56 payload-missing, 55 partially verifiable, 15 corrupt). Validly re-signed insider forgeries were caught as semantic mismatches in 15/15 tests, and forged recoverability-level claims were rejected in 12/12 tests. On a clean machine, 24/24 biomedical cohort objects were independently reproduced and reanalyzed directly from published files (including GBSG2 log-rank χ² = 8.565, *P* = 0.0034, and 1500-day restricted mean survival time).

**Conclusion:** Summary Codec/STUP enables common biomedical figures and tables to carry explicit, machine-verifiable recoverability and semantic-consistency guarantees, supporting reproducible clinical-research informatics and secondary evidence reuse alongside repositories and provenance standards.

**Keywords:** Clinical research informatics; Reproducible research; Biomedical data representation; Semantic validation; Provenance; Secondary data analysis

## 1. Introduction

Clinical and translational research communicates quantitative evidence primarily through compact publication artifacts: Kaplan–Meier survival curves, baseline characteristic tables (Table 1), 2×2 contingency tables, distributional histograms, and group-level statistical summaries. Once published, these result objects routinely outlive the original analysis environment and become the practical interface for evidence synthesis, peer review, methodological auditing, and secondary reuse. Yet for a reader or automated system attempting to verify or reuse a published biomedical result, the artifact in front of them is typically computationally terminal: the displayed numbers are visible to a human reader, but nothing inside the figure or table formally declares—let alone proves—what underlying structured information remains recoverable from it.

This representation gap carries concrete consequences for clinical research informatics. New statistical estimands (such as restricted mean survival time alongside hazard ratios), updated quality-control checks, meta-analytic pooling methods, and subgroup balance audits routinely emerge after a study is published [1–4]. Under current publishing workflows, recovering quantitative information from a published biomedical figure or table depends on externally fragmented mechanisms: separate supplementary spreadsheets, long-term repository link stability, ad-hoc author responsiveness, or undocumented mappings between a rendered chart and its source files. Even when supplementary files exist, no standardized check confirms that the displayed result in the published figure remains semantically consistent with the accompanying data.

Over the past two decades, the biomedical informatics and open-science communities have developed essential infrastructure to improve research reproducibility: formal reproducibility definitions [5], the FAIR Guiding Principles and clinical common data element harmonization [6,7], research compendia [8], Research Objects and RO-Crate packaging [9,10], Machine-FAIR semantic composability [11], FAIR Digital Objects [12], executable papers [13,14], semantic publishing models [15–17], cryptographic content credentials such as C2PA [18], and biomedical provenance frameworks [19–22]. As detailed in Section 2, these approaches solve complementary problems in archival preservation, multi-artifact packaging, workflow execution, and file edit-history tracking. However, none defines a standardized, level-aware, machine-verifiable contract directly inside an individual biomedical figure or table that binds visible output, recoverable payload, analysis semantics, provenance, and integrity into an independently testable status.

This work addresses a specific biomedical informatics research question: *Can a biomedical research figure or table carry a declared, machine-verifiable contract specifying what scientific information can be recovered, reproduced, or reanalyzed from that result object?* To answer this question, I introduce **Summary Codec**, a biomedical informatics methodology and open-source software ecosystem implementing the **Scientific Traceability and Usability Protocol (STUP)**, which maps each declared recoverability level (L0–L4) to a mandatory machine-verifiable validation contract. Importantly, Summary Codec is not a steganography scheme, a compression algorithm, a generic metadata wrapper, or a fraud-detection tool. Its contribution is the formal, enforceable semantic contract layer separating cryptographic authenticity from scientific semantic consistency: a cryptographically valid biomedical result object can still be semantically inconsistent, and STUP detects that discrepancy deterministically.

Specifically, this paper makes four methodological contributions: (1) a formal representation and cumulative recoverability contract model (L0–L4) for biomedical result objects carried transparently inside standard SVG, PNG, and TIFF files without altering visible pixels; (2) an automated verification engine that enforces declared level contracts and detects semantic mismatches even after valid cryptographic re-signing; (3) an explicit state-of-the-art comparison positioning STUP alongside FAIR repositories, RO-Crate, embedded-data figures, and C2PA; and (4) controlled, adversarial, and independent biomedical evaluations spanning five core clinical reporting object classes and three public clinical cohorts (GBSG2 breast cancer, Wisconsin Diagnostic Breast Cancer, and Efron diabetes).

### Statement of Significance

| Heading | Statement |
|---|---|
| **Problem or Issue** | Published biomedical figures and tables (such as Kaplan–Meier curves, Table 1 summaries, and 2×2 tables) are human-readable but computationally terminal: no machine-verifiable contract specifies what data, analyses, or secondary queries remain recoverable from the result object itself. |
| **What is Already Known** | FAIR repositories, RO-Crate research objects, executable papers, and C2PA provenance standards improve archival preservation, packaging, and edit-history tracking, but none enforces a level-specific recoverability and semantic-consistency contract inside an individual figure or table. |
| **What this Paper Adds** | Summary Codec implements the Scientific Traceability and Usability Protocol (STUP), binding cumulative recoverability levels (L0–L4) to automated integrity, semantic-equivalence, and query-execution checks across SVG, PNG, and TIFF, detecting semantic mismatches even after valid cryptographic re-signing. |
| **Who would benefit from the new knowledge in this paper** | Clinical researchers, biomedical informaticians, evidence-synthesis teams, peer reviewers, and journal editors who verify, reproduce, or reanalyze published biomedical results. |

## 2. Related Work

Existing approaches to biomedical research reproducibility and artifact reuse operate across four distinct layers—data repositories, research-object packaging, executable or semantic publishing, and provenance or content-integrity standards—yet leave an unaddressed gap at the level of individual published result objects (Table 2).

### 2.1 FAIR Repositories and Clinical Data Harmonization

The FAIR Guiding Principles [6] and domain-specific clinical harmonization initiatives using common data elements [7] have substantially improved dataset findability, metadata standardization, and cross-study interoperability in clinical research informatics. Public repositories (such as Zenodo, Dryad, Figshare, and institutional clinical data warehouses) provide durable persistent identifiers, access governance for sensitive patient cohorts, and file-level checksums. Similarly, supplementary CSV deposits attached to journal articles preserve tabular inputs alongside manuscripts. However, repository deposits and supplementary files remain externally decoupled from the rendered figure or table: they do not declare a per-figure recoverability level, do not guarantee that a specific published chart can be recomputed from the deposited file, and leave the linkage between visible output and source data vulnerable to detachment or silent divergence.

### 2.2 Research Objects, RO-Crate, and Machine-FAIR Representations

Research compendia [8], Research Objects [9], RO-Crate [10], and FAIR Digital Objects [12] aggregate datasets, scripts, workflows, and JSON-LD metadata into self-contained archival bundles. Recent biomedical informatics work on Machine-FAIR representations [11] further demonstrated that automated reuse of biomedical datasets and software by machines requires explicit, formally represented semantic constraints rather than syntax-only format matching. Summary Codec/STUP shares this machine-actionable philosophy but operates at a finer granularity: whereas RO-Crate and Machine-FAIR target multi-artifact study packages and repository workflow composition, STUP embeds an executable semantic contract directly inside an individual published figure or table so that any downstream reader can verify and query the artifact standalone.

### 2.3 Executable Papers and Semantic Publishing

Executable paper frameworks [13,14] allow readers to re-run embedded notebooks or computational stacks inside specialized web environments, while semantic publishing proposals—including nanopublications [16] and biomedical micropublications [17]—encode assertions, claims, and evidence graphs in machine-readable RDF [15]. Executable documents provide strong computational reproducibility when the hosting runtime persists, but depend on specialized rendering infrastructure and do not standardize lightweight, self-verifying recoverability contracts inside conventional SVG, PNG, or TIFF publication artwork. Semantic publishing encodes structured scientific claims, but does not recompute rendered statistical figures from embedded inputs to check visual–semantic equivalence.

### 2.4 Provenance Infrastructure, C2PA, and Image-Integrity Screening

Biomedical informatics has produced mature provenance models—including W3C PROV-O [22], domain-specific provenance templates for clinical decision support and learning health systems [19], the BMS-LM study-lifecycle ontology [20], and provenance-backed clinical data warehouses such as gitOmmix [21]—that trace data transformations across longitudinal clinical and research workflows. At the media-file layer, the Coalition for Content Provenance and Authenticity (C2PA) Content Credentials specification [18] embeds PKI-backed cryptographic manifests recording authorship and edit history (*what happened to this file*). Orthogonal to provenance, forensic image-integrity screening [23,24] detects pixel duplication or inappropriate raster manipulation. Neither provenance manifests nor pixel-forensic tools verify whether the quantitative values displayed in a biomedical figure match the statistical analysis of its underlying data. Summary Codec/STUP is deliberately complementary to these systems (Table 2; Supplementary Fig. S3): provenance records file history, repositories govern durable data storage, and STUP enforces what can be recomputed from a published result object and whether that claim remains true.

## 3. Methods

### 3.1 Formal Object Model and Derivation Chain

Summary Codec formalizes a published biomedical figure or table as a five-tuple scientific object:

$$O = (V, P, M, C, \Sigma) \qquad \text{(1)}$$

where *V* is the visible representation consumed by a human reader (vector markup for SVG or decoded RGB pixel array for PNG and TIFF); *P* is a canonical-JSON payload serialized with sorted keys and minimal separators (`json.dumps(..., sort_keys=True, separators=(",", ":"))`) containing `inputs`, `displayed` (the exact rendered values), and level-dependent `analysis_results`, `secondary_queries`, and `canonical_sha256`; *M* is the schema-v1 manifest declaring `object_id`, `object_class`, `declared_level`, `payload_hash`, `visible_hash`, `manifest_hash`, codec and schema versions, ordered provenance events, and (at L4) the canonical-dataset contract; *C* is the mandatory STUP validation contract mapped to `declared_level`; and Σ is an Ed25519 digital signature over the joint digest of manifest and payload:

$$\Sigma = \mathrm{Sign}_{\mathrm{Ed25519}}\!\left(\mathrm{SHA256}(\mathit{manifest\_hash}) \,\|\, \mathrm{SHA256}(\mathit{payload\_hash})\right) \qquad \text{(2)}$$

To bind the visible artifact without perturbing pixels, `visible_hash` hashes the SVG XML document excluding the codec `<metadata>` block, or the decoded RGB pixel array for PNG and TIFF. For codec-rendered objects, Summary Codec records an explicit derivation chain—canonical or recovered data (*D*) → analysis (*A*) → scientific semantic scene (*S*) → rendered image (*I*)—with independent SHA-256 digests at each stage (`canonical_sha256`, `scientific_semantic_hash`, and `rendered_image_hash`). A rendering-only change (such as export DPI) alters `rendered_image_hash` while leaving `scientific_semantic_hash` invariant, cleanly separating pixel identity from semantic identity.

### 3.2 STUP Recoverability Levels and Validation Contracts

The Scientific Traceability and Usability Protocol (STUP) defines five strictly cumulative recoverability levels (L0–L4), each defined by *what an independent verifier is guaranteed to be able to do with the object* rather than merely which bytes are present (Table 1; Fig. 2a):

- **L0 (Visual integrity only):** Confirms that the visible representation has not changed since signing; carries no scientific recovery payload.
- **L1 (Displayed-value recovery):** Guarantees that the exact displayed result map (`displayed`) is recoverable from the embedded payload.
- **L2 (Analysis reproduction):** Guarantees that re-executing `analyze()` on embedded `inputs` reproduces the stored `analysis_results`.
- **L3 (Prespecified secondary reanalysis):** Guarantees that the object class's prespecified family of secondary-analysis queries is declared in the payload and executes cleanly on the payload.
- **L4 (Canonical dataset recovery):** Guarantees byte-identical reconstruction of the canonical input dataset verified against `canonical_sha256`, reproducing the entire analysis chain.

Levels are cumulative ($$L_k$$ enforces all checks of $$L_0 \dots L_{k-1}$$), and the encoder refuses to emit an object at any level whose mandatory contract content is absent. Choosing a level is an editorial and data-governance decision: higher levels are not universally appropriate when individual-level clinical records are subject to privacy regulations or licensing restrictions.

### 3.3 Validation Engine and Semantic Equivalence Rules

The `summarycodec verify` engine executes nine ordered checks: (1) format detection, (2) envelope presence, (3) envelope parsing, (4) declared-level validity, (5) `payload_hash`, (6) `visible_hash`, (7) `manifest_hash`, (8) Ed25519 signature and public-key manifest match, and (9) semantic equivalence and STUP level-contract checks (Fig. 1b). Verification returns one of nine explicit status codes: `VALID`, `PAYLOAD_MISSING`, `SIGNATURE_INVALID`, `SEMANTIC_MISMATCH`, `PARTIALLY_VERIFIABLE`, `LEVEL_NOT_SATISFIED`, `CORRUPT`, `FORMAT_UNSUPPORTED`, or `INVALID`. Any hash mismatch fails early with `SIGNATURE_INVALID` before signature evaluation.

Each object class implements a deterministic `displayed()` mapping and semantic equivalence rule. During verification, the semantic validator re-instantiates the object class from payload `inputs`, re-executes `analyze()`, and compares recomputed versus stored `displayed` values using NaN-aware deep equality with a relative numeric tolerance of 10⁻⁶. If the recomputed result diverges from the stored visible mapping, verification returns `SEMANTIC_MISMATCH` even when every hash and signature check passes. Formally, STUP enforces two core distinctions: **cryptographic validity ≠ semantic validity** (a validly signed file can still misrepresent its own underlying data), and **semantic validity ≠ scientific truth** (a self-consistent file cannot prove that source clinical measurements were truthful prior to signing).

### 3.4 Object-Class Adapters and Format Transport

A single format-agnostic core implements STUP levels, manifests, contracts, hashing, provenance, and semantic validators, while thin transport adapters handle only container-specific `detect`, `embed`, `extract`, and `visible_bytes` operations across three publication formats: SVG (`<metadata id="summary-codec">` CDATA block after the root element), PNG (private ancillary chunk `scDC` immediately preceding `IEND`), and TIFF (private tag `65000` written via `tifffile` `extratags`). Because transport adapters never modify raster pixel arrays or vector drawing elements, visible rendering is preserved identically.

Five declarative object classes cover dominant quantitative reporting artifacts in clinical and biomedical research:
1. **`mean_sd`**: Group-wise sample size *n*, mean, standard deviation, standard error, and 95% confidence intervals, plus Welch's *t*-test for two-group comparisons (sorted canonically by group key to preserve deterministic directionality); secondary queries include subgroup and pooled means.
2. **`contingency`**: 2×2 cell counts, group risks, risk ratio, odds ratio, χ² test, and Fisher's exact test; secondary queries include odds-ratio recomputation and attributable risk.
3. **`histogram`**: Bin counts, bin edges, density, and distributional moments; secondary queries include histogram re-binning (`reaggregate_histogram`) and quantiles.
4. **`survival`**: Kaplan–Meier [25] step coordinates, at-risk counts, and censoring summaries; secondary queries include landmark survival at time *t* (`survival_at`), median survival, log-rank test (`logrank`), and restricted mean survival time (`rmst`).
5. **`table1`**: Composite baseline-characteristic tables storing structured records, variable schema, stratification key, and missingness policy; secondary queries include subgroup Table 1 reconstruction (`subgroup_table1`), cell counts, and standardized mean differences (SMDs).

Additional biomedical object classes can be added by implementing a documented Python interface specifying `analyze()`, `displayed()`, `secondary_queries()`, `canonical_dataset()`, and semantic equivalence rules.

### 3.5 Cryptographic Integrity, External Attach, and Threat Model

Key generation (`summarycodec keygen`) creates persistent Ed25519 keypairs via the Python `cryptography` library, and `summarycodec sign` re-signs an object while updating a short public-key fingerprint (optionally rendered as a visible badge that is refreshed on re-signing to prevent stale fingerprints). For pre-existing figures generated outside the codec, `summarycodec attach` binds a payload, manifest, and signature to the external artwork; cryptographic integrity and semantic recomputation still verify, but because the full *D* → *A* → *S* → *I* rendering derivation cannot be attested for an externally rendered image, attached objects are classified as `PARTIALLY_VERIFIABLE` rather than `VALID`.

The claimed threat model explicitly covers post-signing payload alteration, visible pixel or markup tampering, metadata stripping, payload swapping, structural corruption, insider semantic forgery with valid re-signing, and unsupported recoverability-level claims (Fig. 6). Signing in v0.1.0 is demonstration-grade: the public key travels inside the envelope and attests key possession and post-signing integrity, not institutional identity. Pre-signing data fabrication, general fraud prevention, and recovery of data an author elected not to disclose are explicitly outside the threat model.

### 3.6 Public Biomedical Cohorts, Independent Reproduction, and Secondary Queries

To evaluate real-world biomedical informatics utility, I constructed 24 L4 result objects (8 logical biomedical figures/tables × 3 formats: SVG, PNG, TIFF) from three frozen public clinical cohorts:
- **GBSG2** (*n* = 686 node-positive breast cancer patients from the German Breast Cancer Study Group 2 randomized trial [26], bundled with `lifelines`): Kaplan–Meier survival curve stratified by hormonal therapy (`gbsg2_km_horth`), baseline characteristic Table 1 (`gbsg2_table1`), and 2×2 contingency table (`gbsg2_2x2`).
- **Wisconsin Diagnostic Breast Cancer (WDBC)** (*n* = 569 breast cytology specimens [27], UCI Machine Learning Repository, CC BY 4.0): 2×2 contingency table (`wdbc_2x2`), tumor-area histogram (`wdbc_hist_area`), and group mean/SD comparison (`wdbc_mean_sd`).
- **Efron diabetes cohort** (*n* = 442 diabetes patients [28], bundled with `scikit-learn`): BMI histogram (`diabetes_hist_bmi`) and group mean/SD comparison (`diabetes_mean_sd`).

All dataset snapshots were frozen prior to analysis and recorded in a machine-readable acquisition ledger (URLs, UTC timestamps, SHA-256 digests, sizes, and licenses). Independent reproduction (`reproduce.py`) ran in a fresh Python virtual environment containing only pinned `requirements.txt` and the installed package, executing `inspect → verify → decode → reproduce → reanalyze` on all 24 objects with zero access to the authoring environment or external raw datasets.

### 3.7 Controlled and Adversarial Evaluation Design

The frozen end-to-end validation protocol comprises seven test suites (deterministic seed `20261006`):
- **T1:** Clean virtual-environment installation (Python 3.10, pinned dependencies).
- **T2:** Cross-format encode/verify round-trips (4 object classes × L1–L4 × 3 formats = 48 fresh CLI encodes; plus 7 synthetic datasets × L1–L4 × 3 formats = 84 synthetic encodings; pixel-identity verification across 14 raster pairs).
- **T3:** Post-signing manipulation stress tests across 168 containers spanning eight conditions: native, copied, re-saved through standard image libraries, metadata-stripped, payload-swapped, visibly altered, format-converted, and structurally corrupted.
- **T4:** Clean-machine independent reproduction and secondary reanalysis of all 24 biomedical cohort objects.
- **T5:** Automated regression, release-feature, and installed-wheel test suite (113 tests).
- **T6 (Insider semantic forgery):** Editing a displayed value inside a valid object, recomputing both hashes, substituting a fresh attacker Ed25519 key, and re-signing the envelope across 3 synthetic and 12 real biomedical objects (15 total), verifying `SEMANTIC_MISMATCH`.
- **T7 (Forged level contracts):** Validly signing 12 forged containers across SVG, PNG, and TIFF—L3 with secondary-query data stripped (3), L3 naming an undeclared query outside the prespecified family (3), L4 missing the canonical-dataset contract (3), and L4 with an incorrect canonical hash (3)—verifying `LEVEL_NOT_SATISFIED`.

### 3.8 Software Implementation, Statistical Calculations, and AI-Assisted Development

Summary Codec v0.1.0 is implemented in Python ≥ 3.10 under the MIT license (`summarycodec==0.1.0` on PyPI; GitHub release `v0.1.0`, commit `4f00ca7`; Zenodo archive [29]), with CLI verbs `plot`, `encode`, `attach`, `keygen`, `sign`, `inspect`, `verify`, `decode`, `reproduce`, and `reanalyze`, and optional dependency extras (`viz`, `survival`, `tiff-compression`, `all`). Core dependencies are `numpy`, `scipy`, `pandas`, `matplotlib`, `pillow`, `tifffile`, `cryptography`, and `lifelines`.

Secondary biomedical reanalysis of the GBSG2 objects computed the two-sided log-rank test (Peto and Peto [30]), restricted mean survival time (RMST [31]) to τ = 1500 days, landmark survival probability at *t* = 1000 days, and baseline covariate SMDs directly from decoded object payloads without accessing external raw data files.

In accordance with Elsevier's policy on disclosing AI tools used in research methods, Devin (Cognition AI) was used as an AI coding assistant during software implementation, automated test scaffolding, and reproducible figure-export scripting, while ChatGPT (OpenAI) assisted with methodological critique and manuscript editing. All code, tests, benchmarks, and statistical outputs were executed deterministically, inspected, and verified by the sole human author; no generative AI model produced any empirical data or statistical estimate.

## 4. Results

### 4.1 Summary Codec Represents Biomedical Result Objects Through STUP Contracts

Summary Codec encapsulates each biomedical figure or table as $$O = (V, P, M, C, \Sigma)$$ and embeds the `{manifest, payload, signature}` envelope transparently inside SVG, PNG, or TIFF containers (Fig. 1a–b). Across all tested raster encodings, decoded RGB pixel arrays before and after encoding were byte-identical (14/14 pixel-identity checks passed), confirming that attaching a STUP contract does not alter the visible biomedical figure. The cumulative recoverability ladder (L0–L4; Table 1, Fig. 2a) maps each declared level to mandatory, executable verification checks rather than descriptive metadata alone.

### 4.2 Recoverability-Level Claims Are Machine-Enforced

Treating STUP level contracts as adversarial targets in T7 demonstrated that recoverability declarations are enforced rather than self-asserted (Fig. 2b–c). Across all 12 forged containers—spanning SVG, PNG, and TIFF—every validly signed object that claimed an unsupported level (L3 with stripped query data, L3 referencing an out-of-family query, L4 lacking a canonical-dataset contract, or L4 carrying an altered canonical hash) was rejected with status `LEVEL_NOT_SATISFIED` and identified the exact failed contract check. Zero forged level claims returned `VALID`. Likewise, the encoding path rejected attempts to emit L3 or L4 objects lacking their mandatory payload fields.

### 4.3 Semantic Inconsistency Is Detectable Despite Valid Re-Signing

In T6, insider forgeries were constructed by altering a displayed value inside a valid object, recomputing `payload_hash` and `manifest_hash`, substituting a fresh attacker keypair, and re-signing the envelope so that every cryptographic integrity and signature check passed (Fig. 3). STUP's semantic validator recomputed the displayed result from the embedded inputs, detected the inconsistency, and returned `SEMANTIC_MISMATCH` in 15/15 forged objects (3/3 synthetic encodings and 12/12 real biomedical cohort objects across SVG, PNG, and TIFF). By contrast, byte-level payload edits without re-signing were intercepted earlier by the hash/signature layer as `SIGNATURE_INVALID`. These results empirically confirm that cryptographic validity and scientific semantic validity are orthogonal and that both layers are required.

### 4.4 The Architecture Generalizes Across Result Classes and File Formats

A single shared STUP core operated consistently across all five biomedical object classes and all three transport formats (Fig. 4a–b; Supplementary Table S1). All 48/48 fresh CLI round-trip encodes (4 object classes × L1–L4 × 3 formats) and all 84/84 encodings in the seven-dataset synthetic matrix verified as `VALID`, yielding identical displayed-value maps across SVG, PNG, and TIFF. Verifying the same Kaplan–Meier survival object across all three container formats returned bit-identical secondary-analysis results. Runtime overhead was negligible for downstream readers: median encoding latency was dominated by figure rasterization (2 ms SVG, 70 ms PNG, 61 ms TIFF), whereas decoding required <1 ms and full contract verification required 2–5 ms (Fig. 4b; Supplementary Fig. S1).

### 4.5 Adversarial Stress Tests Characterize Failure Modes Without Silent Acceptance

All 113/113 automated unit, release-feature, and adversarial tests passed on a clean checkout (T1, T5). Across the 168 post-signing manipulation stress tests covering eight conditions (T3; Fig. 4c; Supplementary Table S2), every container was either correctly accepted (42/42 native and copied objects → `VALID`) or explicitly rejected with a diagnostic failure class: metadata stripping and format conversion yielded `PAYLOAD_MISSING` (56/56); visible pixel/markup alteration, payload swapping, partial corruption, or editor re-save remnants yielded `PARTIALLY_VERIFIABLE` (55/55); and structurally damaged files yielded `CORRUPT` (15/15). Crucially, **zero tested manipulations produced a silent `VALID` classification**.

One practical pipeline constraint was deliberately characterized rather than concealed: re-saving encoded PNG or TIFF files through naive image editors or standard libraries (`PIL`/Pillow or `tifffile` rewrites) strips unrecognized ancillary chunks and private tags, degrading 14/21 re-saved containers to `PAYLOAD_MISSING` and 7/21 to `PARTIALLY_VERIFIABLE` (Supplementary Fig. S2). Although shared with all embedded-credential systems including C2PA manifests, this failure is explicitly surfaced rather than silently accepted.

### 4.6 Independent Biomedical Reproduction and Secondary Reanalysis

In T4, executing the independent-reader workflow (`inspect → verify → decode → reproduce → reanalyze`) in a clean virtual environment verified 24/24 biomedical cohort objects across GBSG2, WDBC, and Efron diabetes as `VALID`, reproduced all 24/24 primary analysis results, and executed all 24/24 prespecified secondary queries without author contact or external raw datasets (Supplementary Table S3).

Post-publication secondary reuse was demonstrated directly on the published GBSG2 figures and tables (Fig. 5). From the published Kaplan–Meier figure file alone—without accessing external cohort files—an independent reader executed queries not required to render the original plot: the two-sided log-rank comparison of hormone-treated versus untreated patients (χ² = 8.565, *P* = 0.0034), 1500-day RMST (1108.0 days untreated vs. 1216.8 days treated), and 1000-day landmark survival probability (0.621 untreated vs. 0.723 treated). From the published GBSG2 Table 1 object alone, the reader recovered subgroup balance SMDs by treatment arm (age SMD = 0.574, tumor size SMD = −0.057, positive nodes SMD = 0.034). Identical queries returned bit-identical outputs across SVG, PNG, and TIFF containers of each object.

### 4.7 Provenance Boundary and Threat-Model Scope

Summary Codec's ordered provenance chain and Ed25519 signature establish a clean architectural boundary with external provenance and integrity infrastructure (Fig. 6; Supplementary Fig. S3). While W3C PROV-O [22] and C2PA [18] record file authorship and edit history, STUP attests what scientific content can be recomputed from the result object and whether that contract holds. The two layers can compose without duplication—for example, by embedding the STUP envelope as a custom C2PA assertion or binding `object_hash` to a C2PA ingredient—while keeping pre-signing fabrication, institutional PKI governance, and undisclosed sensitive data outside the codec's claimed scope.

## 5. Discussion

### 5.1 Contribution to Biomedical Informatics Methodology

A natural editorial question is why Summary Codec/STUP belongs in biomedical informatics rather than general scientific publishing infrastructure. The answer lies in the core informatics problem it formalizes: *computable representation, semantic validation, and secondary-reuse semantics of biomedical research result objects*. Clinical and translational research relies heavily on standardized quantitative representations—Kaplan–Meier survival estimators, baseline covariate balance tables (Table 1), 2×2 diagnostic or treatment contingency tables, and continuous biomarker distributions—that serve as the inputs to systematic reviews, clinical guideline synthesis, and secondary statistical audits. Summary Codec treats these biomedical artifacts not as inert illustrations, but as typed, machine-actionable information objects with explicit equivalence rules and executable secondary-query families.

This formalization extends recent biomedical informatics work on Machine-FAIR digital objects [11], which observed that automated scientific reuse fails when semantic constraints remain implicit. By embedding a cumulative, machine-enforced contract (L0–L4) inside the published object itself, STUP shifts the unit of verifiable computational reuse [32] from the entire study repository down to the individual biomedical figure or table, while proving empirically that cryptographic authenticity alone is insufficient to guarantee semantic consistency.

### 5.2 Relation to Existing Biomedical Research-Data Infrastructure

As summarized in Table 2, Summary Codec/STUP complements—rather than replaces—existing biomedical data-sharing and provenance ecosystems. FAIR repositories [6,7] and provenance-enabled clinical data warehouses [20,21] remain essential for long-term archival storage, large multi-modal datasets (such as genomics or medical imaging), and controlled-access governance of protected health information. RO-Crate [10] packages full multi-file study compendia, and C2PA [18] provides institutional PKI-backed media provenance. Summary Codec fills the missing object-level layer: when a figure or table leaves a repository or manuscript PDF and circulates in slides, reviews, or secondary analyses, its STUP contract travels with it, and its decoded payload can in turn be archived in a repository as a durable companion.

### 5.3 Practical Adoption Path and Clinical-Research Workflow Relevance

Practical translation into clinical research workflows requires minimal disruption to existing authoring and publishing tools. Because Summary Codec reuses standard SVG, PNG, and TIFF containers and completes verification in 2–5 ms, authors or journal production pipelines can encode flagship figures and tables at manuscript acceptance or preprint posting via a single CLI command (`summarycodec encode` or `plot`), while peer reviewers, evidence-synthesis teams, and journal editorial offices can run `summarycodec verify` and `reanalyze` automatically during technical screening. Crucially, the cumulative L0–L4 design respects clinical data-governance boundaries: studies with restricted individual-level EHR data can publish verifiable L1–L2 aggregate summaries without exposing patient-level records, reserving L4 canonical recovery for fully public or de-identified benchmark cohorts.

### 5.4 Limitations

Several substantive limitations bound the present study and must be stated candidly:
1. **Research-informatics utility rather than clinical-decision impact:** The current evaluation demonstrates methodological and research-informatics utility (reproducibility, semantic verification, and secondary reanalysis) rather than downstream clinical-decision or patient-care impact.
2. **Bounded object-class library:** Five declarative object classes cover major clinical reporting artifacts, but complex multi-panel figures, regression nomograms, high-dimensional omics heatmaps, and medical imaging overlays are not yet implemented (though the adapter interface supports extension).
3. **Public demonstration cohorts and no prospective deployment:** Validation used three public biomedical cohorts and controlled/adversarial test suites; prospective journal production deployment, clinical-workflow integration, and empirical citation-benefit studies have not yet been performed.
4. **No multi-clinician usability evaluation:** Although the problem and evaluation scenarios were motivated from the perspective of a physician and biomedical data-science researcher working with clinical research outputs, no formal multi-user study with external healthcare professionals or journal editors was conducted.
5. **Metadata stripping in publishing pipelines:** Naive image re-saving, web-CMS recompression, or PDF rasterization strips PNG ancillary chunks and TIFF private tags. While always detected as `PAYLOAD_MISSING` rather than silently accepted, preserving envelopes in production requires pipeline awareness or companion repository archival.
6. **Demonstration-grade key management and C2PA boundary:** Ed25519 keys in v0.1.0 are self-contained and prove key possession and integrity rather than institutional identity; production deployment requires binding to publisher/institutional PKI or a completed C2PA integration (currently defined as an interoperability path, not a production integration).
7. **Privacy, governance, and pre-signing threat boundary:** Payloads are public by design rather than encrypted, so high recoverability levels (L3–L4) may violate privacy or data-use agreements for sensitive clinical cohorts. Finally, STUP cannot detect fabrication or analytical errors introduced *before* signing; pre-signing scientific truth remains the province of study design, auditing, and external data governance.

## 6. Conclusion

Summary Codec and the Scientific Traceability and Usability Protocol (STUP) demonstrate that common biomedical research figures and tables can carry explicit, machine-verifiable recoverability and semantic-consistency contracts directly inside standard SVG, PNG, and TIFF files. Across controlled, adversarial, and independent biomedical cohort evaluations—84/84 valid encodings, 168 post-signing stress tests with zero silent acceptance, 15/15 re-signed semantic-mismatch detections, 12/12 forged level-claim rejections, 113/113 passing tests, and 24/24 independently reproduced and reanalyzed clinical objects—the method establishes that cryptographic validity and scientific semantic validity can be enforced separately and deterministically.

**Applicability:** The methodology is immediately applicable to clinical research informatics workflows involving public or de-identified quantitative biomedical results—including peer-review verification, systematic-review and meta-analytic data extraction, secondary survival and subgroup reanalysis, and journal reproducibility screening—while operating cleanly alongside existing FAIR repositories, RO-Crate bundles, and provenance standards.

## CRediT authorship contribution statement

**Tatsuki Onishi (T.O.):** Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Visualization, Writing – original draft, Writing – review and editing.

## Declaration of competing interest

I declare that I have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Funding

I received no specific funding for this work from funding agencies in the public, commercial, or not-for-profit sectors.

## Data and code availability

All datasets are public third-party biomedical cohorts: GBSG2 is bundled with `lifelines` [26]; WDBC is distributed by the UCI Machine Learning Repository (`https://doi.org/10.24432/C5DW2B`, CC BY 4.0) [27]; and the Efron diabetes cohort is bundled with `scikit-learn` [28]. Raw acquisition records (URLs, UTC timestamps, SHA-256 checksums, sizes, and licenses) are preserved in `04_PHASE2/datasets/raw/acquisition_ledger.json`, and all 24 self-describing encoded biomedical objects are preserved in `04_PHASE2/biomedical_objects/`. The complete software implementation (`summarycodec` v0.1.0, Python ≥ 3.10, MIT license), 113-test suite, frozen evidence, and reproducibility bundle are publicly available on GitHub at `https://github.com/bougtoir/summary-codec` (release `v0.1.0`, commit `4f00ca7`), on PyPI (`summarycodec==0.1.0`), and archived on Zenodo at `https://doi.org/10.5281/zenodo.24773589` [29].

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During the preparation of this work, I used ChatGPT (OpenAI) to assist with manuscript organization, methodological critique, editing, and language refinement, and Devin (Cognition AI) to assist with software implementation, test automation, and submission-package formatting (as further described in Section 3.8). After using these tools, I reviewed, tested, and edited the content as needed and take full responsibility for the content of the published article.

## References

[1] M. Baker, 1,500 scientists lift the lid on reproducibility, Nature 533 (2016) 452–454. https://doi.org/10.1038/533452a.

[2] M.R. Munafò, B.A. Nosek, D.V.M. Bishop, K.S. Button, C.D. Chambers, N. Percie du Sert, U. Simonsohn, E.-J. Wagenmakers, J.J. Ware, J.P.A. Ioannidis, A manifesto for reproducible science, Nat. Hum. Behav. 1 (2017) 0021. https://doi.org/10.1038/s41562-016-0021.

[3] R.D. Peng, Reproducible research in computational science, Science 334 (2011) 1226–1227. https://doi.org/10.1126/science.1213847.

[4] L. McIntosh, C. Hudson-Vitale, F. Prior, Special Issue on Reproducible Research for Biomedical Informatics, J. Biomed. Inform. 59 (2016) 317–318. https://doi.org/10.1016/j.jbi.2015.12.011.

[5] P. Vandewalle, J. Kovačević, M. Vetterli, Reproducible research in signal processing, IEEE Signal Process. Mag. 26 (2009) 37–47. https://doi.org/10.1109/MSP.2009.932122.

[6] M.D. Wilkinson, M. Dumontier, I.J. Aalbersberg, G. Appleton, M. Axton, A. Baak, N. Blomberg, J.-W. Boiten, L.B. da Silva Santos, P.E. Bourne, J. Bouwman, A.J. Brookes, T. Clark, M. Crosas, I. Dillo, O. Dumon, S. Edmunds, C.T. Evelo, R. Finkers, A. Gonzalez-Beltran, A.J.G. Gray, P. Groth, C. Goble, J.S. Grethe, J. Heringa, P.A.C. ’t Hoen, R. Hooft, T. Kuhn, R. Kok, J. Kok, S.J. Lusher, M.E. Martone, A. Mons, A.L. Packer, B. Persson, P. Rocca-Serra, M. Roos, R. van Schaik, S.-A. Sansone, E. Schultes, T. Sengstag, T. Slater, G. Strawn, M.A. Swertz, M. Thompson, J. van der Lei, E. van Mulligen, J. Velterop, A. Waagmeester, P. Wittenburg, K. Wolstencroft, J. Zhao, B. Mons, The FAIR Guiding Principles for scientific data management and stewardship, Sci. Data 3 (2016) 160018. https://doi.org/10.1038/sdata.2016.18.

[7] R.D. Kush, D. Warzel, M.A. Kush, A. Sherman, E.A. Navarro, R. Fitzmartin, F. Pétavy, J. Galvez, L.B. Becnel, F.L. Zhou, N. Harmon, B. Jauregui, T. Jackson, L. Hudson, FAIR data sharing: The roles of common data elements and harmonization, J. Biomed. Inform. 107 (2020) 103421. https://doi.org/10.1016/j.jbi.2020.103421.

[8] R. Gentleman, D. Temple Lang, Statistical analyses and reproducible research, J. Comput. Graph. Stat. 16 (2007) 1–23. https://doi.org/10.1198/106186007X178663.

[9] S. Bechhofer, I. Buchan, D. De Roure, P. Missier, J. Ainsworth, J. Bhagat, P. Couch, D. Cruickshank, M. Delderfield, I. Dunlop, M. Gamble, D. Michaelides, S. Owen, D. Newman, S. Sufi, C. Goble, Why linked data is not enough for scientists, Future Gener. Comput. Syst. 29 (2013) 599–611. https://doi.org/10.1016/j.future.2011.08.004.

[10] S. Soiland-Reyes, P. Sefton, M. Crosas, L.J. Castro, F. Coppens, J.M. Fernández, D. Garijo, B. Grüning, M. La Rosa, S. Leo, E. Ó Carragáin, M. Portier, A. Trisovic, RO-Crate Community, P. Groth, C. Goble, Packaging research artefacts with RO-Crate, Data Sci. 5 (2022) 97–138. https://doi.org/10.3233/DS-210053.

[11] M.M. Wagner, W.R. Hogan, J.D. Levander, M. Diller, Towards Machine-FAIR: Representing software and datasets to facilitate reuse and scientific discovery by machines, J. Biomed. Inform. 154 (2024) 104647. https://doi.org/10.1016/j.jbi.2024.104647.

[12] K. De Smedt, D. Koureas, P. Wittenburg, FAIR Digital Objects for Science: from data pieces to actionable knowledge units, Publications 8 (2020) 21. https://doi.org/10.3390/publications8020021.

[13] K. Hinsen, A data and code model for reproducible research and executable papers, Procedia Comput. Sci. 4 (2011) 579–588. https://doi.org/10.1016/j.procs.2011.04.061.

[14] G. Maciocci, E. Tsang, N. Bentley, M. Aufreiter, Reproducible Document Stack: towards a scalable solution for reproducible articles, eLife Labs, https://elifesciences.org/labs/b521cf4d/, 2019 (accessed 17 December 2026).

[15] D. Shotton, Semantic publishing: the coming revolution in scientific journal publishing, Learn. Publ. 22 (2009) 85–94. https://doi.org/10.1087/2009202.

[16] P. Groth, A. Gibson, J. Velterop, The anatomy of a nanopublication, Inf. Serv. Use 30 (2010) 51–56. https://doi.org/10.3233/ISU-2010-0613.

[17] T. Clark, P.N. Ciccarese, C.A. Goble, Micropublications: a semantic model for claims, evidence, arguments and annotations in biomedical communications, J. Biomed. Semantics 5 (2014) 28. https://doi.org/10.1186/2041-1480-5-28.

[18] Coalition for Content Provenance and Authenticity (C2PA), C2PA Technical Specification v2.1, https://c2pa.org/specifications/specifications/2.1/specs/C2PA_Specification.html, 2024 (accessed 17 December 2026).

[19] V. Curcin, E. Fairweather, R. Danger, D. Corrigan, Templates as a method for implementing data provenance in decision support systems, J. Biomed. Inform. 65 (2017) 1–21. https://doi.org/10.1016/j.jbi.2016.10.022.

[20] A. Raboudi, M. Allanic, D. Balvay, P.-Y. Hervé, T. Viel, T. Yoganathan, F. Frouin, B. Tavitian, E. Chereul, C. Léger, A.B.S. Gabsi, B. Gibaud, C. Barillot, The BMS-LM ontology for biomedical data reporting throughout the lifecycle of a research study: From data model to ontology, J. Biomed. Inform. 127 (2022) 104007. https://doi.org/10.1016/j.jbi.2022.104007.

[21] M. Wack, A. Coulet, A. Burgun, B. Rance, Enhancing clinical data warehousing with provenance data to support longitudinal analyses and large file management: The gitOmmix approach for genomic and image data, J. Biomed. Inform. 163 (2025) 104788. https://doi.org/10.1016/j.jbi.2025.104788.

[22] T. Lebo, S. Sahoo, D. McGuinness, PROV-O: The PROV Ontology, W3C Recommendation, https://www.w3.org/TR/prov-o/, 2013 (accessed 17 December 2026).

[23] E.M. Bik, A. Casadevall, F.C. Fang, The prevalence of inappropriate image duplication in biomedical research publications, mBio 7 (2016) e00809-16. https://doi.org/10.1128/mBio.00809-16.

[24] D.W. Cromey, Avoiding twisted pixels: ethical guidelines for the appropriate use and manipulation of scientific digital images, Sci. Eng. Ethics 16 (2010) 639–667. https://doi.org/10.1007/s11948-010-9201-y.

[25] E.L. Kaplan, P. Meier, Nonparametric estimation from incomplete observations, J. Am. Stat. Assoc. 53 (1958) 457–481. https://doi.org/10.1080/01621459.1958.10501452.

[26] M. Schumacher, G. Bastert, H. Bojar, K. Hübner, M. Olschewski, W. Sauerbrei, C. Schmoor, C. Beyerle, R.L.A. Neumann, H.F. Rauschecker, Randomized 2 × 2 trial evaluating hormonal treatment and the duration of chemotherapy in node-positive breast cancer patients, J. Clin. Oncol. 12 (1994) 2086–2093. https://doi.org/10.1200/JCO.1994.12.10.2086.

[27] [dataset] W. Wolberg, O. Mangasarian, N. Street, W. Street, Breast Cancer Wisconsin (Diagnostic), UCI Machine Learning Repository, 1993. https://doi.org/10.24432/C5DW2B.

[28] B. Efron, T. Hastie, I. Johnstone, R. Tibshirani, Least angle regression, Ann. Stat. 32 (2004) 407–499. https://doi.org/10.1214/009053604000000067.

[29] T. Onishi, Summary Codec: selectively recoverable and verifiable scientific figures and tables (v0.1.0) [software], Zenodo, 2026. https://doi.org/10.5281/zenodo.24773589.

[30] R. Peto, J. Peto, Asymptotically efficient rank invariant test procedures, J. R. Stat. Soc. A 135 (1972) 185–207. https://doi.org/10.2307/2344317.

[31] P. Royston, M.K.B. Parmar, Restricted mean survival time: an alternative to the hazard ratio for the design and analysis of randomized trials with a time-to-event outcome, BMC Med. Res. Methodol. 13 (2013) 152. https://doi.org/10.1186/1471-2288-13-152.

[32] M. Gavish, D. Donoho, Three dream applications of verifiable computational results, Comput. Sci. Eng. 14 (2012) 26–31. https://doi.org/10.1109/MCSE.2012.65.

## Tables

**Table 1.** STUP recoverability levels: guarantees, mandatory content, and appropriate use in biomedical research.

| Level | Guarantee (what a verifier may do) | Mandatory payload/manifest content | Typical biomedical use | When not appropriate |
|---|---|---|---|---|
| L0 | Confirm the visible file has not changed (visual integrity only; no scientific recovery payload) | Visible-file hash, manifest hash chain, Ed25519 signature | Archival and visual-integrity tagging | When any quantitative recovery is expected |
| L1 | Recover the displayed values from the embedded payload | L0 plus `inputs` and `displayed` (recoverable displayed-value map) | Descriptive summary tables and static clinical charts | When analysis re-execution is promised |
| L2 | Re-run the declared analysis on embedded inputs and confirm equality with stored `analysis_results` | L1 plus `analysis_results` | Analytic figures (Kaplan–Meier curves, 2×2 tests, group comparisons) | When secondary queries are promised or inputs are sensitive |
| L3 | Execute the object's prespecified secondary-query family directly on the payload | L2 plus `secondary_queries` (names and parameters) and query runtime | Figures intended for post-publication reuse (log-rank, RMST, re-binning, subgroup balance) | When no stable query family exists or for ad-hoc objects |
| L4 | Reconstruct the canonical dataset byte-identically (hash-checked) and reproduce the full analysis chain | L3 plus `canonical_sha256` canonical-dataset contract | Flagship public-cohort results, benchmark datasets, teaching sets | Restricted, licensed, or privacy-sensitive data; very large datasets |

*Table 1 notes:* Levels are strictly cumulative (each level includes all guarantees of lower levels). Encoding refuses to emit any level whose mandatory contract content is absent. Selecting a level is an editorial and governance decision; a higher level is not universally preferred when patient privacy or licensing prohibits embedding individual-level records.

**Table 2.** Comparison of approaches for biomedical research-result reuse and verification.

| Approach | Visible result preserved | Payload linked to object | Declared recoverability level | Executable level contract | Semantic consistency validation | Cryptographic integrity | Provenance support | Secondary-analysis guarantee | Canonical data recovery guarantee | Independent of separate repository | Behavior under metadata stripping |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Conventional figure or table | Yes | No | No | No | No | No | No | No | No | Yes (visual only) | Visual intact; no metadata |
| Figure plus supplementary CSV | Yes | External link only | No | No | No | No | Optional manual | Unverified | Unverified | No | Link or file easily detached |
| Repository deposit (FAIR archive) | Separate | External link only | No (dataset metadata) | No | No | Checksum on deposit | Repository metadata | Unverified at figure level | Dataset-level only | No | Unaffected if external link persists |
| Embedded-data figure (ad-hoc) | Yes | Yes (embedded) | No | No | No | Optional | Optional | Unverified | Unverified | Yes | Embedded data dropped silently |
| C2PA / Content Credentials [18] | Yes | Yes (manifest) | No | No | No | Yes (PKI-backed) | Yes (edit history) | No | No | Yes | Manifest lost; detected as absent |
| Research Object / RO-Crate [9,10] | Packaged | Yes (bundle) | No (package metadata) | No | No | Optional checksums | Yes (PROV/JSON-LD) | Workflow-dependent | Package-dependent | No (archive bundle) | N/A (external package) |
| Summary Codec / STUP (this work) | Yes (pixel-identical) | Yes (embedded envelope) | Yes (L0–L4) | Yes (enforced) | Yes (recomputed equivalence) | Yes (demo Ed25519) | Yes (ordered chain) | Yes (at L3–L4) | Yes (hash-checked at L4) | Yes (self-contained) | Detected as `PAYLOAD_MISSING` (never silent) |

*Table 2 notes:* Feature marks reflect capabilities demonstrably supported by each approach's core specification. Summary Codec/STUP complements FAIR repositories, RO-Crate bundles, and C2PA Content Credentials by binding an executable recoverability and semantic-consistency contract directly to an individual published biomedical figure or table.

## Figure Captions

**Fig. 1.** The Summary Codec object model and STUP verification pipeline. **(a)** A published biomedical figure or table is represented as a scientific object *O* = (*V*, *P*, *M*, *C*, Σ) combining visible representation *V*, canonical-JSON payload *P*, manifest *M*, cumulative STUP validation contract *C*, and Ed25519 signature Σ, transported inside standard SVG (`<metadata>`), PNG (`scDC` chunk), or TIFF (tag `65000`) files without altering visible pixels. **(b)** Verification recomputes hashes, verifies the signature, recomputes the displayed result from embedded inputs to test semantic equivalence, executes level-specific contract checks, and returns an explicit status code.

**Fig. 2.** Recoverability levels as machine-enforced STUP contracts. **(a)** Cumulative levels L0–L4, each defined by verifiable operations permitted to an independent reader; higher levels are not universally appropriate under privacy or governance constraints. **(b)** Adversarial forged level claims (T7): L3 stripped of query data, L3 naming an out-of-family query, and L4 with missing or altered canonical-dataset hashes. **(c)** All 12 forged containers across SVG, PNG, and TIFF were rejected as `LEVEL_NOT_SATISFIED` with zero silent `VALID` outcomes.

**Fig. 3.** Semantic validity is independent of cryptographic validity (T6). An insider alters a displayed value, recomputes `payload_hash` and `manifest_hash`, substitutes a fresh keypair, and validly re-signs the envelope. Every cryptographic check passes, but STUP's semantic validator recomputes the displayed result from embedded inputs and rejects the object as `SEMANTIC_MISMATCH`. All 15/15 forged objects (3 synthetic encodings and 12 real biomedical cohort objects) were detected.

**Fig. 4.** Cross-format generalization, runtime benchmarks, and post-signing manipulation stress tests. **(a)** Encode–verify matrix: 4/4 level encodings per object class per format (48/48 CLI round-trips; 84/84 across the seven-dataset synthetic matrix). **(b)** Median encode time per format (2 ms SVG, 70 ms PNG, 61 ms TIFF); decode <1 ms and verify 2–5 ms. **(c)** Classification across 168 manipulated containers spanning eight post-signing conditions (T3): 42 `VALID` (native/copied), 55 `PARTIALLY_VERIFIABLE`, 56 `PAYLOAD_MISSING`, and 15 `CORRUPT`—zero silent acceptance.

**Fig. 5.** Independent biomedical reproduction and post-publication secondary reanalysis from published GBSG2 objects alone (*n* = 686; T4). **(a)** Landmark survival probability at 1000 days (0.621 untreated vs. 0.723 hormone-treated). **(b)** Restricted mean survival time at τ = 1500 days (1108.0 vs. 1216.8 days). **(c)** Baseline standardized mean differences recovered from the Table 1 object (age 0.574, tumor size −0.057, positive nodes 0.034). Log-rank comparison recovered χ² = 8.565, *P* = 0.0034. All 24/24 biomedical cohort objects verified as `VALID`, reproduced, and answered prespecified secondary queries; values are deterministic recomputations from embedded data (no error bars apply).

**Fig. 6.** Claimed threat-model boundary. Detection classes enforced inside the STUP threat model (left) contrasted with explicitly excluded properties (right): pre-signing fabrication, general fraud prevention, author-chosen non-disclosure, and naive editor re-saves that strip raster envelopes (detected as `PAYLOAD_MISSING`, never silent).
