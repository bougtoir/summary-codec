# Table 2. Comparison of approaches for biomedical research-result reuse and verification

| Approach | Visible result preserved | Payload linked to object | Declared recoverability level | Executable level contract | Semantic consistency validation | Cryptographic integrity | Provenance support | Secondary-analysis guarantee | Canonical data recovery guarantee | Independent of separate repository | Behavior under metadata stripping |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Conventional figure or table | Yes | No | No | No | No | No | No | No | No | Yes (visual only) | Visual intact; no metadata |
| Figure plus supplementary CSV | Yes | External link only | No | No | No | No | Optional manual | Unverified | Unverified | No | Link or file easily detached |
| Repository deposit (FAIR archive) | Separate | External link only | No (dataset metadata) | No | No | Checksum on deposit | Repository metadata | Unverified at figure level | Dataset-level only | No | Unaffected if external link persists |
| Embedded-data figure (ad-hoc) | Yes | Yes (embedded) | No | No | No | Optional | Optional | Unverified | Unverified | Yes | Embedded data dropped silently |
| C2PA / Content Credentials [18] | Yes | Yes (manifest) | No | No | No | Yes (PKI-backed) | Yes (edit history) | No | No | Yes | Manifest lost; detected as absent |
| Research Object / RO-Crate [9,10] | Packaged | Yes (bundle) | No (package metadata) | No | No | Optional checksums | Yes (PROV/JSON-LD) | Workflow-dependent | Package-dependent | No (archive bundle) | N/A (external package) |
| Summary Codec / STUP (this work) | Yes (pixel-identical) | Yes (embedded envelope) | Yes (L0-L4) | Yes (enforced) | Yes (recomputed equivalence) | Yes (demo Ed25519) | Yes (ordered chain) | Yes (at L3-L4) | Yes (hash-checked at L4) | Yes (self-contained) | Detected as `PAYLOAD_MISSING` (never silent) |

*Notes:* Feature marks reflect capabilities demonstrably supported by each approach's core specification rather than hypothetical extensions. Summary Codec/STUP is complementary to FAIR repositories, RO-Crate bundles, and C2PA Content Credentials: repositories provide durable external archival and governance for sensitive or large datasets, RO-Crate packages multi-artifact studies, and C2PA provides institutional PKI-backed media provenance, whereas STUP binds a machine-verifiable recoverability and semantic-consistency contract directly to an individual published figure or table.
