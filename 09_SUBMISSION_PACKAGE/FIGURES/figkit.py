"""Shared layout, export and layout-QC helpers for the Summary Codec figures.

Text follows the Nature final-artwork guide: sans-serif (Nimbus Sans, a
Helvetica-metric font; Helvetica/Arial fallbacks in SVG), 5-7 pt at final size.
SVG text stays editable (<text> elements, not outlines).
Figures are laid out in millimetres at final print size and exported to
SVG (vector), PNG (300 dpi) and TIFF (600 dpi, LZW, RGB) from one figure object.
"""
import io
import re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.text as mtext
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from PIL import Image

FS = 7
MM = 1 / 25.4
PNG_DPI, TIFF_DPI = 300, 600
# Glyphs missing from Nimbus Sans; matplotlib falls back to DejaVu Sans for them.
SYMBOL_GLYPHS = "\u2713\u2717"
SVG_FONTS_MPL = "font-family: 'Nimbus Sans', 'Liberation Sans', 'DejaVu Sans'"
SVG_FONTS = ("font-family: 'Nimbus Sans', Helvetica, Arial, 'Liberation Sans', "
             "'DejaVu Sans', sans-serif")
plt.rcParams.update({
    "font.family": ["Nimbus Sans", "Liberation Sans", "DejaVu Sans"], "font.size": FS,
    "axes.titlesize": FS, "axes.labelsize": FS, "xtick.labelsize": FS,
    "ytick.labelsize": FS, "legend.fontsize": FS, "axes.linewidth": 0.6,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.major.size": 2.5, "ytick.major.size": 2.5,
    "axes.titlepad": 3, "axes.labelpad": 2, "figure.dpi": 300,
    "svg.fonttype": "none", "svg.hashsalt": "summarycodec",
})


