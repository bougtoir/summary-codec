"""Main Figures 1-6 (SVG, PNG 300 dpi, TIFF 600 dpi) at final print size."""
import json, os, sys
import numpy as np, matplotlib, pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figkit import MMFigure, FS, measure_mm, box, frame, arrow, bar_labels, despine, save, layout_qc

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.dirname(os.path.abspath(__file__))
W = 180


def figure_1():
    F = MMFigure(W, 76)
    ax = F.axes(0, 0, 102, 70, schematic=True)
    V = box(ax, 51, 58, "Visible object V\n(figure or table)", "#dce9f7", w=34)
    M = box(ax, 51, 35, "Manifest M\nlevel, hashes,\nprovenance, contract C", "#fdf2d0")
    pt, st = "Payload P\ncanonical JSON:\ninputs, displayed", "Signature Σ\nEd25519 over\nH(M)+H(P)"
    pw, sw, gap = measure_mm(ax, pt)[0] + 4, measure_mm(ax, st)[0] + 4, 6
    P = box(ax, M["x0"] - gap - pw / 2, 35, pt, "#e9f5e6", w=pw, h=M["h"])
    S = box(ax, M["x1"] + gap + sw / 2, 35, st, "#f7dcdc", w=sw, h=M["h"])
    E = box(ax, 51, 13, "Envelope in container\nSVG metadata · PNG scDC · TIFF tag", "#e8e8e8")
    ax.text(51, 2.5, "O = (V, P, M, C, Σ)", ha="center", va="center", fontsize=FS,
            fontweight="bold")
    arrow(ax, (51, V["y0"]), (51, M["y1"]))
    arrow(ax, (P["x1"], 35), (M["x0"], 35))
    arrow(ax, (M["x1"], 35), (S["x0"], 35))
    arrow(ax, (51, M["y0"]), (51, E["y1"]))
    bx = F.axes(108, 0, 72, 70, schematic=True)
    steps = ["1 detect format", "2 extract envelope", "3 verify hashes", "4 verify signature",
             "5 recompute V from P", "6 run level contract", "→ explicit status"]
    colours = ["#dce9f7"] * 5 + ["#fdf2d0"] + ["#e9f5e6"]
    h, g, top = 6.0, 3.6, 66.5
    for i, (s, c) in enumerate(zip(steps, colours)):
        y1 = top - i * (h + g)
        box(bx, 36, y1 - h / 2, s, c, w=58, h=h)
        if i < 6:
            arrow(bx, (36, y1 - h), (36, y1 - h - g), ms=6)
    F.label(1, 75, "a"); F.label(109, 75, "b")
    return F


def figure_2():
    F = MMFigure(W, 64)
    ax = F.axes(0, 0, 66, 58, schematic=True)
    lv = [("L0", "visual integrity"), ("L1", "displayed values"), ("L2", "re-run analysis"),
          ("L3", "prespecified secondary queries"), ("L4", "canonical dataset")]
    cols = ["#f2f2f2", "#dce9f7", "#b7d4ee", "#8fbde4", "#5f9fd4"]
    x0, xd, h, g, top = 1.5, 7.5, 7.4, 1.8, 56.5
    widths, prev = [], 0
    for i, (l, d) in enumerate(lv):
        w = max(18 + 10.5 * i, xd + measure_mm(ax, d)[0] + 2.5, prev + 6)
        widths.append(w); prev = w
    for i, (l, d) in enumerate(lv):
        y1 = top - i * (h + g)
        ax.add_patch(FancyBboxPatch((x0, y1 - h), widths[i], h, boxstyle="round,pad=0,rounding_size=1.2",
                                    fc=cols[i], ec="k", lw=0.6))
        ax.text(x0 + 1.8, y1 - h / 2, l, fontweight="bold", fontsize=FS, va="center")
        ax.text(x0 + xd, y1 - h / 2, d, fontsize=FS, va="center")
    ax.text(x0 + widths[-1] / 2, 3.2, "cumulative; higher is not always better", fontsize=FS,
            style="italic", ha="center", va="center")
    bx = F.axes(70, 0, 56, 58, schematic=True)
    bx.text(1, 54.5, "T7 forged level claims", fontsize=FS, fontweight="bold", va="center")
    cases = [("L3, no secondary data", "LEVEL_NOT_SATISFIED"), ("L3, unknown query", "LEVEL_NOT_SATISFIED"),
             ("L4, missing contract", "LEVEL_NOT_SATISFIED"), ("L4, wrong canonical hash", "LEVEL_NOT_SATISFIED")]
    for i, (c, r) in enumerate(cases):
        y = 46.5 - i * 10.5
        bx.text(1.5, y, f"• {c}", fontsize=FS, va="center")
        bx.text(4.5, y - 4.0, f"→ {r}", fontsize=FS, color="#b02020", fontweight="bold", va="center")
    cx = F.axes(141, 9, 37, 47)
    cx.bar(["Forged\nclaims", "Correctly\nrejected"], [12, 12], color=["#b7d4ee", "#5f9fd4"], width=0.5)
    cx.annotate("12/12", (1, 12), xytext=(0, 1.5), textcoords="offset points", ha="center",
                va="bottom", fontsize=FS, fontweight="bold")
    cx.set_ylabel("containers"); cx.set_ylim(0, 14)
    despine(cx)
    F.label(1, 63, "a"); F.label(71, 63, "b"); F.label(F.left_mm(cx), 63, "c")
    return F


