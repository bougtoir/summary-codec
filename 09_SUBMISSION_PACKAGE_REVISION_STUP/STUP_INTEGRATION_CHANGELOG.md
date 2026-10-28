# STUP INTEGRATION CHANGELOG

Scope: manuscript + cover letter + titles/abstract + terminology.
Frozen originals in `09_SUBMISSION_PACKAGE/` left untouched; frozen
evidence, gates, and Phase 1–2 artifacts unchanged.

## Naming
- Adopted **STUP = Scientific Traceability and Usability Protocol** as
  the protocol layer; Summary Codec remains the ecosystem/software
  name. Project NOT renamed (per §"do not rename unless clearly
  superior" — Summary Codec stays).

## Manuscript (MAIN_MANUSCRIPT_STUP_REVISED.md)
- Title → "Summary Codec enables selectively recoverable and
  verifiable scientific figures and tables" (preferred §10 option).
- Intro rewritten problem-first: methods evolve after publication;
  terminal result objects; concrete reuse examples; distinguishes
  supplementary data / repositories / machine-readable figures /
  embedded data / provenance standards; names the missing capability;
  introduces Summary Codec + STUP first-use definition verbatim.
- Core novelty logic inserted verbatim: "Data embedding is not the
  novelty. STUP defines a level-aware scientific contract…" + the
  declared-level → mandatory contract → verifiable status chain.
- Results sections retitled/reframed:
  - §2 → "STUP rejects unsupported recoverability-level claims" (T7
    wording per spec, exact frozen counts).
  - §3 → "STUP detects semantic mismatch after valid re-signing" (T6
    headline wording per spec).
  - §5 → "Post-signing stress tests: no silent acceptance" (T3 framed
    as post-signing integrity/provenance stress tests).
  - §6 → "Recovery contracts stay usable outside the authoring
    environment" (T4 wording per spec).
- Discussion sharpened with the container-vs-contract distinction, the
  prominent limitation sentence ("STUP can expose inconsistency with a
  declared post-signing contract, but it cannot establish that the
  source data were truthful before signing"), and the single permitted
  memorable line.
- Methods: "Recovery levels" → "STUP recovery levels" with protocol
  definition; validation engine + adapters updated to attribute
  semantics to the STUP layer.
- References, statistics, availability statements: unchanged (frozen
  numbers only).

## Cover letter (COVER_LETTER_STUP_REVISED.md)
- Rewritten per §8: opening = status-change sentence; second paragraph
  = STUP introduction verbatim; negative novelty list; T6/T7/
  cross-format/independent reproduction emphasized; boundaries stated;
  closing ties to thesis. Heat audit 18/20.

## Figures
- Lightweight label revisions only (§6): Figure 1 panel b step 5
  relabeled "recompute V from P"; step 6 "run STUP level contract";
  Figure 2 panel a bars now read "Lk → STUP contract k" labels via the
  same generator script (Figure_1/2 revised copies in this directory's
  FIGURES_REVISED/). No redraw of data panels.

## Not changed
- Gate scores (G1 GO, G2 29/32, G3 35/40), frozen evidence CSVs/JSON,
  software code, spec docs, Survival Comb, Prediction Comb, Phase 3/4.
