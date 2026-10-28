"""User-visible signing and re-signing of Summary Codec objects."""

from __future__ import annotations

import json

from . import crypto, formats, provenance
from .core import canonical_json, sha256_hex
from .objects import REGISTRY


def resign(path: str, out_path: str, private_key, actor: str = "author") -> dict:
    with open(path, "rb") as fh:
        container = fh.read()
    adapter = formats.detect(container)
    if adapter is None:
        raise ValueError("FORMAT_UNSUPPORTED")
    raw = adapter.extract(container)
    if raw is None:
        raise ValueError("PAYLOAD_MISSING")
    env = json.loads(raw.decode("utf-8"))
    manifest, payload = env["manifest"], env["payload"]

    pub = private_key.public_key()
    pub_pem = crypto.public_key_pem(pub)
    fingerprint = crypto.key_fingerprint(pub)

    # If the signature is visibly badged, re-render the figure with the new
    # fingerprint so that visible attribution and cryptographic attribution
    # cannot silently diverge. A true L0 object carries no source data, so a
    # visible badge cannot be safely rewritten without the original inputs.
    render_spec = payload.get("render_spec")
    if payload.get("signature_badge_text") and "inputs" not in payload:
        raise ValueError(
            "cannot re-sign a visual-only L0 object with a visible signature "
            "badge without source inputs; regenerate it from source instead"
        )
    if payload.get("signature_badge_text") and render_spec:
        from .rendering import RenderSpec, render_visible
        obj = REGISTRY[payload["object_class"]](
            payload["inputs"], title=payload.get("title", ""),
            rounding=payload.get("rounding_rule", "2"))
        badge = f"STUP signed {fingerprint}"
        payload["signature_badge_text"] = badge
        visible = render_visible(
            obj, manifest["format"], payload["displayed"],
            RenderSpec(**render_spec), badge)
    else:
        visible = adapter.strip_envelope(container)

    visible_hash = sha256_hex(adapter.visible_bytes(visible))
    payload_hash = sha256_hex(canonical_json(payload))

    manifest["visible_hash"] = visible_hash
    manifest["rendered_image_hash"] = visible_hash
    manifest["payload_hash"] = payload_hash
    manifest["public_key_pem"] = pub_pem
    manifest["signature_fingerprint"] = fingerprint
    provenance.append(
        manifest.setdefault("provenance", {}).setdefault("chain", []),
        "signed", actor, f"Ed25519:{fingerprint}",
    )
    manifest.pop("manifest_hash", None)
    manifest.pop("object_hash", None)
    manifest["manifest_hash"] = sha256_hex(canonical_json(manifest))
    manifest["object_hash"] = sha256_hex(
        (manifest["visible_hash"] + manifest["payload_hash"] +
         manifest["manifest_hash"]).encode("ascii")
    )

    signature = {
        "alg": "Ed25519",
        "public_key_pem": pub_pem,
        "fingerprint": fingerprint,
        "sig": crypto.sign(private_key, manifest["manifest_hash"], payload_hash),
    }
    envelope = json.dumps({
        "manifest": manifest, "payload": payload, "signature": signature
    }, sort_keys=True).encode("utf-8")
    out = adapter.embed(visible, envelope)
    with open(out_path, "wb") as fh:
        fh.write(out)
    return {
        "object_id": manifest.get("object_id"),
        "signature_fingerprint": fingerprint,
        "visible_badge": bool(payload.get("signature_badge_text")),
        "out": out_path,
    }
