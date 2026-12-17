# Statement of Significance

| Heading | Statement |
|---|---|
| **Problem or Issue** | Published biomedical figures and tables (such as Kaplan-Meier curves, Table 1 summaries, and 2x2 tables) are human-readable but computationally terminal: no machine-verifiable contract specifies what data, analyses, or secondary queries remain recoverable from the result object itself. |
| **What is Already Known** | FAIR repositories, RO-Crate research objects, executable papers, and C2PA provenance standards improve archival preservation, packaging, and edit-history tracking, but none enforces a level-specific recoverability and semantic-consistency contract inside an individual figure or table. |
| **What this Paper Adds** | Summary Codec implements the Scientific Traceability and Usability Protocol (STUP), binding cumulative recoverability levels (L0-L4) to automated integrity, semantic-equivalence, and query-execution checks across SVG, PNG, and TIFF, detecting semantic mismatches even after valid cryptographic re-signing. |
| **Who would benefit from the new knowledge in this paper** | Clinical researchers, biomedical informaticians, evidence-synthesis teams, peer reviewers, and journal editors who verify, reproduce, or reanalyze published biomedical results. |
