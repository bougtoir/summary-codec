# NATURE METHODS — CURRENT REQUIREMENTS (verified 2026-10-06)

Sources: nature.com/nmeth — "Content Types" (https://www.nature.com/nmeth/content),
"Submission guidelines" (https://www.nature.com/nmeth/submission-guidelines),
"AIP and formatting" (https://www.nature.com/nmeth/submission-guidelines/aip-and-formatting),
"Preparing your submission" (https://www.nature.com/nmeth/submission-guidelines/preparing-your-submission).

## Article type → **Article**

"A report describing a novel method or tool… full technical descriptions…
strong validation data to demonstrate performance, reproducibility,
general applicability." Alternatives (Brief Communication: ≤1,200 w, ≤2
figures) too small for this validation surface; Resource/Analysis types
do not fit.

## Limits (Article)

- **Abstract**: ≤150 words, unreferenced.
- **Main text**: ~3,000 words (≤5,000 with editorial discretion),
  excluding abstract, Methods, references, figure legends.
- **Display items**: ≤6 figures/tables total.
- **Sections**: Introduction (no heading) → Results → Discussion
  → Online Methods; Results+Methods carry topical subheadings;
  Discussion none.
- **References**: ≤50 as guideline; titles required for long-form;
  numeric citations; URL-only sources go in text, not reference list.
- **Extended Data**: ≤10 online-only display items, must be essential.
- **Supplementary Information**: only what is needed to understand and
  replicate; sent to reviewers alongside manuscript.

## Formatting (submission)

- Word or LaTeX (no PDF for final). Any standard font; Symbol font for
  Greek. For initial submission a single combined manuscript file
  (incl. Methods, figures, Extended Data) is acceptable; figure files
  can also be uploaded separately.
- Figures: ≥300 dpi, ≤180 mm width, 5–7 pt sans-serif labels, cited in
  sequence as "Fig. 1" etc.; legends need brief title + per-panel
  description + n, stats, P values; no methodological detail.
- Tables at end of text document; complex tables as separate Excel.
- Equations editable (Word equation editor / OMML accepted).
- Manuscript file must contain author names/affiliations (unless
  double-anonymized review chosen — optional).

## Mandatory content elements

- **Data availability** statement (required).
- **Code availability** statement (required — Nature Portfolio journals
  mandate a code availability section for software-describing work;
  deposit in a recognized repository + DOI strongly expected).
- **Reporting Summary**: Nature Portfolio life-science papers must
  include the Reporting Summary (statistics, software, data items) —
  provided as a separate submission file.
- **Source data**: underlying numerical data for every figure with
  quantitative content, provided per figure.
- Competing interests + funding declarations.
- Cover letter disclosing related manuscripts, prior editor discussions;
  optional suggested/excluded reviewers; not seen by reviewers.

## Policy notes

- Preprints allowed ("In Review" sharing supported).
- Presubmission inquiries accepted.
- Peer review: single-anonymized by default; double-anonymized optional.
- LLMs cannot be authors; LLM use documented in Methods.
- Step-by-step protocols encouraged to be deposited on protocols.io.

## Implications for this package

- 6 main figures exactly at the limit — merge nothing further.
- Abstract drafted ≤150 words.
- Main text target ~3,000–3,400 words.
- Methods = "Online Methods" with bold subheads.
- Reporting Summary + Source Data generated as separate files.
- Code availability → public repo `bougtoir/summary-codec` + release
  v0.1.0 (Zenodo DOI is the standard archive path; flagged in the
  availability section as to-do before submission if DOI not yet minted).
