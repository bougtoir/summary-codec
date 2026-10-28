# RELEASE SECURITY CHECK — secrets & key hygiene

Date (UTC): 2026-10-06. Scope: `summary_codec/` tree destined for the
public mirror `bougtoir/summary-codec`.

## Scans performed

- `rg "PRIVATE KEY|BEGIN .*PRIVATE|BEGIN OPENSSH"` across the tree:
  no private-key material found.
- `find -name "*.pem" / "*.key" / "*private*"`: no persisted key files.
- `rg "api_key|token|secret|password"`: only innocuous uses (schema
  field names, docs prose); no credential values.
- Key handling review: signing keys are generated in-memory at encode
  time (`Ed25519PrivateKey.generate()` in
  `summarycodec/crypto/__init__.py`) and embedded as the object's
  envelope keypair — these are per-object demonstration keys, not
  long-lived secrets; no real secret is present.
- Test fixtures: contain demo/demo-generated material only; no
  production credentials.
- `.venv`, `__pycache__`, temp files: not tracked; excluded from the
  public sync map by `sync-to-repos.yml` (raw CSVs, `06_MANUSCRIPT/`,
  and bootstrap checks are also excluded from the public mirror).

## Result

**PASS — no secrets, private keys, tokens or credentials present.**

Caveat for release: per-object envelope keypairs are intentionally
embedded and public-by-design (demonstration-grade trust model, see
`08_GATE3/KEY_MANAGEMENT_DESIGN_NOTE.md`); they carry no authority
outside the demo.
