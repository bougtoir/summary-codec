"""TIFF adapter: envelope in private tag 65000."""

from __future__ import annotations

import io

import numpy as np

from ..base import Adapter

TAG = 65000


def _tifffile():
    try:
        import tifffile
        return tifffile
    except ImportError as e:
        raise RuntimeError(
            'TIFF support requires optional dependencies; install "summarycodec[viz]"'
        ) from e


def _resolution_kwargs(data: bytes) -> dict:
    tifffile = _tifffile()
    try:
        with tifffile.TiffFile(io.BytesIO(data)) as tf:
            p = tf.pages[0]
            x = p.tags.get("XResolution")
            y = p.tags.get("YResolution")
            unit = p.tags.get("ResolutionUnit")
            if not (x and y):
                return {}
            xv, yv = x.value, y.value

            def as_float(v):
                if isinstance(v, tuple):
                    return float(v[0]) / float(v[1])
                return float(v)

            out = {"resolution": (as_float(xv), as_float(yv))}
            if unit is not None:
                uv = int(unit.value)
                if uv == 2:
                    out["resolutionunit"] = "INCH"
                elif uv == 3:
                    out["resolutionunit"] = "CENTIMETER"
            return out
    except Exception:
        return {}


class TiffAdapter(Adapter):
    name = "tiff"

    def detect(self, data: bytes) -> bool:
        return data[:4] in (b"II*\x00", b"MM\x00*", b"II+\x00", b"MM\x00+")

    def embed(self, visible_bytes: bytes, envelope: bytes) -> bytes:
        tifffile = _tifffile()
        visible_bytes = self.strip_envelope(visible_bytes)
        arr = tifffile.imread(io.BytesIO(visible_bytes))
        buf = io.BytesIO()
        kwargs = _resolution_kwargs(visible_bytes)
        tifffile.imwrite(
            buf, arr,
            extratags=[(TAG, "B", len(envelope), envelope, True)],
            **kwargs,
        )
        return buf.getvalue()

    def extract(self, container: bytes) -> bytes | None:
        tifffile = _tifffile()
        try:
            with tifffile.TiffFile(io.BytesIO(container)) as tf:
                tag = tf.pages[0].tags.get(TAG)
                if tag is None:
                    return None
                v = tag.value
                return bytes(v) if not isinstance(v, bytes) else v
        except Exception:
            return None

    def strip_envelope(self, container: bytes) -> bytes:
        tifffile = _tifffile()
        if not self.detect(container):
            raise ValueError("not a TIFF document")
        arr = tifffile.imread(io.BytesIO(container))
        buf = io.BytesIO()
        kwargs = _resolution_kwargs(container)
        tifffile.imwrite(buf, arr, **kwargs)
        return buf.getvalue()

    def visible_bytes(self, container: bytes) -> bytes:
        tifffile = _tifffile()
        arr = tifffile.imread(io.BytesIO(container))
        return np.asarray(arr).tobytes()
