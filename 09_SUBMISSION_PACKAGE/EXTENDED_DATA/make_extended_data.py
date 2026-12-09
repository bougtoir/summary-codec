"""Extended Data Figs 1-3 (SVG, PNG 300 dpi, TIFF 600 dpi) at final print size."""
import json, os, sys
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "FIGURES"))
from figkit import MMFigure, FS, frame, bar_labels, despine, save, layout_qc

ROOT = os.path.dirname(os.path.dirname(HERE))
W = 180
FMT = ["svg", "png", "tiff"]


def ed_fig1():
    perf = pd.read_csv(f"{ROOT}/03_PHASE1/benchmarks/performance.csv")
    med = perf.groupby("format")[["encode_s", "decode_s", "verify_s"]].median().reindex(FMT) * 1000
    F = MMFigure(W, 56)
    for i, (col, name) in enumerate([("encode_s", "encode"), ("decode_s", "decode"), ("verify_s", "verify")]):
        ax = F.axes(13 + i * 58, 8, 46, 40)
        v = med[col].values
        ax.bar(FMT, v, color="#8fbde4", width=0.55)
        bar_labels(ax, range(3), v, lambda x: f"{x:.1f}")
        ax.set_title(f"median {name} (ms)", fontsize=FS, pad=9)
        if i == 0:
            ax.set_ylabel("ms")
        despine(ax)
    return F


def ed_fig2():
    res = pd.read_csv(f"{ROOT}/03_PHASE1/corruption_tests/results.csv")
    rs = res[res.condition == "re_saved"]
    cnt = rs.groupby(["format", "observed"]).size().unstack(fill_value=0)
    fmts = ["png", "svg", "tiff"]
    colours = {"PARTIALLY_VERIFIABLE": "#5f9fd4", "PAYLOAD_MISSING": "#e8a33d"}
    F = MMFigure(89, 58)
    ax = F.axes(14, 8, 71, 36)
    for f in fmts:
        row = cnt.loc[f]
        for st, n in row[row > 0].items():
            ax.bar(f, int(n), color=colours[st], width=0.55)
    ax.set_yticks(range(0, 8))
    ax.set_ylabel("re-saved containers")
    despine(ax)
    ax.legend(handles=[Patch(color=colours[s], label=s) for s in colours], loc="lower left",
              bbox_to_anchor=(0, 1.02), ncol=2, frameon=False, borderaxespad=0,
              handlelength=1.2, columnspacing=1.5, handletextpad=0.5)
    return F


def ed_fig3():
    F = MMFigure(W, 86)
    ax = F.axes(0, 0, W, 86, schematic=True)
    ax.text(90, 81, "Complementary layers: C2PA vs Summary Codec", ha="center", va="center",
            fontsize=FS, fontweight="bold")
    cols = [  # x0, width, face, edge, title colour
        (2, 58, "#eef3fb", "#3b6bb5", "#1f4e8c"),
        (64, 52, "#fdf6e8", "#b5892b", "#7a5c12"),
        (120, 58, "#eef7ee", "#3d8a3d", "#256b25")]
    y0, h = 12, 62
    for x0, w, fc, ec, _ in cols:
        frame(ax, x0, y0, w, h, fc, ec=ec, lw=0.9)
    titles = ["C2PA / Content Credentials", "shared / integration layer", "Summary Codec"]
    bullets = [
        ["• authorship / attribution claims", "• provenance events (create, edit)",
         "• content history / ingredients", "• authenticity, modification chain",
         "• industry trust infrastructure"],
        ["signatures (Ed25519 / CA certs)", "signed manifests",
         "object_hash ↔ C2PA ingredient binding", "publisher / institution attestation"],
        ["• declared recoverability level (L0–L4)", "• level-specific mandatory validation",
         "• payload↔visible semantic consistency", "• secondary-analysis guarantees (L3)",
         "• canonical-data recovery (L4)"]]
    questions = ["question: “who made this file and\nwhat happened to it?”", None,
                 "question: “what can you recompute,\nand is that still true?”"]
    for (x0, w, _, _, tc), t, bl, q in zip(cols, titles, bullets, questions):
        ax.text(x0 + w / 2, 68.5, t, ha="center", va="center", fontsize=FS, fontweight="bold", color=tc)
        for j, b in enumerate(bl):
            ax.text(x0 + 3, 61 - j * 6.2, b, va="center", fontsize=FS, color="#222222")
        if q:
            ax.text(x0 + 3, 21, q, va="center", fontsize=FS, style="italic", color="#444444",
                    linespacing=1.25)
    for xa, xb in ((60, 64), (116, 120)):
        ax.plot([xa, xb], [61, 61], color="#999999", lw=0.9)
    ax.text(90, 5, "one file, two orthogonal guarantees: identity/history (C2PA) + recoverability "
            "semantics (Summary Codec)", ha="center", va="center", fontsize=FS, color="#555555")
    return F


FIGURES = {"Extended_Data_Fig1_benchmarks": ed_fig1, "Extended_Data_Fig2_resave": ed_fig2,
           "Extended_Data_Fig3_C2PA_complementarity": ed_fig3}

if __name__ == "__main__":
    for stem, fn in FIGURES.items():
        F = fn()
        issues = layout_qc(F.fig)
        save(F.fig, HERE, stem)
        plt.close(F.fig)
        print(stem, "layout issues:", issues or "none")
