"""Reproduce analysis, semantic scene, and rendering from an encoded object."""

from __future__ import annotations

from .core import canonical_json, sha256_hex
from .decoders import detect_and_extract
from .objects import REGISTRY
from .rendering import RenderSpec, render_visible, visible_hash_for_bytes


def reproduce(path: str, out_path: str | None = None) -> dict:
    adapter, env = detect_and_extract(path)
    if adapter is None or env is None or env.get("__corrupt__"):
        raise ValueError("object is not reproducible")
    manifest, payload = env["manifest"], env["payload"]
    obj = REGISTRY[payload["object_class"]](
        payload["inputs"], title=payload.get("title", ""),
        rounding=payload.get("rounding_rule", "2"))

    results = obj.analyze()
    displayed = obj.displayed(results)
    scene = obj.semantic_scene(results, displayed)
    semantic_hash = sha256_hex(canonical_json(scene))

    spec_dict = payload.get("render_spec") or {
        "dpi": 100, "width_px": 640, "height_px": 400,
        "png_compress_level": 6, "tiff_compression": None,
        "signature_badge": False,
    }
    spec = RenderSpec(**spec_dict)
    badge = payload.get("signature_badge_text") if spec.signature_badge else None
    visible = render_visible(obj, manifest["format"], displayed, spec, badge)
    render_hash = visible_hash_for_bytes(manifest["format"], visible)

    if out_path:
        with open(out_path, "wb") as fh:
            fh.write(visible)

    analysis_ok = canonical_json(results) == canonical_json(
        payload.get("analysis_results"))
    displayed_ok = canonical_json(displayed) == canonical_json(
        payload.get("displayed"))
    semantic_ok = semantic_hash == payload.get("scientific_semantic_hash", semantic_hash)
    render_expected = manifest.get("rendered_image_hash", manifest.get("visible_hash"))
    render_ok = render_hash == render_expected

    return {
        "object_id": manifest.get("object_id"),
        "generation_mode": payload.get("generation_mode", "legacy"),
        "analysis_reproduction": bool(analysis_ok),
        "displayed_reproduction": bool(displayed_ok),
        "semantic_scene": bool(semantic_ok),
        "render_reproduction": bool(render_ok),
        "scientific_semantic_hash": semantic_hash,
        "rendered_image_hash": render_hash,
        "output": out_path,
    }
