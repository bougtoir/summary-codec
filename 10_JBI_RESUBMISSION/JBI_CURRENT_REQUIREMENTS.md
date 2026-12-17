# Journal of Biomedical Informatics (JBI) — Current Official Requirements

- **Journal:** Journal of Biomedical Informatics (ISSN 1532-0464, Elsevier; endorsed by the American Medical Informatics Association)
- **Verification date (UTC):** 2026-12-17T00:48:37Z
- **Authoritative sources archived in `RAW_GUIDELINES/`:**
  - Guide for Authors: `https://www.sciencedirect.com/journal/journal-of-biomedical-informatics/publish/guide-for-authors` (`jbi_guide_for_authors_2026-12-17.txt`, SHA-256 `3bf72ab9...`)
  - Open Access Options: `https://www.sciencedirect.com/journal/journal-of-biomedical-informatics/publish/open-access-options` (`jbi_aims_oa_excerpt_2026-12-17.txt`, SHA-256 `e14d2584...`)
  - Elsevier Generative AI Policies for Journals: `https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals` (`elsevier_genai_policy_journals_2026-12-17.txt`, SHA-256 `9cfdf014...`)
- **Submission portal:** Editorial Manager (`https://www.editorialmanager.com/jbi`)
- **Peer review model:** Single anonymized review process (minimum of two independent reviewers after initial editorial assessment).

## 1. Aims & Scope Requirements
- JBI is a methodology journal in biomedical informatics emphasizing **novel methodologies and techniques with general applicability**.
- Papers must:
  1. Focus on a **real-world biomedical or clinical problem**;
  2. Develop a **novel informatics approach** to address the problem;
  3. Evaluate its appropriateness in **comparison to current state-of-the-art (SoA) methods**;
  4. Demonstrate **generalizability** and pragmatic translation/usefulness in biomedical informatics.
- **Healthcare-professional involvement** in motivating the work and evaluation of results is expected by the scope statement.
- **Explicitly in scope:** clinical research informatics, knowledge representation for healthcare, translational bioinformatics, clinical informatics.
- **Explicitly out of scope:** pure signal processing, imaging, medical devices, or communication networks unless combined with knowledge-intensive approaches; routine informatics applications without methodological novelty.

## 2. Article Types & Mandatory Limits
- **Original research:** Select article type **"Research Paper"** during submission.
- **Structured Abstract:** Required headings: **Objective**, **Methods**, **Results**, **Conclusion**; **<= 300 words** total. Standalone; avoid references and non-standard abbreviations (define if essential).
- **Keywords:** **1 to 7 keywords** in English; avoid multi-word phrases using "and" or "of"; avoid non-standard abbreviations.
- **Manuscript Body Structure & Word Limit:**
  - Required numbered sections: **1. Introduction**, **2. Related Work**, **3. Methods**, **4. Results**, **5. Discussion**, **6. Conclusion** (subsections numbered `1.1`, `1.1.1`, etc.; abstract not numbered).
  - **Total body length <= 6,000 words**.
  - **Conclusion** must explicitly state the **applicability** of the research.
  - A Glossary is **not** needed for JBI papers.
- **Figures and Tables Limit:** **Total number of figures and tables <= 8**.
- **Statement of Significance (REQUIRED):**
  - Placed **at the end of Section 1 (Introduction)** as a table **AND** listed as a required submission item (uploaded separately as well).
  - **<= 150 words** total across four exact headings:
    1. `Problem or Issue`
    2. `What is Already Known`
    3. `What this Paper Adds`
    4. `Who would benefit from the new knowledge in this paper`
- **Graphical Abstract (REQUIRED):**
  - Required at submission as a separate file.
  - **At least 1328 pixels wide**, **longest side horizontal**, readable at **13 cm width**.
  - Preferred formats: **TIFF, EPS, PDF, or MS Office files**.
  - General-purpose generative AI image tools must **not** be used to create graphical abstracts; reproducible code-generated vector/raster artwork is compliant.
- **Highlights:** Not listed as required in the JBI Guide for Authors or JBI Submission Checklist (JBI relies on Statement of Significance + Graphical Abstract). An optional `HIGHLIGHTS.txt` (<=85 characters per bullet, 3–5 bullets) is prepared in case Editorial Manager requests it, clearly marked optional.

## 3. Formatting, Figures, Tables, Equations, References
- **File format:** Editable `.docx` (single-column layout) or `.tex`. Remove strikethrough/underline.
- **Title page:** Concise informative title (avoid abbreviations/formulae), full author name(s), affiliations with lowercase superscript letters and full postal address including country, corresponding author email.
- **Math formulae:** Editable text (native Word OMML in `.docx`), not images; variables in italics; display equations numbered consecutively.
- **Tables:** Editable text (not images); placed next to relevant text or on separate pages at end; consecutively numbered; captions above, notes below; avoid vertical rules and cell shading.
- **Figures:** Supplied as **separate files** (`Figure_1`, `Figure_2`, etc.); cited and numbered in order of appearance; captions supplied separately (brief title not on figure itself + description). Vector drawings: EPS/PDF with embedded fonts; raster/color: TIFF/PNG >= 300 dpi (min width 1063 px single column, 2244 px full page; line art >= 1000 dpi).
- **Supplementary material:** Cited in manuscript text; concise caption for each file; published online as received without typesetting.
- **Research data (Option C):** Deposit research data/code in a relevant repository (GitHub is explicitly on JBI's accepted repository list; Zenodo archival DOI also provided) and provide a link during submission.
- **References:** Numbered consecutively in order of appearance in **square brackets** (`[1]`, `[3,6]`). Journal names abbreviated per LTWA. Include DOIs wherever available. Dataset references prefixed with `[dataset]`; software references marked `[software]`.

## 4. Required Declarations & Cover Letter
- **CRediT authorship contribution statement** (required).
- **Declaration of competing interest** (required; also listed as standalone checklist item).
- **Funding:** Standard Elsevier phrasing for unfunded work (*"This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors."* — harmonized with sole-author first person).
- **Declaration of generative AI and AI-assisted technologies in the manuscript preparation process** (required immediately before References when AI tools were used; exact section title and template from Elsevier 2026 policy; research/coding AI tool use also documented reproducibly in Methods).
- **Acknowledgments:** Placed in a separate section directly before References (not on title page).
- **Cover letter:** Short (ideally < 1 page), focused; articulate aim, main findings, JBI Aims & Scope fit, novelty and broader impact; **must NOT include funding information, author declarations, or suggested/opposed reviewers**.

## 5. Publication Model / APC
- **Hybrid journal:** Authors choose **Subscription (no open access publication fee, USD 0 APC)** or Gold Open Access (USD 3,550 excl. taxes; CC BY / CC BY-NC / CC BY-NC-ND).
- **Self-archiving (Subscription):** Green OA accepted manuscript embargo is **12 months**.
- **Selected route:** **Subscription (non-OA, USD 0 APC)** — see `PUBLICATION_MODEL.md`.
