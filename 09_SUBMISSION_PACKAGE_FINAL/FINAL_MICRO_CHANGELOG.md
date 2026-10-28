# FINAL MICRO-FINISHING CHANGELOG

Exactly the 3 intended substantive edits + 1 mechanical placeholder.
Sources: STUP revision copies in `09_SUBMISSION_PACKAGE_REVISION_STUP/`.

## Edit 1 — Cover letter: NM-fit reframed to life-science methods
- Before: "Why Nature Methods: this is a method for scientific
  publishing itself."
- After: "this is a method for preserving the computational usability
  and verifiability of life-science results after publication — the
  survival curves, contingency tables and baseline characteristic
  tables on which biomedical inference runs." Ambition preserved;
  generic-infrastructure framing removed.

## Edit 2 — Introduction: collegial boundary for adjacent approaches
- Before: "All of these solutions treat the *container*: where data are
  stored, how they are packaged, or what happened to the file."
- After: "These approaches address complementary parts of preservation,
  packaging, execution and provenance, but they do not by themselves
  define a standardized, level-specific contract for what must remain
  recoverable from an individual published result object — nor do they
  make such a declaration independently testable." FAIR, RO-Crate,
  executable papers, repositories and provenance standards are no
  longer caricatured; the novelty boundary is unchanged.

## Edit 3 — Cover letter: one why-now sentence
- Added once, inside the STUP-introduction paragraph: "As life-science
  analyses become increasingly computational and methods continue to
  evolve after publication, the inability to determine what a published
  result still supports has become a practical limit on reproducibility
  and reuse."

## Mechanical
- Code availability: replaced the prose DOI note with the literal
  marker `[ZENODO DOI TO BE INSERTED BEFORE SUBMISSION]` (per prompt
  §6; no DOI invented).

## Late edit (release-prep prompt §1) — cover letter recovery wording
- Before: "From the published Kaplan–Meier figure alone, a reader
  recovers a log-rank comparison, restricted mean survival time and
  landmark survival never needed to draw the figure."
- After: "From the published Summary Codec Kaplan–Meier object, a
  reader can recover a log-rank comparison, restricted mean survival
  time and landmark survival that were not required to draw the
  original figure."
- Reason: previous wording could be read as recovery from visible
  pixels alone; recovery is from the Summary Codec object, and "can
  recover" avoids implying automatic recovery.

## Preserved (verified, not edited)
- "A signed figure can still be scientifically inconsistent; STUP is
  designed to detect that distinction." — retained verbatim.
- All frozen numbers, threat model, terminology split, gate scores.
- No other sentences touched.
