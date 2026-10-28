"""Release-feature tests: signing, rendering, reproduction, plotting, and size policy."""

import json

import numpy as np
import pytest

from summarycodec import crypto
from summarycodec.api import plot as api_plot
from summarycodec.core import Level, Status
from summarycodec.core.codec import encode
from summarycodec.objects import make
from summarycodec.rendering import normalize_render_spec
from summarycodec.reproduction import reproduce
from summarycodec.signing import resign
from summarycodec.validators import validate


SIMPLE = {
    "cells": [[40, 60], [15, 85]],
    "row_labels": ["T", "C"],
    "col_labels": ["E", "N"],
}


@pytest.mark.parametrize("fmt", ["svg", "png", "tiff"])
def test_reproduce_full_derivation_chain(fmt, tmp_path):
    obj = make("contingency", SIMPLE, title="demo")
    path = tmp_path / f"figure.{fmt}"
    spec = normalize_render_spec(dpi=200, width_px=800, height_px=500)
    encode(obj, fmt, Level.L4, str(path), render_spec=spec)
    rep = reproduce(str(path))
    assert rep["analysis_reproduction"]
    assert rep["displayed_reproduction"]
    assert rep["semantic_scene"]
    assert rep["render_reproduction"]
    assert validate(str(path)).status == Status.VALID


def test_signature_badge_is_bound_to_signing_key(tmp_path):
    obj = make("contingency", SIMPLE, title="signed")
    first = tmp_path / "first.svg"
    second = tmp_path / "second.svg"

    key1, _ = crypto.generate_keypair()
    key2, _ = crypto.generate_keypair()
    spec = normalize_render_spec(signature_badge=True)
    m1 = encode(obj, "svg", Level.L3, str(first),
                private_key=key1, render_spec=spec)
    fp1 = m1["signature_fingerprint"]
    assert fp1.encode() in first.read_bytes()
    assert validate(str(first)).status == Status.VALID

    out = resign(str(first), str(second), key2, actor="second-author")
    fp2 = out["signature_fingerprint"]
    assert fp2 != fp1
    data = second.read_bytes()
    from summarycodec import formats
    visible = formats.detect(data).visible_bytes(data)
    assert fp2.encode() in visible
    assert fp1.encode() not in visible
    assert validate(str(second)).status == Status.VALID


def test_max_size_never_silently_downgrades(tmp_path):
    obj = make("contingency", SIMPLE)
    with pytest.raises(ValueError, match="no data were discarded"):
        encode(obj, "svg", Level.L4, str(tmp_path / "tiny.svg"),
               max_size="100B")


def test_png_dimensions_and_dpi(tmp_path):
    pytest.importorskip("PIL")
    from PIL import Image

    obj = make("contingency", SIMPLE)
    path = tmp_path / "figure.png"
    spec = normalize_render_spec(dpi=300, width_px=900, height_px=600)
    encode(obj, "png", Level.L3, str(path), render_spec=spec)
    with Image.open(path) as im:
        assert im.size == (900, 600)
    assert validate(str(path)).status == Status.VALID


def test_tiff_dimensions_and_resolution(tmp_path):
    tifffile = pytest.importorskip("tifffile")
    obj = make("contingency", SIMPLE)
    path = tmp_path / "figure.tiff"
    spec = normalize_render_spec(dpi=600, width_px=1200, height_px=800)
    encode(obj, "tiff", Level.L3, str(path), render_spec=spec)
    with tifffile.TiffFile(path) as tf:
        page = tf.pages[0]
        assert page.shape[1] == 1200
        assert page.shape[0] == 800
        assert int(page.tags["ResolutionUnit"].value) == 2
    assert validate(str(path)).status == Status.VALID


def test_csv_plot_pipeline(tmp_path):
    pd = pytest.importorskip("pandas")
    df = pd.DataFrame({
        "value": np.linspace(0, 1, 30),
        "group": ["A"] * 15 + ["B"] * 15,
    })
    csv = tmp_path / "data.csv"
    out = tmp_path / "plot.svg"
    df.to_csv(csv, index=False)
    manifest = api_plot(
        csv, kind="mean_sd", value="value", group="group",
        level="L3", format="svg", output=str(out),
        signature_badge=True,
    )
    assert manifest["generation_mode"] == "summarycodec"
    assert validate(str(out)).status == Status.VALID
    rep = reproduce(str(out))
    assert rep["render_reproduction"]


def test_cli_keygen_sign_reproduce(tmp_path):
    from summarycodec.cli import main

    inputs = tmp_path / "inputs.json"
    inputs.write_text(json.dumps(SIMPLE))
    private = tmp_path / "key.pem"
    public = tmp_path / "key.pub.pem"
    unsigned = tmp_path / "first.svg"
    signed = tmp_path / "signed.svg"
    reproduced = tmp_path / "reproduced.svg"

    assert main(["keygen", "--private", str(private),
                 "--public", str(public)]) == 0
    assert main([
        "encode", "--object", "contingency", "--format", "svg",
        "--level", "L3", "--inputs", str(inputs), "--out", str(unsigned),
        "--private-key", str(private), "--signature-badge",
    ]) == 0
    assert main(["verify", str(unsigned), "--explain"]) == 0
    assert main(["sign", str(unsigned), "--key", str(private),
                 "--out", str(signed)]) == 0
    assert main(["reproduce", str(signed),
                 "--out", str(reproduced)]) == 0
    assert reproduced.exists()


def test_render_spec_mm_conversion():
    spec = normalize_render_spec(
        dpi=254, width_mm=100, height_mm=50)
    assert spec.width_px == 1000
    assert spec.height_px == 500


def test_external_attach_is_honestly_partial(tmp_path):
    from summarycodec.attaching import attach

    obj = make("contingency", SIMPLE, title="external")
    visible = tmp_path / "external.svg"
    visible.write_bytes(obj.render_svg(obj.displayed(obj.analyze())))
    out = tmp_path / "attached.svg"
    manifest = attach(str(visible), obj, Level.L3, str(out))
    assert manifest["generation_mode"] == "external"
    rep = validate(str(out))
    assert rep.status == Status.PARTIALLY_VERIFIABLE
    assert any(c["check"] == "generation_provenance" and not c["ok"]
               for c in rep.checks)


def test_l0_is_genuinely_visual_only(tmp_path):
    from summarycodec.decoders import decode
    obj = make("contingency", SIMPLE, title="visual only")
    p = tmp_path / "l0.svg"
    encode(obj, "svg", Level.L0, str(p))
    payload = decode(str(p))
    assert payload["level"] == "L0"
    assert payload["payload_scope"] == "none"
    assert "inputs" not in payload
    assert "analysis_results" not in payload
    assert "displayed" not in payload
    assert validate(str(p)).status == Status.VALID