def figure_3():
    F = MMFigure(140, 82)
    ax = F.axes(0, 0, 140, 82, schematic=True)
    A = box(ax, 24, 70, "Insider edits\ndisplayed value", "#fdf2d0", w=42, h=13)
    B = box(ax, 24, 48, "recompute hashes\n+ new key + re-sign", "#fdf2d0", w=42, h=13)
    C = box(ax, 70, 59, "Object passes all\ncryptographic checks\n✓ hashes ✓ signature", "#dce9f7", w=36, h=16)
    D = box(ax, 70, 29, "recomputed V\n≠ stored displayed", "#f7dcdc", w=36, h=14)
    E = box(ax, 120, 46, "SEMANTIC_\nMISMATCH", "#b02020", w=28, h=20, color="white",
            fontweight="bold")
    arrow(ax, (A["x1"], A["cy"]), (C["x0"], C["cy"] + 4), lw=0.9, ms=8)
    arrow(ax, (B["x1"], B["cy"]), (C["x0"], C["cy"] - 4), lw=0.9, ms=8)
    arrow(ax, (C["cx"], C["y0"]), (D["cx"], D["y1"]), lw=0.9, ms=8)
    arrow(ax, (D["x1"], D["cy"]), (E["x0"], E["cy"] - 5), lw=0.9, ms=8)
    arrow(ax, (C["x1"], C["cy"]), (E["x0"], E["cy"] + 5), lw=0.9, ms=8)
    ax.text(70, 12, "15/15 forged objects detected — cryptography alone cannot tell the lie",
            ha="center", va="center", fontsize=FS, fontweight="bold")
    ax.text(70, 5, "truth ≠ signature;  the contract = integrity + semantics + level",
            ha="center", va="center", fontsize=FS, style="italic")
    return F


def figure_4():
    F = MMFigure(W, 64)
    ax = F.axes(19, 10, 36, 46)
    m = np.ones((4, 3))
    ax.imshow(m, cmap=matplotlib.colors.ListedColormap(["#5f9fd4"]), vmin=0, vmax=1, aspect="auto")
    ax.set_xticks(range(3)); ax.set_xticklabels(["SVG", "PNG", "TIFF"])
    ax.set_yticks(range(4)); ax.set_yticklabels(["mean_sd", "contingency", "histogram", "survival"])
    for i in range(4):
        for j in range(3):
            ax.text(j, i, "4/4\nVALID", ha="center", va="center", fontsize=FS, color="white",
                    linespacing=1.1)
    ax.set_title("encode→verify matrix", fontsize=FS, pad=9)
    bx = F.axes(77, 10, 30, 46)
    d = [0.002, 0.070, 0.061]
    bx.bar(["SVG", "PNG", "TIFF"], d, color="#8fbde4", width=0.55)
    bar_labels(bx, range(3), d, lambda v: f"{v*1000:.0f} ms")
    bx.set_ylabel("encode time (s)"); bx.set_title("median encode", fontsize=FS, pad=9)
    despine(bx)
    cx = F.axes(146, 10, 30, 46)
    res = pd.read_csv(f"{ROOT}/03_PHASE1/corruption_tests/results.csv")
    grp = res.groupby("observed").size().reindex(
        ["VALID", "PARTIALLY_VERIFIABLE", "PAYLOAD_MISSING", "CORRUPT"]).fillna(0)
    colors = {"VALID": "#5f9fd4", "PARTIALLY_VERIFIABLE": "#e8a33d", "PAYLOAD_MISSING": "#d96a6a",
              "CORRUPT": "#8a5fa0"}
    cx.barh(range(len(grp)), grp.values, color=[colors[s] for s in grp.index], height=0.6)
    for i, v in enumerate(grp.values):
        cx.annotate(str(int(v)), (v, i), xytext=(1.5, 0), textcoords="offset points",
                    va="center", fontsize=FS)
    cx.set_yticks(range(len(grp))); cx.set_yticklabels(grp.index, fontsize=FS)
    cx.set_xticks(range(0, 51, 10))
    cx.invert_yaxis(); cx.set_xlabel("manipulated containers (n=168)")
    cx.set_title("no silent VALID", fontsize=FS, pad=9)
    despine(cx)
    top = 63
    F.label(F.left_mm(ax), top, "a"); F.label(F.left_mm(bx), top, "b"); F.label(F.left_mm(cx), top, "c")
    return F


