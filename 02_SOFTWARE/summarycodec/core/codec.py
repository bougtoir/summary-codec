"""Encode pipeline: build O = (V, P, M, C, Σ) and embed in a container.

Summary Codec delegates analysis and drawing to established scientific
libraries, then binds the complete D→A→S→I derivation chain to a STUP
recoverability contract.
"""

from __future__ import annotations

import json
import uuid

from ..core import CODEC_VERSION, Level, canonical_json, sha256_hex
from .. import crypto, formats, provenance
from ..rendering import (
    RenderSpec,
    normalize_render_spec,
    parse_size,
    render_visible,
    visible_hash_for_bytes,
)


def _mandatory_checks(level: Level, generation_mode: str = "summarycodec") -> list[str]:
    if level.rank == 0:
        return ["envelope_present", "hash_chain", "signature", "visible_hash"]
    checks = [
        "envelope_present", "hash_chain", "signature",
        "displayed_recomputed", "semantic_equivalence",
        "scientific_semantic_hash",
    ]
    if generation_mode == "summarycodec":
        checks.append("render_reproduced")
    if level.rank >= 2:
        checks.append("analysis_reproduced")
    if level.rank >= 3:
        checks.append("secondary_queries_executable")
    if level.rank >= 4:
        checks.append("canonical_dataset_hash")
    return checks


def build_payload(obj, level: Level, *, render_spec: RenderSpec | None = None,
                  generation_mode: str = "summarycodec",
                  signature_badge_text: str | None = None) -> dict:
    if level.rank == 0:
        payload = {
            "object_class": obj.object_class,
            "level": level.value,
            "title": obj.title,
            "generation_mode": generation_mode,
            "payload_scope": "none",
        }
        if render_spec is not None:
            payload["render_spec"] = render_spec.to_dict()
        if signature_badge_text:
            payload["signature_badge_text"] = signature_badge_text
        return payload

    results = obj.analyze()
    displayed = obj.displayed(results)
    scene = obj.semantic_scene(results, displayed)
    payload = {
        "object_class": obj.object_class,
        "level": level.value,
        "title": obj.title,
        "rounding_rule": obj.rounding,
        "analysis_spec": {
            "object_class": obj.object_class,
            "method": f"{obj.object_class}.analyze",
        },
        "inputs": obj.inputs,
        "analysis_results": results,
        "displayed": displayed,
        "semantic_scene": scene,
        "scientific_semantic_hash": sha256_hex(canonical_json(scene)),
        "generation_mode": generation_mode,
        "payload_scope": "analysis_inputs",
    }
    if render_spec is not None:
        payload["render_spec"] = render_spec.to_dict()
    if signature_badge_text:
        payload["signature_badge_text"] = signature_badge_text
    if level.rank >= 3:
        qnames = list(obj.secondary_queries())
        if not qnames:
            raise ValueError(
                f"L3 declared but {obj.object_class} has no secondary queries"
            )
        payload["secondary_queries"] = qnames
    if level.rank >= 4:
        from ..objects.base import encode_dataset_canonical
        payload["canonical_sha256"] = sha256_hex(
            encode_dataset_canonical(obj.canonical_dataset())
        )
    return payload


def encode(obj, fmt: str, level: Level, out_path: str,
           private_key=None, actor: str = "author",
           external_refs: list[str] | None = None,
           render_spec: RenderSpec | dict | None = None,
           max_size: str | int | None = None,
           generation_mode: str = "summarycodec") -> dict:
    level = Level(level)
    adapter = formats.get(fmt)

    if render_spec is None:
        spec = normalize_render_spec()
    elif isinstance(render_spec, RenderSpec):
        spec = render_spec
    else:
        spec = normalize_render_spec(**render_spec)

    priv = private_key or crypto.generate_keypair()[0]
    pub = priv.public_key()
    pub_pem = crypto.public_key_pem(pub)
    fingerprint = crypto.key_fingerprint(pub)
    badge = f"STUP signed {fingerprint}" if spec.signature_badge else None

    payload = build_payload(
        obj, level, render_spec=spec, generation_mode=generation_mode,
        signature_badge_text=badge,
    )
    if level.rank == 0:
        displayed = obj.displayed(obj.analyze())
    else:
        displayed = payload["displayed"]
    visible = render_visible(obj, fmt, displayed, spec, badge)
    visible_hash = visible_hash_for_bytes(fmt, visible)

    payload_hash = sha256_hex(canonical_json(payload))

    manifest = {
        "codec": "summary-codec",
        "codec_version": CODEC_VERSION,
        "object_id": f"sc-{uuid.uuid4().hex[:12]}",
        "object_class": obj.object_class,
        "declared_level": level.value,
        "created_utc": provenance.utcnow(),
        "format": fmt,
        "visible_hash": visible_hash,
        "rendered_image_hash": visible_hash,
        "scientific_semantic_hash": payload.get("scientific_semantic_hash"),
        "generation_mode": generation_mode,
        "render_spec": spec.to_dict(),
        "payload_hash": payload_hash,
        "signature_scheme": "Ed25519",
        "signature_fingerprint": fingerprint,
        "public_key_pem": pub_pem,
        "provenance": {
            "chain": provenance.make_chain(
                [
                    ("created", actor, f"object_class={obj.object_class}"),
                    *([] if level.rank == 0 else [
                        ("analyzed", actor, payload["analysis_spec"]["method"])
                    ]),
                    ("rendered", actor, f"format={fmt}; dpi={spec.dpi}; "
                                        f"size={spec.width_px}x{spec.height_px}"),
                    ("signed", actor, f"Ed25519:{fingerprint}"),
                ]
            ),
            "external_refs": external_refs or [],
        },
        "contract": {
            "equivalence_rule": obj.equivalence_rule,
            "mandatory_checks": _mandatory_checks(level, generation_mode),
            "secondary_queries": payload.get("secondary_queries", []),
            "canonical_sha256": payload.get("canonical_sha256"),
        },
        "rounding_rule": obj.rounding,
    }
    manifest["manifest_hash"] = sha256_hex(canonical_json(manifest))
    manifest["object_hash"] = sha256_hex(
        (manifest["visible_hash"] + manifest["payload_hash"] +
         manifest["manifest_hash"]).encode("ascii")
    )

    sig = crypto.sign(priv, manifest["manifest_hash"], payload_hash)
    envelope = json.dumps({
        "manifest": manifest,
        "payload": payload,
        "signature": {
            "alg": "Ed25519",
            "public_key_pem": pub_pem,
            "fingerprint": fingerprint,
            "sig": sig,
        },
    }, sort_keys=True).encode("utf-8")

    container = adapter.embed(visible, envelope)
    limit = parse_size(max_size)
    if limit is not None and len(container) > limit:
        raise ValueError(
            f"{level.value} contract requires {len(container)} bytes, "
            f"exceeding requested max_size={limit}; no data were discarded"
        )
    with open(out_path, "wb") as fh:
        fh.write(container)
    return manifest
