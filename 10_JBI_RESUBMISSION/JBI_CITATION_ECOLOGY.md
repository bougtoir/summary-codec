# JBI Citation Ecology Audit

- **Audit date:** 2026-12-17
- **Policy:** Add JBI and biomedical-informatics citations **only** where substantively relevant to reproducible biomedical informatics, FAIR clinical data sharing, data provenance, and machine-actionable research objects. Zero citation-gaming.
- **Verification:** All added JBI references were verified directly via the Crossref REST API (`https://api.crossref.org/works/<doi>`). All 26 retained references from the Nature Methods manuscript were cross-checked for exact bibliographic details, LTWA journal abbreviations, and DOIs.

## Substantive JBI Additions (6 Verified References)
| Ref # (JBI order) | Citation (Crossref-verified) | Substantive Role in Manuscript |
|---|---|---|
| `[4]` | L. McIntosh, C. Hudson-Vitale, F. Prior, Special Issue on Reproducible Research for Biomedical Informatics, J. Biomed. Inform. 59 (2016) 317–318. https://doi.org/10.1016/j.jbi.2015.12.011. | Frames reproducibility specifically as a biomedical informatics challenge spanning protocols, code, datasets, and metadata under protected-data constraints (Section 1). |
| `[7]` | R.D. Kush, D. Warzel, M.A. Kush, A. Sherman, E.A. Navarro, R. Fitzmartin, F. Pétavy, J. Galvez, L.B. Becnel, F.L. Zhou, N. Harmon, B. Jauregui, T. Jackson, L. Hudson, FAIR data sharing: The roles of common data elements and harmonization, J. Biomed. Inform. 107 (2020) 103421. https://doi.org/10.1016/j.jbi.2020.103421. | Contextualizes FAIR clinical-research data sharing and harmonization at the repository/dataset level, contrasting with per-object result recoverability (Sections 1, 2). |
| `[11]` | M.M. Wagner, W.R. Hogan, J.D. Levander, M. Diller, Towards Machine-FAIR: Representing software and datasets to facilitate reuse and scientific discovery by machines, J. Biomed. Inform. 154 (2024) 104647. https://doi.org/10.1016/j.jbi.2024.104647. | Directly motivates machine-actionable semantic constraints on biomedical research digital objects; Summary Codec/STUP complements Machine-FAIR by binding executable recoverability contracts to published figures and tables (Sections 1, 2, 5). |
| `[19]` | V. Curcin, E. Fairweather, R. Danger, D. Corrigan, Templates as a method for implementing data provenance in decision support systems, J. Biomed. Inform. 65 (2017) 1–21. https://doi.org/10.1016/j.jbi.2016.10.022. | Establishes provenance-template capture in medical research and learning health systems, clarifying the boundary between workflow provenance and STUP post-publication result-object contracts (Section 2). |
| `[20]` | A. Raboudi, M. Allanic, D. Balvay, P.-Y. Hervé, T. Viel, T. Yoganathan, F. Frouin, B. Tavitian, E. Chereul, C. Léger, A.B.S. Gabsi, B. Gibaud, C. Barillot, The BMS-LM ontology for biomedical data reporting throughout the lifecycle of a research study: From data model to ontology, J. Biomed. Inform. 127 (2022) 104007. https://doi.org/10.1016/j.jbi.2022.104007. | Represents lifecycle provenance/metadata ontologies for biomedical studies, distinct from object-level semantic recomputation (Section 2). |
| `[21]` | M. Wack, A. Coulet, A. Burgun, B. Rance, Enhancing clinical data warehousing with provenance data to support longitudinal analyses and large file management: The gitOmmix approach for genomic and image data, J. Biomed. Inform. 163 (2025) 104788. https://doi.org/10.1016/j.jbi.2025.104788. | Recent JBI work on provenance-backed clinical data warehousing for longitudinal reproducibility; complementary to self-verifying published result artifacts (Section 2, 5). |

## Retained Core References (26 Verified References)
- Reproducibility foundations: Baker (2016), Munafò et al. (2017), Peng (2011), Vandewalle et al. (2009), Gavish & Donoho (2012).
- FAIR, Research Objects, Executable & Semantic Publishing: Wilkinson et al. (2016), Gentleman & Temple Lang (2007), Bechhofer et al. (2013), Soiland-Reyes et al. (2022), De Smedt et al. (2020), Hinsen (2011), Maciocci et al. (2019), Shotton (2009), Groth et al. (2010), Clark et al. (2014).
- Provenance & Image Integrity: Lebo et al. / W3C PROV-O (2013), C2PA v2.1 (2024), Bik et al. (2016), Cromey (2010).
- Biomedical Cohorts & Statistical Methods: Schumacher et al. / GBSG2 (1994), Wolberg et al. / WDBC (1993, UCI DOI `10.24432/C5DW2B`), Efron et al. (2004), Kaplan & Meier (1958), Peto & Peto (1972), Royston & Parmar (2013).
- Software Archive: Onishi (2026), Summary Codec v0.1.0, Zenodo `https://doi.org/10.5281/zenodo.24773589`.

## Total Reference Count
- **32 references**, numbered `[1]`–`[32]` strictly in order of first appearance in the JBI manuscript (Section 1 → Section 2 → Section 3 → Section 4 → Section 5 → Code availability).
- Format: Elsevier / JBI numbered style (`[n]`), LTWA journal abbreviations, full DOIs included where available, `[dataset]` / `[software]` tags per JBI Guide for Authors.
