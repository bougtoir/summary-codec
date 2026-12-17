# Supplementary Material — Journal of Biomedical Informatics

## Supplementary Figures

**Supplementary Fig. S1. Encoding, decoding, and verification latency across formats.**
Median wall-clock latency across SVG, PNG, and TIFF containers for Summary Codec v0.1.0 (encode: 2 ms SVG, 70 ms PNG, 61 ms TIFF, dominated by figure rasterization; decode: <1 ms; verify: 2–5 ms). File: `Supplementary_Fig_S1_benchmarks.{png,svg,tiff}`.

**Supplementary Fig. S2. Naive editor re-save behavior across transport formats.**
Outcome of re-saving encoded SVG, PNG, and TIFF files through standard image libraries that strip unrecognized ancillary chunks or private tags: raster containers degrade to `PAYLOAD_MISSING` (detected, never silent), illustrating a shared constraint of all embedded-credential systems. File: `Supplementary_Fig_S2_resave.{png,svg,tiff}`.

**Supplementary Fig. S3. Architectural complementarity between Summary Codec/STUP and C2PA Content Credentials.**
Layered boundary showing how W3C PROV-O and C2PA record file authorship and edit history (*what happened to the file*), whereas STUP enforces recoverability and semantic consistency (*what can be recomputed from the result and whether it still matches*), with an interoperability path via C2PA assertions or ingredient hashes. File: `Supplementary_Fig_S3_C2PA_complementarity.{png,svg,tiff}`.

## Supplementary Tables

**Supplementary Table S1. Synthetic object-class and format verification matrix (`Supplementary_Table_S1_object_class_matrix.csv`).**
Complete 84-row verification matrix across seven synthetic datasets, four recovery levels (L1–L4), and three transport formats (SVG, PNG, TIFF); 84/84 verified as `VALID`.

**Supplementary Table S2. Post-signing manipulation stress-test classification summary (`Supplementary_Table_S2_manipulation_detail.csv`).**
Status distribution across 168 manipulated containers spanning eight post-signing conditions (native, copied, re-saved, metadata-stripped, payload-swapped, visibly altered, format-converted, and corrupted); zero silent `VALID` classifications.

**Supplementary Table S3. Independent biomedical reproduction and secondary-reanalysis results (`Supplementary_Table_S3_reproduction.csv`).**
Clean-environment reproduction log for all 24 biomedical result objects across GBSG2, WDBC, and Efron diabetes cohorts (24/24 `VALID`, 24/24 reproduced, 24/24 prespecified secondary queries executed).
