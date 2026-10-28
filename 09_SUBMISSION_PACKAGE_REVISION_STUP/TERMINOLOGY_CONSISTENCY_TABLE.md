# TERMINOLOGY CONSISTENCY TABLE

| Term | Meaning | Allowed scope |
|------|---------|---------------|
| Summary Codec | whole method/software ecosystem | general |
| STUP (Scientific Traceability and Usability Protocol) | protocol layer within Summary Codec | recovery levels + contracts + semantic/provenance verification |
| Recoverability level | L0–L4 declared claim | declared scientific capability |
| Validation contract | mandatory checks for each level | machine-verifiable |
| Semantic validity | payload/result scientific consistency | not truth |
| Cryptographic validity | integrity/signature validity | not semantic consistency |

## Usage rules applied
- First formal mention (Intro ¶2): "the Scientific Traceability and
  Usability Protocol (STUP), a protocol layer that links each declared
  recoverability level (L0–L4) to a mandatory, machine-verifiable
  validation contract" — matches the mandated first-use definition.
- "STUP" used only for protocol/contract-layer references; "Summary
  Codec" for the whole framework/software/CLI.
- Abstract uses STUP once; cover letter once per paragraph at most.
- Central logic kept consistent everywhere: *declared recovery level →
  mandatory STUP validation contract → independently verifiable status*.

## Consistency check (occurrences)
- Manuscript: STUP defined once, then used for contract/level/semantic
  machinery (Methods §STUP recovery levels, validation engine); Summary
  Codec used for ecosystem/container/implementation/CLI. No loose
  alternation.
- Cover letter: STUP = protocol; Summary Codec = implementation. PASS.
- Title/abstract/keywords: title keeps Summary Codec (non-acronym);
  abstract defines STUP once. PASS.
- Figure legends: Fig. 1 = object model (Summary Codec architecture +
  STUP check suite); Fig. 2 = STUP contracts L1–L4. PASS.
