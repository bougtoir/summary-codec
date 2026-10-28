# FINAL HOSTILE REVIEW — Summary Codec v0.1.0 / Nature Methods package

24 anticipated reviewer attacks, classified: FATAL / MAJOR / MINOR / ALREADY-ADDRESSED.

| # | Attack | Class | Status |
|---|--------|-------|--------|
| 1 | "Signature proves truth" strawman | ALREADY-ADDRESSED | manuscript explicitly separates cryptographic validity ≠ semantic validity ≠ scientific truth (§STUP detects…, Limitations) |
| 2 | Insider forgery (re-hash + re-sign) goes undetected | FATAL → ALREADY-ADDRESSED | SEMANTIC_MISMATCH demonstrated on 15 forged objects; cryptographic checks pass, semantic check catches it |
| 3 | Payload strip → silent VALID | ALREADY-ADDRESSED | returns PAYLOAD_MISSING; never silent (168-case matrix) |
| 4 | Editor re-save destroys envelope | MAJOR → DISCLOSED | ancillary-chunk loss detected as PAYLOAD_MISSING, not VALID; mitigation paths disclosed (Ext Data Fig.2, Limitations) |
| 5 | Level claim without enforcement | ALREADY-ADDRESSED | LEVEL_NOT_SATISFIED on all 12 forged declarations; encode refuses unprovable claims |
| 6 | DPI/render change flagged as tamper | MINOR → ADDRESSED | render-only change → PARTIALLY_VERIFIABLE with stage attribution (DPI test, PNG render-hash differs, semantic hash identical) |
| 7 | attach() fakes provenance | MAJOR → ADDRESSED | external attach returns PARTIALLY_VERIFIABLE, never VALID; weaker-provenance stated in Methods + manuscript |
| 8 | max-size silently drops content | CHECKED | compresses/degrades loudly; no silent drop (encode options verified in wheel E2E) |
| 9 | Benchmark numbers inconsistent manuscript vs Ext Data | MAJOR → FIXED | single canonical registry (medians); Fig.4b legend + Ext Data Fig.1 corrected |
| 10 | Fig.6 uncited / Ext Data Fig.1 missing | MINOR → FIXED | Fig.6 cited in threat-model sentence; Ext Data renumbered 2–4 → 1–3 (files + refs) |
| 11 | Fabricated/unverifiable references | FATAL → FIXED | Ref 10 replaced (Hinsen 2011, verified); Refs 14/20/22 corrected; Ref 24 verified correct |
| 12 | Math as plain text/Unicode in docx | MINOR → FIXED | O=(V,P,M,C,Σ) and SHA256 formula emitted as real OMML (6 m:oMath nodes) |
| 13 | Markdown residue in docx | MINOR → CHECKED | zero `**`, backticks, `$$`, LaTeX in document.xml |
| 14 | Overclaim: fraud prevention / publisher replacement | MAJOR → ADDRESSED | Limitations state scope boundary; "authenticity" used only in derivational sense |
| 15 | "DSAI" sold as design | MINOR → FIXED | Derivation-chain paragraph describes D→A→S→I hashes factually, no branding claim |
| 16 | L0 claim "nothing verified" | ALREADY-ADDRESSED | L0 returns VALID only on true visual/hash checks; semantic checks N/A — disclosed |
| 17 | Verify slower than claimed | MINOR → CHECKED | medians 2.4–4.6 ms ≤ "2–5 ms" claim; max 35 ms disclosed in registry |
| 18 | Keys embedded / credentials in package | SECURITY → CHECKED | zero secrets/keys/paths in package, wheel, sdist, examples (grep audit clean) |
| 19 | Test count stale (101) | MINOR → FIXED | 113 tests, all passing; manuscript updated ×3 |
| 20 | Reanalysis numbers hand-picked | ALREADY-ADDRESSED | χ²/RMST/S(1000)/SMD all regenerate from reanalysis_results.json on clean run |
| 21 | Public mirror stale → reproducibility claim unverifiable | PROCESS → DISCLOSED | PUBLIC REPRODUCTION NOT YET EXECUTED (mirror last synced pre-#623); disclosed honestly in HANDOFF |
| 22 | Object classes cherry-picked | MINOR → ADDRESSED | 5 classes × all levels × 3 formats + 7-dataset matrix + 3 real cohorts |
| 23 | Ed25519 misuse / fingerprint confusion | MINOR → CHECKED | re-sign updates visible fingerprint correctly; fingerprint ≠ truth stated |
| 24 | "Reanalysis ≠ reproduction" | ALREADY-ADDRESSED | manuscript presents reanalysis as distinct demonstration on GBSG2 |

No surviving FATAL. No silent-VALID path exists in the validator (checked:
every early-exit returns a non-VALID status; VALID only on the full pass).
