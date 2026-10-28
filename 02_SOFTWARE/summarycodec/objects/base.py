"""ScientificObject: abstract recoverable-object interface.

A subclass implements the scientific content only; transport, hashing,
signing, rendering contracts, and level enforcement live in the shared core.
"""

from __future__ import annotations

import io
import json
import zlib

import numpy as np


class ScientificObject:
    #: registry key, matches MANIFEST_SCHEMA object_class enum
    object_class: str = ""
    #: human-readable equivalence rule used in the manifest contract
    equivalence_rule: str = ""

    def __init__(self, inputs: dict, title: str = "", rounding: str = "2"):
        self.inputs = inputs
        self.title = title or self.object_class
        self.rounding = rounding

    # -- analysis ---------------------------------------------------------
    def analyze(self) -> dict:
        """Recompute the reported analysis from self.inputs."""
        raise NotImplementedError

    def displayed(self, results: dict) -> dict:
        """Map analysis results to the exact values rendered in V."""
        raise NotImplementedError

    def semantic_scene(self, results: dict, displayed: dict) -> dict:
        """Canonical scientific semantics independent of rasterization.

        Subclasses may override this with a more compact scene graph. The
        default intentionally contains the full analysis result plus the
        displayed map, so that a scientific-semantic hash is stronger than a
        pixel hash and survives harmless rendering changes.
        """
        return {
            "object_class": self.object_class,
            "analysis_results": results,
            "displayed": displayed,
        }

    # -- secondary analysis (L3) -----------------------------------------
    def secondary_queries(self) -> dict:
        return {}

    # -- canonical dataset (L4) ------------------------------------------
    def canonical_dataset(self) -> dict:
        return self.inputs

    # -- rendering --------------------------------------------------------
    def draw_figure(self, ax, displayed: dict) -> None:
        raise NotImplementedError

    def svg_body(self, displayed: dict) -> str:
        raise NotImplementedError

    def render_svg(self, displayed: dict, render_spec: dict | None = None,
                   badge: str | None = None) -> bytes:
        spec = render_spec or {}
        width = int(spec.get("width_px", 640))
        height = int(spec.get("height_px", 400))
        body = self.svg_body(displayed)
        badge_markup = ""
        if badge:
            badge_markup = (
                f'<text x="630" y="392" font-size="7" text-anchor="end" '
                f'fill="#555">{_esc(badge)}</text>'
            )
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" '
            'xmlns:sc="https://example.org/summary-codec" '
            f'width="{width}" height="{height}" viewBox="0 0 640 400">'
            f'<title>{_esc(self.title)}</title>'
            f'<rect width="640" height="400" fill="white"/>'
            f"{body}{badge_markup}</svg>"
        )
        return svg.encode("utf-8")

    def render_pixels(self, displayed: dict, render_spec: dict | None = None,
                      badge: str | None = None) -> np.ndarray:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        spec = render_spec or {}
        dpi = int(spec.get("dpi", 100))
        width_px = int(spec.get("width_px", 640))
        height_px = int(spec.get("height_px", 400))
        fig, ax = plt.subplots(
            figsize=(width_px / dpi, height_px / dpi), dpi=dpi
        )
        self.draw_figure(ax, displayed)
        if badge:
            fig.text(0.995, 0.005, badge, ha="right", va="bottom",
                     fontsize=6, color="#555555")
        fig.tight_layout()
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=dpi)
        plt.close(fig)
        buf.seek(0)
        from PIL import Image
        return np.asarray(Image.open(buf).convert("RGB"))

    # -- helpers ----------------------------------------------------------
    def fmt(self, x: float) -> str:
        return f"{float(x):.{int(self.rounding)}f}"


def _esc(s: str) -> str:
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;"))


def encode_dataset_canonical(dataset: dict) -> bytes:
    from ..core import canonical_json
    return canonical_json(dataset)


def compress_blob(obj) -> str:
    from ..core import canonical_json
    return zlib.compress(canonical_json(obj), 9).hex()


def decompress_blob(hexstr: str):
    return json.loads(zlib.decompress(bytes.fromhex(hexstr)).decode("utf-8"))
