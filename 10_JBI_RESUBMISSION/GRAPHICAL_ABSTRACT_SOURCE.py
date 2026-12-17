"""Generate the JBI Graphical Abstract reproducibly from code (no generative AI).
Outputs: GRAPHICAL_ABSTRACT.tiff (LZW, 300 dpi, 3150x1260 px), .pdf, .svg, .png.
Satisfies Elsevier JBI requirements: >=1328 px wide, horizontal, readable at 13 cm width,
opaque white background, clean vector-first typography.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = Path(__file__).resolve().parent


def draw_card(ax, x, y, w, h, title, body_lines, header_fc, body_fc, edge_c, title_color="white"):
    body = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.0,rounding_size=0.018",
        facecolor=body_fc, edgecolor=edge_c, linewidth=1.6, zorder=2
    )
    ax.add_patch(body)
    hh = 0.145
    hdr = FancyBboxPatch(
        (x, y + h - hh), w, hh,
        boxstyle="round,pad=0.0,rounding_size=0.018",
        facecolor=header_fc, edgecolor=edge_c, linewidth=1.4, zorder=3
    )
    ax.add_patch(hdr)
    ax.text(
        x + w / 2, y + h - hh / 2, title,
        ha="center", va="center", fontsize=9.2, fontweight="bold",
        color=title_color, family="DejaVu Sans", zorder=4
    )
    n = len(body_lines)
    top_y = y + h - hh - 0.045
    avail = h - hh - 0.085
    step = avail / max(n, 1)
    for idx, (txt, is_bold) in enumerate(body_lines):
        ly = top_y - idx * step - step * 0.42
        ax.text(
            x + w / 2, ly, txt,
            ha="center", va="center",
            fontsize=8.3 if not is_bold else 8.6,
            fontweight="bold" if is_bold else "normal",
            color="#102a43", family="DejaVu Sans", zorder=4
        )


def draw_arrow(ax, x0, y0, x1, y1, color="#334e68"):
    arr = FancyArrowPatch(
        (x0, y0), (x1, y1),
        arrowstyle="-|>,head_length=7,head_width=4.5",
        color=color, linewidth=2.0, zorder=5
    )
    ax.add_patch(arr)


def main():
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["pdf.fonttype"] = 42

    # 10.5 x 4.2 inches @ 300 dpi -> 3150 x 1260 px (horizontal, >=1328 px wide)
    fig = plt.figure(figsize=(10.5, 4.2), dpi=300, facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1], facecolor="white")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # Top title banner
    ax.text(
        0.5, 0.925,
        "Summary Codec + STUP: Machine-Verifiable Recoverability for Biomedical Figures and Tables",
        ha="center", va="center", fontsize=12.0, fontweight="bold",
        color="#102a43", family="DejaVu Sans"
    )

    y_card = 0.21
    h_card = 0.63
    w_card = 0.164
    gap = 0.034
    x0 = (1.0 - (5 * w_card + 4 * gap)) / 2.0
    xs = [x0 + i * (w_card + gap) for i in range(5)]

    draw_card(
        ax, xs[0], y_card, w_card, h_card,
        "1. Biomedical Output",
        [
            ("Published Result", True),
            ("Kaplan–Meier curves", False),
            ("Table 1 & 2×2 tables", False),
            ("Group summaries", False),
            ("SVG / PNG / TIFF", False),
        ],
        header_fc="#486581", body_fc="#f0f4f8", edge_c="#486581"
    )

    draw_card(
        ax, xs[1], y_card, w_card, h_card,
        "2. Informatics Gap",
        [
            ("Computationally", True),
            ("Terminal Artifact", True),
            ("Human-readable only", False),
            ("Recoverability implicit", False),
            ("No semantic proof", False),
        ],
        header_fc="#b83227", body_fc="#fff5f5", edge_c="#b83227"
    )

    draw_card(
        ax, xs[2], y_card, w_card, h_card,
        "3. Summary Codec",
        [
            ("STUP Contract", True),
            ("O = (V, P, M, C, Σ)", False),
            ("Cumulative L0–L4", False),
            ("Ed25519 + SHA-256", False),
            ("Visible pixels intact", False),
        ],
        header_fc="#1d4ed8", body_fc="#eff6ff", edge_c="#1d4ed8"
    )

    draw_card(
        ax, xs[3], y_card, w_card, h_card,
        "4. Reader Pipeline",
        [
            ("Independent Reuse", True),
            ("verify contract", False),
            ("decode payload", False),
            ("reproduce analysis", False),
            ("reanalyze queries", False),
        ],
        header_fc="#0f766e", body_fc="#f0fdfa", edge_c="#0f766e"
    )

    draw_card(
        ax, xs[4], y_card, w_card, h_card,
        "5. Validated Results",
        [
            ("84/84 encodings VALID", True),
            ("168 stress: 0 silent", False),
            ("15/15 mismatch caught", False),
            ("12/12 forged L rejected", False),
            ("24/24 bio reproduced", True),
        ],
        header_fc="#15803d", body_fc="#f0fdf4", edge_c="#15803d"
    )

    ym = y_card + h_card / 2
    for i in range(4):
        draw_arrow(ax, xs[i] + w_card + 0.005, ym, xs[i + 1] - 0.005, ym)

    bar = FancyBboxPatch(
        (x0, 0.055), 5 * w_card + 4 * gap, 0.095,
        boxstyle="round,pad=0.0,rounding_size=0.015",
        facecolor="#f8fafc", edgecolor="#cbd5e1", linewidth=1.2, zorder=2
    )
    ax.add_patch(bar)
    ax.text(
        0.5, 0.102,
        "Cryptographic validity ≠ semantic validity ≠ scientific truth   |   Complements repositories, FAIR, RO-Crate & C2PA   |   MIT open source (v0.1.0)",
        ha="center", va="center", fontsize=8.5, fontweight="bold",
        color="#334e68", family="DejaVu Sans", zorder=3
    )

    fig.savefig(OUT / "GRAPHICAL_ABSTRACT.png", dpi=300, facecolor="white")
    fig.savefig(OUT / "GRAPHICAL_ABSTRACT.tiff", dpi=300, facecolor="white", pil_kwargs={"compression": "tiff_lzw"})
    fig.savefig(OUT / "GRAPHICAL_ABSTRACT.pdf", facecolor="white")
    fig.savefig(OUT / "GRAPHICAL_ABSTRACT.svg", facecolor="white")
    plt.close(fig)
    print("Generated GRAPHICAL_ABSTRACT.{png,tiff,pdf,svg}")


if __name__ == "__main__":
    main()
