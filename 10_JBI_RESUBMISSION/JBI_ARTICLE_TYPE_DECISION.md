# JBI Article Type Decision

- **Selected Editorial Manager Article Type:** **Research Paper** (Original Research)
- **Official JBI definition (verified 2026-12-17):**
  > *"Presentation and discussion of a biomedically or clinically motivated system or approach that has required the development of innovative methods rather than the application of established techniques. Motivating applications may be discussed, but the new method should be discussed so that generalizability is clear, ideally with an assessment of its range of applicability. Please choose the article type 'Research Paper' during the submission process."*

## Rationale
1. **Novel informatics methodology:** Summary Codec / STUP introduces a formal object model $O = (V, P, M, C, \Sigma)$ and cumulative, machine-enforced recoverability contracts (L0–L4) that decouple semantic consistency from cryptographic authenticity.
2. **Generalizability demonstrated:** Validated across five common biomedical result-object classes (`mean_sd`, `contingency`, `histogram`, `survival`, `table1`) and three transport formats (SVG, PNG, TIFF) sharing a single format-agnostic core.
3. **Controlled & adversarial evaluation:** 84/84 synthetic encodings, 168 post-signing manipulation stress tests with zero silent acceptance, 15/15 re-signed semantic-mismatch insider forgeries, 12/12 forged level-contract rejections, and 113/113 automated tests.
4. **Independent biomedical reproduction & secondary reuse:** 24/24 objects across three public biomedical cohorts (GBSG2 breast-cancer trial, Wisconsin Diagnostic Breast Cancer, Efron diabetes) independently reproduced and reanalyzed on a clean machine.
5. **State-of-the-art comparison:** Explicit structured comparison (Table 2) against conventional figures, supplementary CSVs, repository deposits, embedded-data figures, C2PA/Content Credentials, and RO-Crate research objects.

## Rejected Alternative Categories
- **Special Communication:** Designed for generalizable lessons from applying *existing* informatics methods or reporting widely adopted community standards (e.g., REDCap, FHIR, OMOP). Summary Codec introduces a new methodology with controlled and adversarial validation, fitting **Research Paper** directly.
- **Methodological Review / Commentary / Editorial:** By invitation only or short commentary; unsuitable for original empirical and methodological validation.
