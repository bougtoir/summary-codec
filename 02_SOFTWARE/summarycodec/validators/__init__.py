"""Level-aware validation: declared level -> mandatory validation suite."""

from __future__ import annotations

import numpy as np

from .. import crypto, formats
from ..core import Level, Status, ValidationReport, canonical_json, sha256_hex
from ..objects import REGISTRY


def _deep_equal(a, b) -> bool:
    if isinstance(a, dict) and isinstance(b, dict):
        return set(a) == set(b) and all(_deep_equal(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_deep_equal(x, y) for x, y in zip(a, b))
    if isinstance(a, float) or isinstance(b, float):
        if isinstance(a, str) or isinstance(b, str):
            return str(a) == str(b)
        try:
            return bool(np.isclose(float(a), float(b), rtol=1e-6, atol=1e-9,
                                   equal_nan=True))
        except (TypeError, ValueError):
            return str(a) == str(b)
    return a == b


def _displayed_match(d1: dict, d2: dict) -> bool:
    if set(d1) != set(d2):
        return False
    return all(str(d1[k]) == str(d2[k]) or _deep_equal(d1[k], d2[k])
               for k in d1)


def validate(path: str) -> ValidationReport:
    rep = ValidationReport(status=Status.VALID)
    with open(path, "rb") as fh:
        container = fh.read()

    adapter = formats.detect(container)
    if adapter is None:
        rep.status = Status.FORMAT_UNSUPPORTED
        rep.add("format_detected", False, "no adapter matched")
        return rep
    rep.add("format_detected", True, adapter.name)

    env_raw = adapter.extract(container)
    if env_raw is None:
        rep.status = Status.PAYLOAD_MISSING
        rep.add("envelope_present", False, "no Summary Codec envelope")
        return rep
    rep.add("envelope_present", True)

    try:
        import json
        env = json.loads(env_raw.decode("utf-8"))
        manifest, payload, sig = env["manifest"], env["payload"], env["signature"]
    except Exception as e:
        rep.status = Status.CORRUPT
        rep.add("envelope_parses", False, str(e))
        return rep
    rep.add("envelope_parses", True)

    rep.object_id = manifest.get("object_id")
    rep.declared_level = manifest.get("declared_level")
    try:
        level = Level(manifest["declared_level"])
    except Exception:
        rep.status = Status.INVALID
        rep.add("declared_level_valid", False)
        return rep

    # 1. file integrity / hash chain
    payload_hash = sha256_hex(canonical_json(payload))
    payload_ok = payload_hash == manifest.get("payload_hash")
    rep.add("payload_hash", payload_ok, payload_hash)

    visible_hash = sha256_hex(adapter.visible_bytes(container))
    visible_ok = visible_hash == manifest.get("visible_hash")
    rep.add("visible_hash", visible_ok, visible_hash)

    m = {k: v for k, v in manifest.items()
         if k not in ("manifest_hash", "object_hash")}
    manifest_hash = sha256_hex(canonical_json(m))
    manifest_ok = manifest_hash == manifest.get("manifest_hash")
    rep.add("manifest_hash", manifest_ok, manifest_hash)

    if not (payload_ok and manifest_ok):
        rep.status = Status.SIGNATURE_INVALID
        return rep

    # 2. attribution / signature
    try:
        pub = crypto.load_public_key(sig["public_key_pem"])
        sig_ok = crypto.verify(pub, manifest["manifest_hash"], payload_hash,
                               sig["sig"])
        key_pinned = sig["public_key_pem"] == manifest.get("public_key_pem")
        fp = crypto.key_fingerprint(pub)
        fp_ok = manifest.get("signature_fingerprint", fp) == fp
    except Exception as e:
        rep.status = Status.SIGNATURE_INVALID
        rep.add("signature", False, str(e))
        return rep

    rep.add("signature", sig_ok, f"Ed25519:{fp}")
    rep.add("public_key_matches_manifest", key_pinned)
    rep.add("signature_fingerprint", fp_ok, fp)
    if not (sig_ok and key_pinned and fp_ok):
        rep.status = Status.SIGNATURE_INVALID
        return rep

    if level.rank == 0:
        rep.add("visual_only_contract", True,
                "L0 carries no scientific recovery payload")
        rep.status = Status.VALID if visible_ok else Status.PARTIALLY_VERIFIABLE
        return rep

    # 3. scientific semantic consistency
    try:
        obj = REGISTRY[payload["object_class"]](
            payload["inputs"], title=payload.get("title", ""),
            rounding=payload.get("rounding_rule", "2"))
        results = obj.analyze()
        recomputed_displayed = obj.displayed(results)
        sem_ok = _displayed_match(recomputed_displayed, payload["displayed"])
        rep.add("semantic_equivalence", sem_ok,
                "displayed result recomputed from payload inputs")
        if not sem_ok:
            rep.status = Status.SEMANTIC_MISMATCH
            return rep

        scene = obj.semantic_scene(results, recomputed_displayed)
        scene_hash = sha256_hex(canonical_json(scene))
        expected_scene_hash = payload.get(
            "scientific_semantic_hash",
            manifest.get("scientific_semantic_hash", scene_hash))
        scene_ok = scene_hash == expected_scene_hash
        rep.add("scientific_semantic_hash", scene_ok, scene_hash)
        if not scene_ok:
            rep.status = Status.SEMANTIC_MISMATCH
            return rep
    except Exception as e:
        rep.status = Status.INVALID
        rep.add("semantic_equivalence", False, f"recompute failed: {e}")
        return rep

    # 4. declared STUP level contracts
    if level.rank >= 2:
        ok = _deep_equal(results, payload.get("analysis_results"))
        rep.add("analysis_reproduced", ok,
                "analysis re-run matches stored results")
        if not ok:
            rep.status = Status.LEVEL_NOT_SATISFIED
            return rep

    if level.rank >= 3:
        declared = payload.get("secondary_queries")
        available = obj.secondary_queries()
        if not declared:
            rep.add("secondary_queries_executable", False,
                    "payload carries no secondary_queries data")
            rep.status = Status.LEVEL_NOT_SATISFIED
            return rep
        declared = set(declared)
        uncovered = set(available) - declared
        unknown = declared - set(available)
        ok = not (uncovered or unknown)
        detail = "all declared queries executable"
        if uncovered:
            detail = f"prespecified family not covered: {sorted(uncovered)}"
        elif unknown:
            detail = f"unknown queries: {sorted(unknown)}"
        if ok:
            for name in sorted(declared):
                try:
                    _try_query(available[name])
                except Exception as e:
                    ok, detail = False, f"{name} failed: {e}"
                    break
        rep.add("secondary_queries_executable", ok, detail)
        if not ok:
            rep.status = Status.LEVEL_NOT_SATISFIED
            return rep

    if level.rank >= 4:
        from ..objects.base import encode_dataset_canonical
        canon_hash = sha256_hex(
            encode_dataset_canonical(obj.canonical_dataset()))
        contract = manifest.get("contract") or {}
        expected = contract.get("canonical_sha256")
        stored = payload.get("canonical_sha256")
        ok = expected is not None and stored is not None and             canon_hash == expected == stored
        detail = canon_hash if ok else             f"recomputed={canon_hash} manifest={expected} payload={stored}"
        rep.add("canonical_dataset_hash", ok, detail)
        if not ok:
            rep.status = Status.LEVEL_NOT_SATISFIED
            return rep

    # 5. D→A→S→I derivation check for Summary Codec-generated objects.
    render_ok = True
    if payload.get("generation_mode") == "summarycodec" and payload.get("render_spec"):
        try:
            from ..rendering import RenderSpec, render_visible, visible_hash_for_bytes
            spec = RenderSpec(**payload["render_spec"])
            badge = payload.get("signature_badge_text") if spec.signature_badge else None
            rerendered = render_visible(
                obj, manifest["format"], recomputed_displayed, spec, badge)
            rerender_hash = visible_hash_for_bytes(manifest["format"], rerendered)
            expected_render = manifest.get(
                "rendered_image_hash", manifest.get("visible_hash"))
            render_ok = rerender_hash == expected_render
            rep.add("render_reproduced", render_ok, rerender_hash)
        except Exception as e:
            render_ok = False
            rep.add("render_reproduced", False, f"rerender failed: {e}")

    # External attach mode binds payload/integrity to a pre-existing figure
    # but cannot prove that the visible figure was derived from that payload.
    if payload.get("generation_mode") == "external":
        rep.add("generation_provenance", False,
                "external figure: D→A→S→I derivation not independently verified")
        rep.status = Status.PARTIALLY_VERIFIABLE
        return rep

    # A rendering mismatch does not invalidate the scientific scene; it
    # downgrades the object to partial verifiability. This distinguishes
    # scientific-semantic integrity from pixel identity.
    if not visible_ok or not render_ok:
        rep.status = Status.PARTIALLY_VERIFIABLE
        return rep

    rep.status = Status.VALID
    return rep


def _try_query(fn):
    for args in ((), (0,), (0.5,), (10,), (4,), (1500,)):
        try:
            return fn(*args)
        except Exception:
            continue
    return fn()
