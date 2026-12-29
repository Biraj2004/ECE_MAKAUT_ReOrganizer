#!/usr/bin/env python3
"""
generate_diagrams.py — Generate crisp 300-DPI publication-grade technical diagrams
for all 8 Modules of PE-EC702B (Digital Image and Video Processing).
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ASSETS_ROOT = Path(__file__).resolve().parent

# Unified Book Palette
NAVY = "#142C54"
BURGUNDY = "#A51C30"
TEAL = "#0D6E7A"
OCHRE = "#AF690A"
CHARCOAL = "#20222A"
SLATE = "#525C6C"
BORDER_GRAY = "#5C6A7E"

TINT_NAVY = "#F0F4FB"
TINT_TEAL = "#ECF7F8"
TINT_BURG = "#FDF1F3"
TINT_OCHRE = "#FEF7EC"
TINT_GRAY = "#F6F8FB"

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["mathtext.fontset"] = "dejavuserif"


def save_fig(fig, mod_folder: str, filename: str):
    out_dir = ASSETS_ROOT / mod_folder
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / filename
    fig.savefig(path, dpi=300, bbox_inches="tight", facecolor="white", pad_inches=0.08)
    plt.close(fig)
    print(f"[GEN] {mod_folder}/{filename} ({path.stat().st_size // 1024} KB)")


def draw_box(ax, x, y, w, h, title, subtitle="", fc=TINT_NAVY, ec=NAVY, lw=1.4, fontsize=8.8):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.04,rounding_size=0.14",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3
    )
    ax.add_patch(box)
    if subtitle:
        ax.text(x + w / 2, y + h * 0.64, title, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=CHARCOAL, zorder=4)
        ax.text(x + w / 2, y + h * 0.27, subtitle, ha="center", va="center",
                fontsize=fontsize - 1.4, color=SLATE, zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=CHARCOAL, zorder=4)


def draw_arrow(ax, x1, y1, x2, y2, color=CHARCOAL, double=False, lw=1.4):
    style = "<|-|>" if double else "-|>"
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle=style, mutation_scale=11,
        linewidth=lw, color=color, zorder=2
    )
    ax.add_patch(arr)


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 2 DIAGRAMS
# ══════════════════════════════════════════════════════════════════════════════
def gen_m2_gray_transforms():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))
    r = np.linspace(0, 1, 300)

    # (a) Intensity mapping curves
    ax1.plot(r, r, "--", color=SLATE, lw=1.3, label="Identity ($s=r$)")
    ax1.plot(r, 1 - r, color=BURGUNDY, lw=2.0, label="Negative ($s=L-1-r$)")
    ax1.plot(r, np.log1p(12 * r) / np.log1p(12), color=TEAL, lw=2.2, label="Log ($s=c\\log(1+r)$)")
    ax1.plot(r, r ** 0.35, color=NAVY, lw=2.1, label="Gamma $\\gamma=0.35$ (Brightens)")
    ax1.plot(r, r ** 2.8, color=OCHRE, lw=2.1, label="Gamma $\\gamma=2.8$ (Darkens)")
    ax1.set_title("(a) Basic Gray-Level Transformations", fontsize=10, fontweight="bold", color=NAVY)
    ax1.set_xlabel("Normalized Input Intensity $r$", fontsize=9)
    ax1.set_ylabel("Normalized Output Intensity $s$", fontsize=9)
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(fontsize=7.8, loc="lower right", frameon=True)

    # (b) Bit-plane slicing schematic
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 8.5)
    ax2.axis("off")
    ax2.set_title("(b) 8-Bit Image Bit-Plane Slicing", fontsize=10, fontweight="bold", color=NAVY)
    for idx in range(8):
        bit = 7 - idx
        y = 7.2 - idx * 0.85
        is_msb = bit >= 4
        fc = TINT_NAVY if is_msb else TINT_OCHRE
        ec = NAVY if is_msb else OCHRE
        draw_box(ax2, 0.5, y, 4.6, 0.68, f"Bit Plane {bit} (weight $2^{bit}={2**bit}$)",
                 fc=fc, ec=ec, lw=1.2, fontsize=8.3)
    draw_box(ax2, 5.7, 4.2, 3.8, 3.3, "MSB Planes (7, 6, 5, 4)",
             "Carry ~90%+ visual\nstructure & contours\n(Used in compression)",
             fc=TINT_TEAL, ec=TEAL, lw=1.5, fontsize=8.8)
    draw_box(ax2, 5.7, 0.7, 3.8, 2.9, "LSB Planes (3, 2, 1, 0)",
             "Subtle texture & noise\n(Used in steganography /\nwatermarking)",
             fc=TINT_BURG, ec=BURGUNDY, lw=1.5, fontsize=8.8)

    plt.tight_layout(pad=1.0)
    save_fig(fig, "module2", "fig_m2_gray_transforms.png")


def gen_m2_histograms():
    fig, axes = plt.subplots(1, 5, figsize=(11.5, 2.7))
    x = np.arange(8)
    profiles = [
        ("Dark Image", [45, 38, 14, 3, 0, 0, 0, 0], NAVY),
        ("Bright Image", [0, 0, 0, 0, 4, 15, 36, 45], OCHRE),
        ("Low Contrast", [0, 0, 12, 46, 36, 6, 0, 0], BURGUNDY),
        ("High Contrast", [13, 12, 13, 12, 13, 12, 13, 12], TEAL),
    ]
    for ax, (title, vals, col) in zip(axes[:4], profiles):
        ax.bar(x, vals, color=col, alpha=0.85, edgecolor=CHARCOAL, lw=0.6)
        ax.set_title(title, fontsize=8.8, fontweight="bold", color=NAVY)
        ax.set_xlabel("Gray $r_k$", fontsize=7.8)
        ax.set_xticks([0, 3, 7])
        ax.set_yticks([])
        ax.set_ylim(0, 54)
        ax.grid(axis="y", linestyle=":", alpha=0.4)

    # Panel 5: 2022-23 Q10(c) Stretch [2..6] -> [0..7]
    ax = axes[4]
    r_in = np.array([2, 3, 4, 5, 6])
    s_out = np.array([0, 2, 4, 5, 7])
    cnt = np.array([50, 60, 50, 20, 10])
    ax.bar(r_in - 0.16, cnt, width=0.32, color=BORDER_GRAY, label="Input [2..6]")
    ax.bar(s_out + 0.16, cnt, width=0.32, color=BURGUNDY, label="Stretched [0..7]")
    ax.set_title("Stretch [2..6]→[0..7]", fontsize=8.8, fontweight="bold", color=BURGUNDY)
    ax.set_xlabel("Gray Level", fontsize=7.8)
    ax.set_xticks(range(8))
    ax.set_yticks([0, 30, 60])
    ax.tick_params(labelsize=7.2)
    ax.legend(fontsize=6.5, loc="upper right")
    ax.grid(axis="y", linestyle=":", alpha=0.4)

    plt.tight_layout(pad=0.7)
    save_fig(fig, "module2", "fig_m2_histograms.png")


def gen_m2_freq_filters():
    fig = plt.figure(figsize=(10.5, 5.4))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.15, 0.85], hspace=0.42, wspace=0.25)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[1, :])

    d = np.linspace(0, 100, 400)
    d0 = 35.0
    ilpf = np.where(d <= d0, 1.0, 0.0)
    blpf1 = 1.0 / (1.0 + (d / d0) ** 2)
    blpf2 = 1.0 / (1.0 + (d / d0) ** 4)
    glpf = np.exp(-(d ** 2) / (2 * d0 ** 2))

    ax1.plot(d, ilpf, color=BURGUNDY, lw=2.0, label="ILPF (Sharp cutoff $\\to$ Ringing)")
    ax1.plot(d, blpf2, color=NAVY, lw=2.0, label="BLPF ($n=2$, smooth)")
    ax1.plot(d, glpf, color=TEAL, lw=2.0, linestyle="--", label="GLPF (Zero ringing)")
    ax1.axvline(d0, color=SLATE, linestyle=":", lw=1.0)
    ax1.text(d0 + 2, 0.88, "$D_0$", fontsize=9, fontweight="bold", color=SLATE)
    ax1.set_title("(a) Low-Pass Filter Radial Profiles $H_{LP}(u,v)$", fontsize=9.5, fontweight="bold", color=NAVY)
    ax1.set_xlabel("Distance from Origin $D(u,v)$", fontsize=8.5)
    ax1.set_ylabel("Gain $|H|$", fontsize=8.5)
    ax1.legend(fontsize=7.5, loc="upper right")
    ax1.grid(True, linestyle=":", alpha=0.5)

    ax2.plot(d, 1 - ilpf, color=BURGUNDY, lw=2.0, label="IHPF ($1 - H_{ILPF}$)")
    ax2.plot(d, 1 - blpf2, color=NAVY, lw=2.0, label="BHPF ($n=2$)")
    ax2.plot(d, 1 - glpf, color=TEAL, lw=2.0, linestyle="--", label="GHPF ($1 - H_{GLPF}$)")
    ax2.axvline(d0, color=SLATE, linestyle=":", lw=1.0)
    ax2.set_title("(b) High-Pass Filter Radial Profiles $H_{HP}(u,v)$", fontsize=9.5, fontweight="bold", color=NAVY)
    ax2.set_xlabel("Distance from Origin $D(u,v)$", fontsize=8.5)
    ax2.set_ylabel("Gain $|H|$", fontsize=8.5)
    ax2.legend(fontsize=7.5, loc="lower right")
    ax2.grid(True, linestyle=":", alpha=0.5)

    # (c) Homomorphic filtering pipeline
    ax3.set_xlim(0, 12)
    ax3.set_ylim(0, 2.5)
    ax3.axis("off")
    ax3.set_title("(c) Homomorphic Filtering Pipeline ($f(x,y) = i(x,y)\\cdot r(x,y)$)", fontsize=9.5, fontweight="bold", color=NAVY)
    stages = [
        (0.2, "Input\n$f(x,y)$", TINT_NAVY, NAVY),
        (2.2, "$\\ln(\\cdot)$\nLog Transform", TINT_TEAL, TEAL),
        (4.2, "2D DFT\n$\\mathcal{F}\\{\\cdot\\}$", TINT_NAVY, NAVY),
        (6.2, "Filter $H(u,v)$\n$\\gamma_L<1,\\;\\gamma_H>1$", TINT_BURG, BURGUNDY),
        (8.2, "2D IDFT\n$\\mathcal{F}^{-1}\\{\\cdot\\}$", TINT_NAVY, NAVY),
        (10.2, "$\\exp(\\cdot)$\nOutput $g(x,y)$", TINT_OCHRE, OCHRE),
    ]
    for i, (x0, lbl, fc, ec) in enumerate(stages):
        draw_box(ax3, x0, 0.55, 1.65, 1.25, lbl, fc=fc, ec=ec, fontsize=8.2)
        if i < len(stages) - 1:
            draw_arrow(ax3, x0 + 1.69, 1.18, stages[i + 1][0] - 0.04, 1.18, color=CHARCOAL)

    save_fig(fig, "module2", "fig_m2_freq_filters.png")


def gen_m2_spatial_derivatives():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.6))

    # (a) 1st vs 2nd order derivative on step + ramp
    x = np.arange(16)
    f = np.array([2, 2, 2, 3, 4, 5, 6, 6, 6, 1, 1, 6, 6, 6, 6, 6], dtype=float)
    d1 = np.diff(f, append=f[-1])
    d2 = np.diff(f, n=2, prepend=f[0], append=f[-1])

    ax1.step(x, f, where="mid", color=NAVY, lw=2.2, label="Intensity $f(x)$ (Ramp + Step)")
    ax1.stem(x, d1, linefmt="C2-", markerfmt="C2o", basefmt=" ", label="1st Deriv. $f'(x)$")
    ax1.plot(x, d2, "-s", color=BURGUNDY, lw=1.4, markersize=4, label="2nd Deriv. $f''(x)$")
    ax1.axhline(0, color=SLATE, lw=0.8)
    ax1.set_title("(a) 1st vs. 2nd-Order Edge Derivative Behavior", fontsize=9.5, fontweight="bold", color=NAVY)
    ax1.set_xlabel("Pixel Position $x$", fontsize=8.5)
    ax1.set_ylabel("Amplitude", fontsize=8.5)
    ax1.legend(fontsize=7.3, loc="upper left")
    ax1.grid(True, linestyle=":", alpha=0.5)

    # (b) Unsharp Masking & Highboost Pipeline
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 5.5)
    ax2.axis("off")
    ax2.set_title("(b) Unsharp Masking ($k=1$) & Highboost ($k>1$)", fontsize=9.5, fontweight="bold", color=NAVY)
    draw_box(ax2, 0.3, 3.3, 1.9, 1.1, "Input $f$", fc=TINT_NAVY, ec=NAVY)
    draw_box(ax2, 2.9, 1.2, 2.2, 1.1, "LPF Blur $\\bar{f}$", fc=TINT_TEAL, ec=TEAL)
    draw_box(ax2, 5.8, 3.3, 1.8, 1.1, "$g_{\\mathrm{mask}}=f-\\bar{f}$", fc=TINT_OCHRE, ec=OCHRE)
    draw_box(ax2, 8.1, 3.3, 1.7, 1.1, "$g=f+k\\,g_{\\mathrm{mask}}$", fc=TINT_BURG, ec=BURGUNDY)
    draw_arrow(ax2, 2.24, 3.85, 5.76, 3.85, color=NAVY)
    draw_arrow(ax2, 1.25, 3.26, 2.86, 1.75, color=TEAL)
    draw_arrow(ax2, 5.14, 1.75, 6.7, 3.26, color=TEAL)
    draw_arrow(ax2, 7.64, 3.85, 8.06, 3.85, color=BURGUNDY)
    ax2.text(5.0, 0.35, "Note: $k=1 \\Rightarrow$ Unsharp Masking;  $k>1 \\Rightarrow$ Highboost Filtering",
             ha="center", va="center", fontsize=8.3, fontweight="bold", color=NAVY)

    plt.tight_layout(pad=0.9)
    save_fig(fig, "module2", "fig_m2_spatial_derivatives.png")


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 3 DIAGRAMS
# ══════════════════════════════════════════════════════════════════════════════
def gen_m3_hsi_and_complements():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.2))

    # (a) 3-Sector HSI Hue Circle + Complements
    ax1.set_xlim(-1.82, 1.82)
    ax1.set_ylim(-1.55, 1.55)
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_title("(a) Color Circle, Complements ($180^\\circ$) & HSI Sectors", fontsize=9.5, fontweight="bold", color=NAVY)

    circle = patches.Circle((0, 0), 1.0, facecolor=TINT_GRAY, edgecolor=NAVY, lw=1.6)
    ax1.add_patch(circle)
    pts = [
        (0, "Red ($0^\\circ$)", "#DC2626"),
        (60, "Yellow ($60^\\circ$)", "#CA8A04"),
        (120, "Green ($120^\\circ$)", "#16A34A"),
        (180, "Cyan ($180^\\circ$)", "#0891B2"),
        (240, "Blue ($240^\\circ$)", "#2563EB"),
        (300, "Magenta ($300^\\circ$)", "#9333EA"),
    ]
    for deg, lbl, col in pts:
        rad = np.deg2rad(deg)
        px, py = np.cos(rad), np.sin(rad)
        ax1.plot(px, py, "o", color=col, markersize=9, markeredgecolor=CHARCOAL)
        lx, ly = 1.40 * np.cos(rad), 1.28 * np.sin(rad)
        ax1.text(lx, ly, lbl, ha="center", va="center", fontsize=7.6, fontweight="bold", color=CHARCOAL)
    # Complement chords
    for deg in [0, 60, 120]:
        r1 = np.deg2rad(deg)
        ax1.plot([-np.cos(r1), np.cos(r1)], [-np.sin(r1), np.sin(r1)], linestyle="--", color=SLATE, lw=1.0)
    ax1.text(0, 0.0, "RG: $0^\\circ\\text{–}120^\\circ$\nGB: $120^\\circ\\text{–}240^\\circ$\nBR: $240^\\circ\\text{–}360^\\circ$",
             ha="center", va="center", fontsize=7.4, color=NAVY,
             bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor=BORDER_GRAY))

    # (b) Color Histogram Equalization Pipeline (HSI I-only)
    ax2.set_xlim(0, 10.6)
    ax2.set_ylim(0, 7.5)
    ax2.axis("off")
    ax2.set_title("(b) Color Histogram Equalization (Preserve Hue $H$ & Sat. $S$)", fontsize=9.5, fontweight="bold", color=NAVY)
    draw_box(ax2, 0.2, 3.1, 1.5, 1.2, "Input\nRGB", fc=TINT_NAVY, ec=NAVY, fontsize=8.0)
    draw_box(ax2, 2.1, 3.1, 1.8, 1.2, "RGB $\\to$ HSI\nSplit", fc=TINT_TEAL, ec=TEAL, fontsize=8.0)
    draw_box(ax2, 4.5, 5.2, 3.0, 1.1, "Hue $H$ (Unchanged)", fc=TINT_GRAY, ec=SLATE, fontsize=7.8)
    draw_box(ax2, 4.5, 3.15, 3.0, 1.1, "Sat. $S$ (Unchanged)", fc=TINT_GRAY, ec=SLATE, fontsize=7.8)
    draw_box(ax2, 4.5, 1.0, 3.0, 1.2, "Equalize Intensity $I$", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.8)
    draw_box(ax2, 8.1, 3.1, 2.1, 1.2, "HSI $\\to$ RGB\nOutput", fc=TINT_OCHRE, ec=OCHRE, fontsize=8.0)
    draw_arrow(ax2, 1.74, 3.7, 2.06, 3.7)
    draw_arrow(ax2, 3.94, 4.0, 4.46, 5.75)
    draw_arrow(ax2, 3.94, 3.7, 4.46, 3.7)
    draw_arrow(ax2, 3.94, 3.4, 4.46, 1.6)
    draw_arrow(ax2, 7.54, 5.75, 8.06, 4.0)
    draw_arrow(ax2, 7.54, 3.7, 8.06, 3.7)
    draw_arrow(ax2, 7.54, 1.6, 8.06, 3.4)
    ax2.text(5.3, 0.2, "Why? Equalizing R, G, B separately corrupts true object color!",
             ha="center", va="center", fontsize=8.0, fontweight="bold", color=BURGUNDY)

    plt.tight_layout(pad=0.9)
    save_fig(fig, "module3", "fig_m3_hsi_and_complements.png")


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 4 DIAGRAMS
# ══════════════════════════════════════════════════════════════════════════════
def gen_m4_discontinuity_masks():
    fig, axes = plt.subplots(2, 4, figsize=(10.5, 4.8))
    masks = [
        ("Point Detection", [[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]], BURGUNDY),
        ("Horizontal Line ($0^\\circ$)", [[-1, -1, -1], [2, 2, 2], [-1, -1, -1]], NAVY),
        ("Vertical Line ($90^\\circ$)", [[-1, 2, -1], [-1, 2, -1], [-1, 2, -1]], NAVY),
        ("Diagonal Line ($+45^\\circ$)", [[-1, -1, 2], [-1, 2, -1], [2, -1, -1]], NAVY),
        ("Roberts $G_x$ ($2\\times 2$)", [[-1, 0], [0, 1]], TEAL),
        ("Prewitt $G_x$ ($3\\times 3$)", [[-1, -1, -1], [0, 0, 0], [1, 1, 1]], TEAL),
        ("Sobel $G_x$ ($3\\times 3$)", [[-1, -2, -1], [0, 0, 0], [1, 2, 1]], BURGUNDY),
        ("Laplacian ($\\nabla^2 f$)", [[0, 1, 0], [1, -4, 1], [0, 1, 0]], OCHRE),
    ]
    for ax, (title, mat, col) in zip(axes.flat, masks):
        n = len(mat)
        ax.set_xlim(0, n)
        ax.set_ylim(0, n)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(title, fontsize=8.5, fontweight="bold", color=NAVY, pad=4)
        for r in range(n):
            for c in range(n):
                val = mat[r][c]
                fc = TINT_BURG if val > 0 else (TINT_TEAL if val < 0 else "#F8FAFC")
                rect = patches.Rectangle((c, n - 1 - r), 1, 1, facecolor=fc, edgecolor=CHARCOAL, lw=1.0)
                ax.add_patch(rect)
                ax.text(c + 0.5, n - 0.5 - r, str(val), ha="center", va="center",
                        fontsize=9.5, fontweight="bold", color=CHARCOAL)
    plt.tight_layout(pad=0.8)
    save_fig(fig, "module4", "fig_m4_discontinuity_masks.png")


def gen_m4_chain_code():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.8))

    # (a) 8-directional compass
    ax1.set_xlim(-1.6, 1.6)
    ax1.set_ylim(-1.6, 1.6)
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_title("(a) 8-Directional Freeman Chain Code", fontsize=9.5, fontweight="bold", color=NAVY)
    dirs = [
        (0, 1, 0, "0 (1)"), (1, 1, 1, "1 ($\\sqrt{2}$)"),
        (2, 0, 1, "2 (1)"), (3, -1, 1, "3 ($\\sqrt{2}$)"),
        (4, -1, 0, "4 (1)"), (5, -1, -1, "5 ($\\sqrt{2}$)"),
        (6, 0, -1, "6 (1)"), (7, 1, -1, "7 ($\\sqrt{2}$)"),
    ]
    ax1.plot(0, 0, "o", color=NAVY, markersize=8)
    for code, dx, dy, lbl in dirs:
        col = TEAL if code % 2 == 0 else BURGUNDY
        ax1.annotate("", xy=(dx * 0.92, dy * 0.92), xytext=(0, 0),
                     arrowprops=dict(arrowstyle="-|>", color=col, lw=1.8))
        ax1.text(dx * 1.25, dy * 1.22, lbl, ha="center", va="center", fontsize=8.3,
                 fontweight="bold", color=col)

    # (b) 3x3 Square clockwise from top-left (2022-23 Q1(XII))
    ax2.set_xlim(-0.4, 3.4)
    ax2.set_ylim(-0.6, 3.4)
    ax2.set_aspect("equal")
    ax2.axis("off")
    ax2.set_title("(b) $3\\times 3$ Square Chain Code: 0 0 6 6 4 4 2 2", fontsize=9.5, fontweight="bold", color=NAVY)
    for r in range(3):
        for c in range(3):
            rect = patches.Rectangle((c, r), 1, 1, facecolor=TINT_NAVY, edgecolor=BORDER_GRAY, lw=1.0)
            ax2.add_patch(rect)
    pts = [(0.5, 2.5), (1.5, 2.5), (2.5, 2.5), (2.5, 1.5), (2.5, 0.5), (1.5, 0.5), (0.5, 0.5), (0.5, 1.5), (0.5, 2.5)]
    codes = ["0", "0", "6", "6", "4", "4", "2", "2"]
    for i in range(8):
        x1, y1 = pts[i]
        x2, y2 = pts[i + 1]
        ax2.annotate("", xy=(x2, y2), xytext=(x1, y1),
                     arrowprops=dict(arrowstyle="-|>", color=BURGUNDY, lw=2.0))
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax2.text(mx, my, codes[i], ha="center", va="center", fontsize=8.5, fontweight="bold",
                 color=NAVY, bbox=dict(boxstyle="circle,pad=0.15", facecolor="white", edgecolor=NAVY))
    ax2.text(1.5, -0.32, "Perimeter $= N_{\\mathrm{even}} + \\sqrt{2}\\,N_{\\mathrm{odd}}$",
             ha="center", va="center", fontsize=8.5, fontweight="bold", color=TEAL)

    plt.tight_layout(pad=0.9)
    save_fig(fig, "module4", "fig_m4_chain_code.png")


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 5 DIAGRAMS
# ══════════════════════════════════════════════════════════════════════════════
def gen_m5_wavelets():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.0))

    # (a) Time-Frequency Tiling: STFT vs Wavelet
    ax1.set_xlim(0, 8)
    ax1.set_ylim(0, 8)
    ax1.set_title("(a) Wavelet Multi-Resolution Time\u2013Frequency Tiling", fontsize=9.5, fontweight="bold", color=NAVY)
    ax1.set_xlabel("Time / Spatial Shift ($b$)", fontsize=8.5)
    ax1.set_ylabel("Frequency ($\\propto 1/a$)", fontsize=8.5)
    ax1.set_xticks([])
    ax1.set_yticks([])
    # Dyadic dyads: y=[0,1], [1,2], [2,4], [4,8]
    bands = [(0, 1, 1, TINT_NAVY, "Low Freq: Narrow $\\Delta f$, Wide $\\Delta t$"),
             (1, 2, 2, TINT_TEAL, ""),
             (2, 4, 4, TINT_OCHRE, ""),
             (4, 8, 8, TINT_BURG, "High Freq: Wide $\\Delta f$, Narrow $\\Delta t$")]
    for y0, y1, nx, fc, note in bands:
        dx = 8.0 / nx
        for k in range(nx):
            rect = patches.Rectangle((k * dx, y0), dx, y1 - y0, facecolor=fc, edgecolor=NAVY, lw=0.9)
            ax1.add_patch(rect)
        if note:
            ax1.text(4.0, (y0 + y1) / 2, note, ha="center", va="center", fontsize=8.0,
                     fontweight="bold", color=CHARCOAL, bbox=dict(boxstyle="round,pad=0.15", facecolor="white", alpha=0.85, edgecolor="none"))

    # (b) 2-Channel QMF Analysis & Synthesis Filter Bank
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6)
    ax2.axis("off")
    ax2.set_title("(b) 2-Channel Subband QMF Filter Bank", fontsize=9.5, fontweight="bold", color=NAVY)
    draw_box(ax2, 0.2, 2.4, 1.3, 1.0, "$x(n)$", fc=TINT_NAVY, ec=NAVY)
    # Upper LPF branch
    draw_box(ax2, 2.0, 3.8, 1.5, 0.9, "$h_0(n)$\nLPF", fc=TINT_TEAL, ec=TEAL)
    draw_box(ax2, 3.9, 3.8, 1.0, 0.9, "$\\downarrow 2$", fc=TINT_GRAY, ec=NAVY)
    draw_box(ax2, 5.4, 3.8, 1.0, 0.9, "$\\uparrow 2$", fc=TINT_GRAY, ec=NAVY)
    draw_box(ax2, 6.8, 3.8, 1.5, 0.9, "$g_0(n)$\nLPF", fc=TINT_TEAL, ec=TEAL)
    # Lower HPF branch
    draw_box(ax2, 2.0, 1.1, 1.5, 0.9, "$h_1(n)$\nHPF", fc=TINT_BURG, ec=BURGUNDY)
    draw_box(ax2, 3.9, 1.1, 1.0, 0.9, "$\\downarrow 2$", fc=TINT_GRAY, ec=NAVY)
    draw_box(ax2, 5.4, 1.1, 1.0, 0.9, "$\\uparrow 2$", fc=TINT_GRAY, ec=NAVY)
    draw_box(ax2, 6.8, 1.1, 1.5, 0.9, "$g_1(n)$\nHPF", fc=TINT_BURG, ec=BURGUNDY)
    draw_box(ax2, 8.7, 2.4, 1.1, 1.0, "$\\hat{x}(n)$", fc=TINT_OCHRE, ec=OCHRE)

    draw_arrow(ax2, 1.52, 3.1, 1.96, 4.25)
    draw_arrow(ax2, 1.52, 2.7, 1.96, 1.55)
    draw_arrow(ax2, 3.54, 4.25, 3.86, 4.25)
    draw_arrow(ax2, 4.94, 4.25, 5.36, 4.25)
    draw_arrow(ax2, 6.44, 4.25, 6.76, 4.25)
    draw_arrow(ax2, 3.54, 1.55, 3.86, 1.55)
    draw_arrow(ax2, 4.94, 1.55, 5.36, 1.55)
    draw_arrow(ax2, 6.44, 1.55, 6.76, 1.55)
    draw_arrow(ax2, 8.34, 4.25, 8.72, 3.1)
    draw_arrow(ax2, 8.34, 1.55, 8.72, 2.7)
    ax2.text(5.15, 5.35, "Subband Processing / Coding", ha="center", va="center",
             fontsize=8.0, fontweight="bold", color=NAVY)
    ax2.text(5.15, 0.35, "Wavelet Packets split BOTH $h_0$ (LL) and $h_1$ (LH/HL/HH) bands recursively",
             ha="center", va="center", fontsize=7.6, fontweight="bold", color=BURGUNDY)

    plt.tight_layout(pad=0.9)
    save_fig(fig, "module5", "fig_m5_wavelets_qmf.png")


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 6 DIAGRAMS
# ══════════════════════════════════════════════════════════════════════════════
def gen_m6_compression():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.5, 5.2), gridspec_kw={"height_ratios": [1.0, 1.25]})

    # (a) Baseline JPEG Encoder Pipeline
    ax1.set_xlim(0, 12)
    ax1.set_ylim(0, 2.6)
    ax1.axis("off")
    ax1.set_title("(a) Baseline JPEG Lossy Compression Encoder Pipeline", fontsize=9.5, fontweight="bold", color=NAVY)
    jpeg_boxes = [
        (0.1, "RGB $\\to$ YCbCr\n& 4:2:0 Subsample", TINT_NAVY, NAVY),
        (2.1, "Level Shift ($-128$)\n& $8\\times 8$ Blocks", TINT_NAVY, NAVY),
        (4.1, "Forward 2D DCT\n(Energy Compaction)", TINT_TEAL, TEAL),
        (6.1, "Quantizer $Q(u,v)$\n(Main Lossy Step!)", TINT_BURG, BURGUNDY),
        (8.1, "Zig-Zag + DPCM(DC)\n+ RLE(AC Zeros)", TINT_OCHRE, OCHRE),
        (10.1, "Huffman / Entropy\nBit-Stream", TINT_TEAL, TEAL),
    ]
    for i, (x0, lbl, fc, ec) in enumerate(jpeg_boxes):
        draw_box(ax1, x0, 0.55, 1.75, 1.35, lbl, fc=fc, ec=ec, fontsize=7.9)
        if i < len(jpeg_boxes) - 1:
            draw_arrow(ax1, x0 + 1.79, 1.22, jpeg_boxes[i + 1][0] - 0.04, 1.22)

    # (b) Exact Solved Huffman Tree for 2022-23 Q11(b)
    ax2.set_xlim(0, 12)
    ax2.set_ylim(0, 5.0)
    ax2.axis("off")
    ax2.set_title("(b) Bottom-Up Huffman Coding Tree (MAKAUT 2022\u201323 Q11(b))", fontsize=9.5, fontweight="bold", color=NAVY)

    # Leaf nodes on left, merging rightward to root=1.0
    leaves = [
        (0.4, 4.2, "$s_1$ (0.40) $\\to$ 0"),
        (0.4, 3.4, "$s_2$ (0.20) $\\to$ 10"),
        (0.4, 2.6, "$s_3$ (0.20) $\\to$ 110"),
        (0.4, 1.8, "$s_4$ (0.10) $\\to$ 1110"),
        (0.4, 1.0, "$s_5$ (0.05) $\\to$ 11110"),
        (0.4, 0.25, "$s_6$ (0.05) $\\to$ 11111"),
    ]
    for x, y, lbl in leaves:
        draw_box(ax2, x, y, 2.5, 0.55, lbl, fc=TINT_NAVY, ec=NAVY, fontsize=8.0)

    # Internal merge nodes
    draw_box(ax2, 3.7, 0.62, 1.4, 0.55, "0.10", fc=TINT_OCHRE, ec=OCHRE, fontsize=8.2)
    draw_box(ax2, 5.5, 1.25, 1.4, 0.55, "0.20", fc=TINT_OCHRE, ec=OCHRE, fontsize=8.2)
    draw_box(ax2, 7.2, 1.95, 1.4, 0.55, "0.40", fc=TINT_TEAL, ec=TEAL, fontsize=8.2)
    draw_box(ax2, 8.9, 2.75, 1.4, 0.55, "0.60", fc=TINT_TEAL, ec=TEAL, fontsize=8.2)
    draw_box(ax2, 10.5, 3.55, 1.2, 0.65, "1.00\n(Root)", fc=TINT_BURG, ec=BURGUNDY, fontsize=8.2)

    # Connections with 0/1 labels
    conns = [
        (2.92, 1.27, 3.68, 0.96, "0"), (2.92, 0.52, 3.68, 0.82, "1"),
        (2.92, 2.07, 5.48, 1.60, "0"), (5.12, 0.90, 5.48, 1.42, "1"),
        (2.92, 2.87, 7.18, 2.30, "0"), (6.92, 1.52, 7.18, 2.12, "1"),
        (2.92, 3.67, 8.88, 3.10, "0"), (8.62, 2.22, 8.88, 2.95, "1"),
        (2.92, 4.47, 10.48, 3.95, "0"), (10.32, 3.02, 10.48, 3.78, "1"),
    ]
    for x1, y1, x2, y2, bit in conns:
        ax2.plot([x1, x2], [y1, y2], color=SLATE, lw=1.2)
        ax2.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.10, bit, fontsize=7.5, fontweight="bold", color=BURGUNDY)

    plt.tight_layout(pad=0.8)
    save_fig(fig, "module6", "fig_m6_compression.png")


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 7 & 8 DIAGRAMS
# ══════════════════════════════════════════════════════════════════════════════
def gen_m7_video_coding():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.9))

    # (a) Block Matching Motion Estimation
    ax1.set_xlim(0, 10.6)
    ax1.set_ylim(0, 7.2)
    ax1.axis("off")
    ax1.set_title("(a) Block Matching Motion Estimation ($16\\times 16$ Macroblock)", fontsize=9.2, fontweight="bold", color=NAVY)
    draw_box(ax1, 0.2, 0.8, 3.5, 4.6, "", fc=TINT_GRAY, ec=NAVY)
    ax1.text(1.95, 5.8, "Current Frame $I_t$", ha="center", va="center", fontsize=8.6, fontweight="bold", color=NAVY)
    draw_box(ax1, 1.25, 2.4, 1.4, 1.4, "Current\n$N\\times N$\nBlock", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.6)

    draw_box(ax1, 5.8, 0.8, 4.5, 4.6, "", fc=TINT_GRAY, ec=TEAL)
    ax1.text(8.05, 5.8, "Reference Frame $I_{t-1}$", ha="center", va="center", fontsize=8.6, fontweight="bold", color=TEAL)
    draw_box(ax1, 6.4, 1.3, 3.3, 3.1, "", fc=TINT_TEAL, ec=TEAL, lw=1.1)
    ax1.text(8.05, 4.75, "Search Window ($\\pm p$)", ha="center", va="center", fontsize=7.6, color=TEAL, fontweight="bold")
    draw_box(ax1, 7.45, 1.75, 1.5, 1.4, "Best\nMatch", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.6)
    draw_arrow(ax1, 2.7, 3.1, 7.4, 2.45, color=BURGUNDY, lw=1.8)
    ax1.text(4.8, 6.55, "Motion Vector $\\mathbf{v}=(dx,dy)$ minimizing MAD / SAD", ha="center", va="center",
             fontsize=7.6, fontweight="bold", color=BURGUNDY, bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor=BURGUNDY))

    # (b) I / P / B Frame Prediction + GOP
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 7.2)
    ax2.axis("off")
    ax2.set_title("(b) I, P, B Frame Prediction & Video Sequence Hierarchy", fontsize=9.2, fontweight="bold", color=NAVY)
    frames = [
        (0.5, "I", TINT_BURG, BURGUNDY),
        (2.1, "B", TINT_TEAL, TEAL),
        (3.7, "B", TINT_TEAL, TEAL),
        (5.3, "P", TINT_OCHRE, OCHRE),
        (6.9, "B", TINT_TEAL, TEAL),
        (8.5, "I", TINT_BURG, BURGUNDY),
    ]
    for x0, lbl, fc, ec in frames:
        draw_box(ax2, x0, 3.4, 1.0, 1.45, lbl, fc=fc, ec=ec, fontsize=10.5)
    # Forward & bidirectional prediction arcs
    ax2.annotate("", xy=(5.8, 4.95), xytext=(1.0, 4.95),
                 arrowprops=dict(arrowstyle="-|>", connectionstyle="arc3,rad=-0.32", color=NAVY, lw=1.5))
    ax2.annotate("", xy=(2.6, 3.35), xytext=(1.0, 3.35),
                 arrowprops=dict(arrowstyle="-|>", connectionstyle="arc3,rad=0.35", color=TEAL, lw=1.2))
    ax2.annotate("", xy=(2.6, 3.35), xytext=(5.8, 3.35),
                 arrowprops=dict(arrowstyle="-|>", connectionstyle="arc3,rad=-0.35", color=TEAL, lw=1.2))
    ax2.text(5.0, 6.45, "GOP (Group of Pictures): I = Intra, P = Forward, B = Bidirectional",
             ha="center", va="center", fontsize=7.8, fontweight="bold", color=NAVY)
    draw_box(ax2, 0.3, 0.35, 9.4, 1.75,
             "Video Sequence Hierarchy:\nSequence → GOP → Picture (Frame)\n→ Slice → Macroblock (16×16) → Block (8×8)",
             fc=TINT_NAVY, ec=NAVY, fontsize=7.6)

    plt.tight_layout(pad=0.9)
    save_fig(fig, "module7", "fig_m7_video_coding.png")


def gen_m8_video_recognition():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.8))

    # (a) Shot boundary detection: Hard cut vs Soft cut
    t = np.arange(45)
    diff = np.full(45, 0.08) + 0.02 * np.sin(t)
    diff[14] = 0.92  # Hard cut
    diff[27:35] = [0.22, 0.36, 0.45, 0.48, 0.44, 0.35, 0.24, 0.14]  # Soft dissolve
    ax1.plot(t, diff, "-o", color=NAVY, lw=1.6, markersize=3.5)
    ax1.axhline(0.70, color=BURGUNDY, linestyle="--", lw=1.3, label="High Threshold $T_H$ (Hard Cut)")
    ax1.axhline(0.20, color=TEAL, linestyle=":", lw=1.3, label="Low Threshold $T_L$ (Soft Cut)")
    ax1.annotate("Hard Cut\n(Abrupt)", xy=(14, 0.92), xytext=(4, 0.82),
                 arrowprops=dict(arrowstyle="->", color=BURGUNDY), fontsize=8, fontweight="bold", color=BURGUNDY)
    ax1.annotate("Soft Cut\n(Fade / Dissolve)", xy=(31, 0.48), xytext=(28, 0.78),
                 arrowprops=dict(arrowstyle="->", color=TEAL), fontsize=8, fontweight="bold", color=TEAL)
    ax1.set_title("(a) Temporal Shot Boundary Detection", fontsize=9.5, fontweight="bold", color=NAVY)
    ax1.set_xlabel("Frame Index $t$", fontsize=8.5)
    ax1.set_ylabel("Frame Difference $D(t)$", fontsize=8.5)
    ax1.set_ylim(0, 1.08)
    ax1.legend(fontsize=7.2, loc="upper right")
    ax1.grid(True, linestyle=":", alpha=0.5)

    # (b) Image Recognition & Classification Pipeline
    ax2.set_xlim(0, 10.6)
    ax2.set_ylim(0, 6)
    ax2.axis("off")
    ax2.set_title("(b) Pattern Recognition & Classification Pipeline", fontsize=9.5, fontweight="bold", color=NAVY)
    draw_box(ax2, 0.2, 2.3, 1.75, 1.35, "Input\nImage", fc=TINT_NAVY, ec=NAVY, fontsize=8.0)
    draw_box(ax2, 2.4, 2.3, 2.45, 1.35, "Segmentation &\nPreprocess", fc=TINT_TEAL, ec=TEAL, fontsize=8.0)
    draw_box(ax2, 5.3, 2.3, 2.35, 1.35, "Feature Vector\nExtraction $\\mathbf{x}$", fc=TINT_OCHRE, ec=OCHRE, fontsize=8.0)
    draw_box(ax2, 8.1, 2.3, 2.3, 1.35, "Classifier\n(Min-Dist / CNN)", fc=TINT_BURG, ec=BURGUNDY, fontsize=8.0)
    draw_arrow(ax2, 1.99, 2.97, 2.36, 2.97)
    draw_arrow(ax2, 4.89, 2.97, 5.26, 2.97)
    draw_arrow(ax2, 7.69, 2.97, 8.06, 2.97)
    draw_box(ax2, 1.2, 0.35, 8.2, 1.25, "Training Knowledge Base & Learned Weights\n(Class Prototypes / Feature Dictionary)", fc=TINT_GRAY, ec=SLATE, fontsize=7.8)
    draw_arrow(ax2, 9.25, 2.26, 8.6, 1.59, double=True, color=SLATE, lw=1.1)

    plt.tight_layout(pad=0.9)
    save_fig(fig, "module8", "fig_m8_shot_recognition.png")


def gen_m1_eye_exam_schematic():
    fig, ax = plt.subplots(figsize=(8.6, 4.3))
    ax.set_xlim(-4.8, 5.4)
    ax.set_ylim(-2.6, 2.7)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Simplified Cross-Section of the Human Eye (Exam-Drawable Schematic)",
                 fontsize=10.2, fontweight="bold", color=NAVY, pad=6)

    # Outer sclera + inner choroid + retina (left side has anterior opening)
    theta = np.linspace(0.42, 2 * np.pi - 0.42, 300)
    for r, col, lw in [(2.05, NAVY, 2.2), (1.88, BURGUNDY, 1.5), (1.72, OCHRE, 1.6)]:
        ax.plot(r * np.cos(theta), r * np.sin(theta), color=col, lw=lw)

    # Optic nerve exit (right-bottom)
    ax.plot([1.72 * np.cos(-0.42), 2.9], [1.72 * np.sin(-0.42) - 0.25, -1.15], color=NAVY, lw=2.0)
    ax.plot([1.72 * np.cos(-0.42) + 0.15, 3.05], [1.72 * np.sin(-0.42) + 0.08, -0.82], color=NAVY, lw=2.0)
    ax.fill_between([1.9, 2.95], [-0.90, -1.15], [-0.62, -0.82], color=TINT_OCHRE, alpha=0.8)

    # Cornea bulge on left
    t_corn = np.linspace(-0.42, 0.42, 80)
    cx = 1.62 + 0.72 * np.cos(t_corn * 2.2)
    cy = 1.15 * np.sin(t_corn * 2.2)
    ax.plot(cx, cy, color=TEAL, lw=2.4)
    ax.plot(-cx + 0.0, cy, color=TEAL, lw=0)  # no-op keep bbox clean

    # Rebuild cornea cleanly on LEFT side (-x is anterior / light entry!)
    ax.clear()
    ax.set_xlim(-4.8, 5.2)
    ax.set_ylim(-2.5, 2.6)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Human Eye Cross-Section for DIP (Exam-Drawable Schematic)",
                 fontsize=10.2, fontweight="bold", color=NAVY, pad=6)

    # Posterior 3 concentric membranes (opening on left around pi +/- 0.40)
    th = np.linspace(-np.pi + 0.40, np.pi - 0.40, 320)
    ax.plot(2.05 * np.cos(th), 2.05 * np.sin(th), color=NAVY, lw=2.3)      # Sclera
    ax.plot(1.88 * np.cos(th), 1.88 * np.sin(th), color=BURGUNDY, lw=1.6)  # Choroid
    ax.plot(1.72 * np.cos(th), 1.72 * np.sin(th), color=OCHRE, lw=1.8)     # Retina

    # Cornea bulge at left (x < 0)
    tc = np.linspace(-np.pi/2.2, np.pi/2.2, 80)
    ax.plot(-1.88 - 0.46 * np.cos(tc), 0.88 * np.sin(tc), color=TEAL, lw=2.4)

    # Iris top & bottom leaves leaving Pupil gap
    ax.fill([-1.75, -1.62, -1.62, -1.75], [0.78, 0.78, 0.28, 0.28], color=TEAL, alpha=0.85)
    ax.fill([-1.75, -1.62, -1.62, -1.75], [-0.28, -0.28, -0.78, -0.78], color=TEAL, alpha=0.85)

    # Lens (biconvex ellipse)
    lens = patches.Ellipse((-1.15, 0.0), width=0.52, height=1.28, facecolor=TINT_NAVY, edgecolor=NAVY, lw=1.8)
    ax.add_patch(lens)

    # Suspensory fibers (top/bottom of lens)
    ax.plot([-1.15, -1.25], [0.64, 1.78], color=SLATE, lw=1.1, ls="--")
    ax.plot([-1.15, -1.25], [-0.64, -1.78], color=SLATE, lw=1.1, ls="--")

    # Incoming light rays focusing on Fovea (x = +1.72, y = 0)
    ax.annotate("", xy=(1.68, 0.0), xytext=(-3.6, 0.22),
                arrowprops=dict(arrowstyle="-|>", color=BURGUNDY, lw=1.1, ls=":"))
    ax.annotate("", xy=(1.68, 0.0), xytext=(-3.6, -0.22),
                arrowprops=dict(arrowstyle="-|>", color=BURGUNDY, lw=1.1, ls=":"))
    ax.plot(1.72, 0.0, "o", color=BURGUNDY, markersize=6)

    # Optic Nerve stem at bottom-right (around angle -22 deg)
    ax.plot([1.88, 2.70], [-0.72, -1.00], color=NAVY, lw=2.0)
    ax.plot([1.72, 2.60], [-0.96, -1.26], color=NAVY, lw=2.0)
    ax.plot(1.62, -0.78, "s", color=CHARCOAL, markersize=5)  # Blind spot marker

    # Clean non-overlapping callout labels
    callouts = [
        ((-2.25, 0.45), (-4.0, 1.35), "Cornea\n(Primary Refraction)", TEAL),
        ((-1.68, 0.55), (-4.0, 0.62), "Iris & Pupil\n(2–8 mm Aperture)", TEAL),
        ((-1.15, -0.35), (-3.9, -1.20), "Flexible Lens\n(Ciliary Focus)", NAVY),
        ((0.0, 2.05), (2.4, 2.15), "Sclera (Outer Coat)", NAVY),
        ((0.55, 1.79), (2.5, 1.62), "Choroid (Middle Coat)", BURGUNDY),
        ((1.18, 1.25), (2.6, 1.08), "Retina (Inner Layer)", OCHRE),
        ((1.75, 0.02), (2.7, 0.15), "Fovea\n(High Cone Density)", BURGUNDY),
        ((2.65, -1.12), (3.10, -1.22), "Optic Nerve &\nBlind Spot", CHARCOAL),
    ]
    for (xy, xytext, lbl, col) in callouts:
        ax.annotate(lbl, xy=xy, xytext=xytext, ha="left" if xytext[0] > 0 else "left",
                    va="center", fontsize=8.0, fontweight="bold", color=col,
                    arrowprops=dict(arrowstyle="->", color=col, lw=1.0))

    ax.text(-3.75, -2.15, "Light Entry $\\longrightarrow$ ($d_f \\approx 17$ mm focal length)",
            fontsize=8.2, fontweight="bold", color=SLATE)
    plt.tight_layout(pad=0.6)
    save_fig(fig, "module1", "fig_m1_eye_exam_schematic.png")


def gen_m3_rgb_hsi_models():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # (a) Exam-Drawable RGB Unit Cube (projection)
    ax1.set_xlim(-0.85, 1.75)
    ax1.set_ylim(-0.75, 1.55)
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_title("(a) RGB Unit Color Cube (Exam-Drawable)", fontsize=9.5, fontweight="bold", color=NAVY)

    # Isometric 3D->2D projection: R=up, G=left-down, B=right-down
    def proj(r, g, b):
        return (0.85 * b - 0.55 * g, 0.95 * r - 0.38 * g - 0.25 * b)

    pts = {k: proj(*k) for k in [
        (0,0,0), (1,0,0), (0,1,0), (0,0,1),
        (1,1,0), (1,0,1), (0,1,1), (1,1,1)
    ]}
    dashed_edges = [((0,0,0),(1,0,0)), ((0,0,0),(0,1,0)), ((0,0,0),(0,0,1))]
    solid_edges = [
        ((1,0,0),(1,1,0)), ((1,0,0),(1,0,1)),
        ((0,1,0),(1,1,0)), ((0,1,0),(0,1,1)),
        ((0,0,1),(1,0,1)), ((0,0,1),(0,1,1)),
        ((1,1,0),(1,1,1)), ((1,0,1),(1,1,1)), ((0,1,1),(1,1,1))
    ]
    for u, v in dashed_edges:
        ax1.plot([pts[u][0], pts[v][0]], [pts[u][1], pts[v][1]], ls="--", color=SLATE, lw=1.2)
    for u, v in solid_edges:
        ax1.plot([pts[u][0], pts[v][0]], [pts[u][1], pts[v][1]], color=NAVY, lw=1.7)
    # Gray-scale main diagonal
    ax1.plot([pts[(0,0,0)][0], pts[(1,1,1)][0]], [pts[(0,0,0)][1], pts[(1,1,1)][1]],
             ls="-.", color=BURGUNDY, lw=1.8)
    ax1.text(0.40, 0.14, "Gray Axis\n(R=G=B)", fontsize=7.4, fontweight="bold", color=BURGUNDY, ha="left")

    v_meta = [
        ((0,0,0), "Black (0,0,0)", CHARCOAL, (-0.06, -0.14), "right"),
        ((1,0,0), "Red (1,0,0)", BURGUNDY, (0.0, 0.11), "center"),
        ((0,1,0), "Green (0,1,0)", TEAL, (-0.06, -0.06), "right"),
        ((0,0,1), "Blue (0,0,1)", NAVY, (0.06, -0.06), "left"),
        ((1,1,0), "Yellow (1,1,0)", OCHRE, (-0.06, 0.06), "right"),
        ((1,0,1), "Magenta (1,0,1)", BURGUNDY, (0.06, 0.06), "left"),
        ((0,1,1), "Cyan (0,1,1)", TEAL, (0.02, -0.14), "center"),
        ((1,1,1), "White (1,1,1)", CHARCOAL, (-0.05, 0.11), "right"),
    ]
    for coord, lbl, col, (dx, dy), ha in v_meta:
        x, y = pts[coord]
        ax1.plot(x, y, "o", color=col, markersize=6.5)
        ax1.text(x + dx, y + dy, lbl, fontsize=7.6, fontweight="bold", color=col, ha=ha, va="center",
                 bbox=dict(boxstyle="round,pad=0.10", facecolor="white", edgecolor="none", alpha=0.85))

    # (b) Exam-Drawable HSI Double-Cone Geometry
    ax2.set_xlim(-2.4, 2.5)
    ax2.set_ylim(-1.45, 1.55)
    ax2.set_aspect("equal")
    ax2.axis("off")
    ax2.set_title("(b) HSI Double-Cone Model (Exam-Drawable)", fontsize=9.5, fontweight="bold", color=NAVY)

    # Vertical Intensity axis
    ax2.annotate("", xy=(0, 1.32), xytext=(0, -1.25),
                 arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=2.0))
    ax2.plot(0, 1.15, "o", color="white", markeredgecolor=NAVY, markersize=7)
    ax2.plot(0, -1.15, "o", color=CHARCOAL, markersize=7)
    ax2.text(0.08, 1.25, "White ($I=1$)", fontsize=8.0, fontweight="bold", color=NAVY)
    ax2.text(0.08, -1.22, "Black ($I=0$)", fontsize=8.0, fontweight="bold", color=CHARCOAL)

    # Central Chroma Ellipse (Saturation plane)
    ell = patches.Ellipse((0, 0), width=3.0, height=0.85, facecolor=TINT_NAVY, edgecolor=TEAL, lw=1.8)
    ax2.add_patch(ell)
    # Double-cone outer slant lines
    for sx in [-1.5, 1.5]:
        ax2.plot([sx, 0], [0, 1.15], color=NAVY, lw=1.5)
        ax2.plot([sx, 0], [0, -1.15], color=NAVY, lw=1.5)

    # Red reference (H=0 deg) + color point P(H,S,I)
    ax2.plot([0, 1.5], [0, 0], color=BURGUNDY, lw=1.5, ls="--")
    ax2.text(1.56, 0.0, "Red ($H=0^\\circ$)", fontsize=7.6, fontweight="bold", color=BURGUNDY, va="center")
    # Vector to a saturated point at 50 deg
    px, py = 0.85, 0.25
    ax2.annotate("", xy=(px, py), xytext=(0, 0),
                 arrowprops=dict(arrowstyle="-|>", color=OCHRE, lw=1.8))
    ax2.text(0.32, 0.28, "$S$ (Radius)", fontsize=7.5, fontweight="bold", color=OCHRE,
             bbox=dict(boxstyle="round,pad=0.10", facecolor=TINT_NAVY, edgecolor="none", alpha=0.85))
    ax2.annotate("", xy=(0.45, 0.13), xytext=(0.55, 0.0),
                 arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=0.35", color=TEAL, lw=1.3))
    ax2.text(0.62, 0.07, "$H$ (Angle)", fontsize=7.4, fontweight="bold", color=TEAL,
             bbox=dict(boxstyle="round,pad=0.08", facecolor=TINT_NAVY, edgecolor="none", alpha=0.85))
    ax2.text(-1.58, 0.0, "Cyan\n($180^\\circ$)", fontsize=7.5, fontweight="bold", color=TEAL, ha="right", va="center")
    ax2.text(-2.25, 1.05, "Intensity $I$:\nVertical Axis\n(Achromatic)", fontsize=7.5, color=SLATE,
             bbox=dict(boxstyle="round,pad=0.25", facecolor=TINT_GRAY, edgecolor=BORDER_GRAY))

    plt.tight_layout(pad=0.6)
    save_fig(fig, "module3", "fig_m3_rgb_hsi_models.png")


if __name__ == "__main__":
    gen_m1_eye_exam_schematic()
    gen_m2_gray_transforms()
    gen_m2_histograms()
    gen_m2_freq_filters()
    gen_m2_spatial_derivatives()
    gen_m3_rgb_hsi_models()
    gen_m3_hsi_and_complements()
    gen_m4_discontinuity_masks()
    gen_m4_chain_code()
    gen_m5_wavelets()
    gen_m6_compression()
    gen_m7_video_coding()
    gen_m8_video_recognition()
