"""Attach a STUP envelope to an externally generated scientific figure.

External attachment is deliberately weaker than Summary Codec generation:
the payload can be verified and recovered, but the package cannot prove that
the visible pixels were derived from the supplied data unless it generated
the figure itself. Such objects verify as PARTIALLY_VERIFIABLE rather than
silently claiming full derivational authenticity.
"""

from __future__ import annotations

import json
import uuid

from . import crypto, formats, provenance
from .core import CODEC_VERSION, Level, canonical_json, sha256_hex
from .core.codec import _mandatory_checks, build_payload


def attach(figure_path: str, obj, level: Level, out_path: str,
           private_key=None, actor: str = "author",
           external_refs: list[str] | None = None) -> dict:
    level = Level(level)
    with open(figure_path, "rb") as fh:
        visible_container = fh.read()
    adapter = formats.detect(visible_container)
    if adapter is None:
        raise ValueError("FORMAT_UNSUPPORTED")
    visible = adapter.strip_envelope(visible_container)

    priv = private_key or crypto.generate_keypair()[0]
    pub = priv.public_key()
    pub_pem = crypto.public_key_pem(pub)
    fingerprint = crypto.key_fingerprint(pub)

    payload = build_payload(
        obj, level, render_spec=None, generation_mode="external")
    payload_hash = sha256_hex(canonical_json(payload))
    visible_hash = sha256_hex(adapter.visible_bytes(visible))

    manifest = {
        "codec": "summary-codec",
        "codec_version": CODEC_VERSION,
        "object_id": f"sc-{uuid.uuid4().hex[:12]}",
        "object_class": obj.object_class,
        "declared_level": level.value,
        "created_utc": provenance.utcnow(),
        "format": adapter.name,
        "visible_hash": visible_hash,
        "rendered_image_hash": visible_hash,
        "scientific_semantic_hash": payload.get("scientific_semantic_hash"),
        "generation_mode": "external",
        "payload_hash": payload_hash,
        "signature_scheme": "Ed25519",
        "signature_fingerprint": fingerprint,
        "public_key_pem": pub_pem,
        "provenance": {
            "chain": provenance.make_chain([
                ("attached", actor, f"external figure; object_class={obj.object_class}"),
                ("analyzed", actor, payload["analysis_spec"]["method"]),
                ("signed", actor, f"Ed25519:{fingerprint}"),
            ]),
            "external_refs": external_refs or [figure_path],
        },
        "contract": {
            "equivalence_rule": obj.equivalence_rule,
            "mandatory_checks": _mandatory_checks(level, "external"),
            "secondary_queries": payload.get("secondary_queries", []),
            "canonical_sha256": payload.get("canonical_sha256"),
            "generation_provenance": "external_not_derivationally_verified",
        },
        "rounding_rule": obj.rounding,
    }
    manifest["manifest_hash"] = sha256_hex(canonical_json(manifest))
    manifest["object_hash"] = sha256_hex(
        (manifest["visible_hash"] + manifest["payload_hash"] +
         manifest["manifest_hash"]).encode("ascii"))
    signature = {
        "alg": "Ed25519",
        "public_key_pem": pub_pem,
        "fingerprint": fingerprint,
        "sig": crypto.sign(priv, manifest["manifest_hash"], payload_hash),
    }
    envelope = json.dumps({
        "manifest": manifest, "payload": payload, "signature": signature
    }, sort_keys=True).encode("utf-8")
    out = adapter.embed(visible, envelope)
    with open(out_path, "wb") as fh:
        fh.write(out)
    return manifest
