"""Installed-wheel end-to-end gate.

This file is copied to /tmp and executed with a fresh virtual environment so
imports cannot fall back to the source checkout.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def run(cmd, *, ok=(0,)):
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode not in ok:
        raise RuntimeError(
            f"command failed ({p.returncode}): {' '.join(map(str, cmd))}\n"
            f"STDOUT:\n{p.stdout}\nSTDERR:\n{p.stderr}")
    return p


def main():
    import summarycodec

    pkg = Path(summarycodec.__file__).resolve()
    if "site-packages" not in str(pkg):
        raise AssertionError(f"not importing installed wheel: {pkg}")
    if summarycodec.__version__ != "0.1.0":
        raise AssertionError(summarycodec.__version__)

    exe = Path(sys.executable).parent / "summarycodec"
    if not exe.exists():
        raise AssertionError(f"console script missing: {exe}")

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        key = td / "author.pem"
        pub = td / "author.pub.pem"
        run([exe, "keygen", "--private", key, "--public", pub])

        inputs = td / "inputs.json"
        inputs.write_text(json.dumps({
            "cells": [[40, 60], [15, 85]],
            "row_labels": ["T", "C"],
            "col_labels": ["E", "N"],
        }))

        # All STUP levels across all transport formats.
        for level in ("L0", "L1", "L2", "L3", "L4"):
            for fmt in ("svg", "png", "tiff"):
                out = td / f"contingency_{level}.{fmt}"
                run([
                    exe, "encode", "--object", "contingency",
                    "--inputs", inputs, "--format", fmt, "--level", level,
                    "--out", out, "--private-key", key,
                    "--dpi", "300", "--width-px", "900",
                    "--height-px", "600",
                ])
                run([exe, "verify", out])

                if level != "L0":
                    reproduced = td / f"reproduced_{level}.{fmt}"
                    run([exe, "reproduce", out, "--out", reproduced])
                    if not reproduced.exists():
                        raise AssertionError("reproduced figure missing")

        # Researcher-facing CSV -> plot -> verify -> reproduce -> reanalyze.
        csv = td / "trial.csv"
        csv.write_text(
            "time,event,group\n"
            "4,1,A\n5,0,A\n7,1,A\n9,1,A\n"
            "3,1,B\n6,1,B\n8,0,B\n10,1,B\n"
        )
        km = td / "km.tiff"
        run([
            exe, "plot", csv, "--kind", "survival",
            "--time", "time", "--event", "event", "--group", "group",
            "--level", "L4", "--format", "tiff",
            "--dpi", "600", "--width-mm", "100",
            "--signature-badge", "--private-key", key, "--out", km,
        ])
        run([exe, "inspect", km])
        run([exe, "verify", km, "--explain"])
        run([exe, "reproduce", km, "--out", td / "km.reproduced.tiff"])
        run([exe, "reanalyze", km, "--query", "rmst", "--args", "[8]"])
        run([exe, "reanalyze", km, "--query", "logrank"])

        # Re-signing must remain valid and preserve visible attribution.
        resigned = td / "km.resigned.tiff"
        run([exe, "sign", km, "--key", key, "--out", resigned])
        run([exe, "verify", resigned])

        # Size ceiling must fail rather than silently reduce recoverability.
        too_small = td / "too-small.svg"
        p = run([
            exe, "encode", "--object", "contingency", "--inputs", inputs,
            "--format", "svg", "--level", "L4", "--out", too_small,
            "--max-size", "100B",
        ], ok=(1,))
        if "no data were discarded" not in (p.stdout + p.stderr):
            raise AssertionError("size-policy failure was not explicit")

        # External attach is intentionally weaker, never silently VALID.
        visible = td / "plain.svg"
        run([
            exe, "encode", "--object", "contingency", "--inputs", inputs,
            "--format", "svg", "--level", "L0", "--out", visible,
        ])
        # strip the envelope by using the installed Python API.
        from summarycodec import formats
        raw = visible.read_bytes()
        visible.write_bytes(formats.detect(raw).strip_envelope(raw))
        attached = td / "attached.svg"
        run([
            exe, "attach", visible, "--object", "contingency",
            "--inputs", inputs, "--level", "L3", "--out", attached,
            "--private-key", key,
        ])
        v = run([exe, "verify", attached], ok=(1,))
        if "PARTIALLY_VERIFIABLE" not in v.stdout:
            raise AssertionError(v.stdout)

    print("INSTALLED_WHEEL_E2E: PASS")


if __name__ == "__main__":
    main()
