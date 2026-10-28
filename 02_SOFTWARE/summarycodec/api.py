"""High-level Python API for Summary Codec."""

from __future__ import annotations

from pathlib import Path

from .core import Level
from .core.codec import encode
from .attaching import attach as attach_object
from .crypto import load_private_key_file
from .decoders import decode
from .objects import REGISTRY
from .plotting import object_from_csv, object_from_dataframe
from .rendering import normalize_render_spec
from .reproduction import reproduce
from .signing import resign
from .validators import validate


def plot(data, *, kind: str, level: str = "L3", format: str = "svg",
         output: str, title: str = "", rounding: str = "2",
         private_key=None, actor: str = "author",
         dpi: int = 100, width_px: int | None = None,
         height_px: int | None = None, width_mm: float | None = None,
         height_mm: float | None = None, png_compress_level: int = 6,
         tiff_compression: str | None = None,
         signature_badge: bool = False, max_size=None, **mapping):
    """Create a recoverable scientific figure from a DataFrame or CSV path."""
    if isinstance(data, (str, Path)):
        obj = object_from_csv(kind, str(data), title=title,
                              rounding=rounding, **mapping)
    else:
        obj = object_from_dataframe(kind, data, title=title,
                                    rounding=rounding, **mapping)
    spec = normalize_render_spec(
        dpi=dpi, width_px=width_px, height_px=height_px,
        width_mm=width_mm, height_mm=height_mm,
        png_compress_level=png_compress_level,
        tiff_compression=tiff_compression,
        signature_badge=signature_badge,
    )
    return encode(
        obj, format, Level(level), output, private_key=private_key,
        actor=actor, render_spec=spec, max_size=max_size,
    )


def attach(figure, *, inputs, object_class: str, level: str = "L2",
           output: str, title: str = "", rounding: str = "2",
           private_key=None, actor: str = "author"):
    """Bind payload to an externally generated figure.

    This intentionally yields PARTIALLY_VERIFIABLE because the D→A→S→I
    derivation was not performed by Summary Codec.
    """
    obj = REGISTRY[object_class](inputs, title=title, rounding=rounding)
    return attach_object(
        str(figure), obj, Level(level), output,
        private_key=private_key, actor=actor)


def verify(path: str):
    return validate(path)


def sign(path: str, *, key, output: str, actor: str = "author"):
    if isinstance(key, (str, Path)):
        key = load_private_key_file(str(key))
    return resign(path, output, key, actor=actor)


def reanalyze(path: str, query: str, *args):
    payload = decode(path)
    obj = REGISTRY[payload["object_class"]](
        payload["inputs"], title=payload.get("title", ""),
        rounding=payload.get("rounding_rule", "2"))
    fn = obj.secondary_queries().get(query)
    if fn is None:
        raise KeyError(f"query not declared: {query}")
    return fn(*args)
