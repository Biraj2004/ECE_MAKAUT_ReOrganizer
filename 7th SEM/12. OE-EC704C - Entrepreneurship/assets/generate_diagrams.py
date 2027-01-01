#!/usr/bin/env python3
"""
generate_diagrams.py — Exam-Drawable 300-DPI Technical Schematics for OE-EC704C (Entrepreneurship)
Matches ECE MAKAUT ReOrganizer book color palette:
  Navy (#142C54), Burgundy (#A51C30), Teal (#0D6E7A), Ochre (#AF690A), Slate (#525C6C)
"""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon

ASSETS_ROOT = Path(__file__).resolve().parent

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

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "mathtext.fontset": "dejavuserif",
    "axes.edgecolor": CHARCOAL,
    "axes.linewidth": 0.9,
})


def save_fig(fig, mod_folder: str, filename: str):
    out_dir = ASSETS_ROOT / mod_folder
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / filename
    fig.savefig(path, dpi=300, bbox_inches="tight", facecolor="white", pad_inches=0.08)
    plt.close(fig)
    print(f"[GEN] {mod_folder}/{filename} ({path.stat().st_size // 1024} KB)")


def draw_box(ax, x, y, w, h, title, subtitle="", fc=TINT_NAVY, ec=NAVY, lw=1.35, fontsize=7.6, title_color=CHARCOAL, subsize=None):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3
    )
    ax.add_patch(box)
    s_fs = subsize if subsize is not None else max(fontsize - 1.1, 6.0)
    if subtitle:
        ax.text(x + w / 2, y + h * 0.66, title, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=title_color, zorder=4)
        ax.text(x + w / 2, y + h * 0.28, subtitle, ha="center", va="center",
                fontsize=s_fs, color=SLATE, zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=title_color, zorder=4)


def draw_arrow(ax, x1, y1, x2, y2, color=CHARCOAL, double=False, lw=1.35, ls="-"):
    style = "<|-|>" if double else "-|>"
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle=style, mutation_scale=10.5,
        linewidth=lw, linestyle=ls, color=color, zorder=4
    )
    ax.add_patch(arr)


def clean_ax(ax, xlim, ylim):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axis("off")