class MMFigure:
    """Figure whose axes are placed in millimetres from the bottom-left."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.fig = plt.figure(figsize=(w * MM, h * MM))
        self.panel_labels = []

    def axes(self, x, y, w, h, schematic=False):
        ax = self.fig.add_axes([x / self.w, y / self.h, w / self.w, h / self.h])
        if schematic:
            ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off")
        return ax

    def label(self, x, y, s):
        t = self.fig.text(x / self.w, y / self.h, s, fontweight="bold",
                          fontsize=FS, ha="left", va="top")
        self.panel_labels.append(t)
        return t

    def text(self, x, y, s, **kw):
        return self.fig.text(x / self.w, y / self.h, s, **kw)

    def left_mm(self, ax):
        bb = ax.get_tightbbox(self.fig.canvas.get_renderer())
        return bb.x0 / self.fig.dpi * 25.4


def extent_mm(fig, t):
    bb = t.get_window_extent(fig.canvas.get_renderer())
    return bb.width / fig.dpi * 25.4, bb.height / fig.dpi * 25.4


def measure_mm(ax, s, **kw):
    """Width and height (mm) of a text string rendered with the given style."""
    kw.setdefault("fontsize", FS)
    t = ax.text(0, 0, s, linespacing=1.25, **kw)
    w, h = extent_mm(ax.figure, t)
    t.remove()
    return w, h


def box(ax, cx, cy, text, fc, w=0, h=0, padx=2.0, pady=1.6, ec="k", lw=0.7,
        **textkw):
    """Rounded box sized to contain its centred text (schematic axes in mm)."""
    textkw.setdefault("fontsize", FS)
    t = ax.text(cx, cy, text, ha="center", va="center", linespacing=1.25,
                zorder=3, **textkw)
    tw, th = extent_mm(ax.figure, t)
    W, H = max(w, tw + 2 * padx), max(h, th + 2 * pady)
    ax.add_patch(FancyBboxPatch((cx - W / 2, cy - H / 2), W, H,
                 boxstyle="round,pad=0,rounding_size=1.2", fc=fc, ec=ec, lw=lw,
                 zorder=2))
    return dict(x0=cx - W / 2, x1=cx + W / 2, y0=cy - H / 2, y1=cy + H / 2,
                cx=cx, cy=cy, w=W, h=H)


def frame(ax, x0, y0, w, h, fc, ec="k", lw=0.9):
    ax.add_patch(FancyBboxPatch((x0, y0), w, h,
                 boxstyle="round,pad=0,rounding_size=2", fc=fc, ec=ec, lw=lw,
                 zorder=1))


def arrow(ax, a, b, lw=0.8, color="0.25", ms=7):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=ms,
                 lw=lw, color=color, shrinkA=0, shrinkB=0, zorder=4))


def bar_labels(ax, xs, vs, fmt, **kw):
    for x, v in zip(xs, vs):
        ax.annotate(fmt(v), (x, v), xytext=(0, 1.5), textcoords="offset points",
                    ha="center", va="bottom", fontsize=FS, **kw)


def despine(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def save(fig, outdir, stem):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", metadata={"Date": None}, facecolor="white")
    svg = buf.getvalue().replace(SVG_FONTS_MPL, SVG_FONTS)
    svg = svg.replace("<svg ", '<svg xml:space="preserve" ', 1)
    svg = re.sub("([%s])" % SYMBOL_GLYPHS,
                 r'<tspan style="font-family: \'DejaVu Sans\', sans-serif">\1</tspan>', svg)
    with open(f"{outdir}/{stem}.svg", "w", encoding="utf-8") as fh:
        fh.write(svg)
    for ext, dpi in (("png", PNG_DPI), ("tiff", TIFF_DPI)):
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=dpi, facecolor="white")
        buf.seek(0)
        im = Image.open(buf).convert("RGB")
        if ext == "png":
            im.save(f"{outdir}/{stem}.png", dpi=(dpi, dpi), optimize=True)
        else:
            im.save(f"{outdir}/{stem}.tiff", dpi=(dpi, dpi), compression="tiff_lzw")


# ---------------------------------------------------------------- layout QC
def _drawn(fig):
    rec = {"text": []}
    orig = mtext.Text.draw

    def draw(self, r):
        orig(self, r)
        if self.get_visible() and self.get_text().strip():
            rec["text"].append((self, self.get_window_extent(r)))
    mtext.Text.draw = draw
    try:
        fig.canvas.draw()
    finally:
        mtext.Text.draw = orig
    return rec["text"]


def _inter(a, b, tol):
    return (min(a.x1, b.x1) - max(a.x0, b.x0) > tol and
            min(a.y1, b.y1) - max(a.y0, b.y0) > tol)


def _contains(outer, inner, tol):
    return (inner.x0 >= outer.x0 - tol and inner.x1 <= outer.x1 + tol and
            inner.y0 >= outer.y0 - tol and inner.y1 <= outer.y1 + tol)


def _shrink(bb, d):
    from matplotlib.transforms import Bbox
    return Bbox.from_extents(bb.x0 + d, bb.y0 + d, bb.x1 - d, bb.y1 - d)


def layout_qc(fig, margin_mm=0.3):
    """Return a list of layout problems: text/text, text/edge, text/shape,
    text/line and legend/data collisions, and font sizes outside 5-7 pt."""
    r = fig.canvas.get_renderer()
    texts = _drawn(fig)
    px = fig.dpi / 25.4
    tol = 0.5
    W, H = fig.bbox.width, fig.bbox.height
    issues = []
    name = lambda t: repr(t.get_text()[:40])
    for t, bb in texts:
        fs = t.get_fontsize()
        if not 5 <= fs <= 7:
            issues.append(f"font size {fs} pt outside 5-7 pt: {name(t)}")
        m = margin_mm * px
        if bb.x0 < m or bb.y0 < m or bb.x1 > W - m or bb.y1 > H - m:
            issues.append(f"text clipped/too close to figure edge: {name(t)}")
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            if _inter(texts[i][1], texts[j][1], tol):
                issues.append(f"text overlap: {name(texts[i][0])} x {name(texts[j][0])}")
    shapes, lines, legends = [], [], []
    for ax in fig.axes:
        for p in ax.patches:
            if isinstance(p, FancyArrowPatch):
                paths, _ = p._get_path_in_displaycoord()
                for path in paths:
                    lines.append(path.interpolated(60).vertices)
            elif isinstance(p, (FancyBboxPatch, Rectangle)) and p.get_visible():
                shapes.append(p.get_window_extent(r))
        for ln in ax.get_lines():
            xy = ln.get_transform().transform(ln.get_xydata())
            from matplotlib.path import Path
            lines.append(Path(xy).interpolated(200).vertices)
        if ax.get_legend():
            legends.append((ax, ax.get_legend().get_window_extent(r)))
    for t, bb in texts:
        for sb in shapes:
            if _inter(bb, sb, tol) and not _contains(sb, bb, tol):
                issues.append(f"text crosses shape edge: {name(t)}")
                break
        sbb = _shrink(bb, tol)
        for v in lines:
            if ((v[:, 0] > sbb.x0) & (v[:, 0] < sbb.x1) &
                    (v[:, 1] > sbb.y0) & (v[:, 1] < sbb.y1)).any():
                issues.append(f"line/arrow through text: {name(t)}")
                break
    for ax, lb in legends:
        for p in ax.patches:
            if isinstance(p, Rectangle) and _inter(lb, p.get_window_extent(r), tol):
                issues.append("legend overlaps data")
                break
    return sorted(set(issues))


def fingerprint(fig):
    """Content fingerprint: drawn strings, bar geometry, data limits, colours."""
    texts = sorted(t.get_text() for t, _ in _drawn(fig))
    axes = []
    for ax in fig.axes:
        if not ax.axison:
            fcs = sorted(matplotlib.colors.to_hex(p.get_facecolor())
                         for p in ax.patches if isinstance(p, FancyBboxPatch))
            axes.append({"schematic": True, "box_colours": fcs,
                         "arrows": sum(isinstance(p, FancyArrowPatch) for p in ax.patches)})
            continue
        bars = sorted((round(p.get_x(), 6), round(p.get_y(), 6), round(p.get_width(), 6),
                       round(p.get_height(), 6), matplotlib.colors.to_hex(p.get_facecolor()))
                      for p in ax.patches if isinstance(p, Rectangle))
        imgs = [round(float(im.get_array().sum()), 6) for im in ax.images]
        axes.append({"schematic": False, "bars": bars, "images": imgs,
                     "xlim": [round(v, 6) for v in ax.get_xlim()],
                     "ylim": [round(v, 6) for v in ax.get_ylim()],
                     "xlabel": ax.get_xlabel(), "ylabel": ax.get_ylabel(),
                     "title": ax.get_title()})
    return {"texts": texts, "axes": axes}
