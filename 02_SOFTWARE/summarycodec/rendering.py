"""Rendering specification and canonical figure generation.

Rendering is intentionally delegated to established scientific libraries.
Summary Codec records the rendering contract and verifies the scientific
semantics and rendered output; it is not a replacement plotting engine.
"""

from __future__ import annotations

import io
import re
from dataclasses import asdict, dataclass

import numpy as np

from .core import sha256_hex
from . import formats


@dataclass(frozen=True)
class RenderSpec:
    dpi: int = 100
    width_px: int = 640
    height_px: int = 400
    png_compress_level: int = 6
    tiff_compression: str | None = None
    signature_badge: bool = False

    def to_dict(self) -> dict:
        return asdict(self)


def normalize_render_spec(*, dpi: int = 100, width_px: int | None = None,
                          height_px: int | None = None,
                          width_mm: float | None = None,
                          height_mm: float | None = None,
                          png_compress_level: int = 6,
                          tiff_compression: str | None = None,
                          signature_badge: bool = False) -> RenderSpec:
    if dpi <= 0:
        raise ValueError("dpi must be > 0")
    if width_px is not None and width_mm is not None:
        raise ValueError("choose width_px or width_mm, not both")
    if height_px is not None and height_mm is not None:
        raise ValueError("choose height_px or height_mm, not both")
    if width_mm is not None:
        width_px = max(1, round(float(width_mm) / 25.4 * dpi))
    if height_mm is not None:
        height_px = max(1, round(float(height_mm) / 25.4 * dpi))
    width_px = int(width_px or 640)
    height_px = int(height_px or 400)
    if width_px <= 0 or height_px <= 0:
        raise ValueError("width/height must be > 0")
    if not (0 <= int(png_compress_level) <= 9):
        raise ValueError("png_compress_level must be 0..9")
    return RenderSpec(
        dpi=int(dpi), width_px=width_px, height_px=height_px,
        png_compress_level=int(png_compress_level),
        tiff_compression=tiff_compression or None,
        signature_badge=bool(signature_badge),
    )


def parse_size(value: str | int | None) -> int | None:
    if value is None:
        return None
    if isinstance(value, int):
        return value
    s = str(value).strip().upper().replace(" ", "")
    m = re.fullmatch(r"(\d+(?:\.\d+)?)(B|KB|MB|GB)?", s)
    if not m:
        raise ValueError(f"invalid size: {value}")
    n = float(m.group(1))
    unit = m.group(2) or "B"
    scale = {"B": 1, "KB": 1000, "MB": 1000**2, "GB": 1000**3}[unit]
    return int(n * scale)


def render_visible(obj, fmt: str, displayed: dict, spec: RenderSpec,
                   badge: str | None = None) -> bytes:
    if fmt == "svg":
        return obj.render_svg(displayed, render_spec=spec.to_dict(),
                              badge=badge)
    arr = obj.render_pixels(displayed, render_spec=spec.to_dict(),
                            badge=badge)
    buf = io.BytesIO()
    if fmt == "png":
        from PIL import Image
        Image.fromarray(arr).save(
            buf, format="PNG",
            dpi=(spec.dpi, spec.dpi),
            compress_level=spec.png_compress_level,
        )
    elif fmt == "tiff":
        import tifffile
        kwargs = {
            "resolution": (spec.dpi, spec.dpi),
            "resolutionunit": "INCH",
        }
        if spec.tiff_compression:
            kwargs["compression"] = spec.tiff_compression
        tifffile.imwrite(buf, arr, **kwargs)
    else:
        raise ValueError(fmt)
    return buf.getvalue()


def visible_hash_for_bytes(fmt: str, visible: bytes) -> str:
    adapter = formats.get(fmt)
    probe = adapter.embed(visible, b"")
    return sha256_hex(adapter.visible_bytes(probe))