def figure_5():
    F = MMFigure(W, 70)
    rr = json.load(open(f"{ROOT}/04_PHASE2/reanalysis_demo/reanalysis_results.json"))
    F.text(W / 2, 67.5, "log-rank χ² = 8.565, P = 0.0034  ·  24/24 objects VALID + reproduced + reanalysis_ok",
           ha="center", va="center", fontsize=FS)
    ax = F.axes(14, 9, 42, 44)
    km = rr["landmark_S1000d"]
    ax.bar(["untreated", "treated"], [km["no"], km["yes"]], color=["#b7d4ee", "#5f9fd4"], width=0.55)
    ax.set_ylabel("S(1000 d)"); ax.set_title("landmark survival (from figure alone)", fontsize=FS, pad=9)
    bar_labels(ax, range(2), [km["no"], km["yes"]], lambda v: f"{v:.3f}")
    despine(ax)
    bx = F.axes(76, 9, 42, 44)
    rm = rr["rmst_1500d"]
    bx.bar(["untreated", "treated"], [rm["no"], rm["yes"]], color=["#b7d4ee", "#5f9fd4"], width=0.55)
    bx.set_ylabel("RMST (days, τ=1500)"); bx.set_title("restricted mean survival", fontsize=FS, pad=9)
    bar_labels(bx, range(2), [rm["no"], rm["yes"]], lambda v: f"{v:.1f}")
    despine(bx)
    cx = F.axes(136, 9, 41, 44)
    smd = rr["table1_smd_by_arm"]
    labels = list(smd.keys()); vals = [smd[k] for k in labels]
    cx.barh(range(len(vals)), vals, color="#8fbde4", height=0.55)
    cx.axvline(0, color="k", lw=0.6)
    cx.set_xticks(np.round(np.arange(0, 0.61, 0.1), 1))
    cx.set_yticks(range(len(vals))); cx.set_yticklabels(labels, fontsize=FS)
    cx.set_xlabel("standardized mean difference"); cx.set_title("Table 1 SMDs", fontsize=FS, pad=9)
    cx.invert_yaxis()
    despine(cx)
    top = 62
    F.label(F.left_mm(ax), top, "a"); F.label(F.left_mm(bx), top, "b"); F.label(F.left_mm(cx), top, "c")
    return F


def figure_6():
    F = MMFigure(140, 62)
    ax = F.axes(0, 0, 140, 62, schematic=True)
    inside = ["post-signing payload edits → SIGNATURE_INVALID", "envelope stripping → PAYLOAD_MISSING",
              "visible-content alteration → PARTIALLY_VERIFIABLE", "insider re-sign forgery → SEMANTIC_MISMATCH",
              "forged level claims → LEVEL_NOT_SATISFIED", "corrupt containers → CORRUPT"]
    outside = ["pre-signing fabrication", "fraud prevention in general", "author-chosen non-disclosure",
               "naive re-save stripping\n(detected, not silent)"]
    y0, y1, top, step = 3, 58, 49.5, 7.6
    frame(ax, 2, y0, 82, y1 - y0, "#e9f5e6")
    frame(ax, 88, y0, 50, y1 - y0, "#f7dcdc")
    ax.text(43, 54, "INSIDE the claimed threat model", ha="center", va="center", fontsize=FS,
            fontweight="bold")
    ax.text(113, 54, "OUTSIDE (disclosed)", ha="center", va="center", fontsize=FS, fontweight="bold")
    for i, t in enumerate(inside):
        ax.text(5, top - i * step, "✓ " + t, fontsize=FS, va="top")
    for i, t in enumerate(outside):
        ax.text(91, top - i * step, "✗ " + t, fontsize=FS, va="top", linespacing=1.25)
    return F


FIGURES = {"Figure_1": figure_1, "Figure_2": figure_2, "Figure_3": figure_3,
           "Figure_4": figure_4, "Figure_5": figure_5, "Figure_6": figure_6}

if __name__ == "__main__":
    for stem, fn in FIGURES.items():
        F = fn()
        issues = layout_qc(F.fig)
        save(F.fig, OUT, stem)
        plt.close(F.fig)
        print(stem, "layout issues:", issues or "none")