# ── MODULE 1 DIAGRAMS ────────────────────────────────────────────────────────
def gen_m1_process_types():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35))
    fig.subplots_adjust(wspace=0.12)

    # (a) 5-Stage Entrepreneurial Process
    clean_ax(ax1, (0, 10.2), (0, 7))
    ax1.set_title("(a) Five-Stage Entrepreneurial Process", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    steps = [
        (0.25, 5.45, 8.65, 1.02, "1. Idea Discovery & Opportunity Identification", "Scan market gaps, customer pain points & tech trends", TINT_NAVY, NAVY),
        (0.25, 4.10, 8.65, 1.02, "2. Concept Development & Business Plan (PPR/DPR)", "Feasibility study, market survey & risk validation", TINT_TEAL, TEAL),
        (0.25, 2.75, 8.65, 1.02, "3. Resource Mobilization (Finance, Men & Machine)", "Seed/VC/Bank capital, raw materials & site setup", TINT_OCHRE, OCHRE),
        (0.25, 1.40, 8.65, 1.02, "4. Enterprise Launching & Execution", "Udyam/GST/SPCB compliance & commercial production", TINT_BURG, BURGUNDY),
        (0.25, 0.05, 8.65, 1.02, "5. Harvesting, Growth & Innovation (Reinvestment)", "Scale output, monitor cash flow & adapt product", TINT_GRAY, CHARCOAL),
    ]
    for i, (x, y, w, h, t, s, fc, ec) in enumerate(steps):
        draw_box(ax1, x, y, w, h, t, s, fc=fc, ec=ec, fontsize=7.6, title_color=ec, subsize=6.5)
        if i < len(steps) - 1:
            draw_arrow(ax1, 4.58, y, 4.58, y - 0.31, color=NAVY, lw=1.4)

    ax1.annotate("", xy=(9.35, 5.95), xytext=(9.35, 0.55),
                 arrowprops=dict(arrowstyle="-|>", connectionstyle="arc3,rad=-0.10", color=TEAL, lw=1.35, ls="--"))
    ax1.text(9.88, 3.25, "Continuous Feedback", rotation=90, va="center", ha="center", fontsize=6.9, color=TEAL, fontweight="bold")

    # (b) Danhof & Functional Classification of Entrepreneurs
    clean_ax(ax2, (0, 10.2), (0, 7))
    ax2.set_title("(b) Classification of Entrepreneurs (Danhof & Domain)", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    top_b = FancyBboxPatch((2.6, 5.78), 5.0, 0.85, boxstyle="round,pad=0.03,rounding_size=0.12", facecolor=NAVY, edgecolor=NAVY, lw=1.4, zorder=5)
    ax2.add_patch(top_b)
    ax2.text(5.1, 6.20, "ENTREPRENEUR TAXONOMY", ha="center", va="center", fontsize=8.2, fontweight="bold", color="white", zorder=6)

    draw_box(ax2, 0.2, 4.48, 4.55, 0.72, "Clarence Danhof (Behavior)", "", fc=TINT_NAVY, ec=NAVY, fontsize=7.5, title_color=NAVY)
    draw_arrow(ax2, 4.1, 5.78, 2.48, 5.20, color=NAVY)

    danhof = [
        (0.2, 3.30, "Innovating", "Introduces new tech/markets", TINT_TEAL, TEAL),
        (0.2, 2.24, "Imitating (Adoptive)", "Copies proven innovations", TINT_NAVY, NAVY),
        (0.2, 1.18, "Fabian", "Skeptical; adopts on loss fear", TINT_OCHRE, OCHRE),
        (0.2, 0.12, "Drone", "Rigid; refuses change at loss", TINT_BURG, BURGUNDY),
    ]
    for x, y, t, s, fc, ec in danhof:
        draw_box(ax2, x, y, 4.55, 0.85, t, s, fc=fc, ec=ec, fontsize=7.4, title_color=ec, subsize=6.3)

    draw_box(ax2, 5.45, 4.48, 4.55, 0.72, "Functional / Modern Types", "", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.5, title_color=BURGUNDY)
    draw_arrow(ax2, 6.1, 5.78, 7.72, 5.20, color=BURGUNDY)

    modern = [
        (5.45, 3.30, "Scalable Startup", "VC-backed rapid growth", TINT_TEAL, TEAL),
        (5.45, 2.24, "Social Entrepreneur", "Solves societal/green gaps", TINT_NAVY, NAVY),
        (5.45, 1.18, "Portfolio Entrepreneur", "Runs multiple firms at once", TINT_OCHRE, OCHRE),
        (5.45, 0.12, "Agricultural Entrepreneur", "Agri-tech & food processing", TINT_GRAY, CHARCOAL),
    ]
    for x, y, t, s, fc, ec in modern:
        draw_box(ax2, x, y, 4.55, 0.85, t, s, fc=fc, ec=ec, fontsize=7.4, title_color=ec, subsize=6.3)

    save_fig(fig, "module1", "fig_m1_entrepreneurial_process.png")


def gen_m1_ssi_support():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35))
    fig.subplots_adjust(wspace=0.12)

    # (a) Institutional Support Architecture for SSIs & Rural Areas
    clean_ax(ax1, (0, 10.4), (0, 7))
    ax1.set_title("(a) SSI & Rural Institutional Support Ecosystem", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    top_box = FancyBboxPatch((1.3, 5.70), 7.8, 0.95, boxstyle="round,pad=0.03,rounding_size=0.12", facecolor=NAVY, edgecolor=NAVY, lw=1.4, zorder=3)
    ax1.add_patch(top_box)
    ax1.text(5.2, 6.32, "APEX POLICY & DEVELOPMENT BANKS", ha="center", va="center", fontsize=7.8, fontweight="bold", color="white", zorder=4)
    ax1.text(5.2, 5.93, "SIDBI   •   NABARD (Rural)   •   SIDO / DC-MSME", ha="center", va="center", fontsize=6.9, color=TINT_NAVY, zorder=4)

    draw_box(ax1, 0.15, 3.60, 3.15, 1.40, "Financial Institutions", "SIDBI, SFCs, RRBs,\nCommercial Banks\n(PSL & CGTMSE)", fc=TINT_TEAL, ec=TEAL, fontsize=7.2, title_color=TEAL, subsize=6.3)
    draw_box(ax1, 3.62, 3.60, 3.15, 1.40, "Tech & Marketing", "NSIC, SIDO, MSME-DI,\nTool Rooms & TCOs", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.2, title_color=OCHRE, subsize=6.3)
    draw_box(ax1, 7.10, 3.60, 3.15, 1.40, "Rural / Local Agency", "DIC (Single Window),\nKVIC, Coir/Silk Boards", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.2, title_color=BURGUNDY, subsize=6.3)

    for cx in (1.72, 5.2, 8.67):
        draw_arrow(ax1, 5.2, 5.70, cx, 5.02, color=NAVY)
        draw_arrow(ax1, cx, 3.60, 5.2, 2.65, color=SLATE)

    draw_box(ax1, 0.5, 1.42, 9.4, 1.20, "NEW ENTREPRENEUR / RURAL & BACKWARD SSI UNIT", "Low-interest credit  •  Seed subsidy  •  Industrial sheds  •  EDP & EOU aid", fc=TINT_NAVY, ec=NAVY, fontsize=7.6, title_color=NAVY, subsize=6.4)
    draw_box(ax1, 0.5, 0.18, 9.4, 0.88, "Socio-Economic Impact", "Rural jobs  •  ~30% GDP  •  Balanced regional growth  •  ~40%+ exports", fc=TINT_GRAY, ec=CHARCOAL, fontsize=7.3, title_color=CHARCOAL, subsize=6.3)
    draw_arrow(ax1, 5.2, 1.42, 5.2, 1.08, color=TEAL)

    # (b) NIP-91 LPG Pillars + MSME 2020 Composite Limits
    clean_ax(ax2, (0, 10.4), (0, 7))
    ax2.set_title("(b) NIP 1991 Pillars & MSME Composite Limits", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    draw_box(ax2, 0.2, 5.52, 3.15, 1.18, "LIBERALIZATION", "Licensing abolished\n(except 5 sectors)", fc=TINT_TEAL, ec=TEAL, fontsize=7.4, title_color=TEAL, subsize=6.3)
    draw_box(ax2, 3.62, 5.52, 3.15, 1.18, "PRIVATIZATION", "PSU disinvestment;\n17 -> 2 reserved", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.4, title_color=OCHRE, subsize=6.3)
    draw_box(ax2, 7.05, 5.52, 3.15, 1.18, "GLOBALIZATION", "FDI up to 51–100%;\nlower import tariffs", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.4, title_color=BURGUNDY, subsize=6.3)

    draw_box(ax2, 0.2, 3.92, 10.0, 1.18, "Key Shift: License Raj -> Market-Driven Competitiveness", "MRTP Rs. 100 Cr ceiling removed  •  Global competition pushes SSI upgrade", fc=TINT_NAVY, ec=NAVY, fontsize=7.4, title_color=NAVY, subsize=6.3)
    for cx in (1.77, 5.20, 8.62):
        draw_arrow(ax2, cx, 5.52, cx, 5.12, color=NAVY)

    draw_box(ax2, 0.2, 2.70, 10.0, 0.72, "MSME Composite Criteria (2020): Investment & Turnover", "", fc=TINT_GRAY, ec=CHARCOAL, fontsize=7.4, title_color=NAVY)
    draw_box(ax2, 0.2, 0.35, 3.15, 1.98, "MICRO UNIT", "Invest <= ₹1 Cr\nTurnover <= ₹5 Cr\n(CGTMSE & MUDRA)", fc=TINT_TEAL, ec=TEAL, fontsize=7.3, title_color=TEAL, subsize=6.2)
    draw_box(ax2, 3.62, 0.35, 3.15, 1.98, "SMALL (SSI) UNIT", "Invest <= ₹10 Cr\nTurnover <= ₹50 Cr\n(EOU & PSL Priority)", fc=TINT_NAVY, ec=NAVY, fontsize=7.3, title_color=NAVY, subsize=6.2)
    draw_box(ax2, 7.05, 0.35, 3.15, 1.98, "MEDIUM UNIT", "Invest <= ₹50 Cr\nTurnover <= ₹250 Cr\n(Export & Tech Aid)", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.3, title_color=OCHRE, subsize=6.2)

    save_fig(fig, "module1", "fig_m1_ssi_institutional_support.png")


# ── MODULE 2 DIAGRAMS ────────────────────────────────────────────────────────
def gen_m2_research_pricing():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35))
    fig.subplots_adjust(wspace=0.14)

    clean_ax(ax1, (0, 10.2), (0, 7))
    ax1.set_title("(a) Five Phases of Marketing Research Process", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    phases = [
        (0.3, 5.45, "1. Problem & Objective Definition", "Formulate testable research Hypothesis", TINT_NAVY, NAVY),
        (0.3, 4.10, "2. Research Design Formulation", "Exploratory / Descriptive; sampling frame & size", TINT_TEAL, TEAL),
        (0.3, 2.75, "3. Data Collection (Field Work)", "Primary (Surveys/Interviews) + Secondary (Reports)", TINT_OCHRE, OCHRE),
        (0.3, 1.40, "4. Data Preparation & Analysis", "Editing, coding, tabulation & statistical testing", TINT_BURG, BURGUNDY),
        (0.3, 0.05, "5. Interpretation & Final Report", "Actionable insights on demand, price & 4Ps", TINT_GRAY, CHARCOAL),
    ]
    for i, (x, y, t, s, fc, ec) in enumerate(phases):
        draw_box(ax1, x, y, 9.6, 1.0, t, s, fc=fc, ec=ec, fontsize=7.7, title_color=ec, subsize=6.5)
        if i < len(phases) - 1:
            draw_arrow(ax1, 5.1, y, 5.1, y - 0.35, color=NAVY)

    clean_ax(ax2, (0, 10.2), (0, 7))
    ax2.set_title("(b) Product Pricing Techniques Comparison", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    draw_arrow(ax2, 1.05, 0.6, 1.05, 6.2, color=NAVY, lw=1.6)
    ax2.text(0.45, 5.7, "HIGH\nPRICE", ha="center", va="center", fontsize=7.1, fontweight="bold", color=BURGUNDY)
    ax2.text(0.45, 3.3, "MID\nPRICE", ha="center", va="center", fontsize=7.1, fontweight="bold", color=NAVY)
    ax2.text(0.45, 1.0, "LOW\nPRICE", ha="center", va="center", fontsize=7.1, fontweight="bold", color=TEAL)

    draw_box(ax2, 1.65, 5.05, 8.3, 1.15, "Price Skimming (Early Adopters / Patents)", "High launch price -> lower gradually as rivals enter", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.6, title_color=BURGUNDY, subsize=6.5)
    draw_box(ax2, 1.65, 3.65, 8.3, 1.15, "Value-Based / Demand-Based Pricing", "Anchored to perceived utility & willingness to pay", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.6, title_color=OCHRE, subsize=6.5)
    draw_box(ax2, 1.65, 2.25, 8.3, 1.15, "Cost-Plus (Markup) & Competitive Pricing", "P = Unit Cost x (1 + Markup); benchmarked to rivals", fc=TINT_NAVY, ec=NAVY, fontsize=7.6, title_color=NAVY, subsize=6.5)
    draw_box(ax2, 1.65, 0.85, 8.3, 1.15, "Penetration Pricing (Mass Volume Entry)", "Low introductory price to capture rapid market share", fc=TINT_TEAL, ec=TEAL, fontsize=7.6, title_color=TEAL, subsize=6.5)

    save_fig(fig, "module2", "fig_m2_marketing_research_pricing.png")


def gen_m2_dist_promo():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35))
    fig.subplots_adjust(wspace=0.14)

    clean_ax(ax1, (0, 10.4), (0, 7))
    ax1.set_title("(a) Direct & Indirect Distribution Channels", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    ax1.text(0.2, 6.25, "0-Level (Direct):", fontsize=7.4, fontweight="bold", color=TEAL, va="center")
    draw_box(ax1, 0.2, 5.1, 2.5, 0.8, "Manufacturer", "", fc=TINT_NAVY, ec=NAVY, fontsize=7.3, title_color=NAVY)
    draw_box(ax1, 7.7, 5.1, 2.5, 0.8, "Consumer", "", fc=TINT_TEAL, ec=TEAL, fontsize=7.3, title_color=TEAL)
    draw_arrow(ax1, 2.7, 5.5, 7.7, 5.5, color=TEAL, lw=1.6)
    ax1.text(5.2, 5.76, "E-commerce / Factory Outlet", ha="center", fontsize=6.7, color=TEAL, fontweight="bold")

    ax1.text(0.2, 4.45, "1-Level (Indirect):", fontsize=7.4, fontweight="bold", color=NAVY, va="center")
    draw_box(ax1, 0.2, 3.35, 2.25, 0.8, "Manufacturer", "", fc=TINT_NAVY, ec=NAVY, fontsize=7.2, title_color=NAVY)
    draw_box(ax1, 4.05, 3.35, 2.25, 0.8, "Retailer", "", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.2, title_color=OCHRE)
    draw_box(ax1, 7.95, 3.35, 2.25, 0.8, "Consumer", "", fc=TINT_TEAL, ec=TEAL, fontsize=7.2, title_color=TEAL)
    draw_arrow(ax1, 2.45, 3.75, 4.05, 3.75, color=NAVY)
    draw_arrow(ax1, 6.30, 3.75, 7.95, 3.75, color=NAVY)

    ax1.text(0.2, 2.7, "2-Level (Indirect):", fontsize=7.4, fontweight="bold", color=BURGUNDY, va="center")
    draw_box(ax1, 0.2, 1.65, 2.05, 0.78, "Manufacturer", "", fc=TINT_NAVY, ec=NAVY, fontsize=6.9, title_color=NAVY)
    draw_box(ax1, 2.85, 1.65, 2.05, 0.78, "Wholesaler", "", fc=TINT_BURG, ec=BURGUNDY, fontsize=6.9, title_color=BURGUNDY)
    draw_box(ax1, 5.5, 1.65, 2.05, 0.78, "Retailer", "", fc=TINT_OCHRE, ec=OCHRE, fontsize=6.9, title_color=OCHRE)
    draw_box(ax1, 8.15, 1.65, 2.05, 0.78, "Consumer", "", fc=TINT_TEAL, ec=TEAL, fontsize=6.9, title_color=TEAL)
    for x1, x2 in [(2.25, 2.85), (4.90, 5.50), (7.55, 8.15)]:
        draw_arrow(ax1, x1, 2.04, x2, 2.04, color=BURGUNDY)

    draw_box(ax1, 0.2, 0.18, 10.0, 1.05, "3-Level: Manufacturer -> Agent -> Wholesaler -> Retailer -> Consumer",
             "Intermediary Value: Bulk-breaking, warehousing, credit risk & wider geographic reach", fc=TINT_GRAY, ec=CHARCOAL, fontsize=6.4, title_color=NAVY, subsize=6.0)

    clean_ax(ax2, (0, 10.4), (0, 7))
    ax2.set_title("(b) Sales Promotion Push–Pull & Startup Finance Ladder", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    draw_box(ax2, 0.2, 4.95, 2.25, 1.55, "PRODUCER\n(Brand)", "Incentives &\nTrade Deals", fc=TINT_NAVY, ec=NAVY, fontsize=7.2, title_color=NAVY, subsize=6.2)
    draw_box(ax2, 4.05, 4.95, 2.30, 1.55, "CHANNEL\n(Trade)", "Margins, Displays,\nDealer Contests", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.2, title_color=OCHRE, subsize=6.2)
    draw_box(ax2, 7.95, 4.95, 2.25, 1.55, "CONSUMER\n(End Buyer)", "Coupons, Samples,\nDiscounts, Rebates", fc=TINT_TEAL, ec=TEAL, fontsize=7.2, title_color=TEAL, subsize=6.2)

    draw_arrow(ax2, 2.45, 5.95, 4.05, 5.95, color=OCHRE, lw=1.5)
    ax2.text(3.25, 6.20, "PUSH", ha="center", fontsize=6.9, fontweight="bold", color=OCHRE)
    draw_arrow(ax2, 6.35, 5.95, 7.95, 5.95, color=OCHRE, lw=1.5)
    draw_arrow(ax2, 7.95, 5.35, 6.35, 5.35, color=BURGUNDY, lw=1.5)
    draw_arrow(ax2, 4.05, 5.35, 2.45, 5.35, color=BURGUNDY, lw=1.5)
    ax2.text(7.15, 5.08, "PULL", ha="center", fontsize=6.9, fontweight="bold", color=BURGUNDY)

    draw_box(ax2, 0.2, 3.45, 10.0, 0.72, "Startup Financing Stages -> Enterprise Launching Formalities", "", fc=TINT_GRAY, ec=CHARCOAL, fontsize=7.3, title_color=NAVY)
    stages = [
        (0.20, "1. Seed Funding", "Own savings, Angel,\nSISFS prototype grant", TINT_TEAL, TEAL),
        (3.65, "2. Growth Capital", "Equity VC, PE funds,\nCGTMSE Term Loans", TINT_NAVY, NAVY),
        (7.10, "3. Launch Approvals", "MCA, PAN/GSTIN,\nUdyam, SPCB & Bank", TINT_BURG, BURGUNDY),
    ]
    for i, (x, t, s, fc, ec) in enumerate(stages):
        draw_box(ax2, x, 0.48, 3.1, 2.38, t, s, fc=fc, ec=ec, fontsize=7.2, title_color=ec, subsize=6.3)
        if i < 2:
            draw_arrow(ax2, x + 3.1, 1.67, x + 3.45, 1.67, color=NAVY)

    save_fig(fig, "module2", "fig_m2_distribution_promotion.png")


# ── MODULE 3 DIAGRAMS ────────────────────────────────────────────────────────
def gen_m3_cap_gst():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35))
    fig.subplots_adjust(wspace=0.14)

    ax1.set_title("(a) Capital Structure: Traditional WACC vs. Leverage", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)
    lev = np.linspace(0.05, 0.90, 200)
    ke = 12.2 + 2.2 * lev + 28.0 * np.maximum(0.0, lev - 0.35) ** 2.1
    kd = 7.2 + 24.0 * np.maximum(0.0, lev - 0.45) ** 2.0
    ko = (1 - lev) * ke + lev * kd

    opt_idx = np.argmin(ko)
    opt_x, opt_y = lev[opt_idx], ko[opt_idx]

    ax1.plot(lev * 100, ke, color=BURGUNDY, lw=2.0, label="Cost of Equity ($K_e$)")
    ax1.plot(lev * 100, ko, color=NAVY, lw=2.3, label="Overall WACC ($K_o$)")
    ax1.plot(lev * 100, kd, color=TEAL, lw=2.0, ls="--", label="Cost of Debt ($K_d$)")
    ax1.scatter([opt_x * 100], [opt_y], color=BURGUNDY, s=45, zorder=5)
    ax1.axvline(opt_x * 100, color=OCHRE, lw=1.2, ls=":")
    ax1.annotate("Optimal Leverage\n(Min $K_o$, Max $V$)", xy=(opt_x * 100, opt_y),
                 xytext=(max(12, opt_x * 100 - 24), opt_y + 3.4),
                 arrowprops=dict(arrowstyle="-|>", color=OCHRE, lw=1.2),
                 fontsize=7.2, fontweight="bold", color=OCHRE,
                 bbox=dict(boxstyle="round,pad=0.25", fc=TINT_OCHRE, ec=OCHRE, lw=0.8))

    ax1.set_xlabel("Financial Leverage: Debt / Total Capital (%)", fontsize=8.0, fontweight="bold", color=CHARCOAL)
    ax1.set_ylabel("Cost of Capital (%)", fontsize=8.0, fontweight="bold", color=CHARCOAL)
    ax1.set_xlim(0, 95)
    ax1.set_ylim(5, 26)
    ax1.grid(True, linestyle=":", alpha=0.45, color=BORDER_GRAY)
    ax1.legend(loc="upper left", fontsize=7.3, frameon=True, facecolor="white", edgecolor=BORDER_GRAY)
    ax1.tick_params(labelsize=7.5)

    clean_ax(ax2, (0, 10.6), (0, 7))
    ax2.set_title("(b) Dual GST Architecture & Seamless ITC Chain", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    nodes = [
        (0.15, 4.35, 2.25, 1.85, "Raw Material\nSupplier", "Output GST: ₹18\nITC: ₹0\nNet Paid: ₹18", TINT_NAVY, NAVY),
        (2.85, 4.35, 2.30, 1.85, "Manufacturer", "Output GST: ₹27\nLess ITC: ₹18\nNet Paid: ₹9", TINT_TEAL, TEAL),
        (5.60, 4.35, 2.30, 1.85, "Distributor /\nRetailer", "Output GST: ₹36\nLess ITC: ₹27\nNet Paid: ₹9", TINT_OCHRE, OCHRE),
        (8.35, 4.35, 2.10, 1.85, "Final\nConsumer", "Bears Total\n₹36 GST\n(No Cascade)", TINT_BURG, BURGUNDY),
    ]
    for i, (x, y, w, h, t, s, fc, ec) in enumerate(nodes):
        draw_box(ax2, x, y, w, h, t, s, fc=fc, ec=ec, fontsize=7.2, title_color=ec, subsize=6.2)
        if i < len(nodes) - 1:
            draw_arrow(ax2, x + w, y + h / 2, nodes[i + 1][0], y + h / 2, color=NAVY)

    draw_box(ax2, 0.15, 2.25, 5.05, 1.55, "Intra-State Supply (Same State)", "Dual Split: CGST (50%) + SGST (50%)\nEx: 18% GST = 9% CGST + 9% SGST", fc=TINT_NAVY, ec=NAVY, fontsize=7.2, title_color=NAVY, subsize=6.2)
    draw_box(ax2, 5.45, 2.25, 5.00, 1.55, "Inter-State Supply & Imports", "IGST = CGST + SGST (Centre collects)\nTransfers share to destination state", fc=TINT_TEAL, ec=TEAL, fontsize=7.2, title_color=TEAL, subsize=6.2)
    draw_box(ax2, 0.15, 0.35, 10.3, 1.38, "Taxes Outside GST (Excluded Items & Slabs)", "Petroleum/Crude/Diesel • Alcohol (human consumption) • Stamp & Electricity Duty\nSlabs: 0% Exempt, 5%, 12%, 18%, 28% (+ Cess)", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.1, title_color=BURGUNDY, subsize=6.1)

    save_fig(fig, "module3", "fig_m3_capital_structure_gst.png")


def gen_m3_bep_wc():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35))
    fig.subplots_adjust(wspace=0.15)

    Q = np.linspace(0, 120, 200)
    FC = np.full_like(Q, 400.0)
    TC = 400.0 + 4.0 * Q
    TR = 10.0 * Q
    q_bep = 400.0 / (10.0 - 4.0)
    s_bep = 10.0 * q_bep

    ax1.set_title("(a) Cost–Volume–Profit Break-Even Chart", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)
    ax1.fill_between(Q[Q <= q_bep], TR[Q <= q_bep], TC[Q <= q_bep], color=TINT_BURG, alpha=0.85, label="Loss Zone")
    ax1.fill_between(Q[Q >= q_bep], TC[Q >= q_bep], TR[Q >= q_bep], color=TINT_TEAL, alpha=0.85, label="Profit Zone")

    ax1.plot(Q, TR, color=TEAL, lw=2.2, label="Total Revenue ($TR = S \\cdot Q$)")
    ax1.plot(Q, TC, color=BURGUNDY, lw=2.2, label="Total Cost ($TC = F + V \\cdot Q$)")
    ax1.plot(Q, FC, color=OCHRE, lw=1.7, ls="--", label="Fixed Cost ($F$)")

    ax1.scatter([q_bep], [s_bep], color=NAVY, s=55, zorder=6)
    ax1.plot([q_bep, q_bep], [0, s_bep], color=NAVY, ls=":", lw=1.2)
    ax1.plot([0, q_bep], [s_bep, s_bep], color=NAVY, ls=":", lw=1.2)

    ax1.annotate("BEP ($Q_{BEP}, S_{BEP}$)\nProfit = 0", xy=(q_bep, s_bep),
                 xytext=(q_bep - 36, s_bep + 185),
                 arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.2),
                 fontsize=7.1, fontweight="bold", color=NAVY,
                 bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=NAVY, lw=0.8))

    ax1.annotate("", xy=(105, 80), xytext=(q_bep, 80),
                 arrowprops=dict(arrowstyle="<->", color=TEAL, lw=1.5))
    ax1.text((105 + q_bep) / 2, 120, "Margin of Safety", ha="center", fontsize=6.9, fontweight="bold", color=TEAL)
    ax1.plot([105, 105], [0, 1050], color=TEAL, ls="-.", lw=1.0, alpha=0.7)
    ax1.text(105, -55, "$Q_{act}$", ha="center", fontsize=7.1, fontweight="bold", color=TEAL)
    ax1.text(q_bep, -55, "$Q_{BEP}$", ha="center", fontsize=7.1, fontweight="bold", color=NAVY)
    ax1.text(92, 690, "Angle of\nIncidence", fontsize=6.8, fontweight="bold", color=CHARCOAL)

    ax1.set_xlabel("Output / Sales Volume (Units $Q$)", fontsize=8.0, fontweight="bold", color=CHARCOAL)
    ax1.set_ylabel("Cost / Revenue (₹)", fontsize=8.0, fontweight="bold", color=CHARCOAL)
    ax1.set_xlim(0, 120)
    ax1.set_ylim(0, 1250)
    ax1.grid(True, linestyle=":", alpha=0.4, color=BORDER_GRAY)
    ax1.legend(loc="upper left", fontsize=6.7, frameon=True, facecolor="white", edgecolor=BORDER_GRAY)
    ax1.tick_params(labelsize=7.5)

    clean_ax(ax2, (0, 10.2), (0, 7))
    ax2.set_title("(b) Operating Cycle & Working Capital Flow", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    draw_box(ax2, 3.65, 5.4, 2.9, 1.15, "CASH", "Working Capital\nPool (CA - CL)", fc=TINT_NAVY, ec=NAVY, fontsize=7.8, title_color=NAVY, subsize=6.3)
    draw_box(ax2, 7.2, 3.3, 2.8, 1.25, "Raw Materials\n(Period R)", "Creditors Pay (C)\nReduces Cycle", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.2, title_color=OCHRE, subsize=6.2)
    draw_box(ax2, 5.9, 0.72, 2.9, 1.25, "Work-in-Progress\n(Period W)", "Conversion +\nDirect Labour", fc=TINT_GRAY, ec=CHARCOAL, fontsize=7.2, title_color=CHARCOAL, subsize=6.2)
    draw_box(ax2, 1.3, 0.72, 2.9, 1.25, "Finished Goods\n(Period F)", "Ready Stock\nStorage", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.2, title_color=BURGUNDY, subsize=6.2)
    draw_box(ax2, 0.2, 3.3, 2.8, 1.25, "Debtors / Sales\n(Period D)", "Credit Sales\nCollection", fc=TINT_TEAL, ec=TEAL, fontsize=7.2, title_color=TEAL, subsize=6.2)

    draw_arrow(ax2, 6.55, 5.8, 8.6, 4.58, color=NAVY)
    draw_arrow(ax2, 8.6, 3.3, 7.35, 1.99, color=NAVY)
    draw_arrow(ax2, 5.9, 1.35, 4.2, 1.35, color=NAVY)
    draw_arrow(ax2, 2.75, 1.99, 1.6, 3.3, color=NAVY)
    draw_arrow(ax2, 1.6, 4.58, 3.65, 5.8, color=TEAL, lw=1.6)

    draw_box(ax2, 3.25, 2.85, 3.7, 1.25, "Operating Cycle (Days)", "O = R + W + F + D - C\nNWC = CA - CL", fc=TINT_TEAL, ec=TEAL, fontsize=7.3, title_color=TEAL, subsize=6.3)

    save_fig(fig, "module3", "fig_m3_break_even_working_capital.png")


# ── MODULE 4 DIAGRAMS ────────────────────────────────────────────────────────
def gen_m4_motivation():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35))
    fig.subplots_adjust(wspace=0.14)

    # (a) Maslow's Hierarchy + Herzberg Dual Factors (wide flat-top pyramid tiers)
    clean_ax(ax1, (0, 10.4), (0, 7))
    ax1.set_title("(a) Maslow's Hierarchy & Herzberg's Dual Factors", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    tiers = [
        ([(0.2, 0.35), (6.0, 0.35), (5.6, 1.43), (0.6, 1.43)], TINT_GRAY, CHARCOAL, "1. Physiological", "Pay, food, shelter", 0.89),
        ([(0.6, 1.51), (5.6, 1.51), (5.2, 2.59), (1.0, 2.59)], TINT_OCHRE, OCHRE, "2. Safety & Security", "Job security, PF", 2.05),
        ([(1.0, 2.67), (5.2, 2.67), (4.8, 3.75), (1.4, 3.75)], TINT_NAVY, NAVY, "3. Social / Affiliation", "Peers & team spirit", 3.21),
        ([(1.4, 3.83), (4.8, 3.83), (4.4, 4.91), (1.8, 4.91)], TINT_TEAL, TEAL, "4. Esteem", "Status & praise", 4.37),
        ([(1.8, 4.99), (4.4, 4.99), (3.8, 6.15), (2.4, 6.15)], TINT_BURG, BURGUNDY, "5. Self-Act.", "Full potential", 5.57),
    ]
    for pts, fc, ec, t, s, cy in tiers:
        poly = Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, lw=1.45, zorder=2)
        ax1.add_patch(poly)
        ax1.text(3.1, cy + 0.16, t, ha="center", va="center", fontsize=6.9, fontweight="bold", color=ec)
        ax1.text(3.1, cy - 0.22, s, ha="center", va="center", fontsize=6.0, color=CHARCOAL)

    draw_box(ax1, 6.3, 3.83, 3.9, 2.32, "MOTIVATORS (Intrinsic)", "Achievement, Recognition,\nResponsibility, Growth\n(Drive Satisfaction)", fc=TINT_TEAL, ec=TEAL, fontsize=7.0, title_color=TEAL, subsize=6.1)
    draw_box(ax1, 6.3, 0.35, 3.9, 3.25, "HYGIENE FACTORS\n(Extrinsic)", "Salary, Policy, Supervision,\nWorking Conditions\n(Prevent Dissatisfaction)", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.0, title_color=OCHRE, subsize=6.1)

    # (b) Adams' Equity Theory & Vroom Expectancy
    clean_ax(ax2, (0, 10.6), (0, 7))
    ax2.set_title("(b) Adams' Equity Ratio & Vroom's Expectancy Model", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    draw_box(ax2, 0.2, 4.95, 4.35, 1.50, "Employee Self Ratio", "Outcomes_Self / Inputs_Self\n(Pay, Praise / Effort, Skill)", fc=TINT_NAVY, ec=NAVY, fontsize=7.2, title_color=NAVY, subsize=6.1)
    draw_box(ax2, 6.05, 4.95, 4.35, 1.50, "Referent Peer Ratio", "Outcomes_Other / Inputs_Other\n(Benchmark Colleague)", fc=TINT_TEAL, ec=TEAL, fontsize=7.2, title_color=TEAL, subsize=6.1)
    ax2.text(5.3, 5.7, "=", ha="center", va="center", fontsize=15, fontweight="bold", color=BURGUNDY)
    draw_box(ax2, 0.2, 3.45, 10.2, 1.08, "Equity Evaluation -> Tension Reduction Response", "< Equity: Cut effort / seek raise  |  = Equity: Maintain  |  > Equity: Raise input", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.1, title_color=OCHRE, subsize=6.1)

    draw_box(ax2, 0.2, 1.75, 2.95, 1.28, "Individual Effort", "Expectancy (E -> P)\nCan I hit target?", fc=TINT_NAVY, ec=NAVY, fontsize=7.0, title_color=NAVY, subsize=6.1)
    draw_box(ax2, 3.82, 1.75, 2.95, 1.28, "Performance", "Instrumentality (P -> O)\nDoes it pay off?", fc=TINT_TEAL, ec=TEAL, fontsize=7.0, title_color=TEAL, subsize=6.1)
    draw_box(ax2, 7.45, 1.75, 2.95, 1.28, "Personal Reward", "Valence (V)\nDo I value reward?", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.0, title_color=BURGUNDY, subsize=6.1)
    draw_arrow(ax2, 3.15, 2.39, 3.82, 2.39, color=NAVY)
    draw_arrow(ax2, 6.77, 2.39, 7.45, 2.39, color=TEAL)
    draw_box(ax2, 0.2, 0.25, 10.2, 1.12, "Vroom Formula: M = E x I x V", "McGregor Contrast: Theory X (Autocratic Control) vs. Theory Y (Participative Autonomy)", fc=TINT_GRAY, ec=CHARCOAL, fontsize=7.2, title_color=NAVY, subsize=6.2)

    save_fig(fig, "module4", "fig_m4_motivation_theories.png")


def gen_m4_forecast_dpr():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35))
    fig.subplots_adjust(wspace=0.14)

    clean_ax(ax1, (0, 10.4), (0, 7))
    ax1.set_title("(a) Demand Forecasting Methods Taxonomy", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    top_box = FancyBboxPatch((2.1, 5.7), 6.2, 0.85, boxstyle="round,pad=0.03,rounding_size=0.12", facecolor=NAVY, edgecolor=NAVY, lw=1.4, zorder=3)
    ax1.add_patch(top_box)
    ax1.text(5.2, 6.12, "DEMAND FORECASTING METHODS", ha="center", va="center", fontsize=8.0, fontweight="bold", color="white", zorder=4)

    draw_box(ax1, 0.2, 4.25, 4.65, 0.90, "Qualitative (Judgmental)", "New products; scarce past data", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.3, title_color=BURGUNDY, subsize=6.3)
    draw_box(ax1, 5.55, 4.25, 4.65, 0.90, "Quantitative (Statistical)", "Historical numeric demand series", fc=TINT_TEAL, ec=TEAL, fontsize=7.3, title_color=TEAL, subsize=6.3)
    draw_arrow(ax1, 4.1, 5.7, 2.52, 5.18, color=BURGUNDY)
    draw_arrow(ax1, 6.3, 5.7, 7.87, 5.18, color=TEAL)

    qual = [
        (0.2, 2.95, "Delphi Technique", "Anonymous iterative expert consensus"),
        (0.2, 1.80, "Jury of Executive Opinion", "Pooled senior-manager judgments"),
        (0.2, 0.65, "Sales Force / Market Survey", "Field salesperson & buyer intent"),
    ]
    for x, y, t, s in qual:
        draw_box(ax1, x, y, 4.65, 0.90, t, s, fc=TINT_NAVY, ec=NAVY, fontsize=7.1, title_color=NAVY, subsize=6.1)

    quant = [
        (5.55, 2.95, "Moving Average (Time-Series)", "F_(t+1) = Sum(A_i) / n"),
        (5.55, 1.80, "Exponential Smoothing", "F_(t+1) = F_t + alpha (A_t - F_t)"),
        (5.55, 0.65, "Regression & Econometric", "Causal demand model: Y = a + bX"),
    ]
    for x, y, t, s in quant:
        draw_box(ax1, x, y, 4.65, 0.90, t, s, fc=TINT_OCHRE, ec=OCHRE, fontsize=7.1, title_color=OCHRE, subsize=6.1)

    clean_ax(ax2, (0, 10.6), (0, 7))
    ax2.set_title("(b) PPR -> Detailed Project Report (DPR) Architecture", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)

    draw_box(ax2, 0.2, 5.4, 3.8, 1.15, "PPR (Preliminary)", "Quick 2–5 pg screening;\nprovisional Udyam/DIC", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.3, title_color=OCHRE, subsize=6.2)
    draw_box(ax2, 6.1, 5.4, 4.3, 1.15, "DPR (Detailed Report)", "Full bankable blueprint for\nterm loans & investors", fc=TINT_NAVY, ec=NAVY, fontsize=7.3, title_color=NAVY, subsize=6.2)
    draw_arrow(ax2, 4.0, 5.95, 6.1, 5.95, color=NAVY, lw=1.6)
    ax2.text(5.05, 6.24, "Expands to", ha="center", fontsize=6.8, fontweight="bold", color=NAVY)

    dpr_parts = [
        (0.2, 3.85, 4.85, 1.10, "1. Promoter & General Profile", "Background, constitution & location", TINT_NAVY, NAVY),
        (5.55, 3.85, 4.85, 1.10, "2. Technical Feasibility", "Process flow, machines, power & layout", TINT_TEAL, TEAL),
        (0.2, 2.35, 4.85, 1.10, "3. Market & Demand Plan", "Survey data, pricing & distribution", TINT_OCHRE, OCHRE),
        (5.55, 2.35, 4.85, 1.10, "4. Financial Viability Plan", "Capital cost, BEP, Cash Flow, NPV, IRR", TINT_BURG, BURGUNDY),
        (0.2, 0.78, 10.2, 1.12, "5. Statutory Compliance, EIA & Implementation Schedule", "SPCB pollution NOC, Gantt execution bar-chart & Bank Risk Appraisal", TINT_GRAY, CHARCOAL),
    ]
    for x, y, w, h, t, s, fc, ec in dpr_parts:
        draw_box(ax2, x, y, w, h, t, s, fc=fc, ec=ec, fontsize=7.1, title_color=ec, subsize=6.1)

    save_fig(fig, "module4", "fig_m4_forecasting_dpr.png")


if __name__ == "__main__":
    gen_m1_process_types()
    gen_m1_ssi_support()
    gen_m2_research_pricing()
    gen_m2_dist_promo()
    gen_m3_cap_gst()
    gen_m3_bep_wc()
    gen_m4_motivation()
    gen_m4_forecast_dpr()
    print("[DONE] All 8 OE-EC704C diagrams regenerated cleanly.")
