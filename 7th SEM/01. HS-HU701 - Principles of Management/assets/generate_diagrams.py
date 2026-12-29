#!/usr/bin/env python3
"""
generate_diagrams.py — Generate crisp 300-DPI exam-drawable schematics
for all 4 Modules of HS-HU701 (Principles of Management).
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon

ASSETS_ROOT = Path(__file__).resolve().parent

# Unified Book Palette (Matches styles/makaut_reorganizer.sty)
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


def draw_box(ax, x, y, w, h, title, subtitle="", fc=TINT_NAVY, ec=NAVY, lw=1.35, fontsize=8.5, title_color=CHARCOAL):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3
    )
    ax.add_patch(box)
    if subtitle:
        ax.text(x + w / 2, y + h * 0.64, title, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=title_color, zorder=4)
        ax.text(x + w / 2, y + h * 0.27, subtitle, ha="center", va="center",
                fontsize=fontsize - 1.3, color=SLATE, zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=title_color, zorder=4)


def draw_arrow(ax, x1, y1, x2, y2, color=CHARCOAL, double=False, lw=1.35, ls="-"):
    style = "<|-|>" if double else "-|>"
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle=style, mutation_scale=10.5,
        linewidth=lw, linestyle=ls, color=color, zorder=2
    )
    ax.add_patch(arr)


def clean_ax(ax, xlim, ylim):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axis("off")


# ── MODULE 1 DIAGRAMS ────────────────────────────────────────────────────────
def gen_m1_levels_skills():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.2))
    fig.subplots_adjust(wspace=0.16)

    # (a) Management Levels Pyramid (Trapezoid tiers with wide flat top so text never touches borders)
    clean_ax(ax1, (0, 10.6), (0, 7))
    ax1.set_title("(a) Hierarchy of Management Levels", fontsize=9.8, fontweight="bold", color=NAVY, pad=6)
    tiers = [
        ([(2.8, 4.4), (7.2, 4.4), (6.3, 6.2), (3.7, 6.2)], TINT_BURG, BURGUNDY, "TOP LEVEL", "CEO, MD, Board", 5.30),
        ([(1.7, 2.5), (8.3, 2.5), (7.2, 4.4), (2.8, 4.4)], TINT_NAVY, NAVY, "MIDDLE LEVEL", "Dept. & Plant Heads", 3.45),
        ([(0.4, 0.6), (9.2, 0.6), (8.3, 2.5), (1.7, 2.5)], TINT_TEAL, TEAL, "FIRST-LINE / SUPERVISORY", "Foremen & Team Leads", 1.55),
    ]
    for pts, fc, ec, t, sub, cy in tiers:
        poly = Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, linewidth=1.6, zorder=2)
        ax1.add_patch(poly)
        cx_tier = 4.8 if cy < 2.0 else 5.0
        ax1.text(cx_tier, cy + 0.19, t, ha="center", va="center", fontsize=8.0, fontweight="bold", color=ec)
        ax1.text(cx_tier, cy - 0.30, sub, ha="center", va="center", fontsize=7.3, color=CHARCOAL)
    ax1.text(10.4, 5.3, "Long-Term\nPolicy", ha="right", va="center", fontsize=7.1, color=BURGUNDY, fontweight="bold")
    ax1.text(10.4, 1.55, "Daily\nExecution", ha="right", va="center", fontsize=7.1, color=TEAL, fontweight="bold")

    # (b) Katz's Skill Mix Bar Matrix
    clean_ax(ax2, (0, 10), (0, 7))
    ax2.set_title("(b) Katz's Managerial Skill Mix by Level", fontsize=9.8, fontweight="bold", color=NAVY, pad=6)
    row_y = [4.3, 2.7, 1.1]
    row_h = 1.45
    levels = ["Top Mgmt.", "Middle Mgmt.", "First-Line"]
    splits = [(0.50, 0.35, 0.15), (0.30, 0.45, 0.25), (0.15, 0.35, 0.50)]
    cols = [
        (TINT_BURG, BURGUNDY, "Conceptual", "Concept."),
        (TINT_OCHRE, OCHRE, "Human", "Human"),
        (TINT_TEAL, TEAL, "Technical", "Tech."),
    ]
    x0, tot_w = 2.35, 7.45
    for ry, lv, sp in zip(row_y, levels, splits):
        ax2.text(2.15, ry + row_h / 2, lv, ha="right", va="center", fontsize=8.0, fontweight="bold", color=NAVY)
        cx = x0
        for frac, (fc, ec, name, short_name) in zip(sp, cols):
            bw = tot_w * frac
            r = patches.Rectangle((cx, ry), bw, row_h, facecolor=fc, edgecolor=ec, linewidth=1.35, zorder=3)
            ax2.add_patch(r)
            lbl = short_name if frac < 0.20 else name
            fs = 6.1 if frac < 0.20 else 7.6
            ax2.text(cx + bw / 2, ry + row_h * 0.63, lbl, ha="center", va="center", fontsize=fs, fontweight="bold", color=ec, zorder=4)
            ax2.text(cx + bw / 2, ry + row_h * 0.27, f"{int(frac*100)}%", ha="center", va="center", fontsize=7.2, color=CHARCOAL, zorder=4)
            cx += bw
    ax2.text(6.0, 0.42, "Higher level needs more Conceptual skill; First-Line needs strong Technical skill.", ha="center", va="center", fontsize=7.3, color=SLATE, style="italic")

    save_fig(fig, "module1", "fig_m1_mgmt_levels_skills.png")


def gen_m1_planning_mbo():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.2))
    fig.subplots_adjust(wspace=0.14)

    # (a) Planning Levels Pyramid + Strategy Cascade
    clean_ax(ax1, (0, 10), (0, 7.2))
    ax1.set_title("(a) Planning & Intent Hierarchy", fontsize=9.8, fontweight="bold", color=NAVY, pad=6)
    boxes = [
        (0.5, 5.4, 9.0, 1.1, "1. VISION & MISSION", "Corporate Purpose (Top Mgmt., 5+ yrs)", TINT_BURG, BURGUNDY),
        (0.85, 3.8, 8.3, 1.1, "2. STRATEGIC PLANS & GOALS", "Long-Term Market Direction (3–5 yrs)", TINT_NAVY, NAVY),
        (1.15, 2.2, 7.7, 1.1, "3. TACTICAL PLANS", "Dept. Action Plans (Middle Mgmt., 1–3 yrs)", TINT_TEAL, TEAL),
        (1.4, 0.6, 7.2, 1.1, "4. OPERATIONAL PLANS & OBJECTIVES", "SOPs, Budgets, Daily Tasks (< 1 yr, First-Line)", TINT_OCHRE, OCHRE),
    ]
    for i, (x, y, w, h, t, sub, fc, ec) in enumerate(boxes):
        draw_box(ax1, x, y, w, h, t, sub, fc=fc, ec=ec, fontsize=8.0)
        if i < len(boxes) - 1:
            draw_arrow(ax1, 5.0, y - 0.04, 5.0, y - 0.48, color=NAVY)

    # (b) Drucker's 6-Step MBO Cycle
    clean_ax(ax2, (0, 10), (0, 7.2))
    ax2.set_title("(b) Drucker's 6-Step MBO Cycle", fontsize=9.8, fontweight="bold", color=NAVY, pad=6)
    steps = [
        (0.5, 5.2, 4.1, 1.15, "1. Define Org. Goals", "Top-level SMART vision", TINT_NAVY, NAVY),
        (5.4, 5.2, 4.1, 1.15, "2. Cascade to Units", "Dept. & team targets", TINT_TEAL, TEAL),
        (5.4, 3.1, 4.1, 1.15, "3. Joint Goal Setting", "Manager + Employee agree", TINT_OCHRE, OCHRE),
        (5.4, 1.0, 4.1, 1.15, "4. Action & Monitor", "Track KPI progress", TINT_TEAL, TEAL),
        (0.5, 1.0, 4.1, 1.15, "5. Performance Review", "Actual vs. set target", TINT_BURG, BURGUNDY),
        (0.5, 3.1, 4.1, 1.15, "6. Feedback & Reward", "Corrective coaching", TINT_NAVY, NAVY),
    ]
    for x, y, w, h, t, sub, fc, ec in steps:
        draw_box(ax2, x, y, w, h, t, sub, fc=fc, ec=ec, fontsize=7.9)
    draw_arrow(ax2, 4.65, 5.75, 5.35, 5.75, color=NAVY)
    draw_arrow(ax2, 7.45, 5.15, 7.45, 4.30, color=TEAL)
    draw_arrow(ax2, 7.45, 3.05, 7.45, 2.20, color=OCHRE)
    draw_arrow(ax2, 5.35, 1.55, 4.65, 1.55, color=BURGUNDY)
    draw_arrow(ax2, 2.55, 2.20, 2.55, 3.05, color=NAVY)
    draw_arrow(ax2, 2.55, 4.30, 2.55, 5.15, color=NAVY, ls="--")

    save_fig(fig, "module1", "fig_m1_planning_mbo_hierarchy.png")


def gen_m1_org_structures():
    fig, axes = plt.subplots(1, 3, figsize=(11.2, 3.9))
    fig.subplots_adjust(wspace=0.14)

    # (a) Line Structure
    ax = axes[0]
    clean_ax(ax, (0, 10), (0, 8))
    ax.set_title("(a) Line Organization\n(Single Scalar Chain)", fontsize=9.2, fontweight="bold", color=NAVY, pad=5)
    draw_box(ax, 2.6, 6.2, 4.8, 1.0, "General Manager", fc=TINT_NAVY, ec=NAVY, fontsize=7.8)
    draw_box(ax, 0.3, 3.7, 4.3, 1.0, "Prod. Manager", fc=TINT_TEAL, ec=TEAL, fontsize=7.5)
    draw_box(ax, 5.4, 3.7, 4.3, 1.0, "Sales Manager", fc=TINT_TEAL, ec=TEAL, fontsize=7.5)
    draw_box(ax, 0.3, 1.1, 4.3, 1.0, "Foreman / Staff", fc=TINT_GRAY, ec=BORDER_GRAY, fontsize=7.4)
    draw_box(ax, 5.4, 1.1, 4.3, 1.0, "Field Reps", fc=TINT_GRAY, ec=BORDER_GRAY, fontsize=7.4)
    draw_arrow(ax, 4.3, 6.15, 2.45, 4.75, color=NAVY)
    draw_arrow(ax, 5.7, 6.15, 7.55, 4.75, color=NAVY)
    draw_arrow(ax, 2.45, 3.65, 2.45, 2.15, color=TEAL)
    draw_arrow(ax, 7.55, 3.65, 7.55, 2.15, color=TEAL)
    ax.text(5.0, 0.3, "1 Superior per Subordinate", ha="center", fontsize=7.3, color=SLATE, style="italic")

    # (b) Functional Structure
    ax = axes[1]
    clean_ax(ax, (0, 10), (0, 8))
    ax.set_title("(b) Functional Organization\n(Specialist Departments)", fontsize=9.2, fontweight="bold", color=NAVY, pad=5)
    draw_box(ax, 2.8, 6.2, 4.4, 1.0, "CEO / Director", fc=TINT_NAVY, ec=NAVY, fontsize=7.8)
    funs = [(0.3, "Finance"), (2.7, "HR"), (5.1, "Ops."), (7.5, "Mktg.")]
    for fx, fn in funs:
        draw_box(ax, fx, 3.7, 2.2, 1.0, fn, fc=TINT_OCHRE, ec=OCHRE, fontsize=7.8)
        draw_arrow(ax, 5.0, 6.15, fx + 1.1, 4.75, color=NAVY)
    draw_box(ax, 0.5, 1.1, 9.0, 1.1, "Specialist Teams Execute Domain Tasks", fc=TINT_GRAY, ec=BORDER_GRAY, fontsize=7.4)
    for fx, _ in funs:
        draw_arrow(ax, fx + 1.1, 3.65, fx + 1.1, 2.25, color=OCHRE)
    ax.text(5.0, 0.3, "High Expertise; Risk of Functional Silos", ha="center", fontsize=7.3, color=SLATE, style="italic")

    # (c) Matrix Structure
    ax = axes[2]
    clean_ax(ax, (0, 10), (0, 8))
    ax.set_title("(c) Matrix Organization\n(Dual-Boss Grid)", fontsize=9.2, fontweight="bold", color=BURGUNDY, pad=5)
    draw_box(ax, 3.0, 6.3, 4.0, 0.95, "President / VP", fc=TINT_NAVY, ec=NAVY, fontsize=8.0)
    draw_box(ax, 0.4, 4.6, 2.7, 0.9, "Engg. Mgr.", fc=TINT_TEAL, ec=TEAL, fontsize=7.4)
    draw_box(ax, 3.6, 4.6, 2.7, 0.9, "QA Mgr.", fc=TINT_TEAL, ec=TEAL, fontsize=7.4)
    draw_box(ax, 6.8, 4.6, 2.8, 0.9, "Mfg. Mgr.", fc=TINT_TEAL, ec=TEAL, fontsize=7.4)
    draw_arrow(ax, 4.0, 6.25, 1.75, 5.55, color=NAVY)
    draw_arrow(ax, 5.0, 6.25, 4.95, 5.55, color=NAVY)
    draw_arrow(ax, 6.0, 6.25, 8.2, 5.55, color=NAVY)

    draw_box(ax, 0.4, 2.7, 2.4, 0.85, "Project A", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.4)
    draw_box(ax, 0.4, 1.2, 2.4, 0.85, "Project B", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.4)
    # Grid nodes
    for px in [4.95, 8.2]:
        for py in [3.12, 1.62]:
            draw_box(ax, px - 0.8, py - 0.35, 1.6, 0.7, "Staff", fc=TINT_GRAY, ec=NAVY, fontsize=7.0)
    # Vertical functional links + horizontal project links
    for px in [4.95, 8.2]:
        ax.plot([px, px], [4.55, 1.98], color=TEAL, lw=1.2, zorder=1)
    for py in [3.12, 1.62]:
        ax.plot([2.85, 8.2], [py, py], color=BURGUNDY, lw=1.2, zorder=1)
    ax.text(5.0, 0.3, "Breaks Unity of Command (2 Bosses)", ha="center", fontsize=7.3, color=BURGUNDY, fontweight="bold")

    save_fig(fig, "module1", "fig_m1_org_structures.png")


def gen_m1_control_loop():
    fig, ax = plt.subplots(figsize=(9.5, 3.2))
    clean_ax(ax, (0, 12), (0, 4.4))
    ax.set_title("Managerial Control Feedback Loop (Why Controlling Is Both Backward & Forward-Looking)", fontsize=9.8, fontweight="bold", color=NAVY, pad=6)

    nodes = [
        (0.4, 1.9, 2.3, 1.25, "1. Set Standards", "Goals from Planning", TINT_NAVY, NAVY),
        (3.3, 1.9, 2.4, 1.25, "2. Measure Actual", "Output / KPI Logs", TINT_TEAL, TEAL),
        (6.3, 1.9, 2.5, 1.25, "3. Compare Variance", "Backward Review", TINT_OCHRE, OCHRE),
        (9.4, 1.9, 2.3, 1.25, "4. Corrective Action", "Forward Prevention", TINT_BURG, BURGUNDY),
    ]
    for i, (x, y, w, h, t, sub, fc, ec) in enumerate(nodes):
        draw_box(ax, x, y, w, h, t, sub, fc=fc, ec=ec, fontsize=8.3)
        if i < len(nodes) - 1:
            draw_arrow(ax, x + w + 0.05, 2.52, nodes[i + 1][0] - 0.05, 2.52, color=CHARCOAL)

    # Feedback curve from Step 4 back to Step 1 / Next Planning Cycle
    ax.plot([10.55, 10.55, 1.55], [1.85, 0.65, 0.65], color=BURGUNDY, lw=1.5, ls="--", zorder=2)
    draw_arrow(ax, 1.55, 0.65, 1.55, 1.85, color=BURGUNDY, lw=1.5, ls="--")
    ax.text(6.0, 0.92, "Feedback into Future Planning (Prevents Repeat Deviations)", ha="center", va="center",
            fontsize=8.0, fontweight="bold", color=BURGUNDY,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=BURGUNDY, lw=0.8))

    save_fig(fig, "module1", "fig_m1_control_loop.png")


# ── MODULE 2 DIAGRAMS ────────────────────────────────────────────────────────
def gen_m2_csr_maslow():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.2))
    fig.subplots_adjust(wspace=0.14)

    # (a) Carroll's 4-Tier CSR Pyramid (Stepped Trapezoids — wide apex so zero border clipping)
    clean_ax(ax1, (0, 10), (0, 7.2))
    ax1.set_title("(a) Carroll's 4-Tier CSR Pyramid", fontsize=9.8, fontweight="bold", color=NAVY, pad=6)
    tiers_csr = [
        ([(2.3, 4.8), (7.7, 4.8), (7.1, 6.2), (2.9, 6.2)], TINT_TEAL, TEAL, "PHILANTHROPIC", "Be a good corporate citizen", 5.50),
        ([(1.7, 3.35), (8.3, 3.35), (7.7, 4.8), (2.3, 4.8)], TINT_OCHRE, OCHRE, "ETHICAL", "Do what is right, just & fair", 4.08),
        ([(1.1, 1.9), (8.9, 1.9), (8.3, 3.35), (1.7, 3.35)], TINT_NAVY, NAVY, "LEGAL", "Obey laws & regulations", 2.63),
        ([(0.4, 0.45), (9.6, 0.45), (8.9, 1.9), (1.1, 1.9)], TINT_BURG, BURGUNDY, "ECONOMIC (Foundation)", "Be profitable & sustain jobs", 1.18),
    ]
    for pts, fc, ec, t, sub, cy in tiers_csr:
        ax1.add_patch(Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, linewidth=1.5, zorder=2))
        ax1.text(5.0, cy + 0.17, t, ha="center", va="center", fontsize=8.0, fontweight="bold", color=ec)
        ax1.text(5.0, cy - 0.25, sub, ha="center", va="center", fontsize=7.2, color=CHARCOAL)

    # (b) Maslow's Hierarchy of Needs (Wide flat-top hierarchy steps — zero text touching lines)
    clean_ax(ax2, (0, 10), (0, 7.2))
    ax2.set_title("(b) Maslow's Need Hierarchy (Motivation)", fontsize=9.8, fontweight="bold", color=NAVY, pad=6)
    maslow = [
        ([(2.7, 5.15), (7.3, 5.15), (6.7, 6.25), (3.3, 6.25)], TINT_BURG, BURGUNDY, "Self-Actualization", 5.70),
        ([(2.1, 4.00), (7.9, 4.00), (7.3, 5.15), (2.7, 5.15)], TINT_OCHRE, OCHRE, "Esteem (Status & Recognition)", 4.58),
        ([(1.5, 2.85), (8.5, 2.85), (7.9, 4.00), (2.1, 4.00)], TINT_TEAL, TEAL, "Social / Belongingness (Team)", 3.42),
        ([(0.95, 1.70), (9.05, 1.70), (8.5, 2.85), (1.5, 2.85)], TINT_NAVY, NAVY, "Safety & Security (Job, Pension, PPE)", 2.28),
        ([(0.4, 0.45), (9.6, 0.45), (9.05, 1.70), (0.95, 1.70)], TINT_GRAY, BORDER_GRAY, "Physiological Needs (Pay, Food, Shelter)", 1.08),
    ]
    for pts, fc, ec, lbl, cy in maslow:
        ax2.add_patch(Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, linewidth=1.45, zorder=2))
        ax2.text(5.0, cy, lbl, ha="center", va="center", fontsize=7.6, fontweight="bold", color=ec if ec != BORDER_GRAY else CHARCOAL)

    save_fig(fig, "module2", "fig_m2_csr_maslow_pyramids.png")


def gen_m2_selection_comm():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.5, 4.7))
    fig.subplots_adjust(hspace=0.36)

    # (a) Employee Selection Funnel (Negative Process)
    clean_ax(ax1, (0, 14), (0, 3.5))
    ax1.set_title("(a) Recruitment (Positive Pool) vs. Step-by-Step Selection Process (Elimination Funnel)", fontsize=9.5, fontweight="bold", color=NAVY, pad=4)
    s_boxes = [
        (0.2, 1.3, 2.0, 1.2, "1. Screening", "CV / App. Blank", TINT_NAVY, NAVY),
        (2.5, 1.3, 2.1, 1.2, "2. Emp. Tests", "Aptitude / Trade", TINT_TEAL, TEAL),
        (4.9, 1.3, 2.1, 1.2, "3. Interview", "HR + Tech Panel", TINT_OCHRE, OCHRE),
        (7.3, 1.3, 2.1, 1.2, "4. Checks", "Ref. & Medical", TINT_TEAL, TEAL),
        (9.7, 1.3, 2.0, 1.2, "5. Job Offer", "Appointment", TINT_NAVY, NAVY),
        (12.0, 1.3, 1.8, 1.2, "6. Onboarding", "Induction", TINT_GRAY, BORDER_GRAY),
    ]
    for i, (x, y, w, h, t, sub, fc, ec) in enumerate(s_boxes):
        draw_box(ax1, x, y, w, h, t, sub, fc=fc, ec=ec, fontsize=7.6)
        if i < len(s_boxes) - 1:
            draw_arrow(ax1, x + w + 0.03, 1.9, s_boxes[i + 1][0] - 0.03, 1.9, color=NAVY)
    for rx in [2.35, 4.75, 7.15, 9.55]:
        draw_arrow(ax1, rx, 1.25, rx, 0.35, color=BURGUNDY, lw=1.1)
    ax1.text(5.9, 0.15, "Unfit applicants filtered out at each hurdle (Selection = Negative Process)", ha="center", fontsize=7.5, color=BURGUNDY, fontweight="bold")

    # (b) Two-Way Communication Process
    clean_ax(ax2, (0, 14), (0, 3.6))
    ax2.set_title("(b) Two-Way Managerial Communication Model (Encoding, Channel & Feedback)", fontsize=9.5, fontweight="bold", color=NAVY, pad=4)
    c_boxes = [
        (0.2, 1.7, 1.9, 1.15, "Sender", "Idea origin", TINT_NAVY, NAVY),
        (2.5, 1.7, 2.1, 1.15, "Encoding", "Words / symbols", TINT_TEAL, TEAL),
        (5.0, 1.7, 2.2, 1.15, "Channel", "Oral / Written", TINT_OCHRE, OCHRE),
        (7.6, 1.7, 2.1, 1.15, "Decoding", "Interprets msg.", TINT_TEAL, TEAL),
        (10.1, 1.7, 2.0, 1.15, "Receiver", "Acts on msg.", TINT_NAVY, NAVY),
    ]
    for i, (x, y, w, h, t, sub, fc, ec) in enumerate(c_boxes):
        draw_box(ax2, x, y, w, h, t, sub, fc=fc, ec=ec, fontsize=7.7)
        if i < len(c_boxes) - 1:
            draw_arrow(ax2, x + w + 0.03, 2.27, c_boxes[i + 1][0] - 0.03, 2.27, color=CHARCOAL)
    draw_box(ax2, 12.4, 1.7, 1.4, 1.15, "Noise", "Barriers", TINT_BURG, BURGUNDY, fontsize=7.5)
    draw_arrow(ax2, 12.35, 2.27, 12.15, 2.27, color=BURGUNDY, double=True, lw=1.0)
    ax2.plot([11.1, 11.1, 1.15], [1.65, 0.55, 0.55], color=TEAL, lw=1.4, ls="--")
    draw_arrow(ax2, 1.15, 0.55, 1.15, 1.65, color=TEAL, lw=1.4, ls="--")
    ax2.text(6.1, 0.78, "Feedback Loop (Closes communication; proves shared understanding)", ha="center", va="center",
             fontsize=7.6, fontweight="bold", color=TEAL, bbox=dict(boxstyle="round,pad=0.18", fc="white", ec=TEAL, lw=0.8))

    save_fig(fig, "module2", "fig_m2_selection_communication.png")


# ── MODULE 3 DIAGRAMS ────────────────────────────────────────────────────────
def gen_m3_leadership_dm():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.2))
    fig.subplots_adjust(wspace=0.16)

    # (a) Ohio State 2x2 Leadership Matrix
    clean_ax(ax1, (0, 10), (0, 7.2))
    ax1.set_title("(a) Ohio State Leadership Dimensions", fontsize=9.6, fontweight="bold", color=NAVY, pad=6)
    draw_arrow(ax1, 1.8, 1.1, 1.8, 6.4, color=NAVY, lw=1.6)
    draw_arrow(ax1, 1.8, 1.1, 9.4, 1.1, color=NAVY, lw=1.6)
    ax1.text(1.45, 3.8, "Consideration\n(People / Trust)", ha="center", va="center", rotation=90, fontsize=8.0, fontweight="bold", color=NAVY)
    ax1.text(5.6, 0.55, "Initiating Structure (Task / Roles)", ha="center", va="center", fontsize=8.0, fontweight="bold", color=NAVY)
    quads = [
        (2.0, 3.7, 3.5, 2.3, "High Consideration\nLow Structure", "Supportive; needs clear SOPs", TINT_TEAL, TEAL),
        (5.7, 3.7, 3.5, 2.3, "High Consideration\nHigh Structure (Ideal)", "Peak performance & morale", TINT_BURG, BURGUNDY),
        (2.0, 1.25, 3.5, 2.25, "Low Consideration\nLow Structure", "Passive / ineffective", TINT_GRAY, BORDER_GRAY),
        (5.7, 1.25, 3.5, 2.25, "Low Consideration\nHigh Structure", "Task-only; high turnover risk", TINT_OCHRE, OCHRE),
    ]
    for x, y, w, h, t, sub, fc, ec in quads:
        draw_box(ax1, x, y, w, h, t, sub, fc=fc, ec=ec, fontsize=7.6)

    # (b) 7-Step Rational Decision-Making Flow
    clean_ax(ax2, (0, 10), (0, 7.2))
    ax2.set_title("(b) Rational Decision-Making Process (7 Steps)", fontsize=9.6, fontweight="bold", color=NAVY, pad=6)
    dm_steps = [
        (0.5, 5.2, 4.1, 1.05, "1. Define Problem", "Diagnose root cause", TINT_NAVY, NAVY),
        (5.4, 5.2, 4.1, 1.05, "2. Identify Criteria", "Cost, time, risk weights", TINT_TEAL, TEAL),
        (5.4, 3.5, 4.1, 1.05, "3. Generate Options", "Brainstorming", TINT_OCHRE, OCHRE),
        (5.4, 1.8, 4.1, 1.05, "4. Evaluate Options", "Score vs. criteria", TINT_TEAL, TEAL),
        (0.5, 1.8, 4.1, 1.05, "5. Select Best Option", "Optimize value/risk", TINT_BURG, BURGUNDY),
        (0.5, 3.5, 4.1, 1.05, "6. Implement & Review", "Feedback loop (Step 7)", TINT_NAVY, NAVY),
    ]
    for x, y, w, h, t, sub, fc, ec in dm_steps:
        draw_box(ax2, x, y, w, h, t, sub, fc=fc, ec=ec, fontsize=7.8)
    draw_arrow(ax2, 4.65, 5.72, 5.35, 5.72, color=NAVY)
    draw_arrow(ax2, 7.45, 5.15, 7.45, 4.60, color=TEAL)
    draw_arrow(ax2, 7.45, 3.45, 7.45, 2.90, color=OCHRE)
    draw_arrow(ax2, 5.35, 2.32, 4.65, 2.32, color=BURGUNDY)
    draw_arrow(ax2, 2.55, 2.90, 2.55, 3.45, color=NAVY)
    draw_arrow(ax2, 2.55, 4.60, 2.55, 5.15, color=NAVY, ls="--")
    ax2.text(5.0, 0.72, "Risk condition: Outcomes uncertain, but probabilities are known.", ha="center", va="center", fontsize=7.5, color=SLATE, style="italic")

    save_fig(fig, "module3", "fig_m3_leadership_dm.png")


def gen_m3_sqc_chart():
    fig, ax = plt.subplots(figsize=(9.8, 3.5))
    samples = np.arange(1, 19)
    vals = np.array([50.2, 49.6, 50.8, 51.1, 49.1, 50.0, 48.9, 50.4, 51.4, 52.1, 53.0, 54.8, 49.9, 50.3, 49.4, 48.2, 47.0, 45.6])
    cl, ucl, lcl = 50.0, 54.0, 46.0

    ax.axhline(ucl, color=BURGUNDY, lw=1.6, ls="--", label="UCL = μ + 3σ (Upper Control Limit)")
    ax.axhline(cl, color=TEAL, lw=1.6, ls="-", label="CL = μ (Process Mean Centerline)")
    ax.axhline(lcl, color=BURGUNDY, lw=1.6, ls="--", label="LCL = μ − 3σ (Lower Control Limit)")
    ax.plot(samples, vals, marker="o", color=NAVY, lw=1.7, markersize=5.2, zorder=4)

    # Highlight out-of-control assignable points (12 and 18) + upward trend (9->12)
    ax.scatter([12, 18], [54.8, 45.6], color=BURGUNDY, s=75, zorder=5)
    ax.annotate("Out of Control (> UCL)\nAssignable Cause!", xy=(12, 54.8), xytext=(13.1, 55.2),
                arrowprops=dict(arrowstyle="->", color=BURGUNDY, lw=1.2), fontsize=8.0, fontweight="bold", color=BURGUNDY)
    ax.annotate("Shift / Downward Trend (< LCL)", xy=(18, 45.6), xytext=(12.2, 44.3),
                arrowprops=dict(arrowstyle="->", color=BURGUNDY, lw=1.2), fontsize=8.0, fontweight="bold", color=BURGUNDY)
    ax.annotate("Normal Chance Variation\n(In Statistical Control)", xy=(4, 51.1), xytext=(1.3, 54.9),
                arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.1), fontsize=7.8, fontweight="bold", color=TEAL)

    ax.set_xlim(0.5, 18.8)
    ax.set_ylim(43.5, 57.0)
    ax.set_xticks(samples)
    ax.set_xlabel("Subgroup / Sample Number", fontsize=8.5, fontweight="bold", color=CHARCOAL)
    ax.set_ylabel("Quality Metric (e.g., X̄)", fontsize=8.5, fontweight="bold", color=CHARCOAL)
    ax.set_title("Statistical Quality Control (SQC) Chart: 3σ Bounds & Assignable Causes", fontsize=9.8, fontweight="bold", color=NAVY, pad=6)
    ax.grid(True, linestyle=":", alpha=0.45)
    ax.legend(loc="lower left", fontsize=7.5, framealpha=0.95)

    save_fig(fig, "module3", "fig_m3_sqc_control_charts.png")


# ── MODULE 4 DIAGRAMS ────────────────────────────────────────────────────────
def gen_m4_eoq_scm():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.0))
    fig.subplots_adjust(wspace=0.22)

    # (a) Exact EOQ Curve for 2022-23 Q5 (D=1800, S=16, H=8.40 -> Q*=82.81)
    q = np.linspace(25, 180, 300)
    D, S, H = 1800.0, 16.0, 8.40
    ord_cost = (D / q) * S
    hold_cost = (q / 2.0) * H
    tot_cost = ord_cost + hold_cost
    q_star = np.sqrt(2 * D * S / H)
    c_star = (D / q_star) * S + (q_star / 2.0) * H

    ax1.plot(q, tot_cost, color=BURGUNDY, lw=2.0, label="Total Cost TC = Ordering + Holding")
    ax1.plot(q, hold_cost, color=TEAL, lw=1.6, ls="--", label="Holding Cost (Q/2)·H")
    ax1.plot(q, ord_cost, color=NAVY, lw=1.6, ls="-.", label="Ordering Cost (D/Q)·S")
    ax1.axvline(q_star, color=OCHRE, lw=1.4, ls=":")
    ax1.scatter([q_star], [c_star], color=BURGUNDY, s=55, zorder=5)
    ax1.annotate(f"EOQ Q* = {q_star:.1f} ≈ 83 units\n(Min. TC ≈ Rs. {c_star:.0f})",
                 xy=(q_star, c_star), xytext=(q_star + 18, c_star + 260),
                 arrowprops=dict(arrowstyle="->", color=OCHRE, lw=1.2), fontsize=7.8, fontweight="bold", color=NAVY)
    ax1.set_title("(a) EOQ Cost Trade-Off (MAKAUT 2022–23 Q5)", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)
    ax1.set_xlabel("Order Quantity Q (Units / Order)", fontsize=8.2, fontweight="bold")
    ax1.set_ylabel("Annual Inventory Cost (Rs.)", fontsize=8.2, fontweight="bold")
    ax1.set_ylim(0, 1450)
    ax1.grid(True, linestyle=":", alpha=0.45)
    ax1.legend(loc="upper right", fontsize=7.2, framealpha=0.95)

    # (b) Supply Chain Management vs Logistics Scope
    clean_ax(ax2, (0, 10), (0, 7))
    ax2.set_title("(b) SCM Scope vs. Logistics Execution", fontsize=9.5, fontweight="bold", color=NAVY, pad=6)
    # Outer SCM Wrapper
    outer = FancyBboxPatch((0.25, 1.0), 9.5, 5.1, boxstyle="round,pad=0.05,rounding_size=0.2",
                           facecolor=TINT_NAVY, edgecolor=NAVY, linewidth=1.6, zorder=1)
    ax2.add_patch(outer)
    ax2.text(5.0, 5.65, "SUPPLY CHAIN MANAGEMENT (End-to-End Network)", ha="center", va="center",
             fontsize=7.3, fontweight="bold", color=NAVY)
    nodes = [
        (0.55, 3.1, 1.9, 1.2, "Raw\nSuppliers", TINT_GRAY, BORDER_GRAY),
        (2.85, 3.1, 1.9, 1.2, "Mfg. &\nAssembly", TINT_TEAL, TEAL),
        (5.15, 3.1, 2.05, 1.2, "Warehouse\n& Transport", TINT_OCHRE, OCHRE),
        (7.60, 3.1, 1.85, 1.2, "End\nCustomer", TINT_BURG, BURGUNDY),
    ]
    for i, (x, y, w, h, t, fc, ec) in enumerate(nodes):
        draw_box(ax2, x, y, w, h, t, fc=fc, ec=ec, fontsize=7.4)
        if i < len(nodes) - 1:
            draw_arrow(ax2, x + w + 0.02, 3.7, nodes[i + 1][0] - 0.02, 3.7, color=CHARCOAL, lw=1.2)
    # Highlight Logistics Subset Box (wide enough to clear text cleanly on both edges)
    log_box = FancyBboxPatch((0.75, 1.38), 8.5, 1.15, boxstyle="round,pad=0.03,rounding_size=0.14",
                             facecolor=TINT_TEAL, edgecolor=TEAL, linewidth=1.3, linestyle="--", zorder=2)
    ax2.add_patch(log_box)
    ax2.text(5.0, 1.95, "LOGISTICS SUBSET: Storage, Fleet & Delivery Flow", ha="center", va="center",
             fontsize=7.3, fontweight="bold", color=TEAL)
    ax2.text(5.0, 0.4, "SCM adds Sourcing, Production & Supplier Collaboration on top of Logistics.",
             ha="center", fontsize=7.3, color=SLATE, style="italic")

    save_fig(fig, "module4", "fig_m4_marketing_scm_eoq.png")


def gen_m4_kaizen_dmaic():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.0))
    fig.subplots_adjust(wspace=0.14)

    # (a) Kaizen 5S Pillars + 3 Mu Waste Targets
    clean_ax(ax1, (0, 10), (0, 7))
    ax1.set_title("(a) Kaizen Workplace System: 5S & 3 Mu", fontsize=9.6, fontweight="bold", color=NAVY, pad=6)
    s5 = [
        (0.4, 5.2, "1S: Seiri (Sort)", "Remove unneeded clutter"),
        (0.4, 4.0, "2S: Seiton (Set in Order)", "A place for everything"),
        (0.4, 2.8, "3S: Seiso (Shine)", "Clean & inspect daily"),
        (0.4, 1.6, "4S: Seiketsu (Standardize)", "Visual SOP checklists"),
        (0.4, 0.4, "5S: Shitsuke (Sustain)", "Discipline & habit loop"),
    ]
    for x, y, t, sub in s5:
        draw_box(ax1, x, y, 5.0, 0.92, t, sub, fc=TINT_TEAL, ec=TEAL, fontsize=7.6)

    draw_box(ax1, 5.8, 4.2, 3.8, 1.8, "MUDA (Waste)", "7 Wastes: Defects,\nWaiting, Overprod.", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.7)
    draw_box(ax1, 5.8, 2.3, 3.8, 1.5, "MURA (Unevenness)", "Irregular flow / spikes", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.6)
    draw_box(ax1, 5.8, 0.4, 3.8, 1.5, "MURI (Overburden)", "Excess strain on staff", fc=TINT_NAVY, ec=NAVY, fontsize=7.6)

    # (b) Six Sigma DMAIC Closed Loop
    clean_ax(ax2, (0, 10), (0, 7))
    ax2.set_title("(b) Six Sigma DMAIC Cycle (≤ 3.4 DPMO)", fontsize=9.6, fontweight="bold", color=NAVY, pad=6)
    dmaic = [
        (0.5, 4.7, 4.0, 1.4, "D — Define", "Project charter & CTQ", TINT_NAVY, NAVY),
        (5.5, 4.7, 4.0, 1.4, "M — Measure", "Baseline defect DPMO", TINT_TEAL, TEAL),
        (5.5, 2.5, 4.0, 1.4, "A — Analyze", "Root cause (Fishbone)", TINT_OCHRE, OCHRE),
        (5.5, 0.4, 4.0, 1.4, "I — Improve", "Pilot fix & DOE tuning", TINT_BURG, BURGUNDY),
        (0.5, 0.4, 4.0, 1.4, "C — Control", "SPC charts & lock gains", TINT_NAVY, NAVY),
    ]
    for x, y, w, h, t, sub, fc, ec in dmaic:
        draw_box(ax2, x, y, w, h, t, sub, fc=fc, ec=ec, fontsize=8.0)
    draw_arrow(ax2, 4.55, 5.4, 5.45, 5.4, color=NAVY)
    draw_arrow(ax2, 7.5, 4.65, 7.5, 3.95, color=TEAL)
    draw_arrow(ax2, 7.5, 2.45, 7.5, 1.85, color=OCHRE)
    draw_arrow(ax2, 5.45, 1.1, 4.55, 1.1, color=BURGUNDY)
    draw_arrow(ax2, 2.5, 1.85, 2.5, 4.65, color=NAVY, ls="--")
    draw_box(ax2, 0.5, 2.6, 4.0, 1.2, "Target: 99.99966%", "Defect-free yield (6σ)", fc=TINT_GRAY, ec=BORDER_GRAY, fontsize=7.8)

    save_fig(fig, "module4", "fig_m4_kaizen_dmaic.png")


if __name__ == "__main__":
    gen_m1_levels_skills()
    gen_m1_planning_mbo()
    gen_m1_org_structures()
    gen_m1_control_loop()
    gen_m2_csr_maslow()
    gen_m2_selection_comm()
    gen_m3_leadership_dm()
    gen_m3_sqc_chart()
    gen_m4_eoq_scm()
    gen_m4_kaizen_dmaic()
    print("[DONE] All HS-HU701 300-DPI diagrams generated cleanly.")
