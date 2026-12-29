#!/usr/bin/env python3
"""
generate_diagrams.py — Exam-Drawable 300-DPI Technical Schematics for PE-EC701B (Satellite Communication)
Matches ECE MAKAUT ReOrganizer book color palette:
  Navy   (#142C54), Burgundy (#A51C30), Teal (#0D6E7A), Ochre (#AF690A), Slate (#525C6C)
"""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Ellipse, Wedge, Polygon

ROOT = Path(__file__).resolve().parent

NAVY = "#142C54"
BURGUNDY = "#A51C30"
TEAL = "#0D6E7A"
OCHRE = "#AF690A"
CHARCOAL = "#20222A"
SLATE = "#525C6C"
BORDER_GRAY = "#B0BCCC"

TINT_NAVY = "#F0F4FB"
TINT_TEAL = "#ECF7F8"
TINT_BURG = "#FDF1F3"
TINT_OCHRE = "#FEF7EC"
TINT_GRAY = "#F6F8FB"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial"],
    "axes.edgecolor": CHARCOAL,
    "axes.linewidth": 0.9,
})


def save_fig(fig, subdir: str, filename: str):
    out_dir = ROOT / subdir
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / filename
    fig.savefig(out_path, dpi=300, bbox_inches="tight", pad_inches=0.08, facecolor="white")
    plt.close(fig)
    print(f"[GEN] {subdir}/{filename} ({out_path.stat().st_size // 1024} KB)")


def draw_box(ax, x, y, w, h, title, subtitle="", fc=TINT_NAVY, ec=NAVY, lw=1.4, fontsize=8.0):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.03,rounding_size=0.14",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3
    )
    ax.add_patch(box)
    if subtitle:
        ax.text(x + w / 2, y + h * 0.65, title, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=CHARCOAL, zorder=4)
        ax.text(x + w / 2, y + h * 0.28, subtitle, ha="center", va="center",
                fontsize=fontsize - 1.2, color=SLATE, zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=CHARCOAL, zorder=4)


def draw_arrow(ax, x1, y1, x2, y2, color=CHARCOAL, lw=1.35, ls="-", double=False):
    style = "<->" if double else "-|>"
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, color=color, lw=lw, ls=ls, mutation_scale=11),
                zorder=4)


def clean_ax(ax, xlim, ylim):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)


# ── MODULE 1: Orbits & Frequency Bands ───────────────────────────────────────
def gen_m1_orbits_bands():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.3))
    fig.subplots_adjust(wspace=0.16)

    # (a) Concentric Satellite Orbits
    clean_ax(ax1, (-5.7, 5.8), (-5.15, 5.1))
    ax1.set_aspect("equal")
    ax1.set_title("(a) Satellite Orbits: LEO, MEO, GEO & Molniya (HEO)", fontsize=9.4, fontweight="bold", color=NAVY, pad=6)

    earth = Circle((0, 0), 0.95, facecolor=TINT_TEAL, edgecolor=TEAL, lw=1.8, zorder=4)
    ax1.add_patch(earth)
    ax1.text(0, 0, "Earth\nR_E=6378km", ha="center", va="center", fontsize=6.8, fontweight="bold", color=NAVY, zorder=5)

    leo = Circle((0, 0), 1.65, facecolor="none", edgecolor=TEAL, lw=1.5, ls="--", zorder=2)
    meo = Circle((0, 0), 2.75, facecolor="none", edgecolor=OCHRE, lw=1.5, ls="-.", zorder=2)
    geo = Circle((0, 0), 4.05, facecolor="none", edgecolor=NAVY, lw=1.8, zorder=2)
    heo = Ellipse((1.2, 0.2), 6.2, 2.8, angle=18, facecolor="none", edgecolor=BURGUNDY, lw=1.6, ls=":", zorder=3)
    for p in (leo, meo, geo, heo):
        ax1.add_patch(p)

    # Markers + crisp non-overlapping labels
    ax1.scatter([0, -2.75, 0, 4.0], [1.65, 0, -4.05, 1.35], color=[TEAL, OCHRE, NAVY, BURGUNDY], s=36, zorder=6)
    ax1.text(0.0, 2.35, "LEO (500–2,000 km)\nDelay: 10–25 ms | ~90–120m", ha="center", fontsize=6.7, fontweight="bold", color=TEAL,
             bbox=dict(boxstyle="round,pad=0.16", fc="white", ec=TEAL, lw=0.7), zorder=7)
    ax1.text(-3.25, -2.35, "MEO (5k–20k km)\nGPS / Nav (~12h)", ha="center", fontsize=6.7, fontweight="bold", color=OCHRE,
             bbox=dict(boxstyle="round,pad=0.16", fc="white", ec=OCHRE, lw=0.7), zorder=7)
    ax1.text(0.0, -4.68, "GEO (35,786 km) • 42.4% Earth/Sat • T = 23h 56m 4s", ha="center", fontsize=6.9, fontweight="bold", color=NAVY,
             bbox=dict(boxstyle="round,pad=0.16", fc=TINT_NAVY, ec=NAVY, lw=0.8), zorder=7)
    ax1.text(3.45, 2.85, "Molniya HEO\n(e≈0.74, 12h)", ha="center", fontsize=6.7, fontweight="bold", color=BURGUNDY,
             bbox=dict(boxstyle="round,pad=0.16", fc=TINT_BURG, ec=BURGUNDY, lw=0.7), zorder=7)

    # (b) Satellite Frequency Bands (Up / Downlink)
    clean_ax(ax2, (0, 10), (0, 8.2))
    ax2.set_title("(b) Satellite Frequency Bands & Up/Down Pairs", fontsize=9.4, fontweight="bold", color=NAVY, pad=6)
    bands = [
        ("L-Band (1–2 GHz)", "GPS, Inmarsat MSS • Low rain loss", TINT_GRAY, BORDER_GRAY, 6.7),
        ("S-Band (2–4 GHz)", "Telemetry (TTC&M), Weather, S-DARS", TINT_TEAL, TEAL, 5.4),
        ("C-Band (6/4 GHz)", "6 GHz Up / 4 GHz Down • Monsoon proof", TINT_NAVY, NAVY, 4.1),
        ("X-Band (8/7 GHz)", "Military & Defense Secure Links", TINT_GRAY, SLATE, 2.8),
        ("Ku-Band (14/12 GHz)", "DTH TV, VSAT • Small dishes, Rain fade", TINT_OCHRE, OCHRE, 1.5),
        ("Ka-Band (30/20 GHz)", "High-Throughput Broadband • Severe rain", TINT_BURG, BURGUNDY, 0.2),
    ]
    for title, desc, fc, ec, y in bands:
        draw_box(ax2, 0.35, y, 9.3, 1.05, title, desc, fc=fc, ec=ec, fontsize=7.6)

    save_fig(fig, "module1", "fig_m1_orbits_and_bands.png")


# ── MODULE 2: Kepler Orbit Geometry, Look Angles & Hohmann Transfer ──────────
def gen_m2_kepler_orbit():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.3))
    fig.subplots_adjust(wspace=0.16)

    # (a) Elliptical Orbit Elements (Apogee, Perigee, Semi-major a)
    clean_ax(ax1, (-5.4, 5.4), (-3.8, 4.1))
    ax1.set_aspect("equal")
    ax1.set_title("(a) Elliptical Orbit Geometry (Kepler's 1st & 2nd Laws)", fontsize=9.2, fontweight="bold", color=NAVY, pad=6)

    # Ellipse centered at (0,0), semi-major a=4.2, semi-minor b=2.8, focal dist c = sqrt(a^2 - b^2) = 3.13 -> Earth at (+2.4) scaled visually
    a, b = 4.3, 2.6
    c = 2.5
    ell = Ellipse((0, 0), 2 * a, 2 * b, facecolor=TINT_GRAY, edgecolor=NAVY, lw=1.8, zorder=2)
    ax1.add_patch(ell)
    ax1.plot([-a, a], [0, 0], color=BORDER_GRAY, lw=1.1, ls="--", zorder=2)
    ax1.plot([0, 0], [-b, b], color=BORDER_GRAY, lw=1.0, ls=":", zorder=2)

    earth = Circle((c, 0), 0.65, facecolor=TINT_TEAL, edgecolor=TEAL, lw=1.6, zorder=4)
    ax1.add_patch(earth)
    ax1.text(c, 0, "Earth\n(Focus)", ha="center", va="center", fontsize=6.6, fontweight="bold", color=NAVY, zorder=5)

    # Perigee (+a, 0) & Apogee (-a, 0)
    ax1.scatter([a, -a], [0, 0], color=[TEAL, BURGUNDY], s=42, zorder=6)
    ax1.text(a - 0.1, 0.55, "Perigee (r_p)\nv_max", ha="center", fontsize=7.0, fontweight="bold", color=TEAL,
             bbox=dict(boxstyle="round,pad=0.14", fc="white", ec=TEAL, lw=0.7))
    ax1.text(-a + 0.15, 0.55, "Apogee (r_a)\nv_min", ha="center", fontsize=7.0, fontweight="bold", color=BURGUNDY,
             bbox=dict(boxstyle="round,pad=0.14", fc="white", ec=BURGUNDY, lw=0.7))

    # Semi-major axis brace text
    ax1.annotate("", xy=(0, -3.1), xytext=(-a, -3.1), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.1))
    ax1.text(-a / 2, -3.45, "Semi-major axis a = (r_a + r_p)/2", ha="center", fontsize=7.0, fontweight="bold", color=NAVY)
    # r_p and r_a spans
    ax1.text((c + a) / 2, -0.55, "r_p", ha="center", fontsize=7.4, fontweight="bold", color=TEAL)
    ax1.text((c - a) / 2, -0.55, "r_a = a(1+e)", ha="center", fontsize=7.2, fontweight="bold", color=BURGUNDY)
    # Equal Area wedge near Apogee vs Perigee note
    ax1.text(0, 3.35, "2nd Law: Radius vector sweeps equal areas in equal times (dA/dt = const.)",
             ha="center", fontsize=6.9, color=SLATE, style="italic")

    # (b) Hohmann Transfer (LEO Parking -> GTO Ellipse -> AKM Burn -> GEO)
    clean_ax(ax2, (-5.2, 5.2), (-4.4, 4.4))
    ax2.set_aspect("equal")
    ax2.set_title("(b) Hohmann Transfer & GEO Injection (GTO → AKM)", fontsize=9.2, fontweight="bold", color=NAVY, pad=6)

    earth2 = Circle((0, 0), 0.72, facecolor=TINT_TEAL, edgecolor=TEAL, lw=1.6, zorder=4)
    ax2.add_patch(earth2)
    ax2.text(0, 0, "Earth", ha="center", va="center", fontsize=7.0, fontweight="bold", color=NAVY, zorder=5)

    leo2 = Circle((0, 0), 1.35, facecolor="none", edgecolor=TEAL, lw=1.5, ls="--", zorder=2)
    geo2 = Circle((0, 0), 3.75, facecolor="none", edgecolor=NAVY, lw=1.8, zorder=2)
    # Transfer ellipse from r_p = +1.35 to r_a = -3.75 -> center at (-1.2, 0), a=2.55, b=2.25
    gto = Ellipse((-1.2, 0), 5.1, 4.5, facecolor="none", edgecolor=BURGUNDY, lw=1.8, ls="-.", zorder=3)
    for p in (leo2, geo2, gto):
        ax2.add_patch(p)

    ax2.scatter([1.35, -3.75], [0, 0], color=[OCHRE, BURGUNDY], s=50, zorder=6)
    ax2.text(2.55, -0.55, "Δv_1 (Perigee)\nParking → GTO", ha="center", fontsize=6.9, fontweight="bold", color=OCHRE,
             bbox=dict(boxstyle="round,pad=0.14", fc=TINT_OCHRE, ec=OCHRE, lw=0.7))
    ax2.text(-3.2, 1.55, "Δv_2 (AKM Burn\nat Apogee → GEO)", ha="center", fontsize=6.9, fontweight="bold", color=BURGUNDY,
             bbox=dict(boxstyle="round,pad=0.14", fc=TINT_BURG, ec=BURGUNDY, lw=0.7))
    ax2.text(0.0, -4.1, "GEO Circular Orbit (35,786 km, i = 0°, e = 0)", ha="center", fontsize=7.1, fontweight="bold", color=NAVY)
    ax2.text(0.0, 2.7, "GTO Elliptical Transfer", ha="center", fontsize=7.0, fontweight="bold", color=BURGUNDY)

    save_fig(fig, "module2", "fig_m2_kepler_orbit_geometry.png")


# ── MODULE 3a: Satellite Bus, Earth Station & Stabilization ──────────────────
def gen_m3_bus_aocs():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.4))
    fig.subplots_adjust(wspace=0.15)

    # (a) Satellite Subsystems & Ground Segment Link
    clean_ax(ax1, (0, 10), (0, 7.6))
    ax1.set_title("(a) Communication Satellite Bus & Earth Segment", fontsize=9.3, fontweight="bold", color=NAVY, pad=6)

    wrapper = FancyBboxPatch((0.25, 2.85), 9.5, 4.25, boxstyle="round,pad=0.04,rounding_size=0.18",
                             facecolor=TINT_NAVY, edgecolor=NAVY, lw=1.5, zorder=1)
    ax1.add_patch(wrapper)
    ax1.text(5.0, 6.75, "SPACE SEGMENT (COMMUNICATION SATELLITE)", ha="center", fontsize=7.5, fontweight="bold", color=NAVY)

    draw_box(ax1, 0.55, 5.1, 2.7, 1.25, "Power Subsystem", "Solar + NiH2 / Li-ion", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.2)
    draw_box(ax1, 3.65, 5.1, 2.7, 1.25, "AOCS", "Wheels & Thrusters", fc=TINT_TEAL, ec=TEAL, fontsize=7.2)
    draw_box(ax1, 6.75, 5.1, 2.7, 1.25, "Thermal & Bus", "MLI, Louvers, Bus", fc=TINT_GRAY, ec=SLATE, fontsize=7.2)

    draw_box(ax1, 0.55, 3.25, 4.1, 1.35, "Payload (Transponders)", "RX Ant → LNA → Mixer → TWTA → TX", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.1)
    draw_box(ax1, 5.35, 3.25, 4.1, 1.35, "TTC&M Subsystem", "Telemetry, Ranging, Commands", fc=TINT_TEAL, ec=TEAL, fontsize=7.1)

    draw_box(ax1, 0.35, 0.35, 9.3, 1.35, "GROUND SEGMENT: EARTH STATION & TTC&M HUB",
             "Baseband MUX ↔ Mod/Demod ↔ Up/Down ↔ HPA/LNA ↔ Dish",
             fc="white", ec=CHARCOAL, fontsize=7.1)

    draw_arrow(ax1, 2.6, 1.75, 2.6, 3.20, color=BURGUNDY, double=True, lw=1.5)
    ax1.text(3.85, 2.38, "6/4 or 14/12 GHz\nPayload RF", ha="center", fontsize=6.6, fontweight="bold", color=BURGUNDY)
    draw_arrow(ax1, 7.2, 1.75, 7.2, 3.20, color=TEAL, double=True, lw=1.5)
    ax1.text(8.45, 2.38, "TTC&M\nBeacon/Cmd", ha="center", fontsize=6.6, fontweight="bold", color=TEAL)

    # (b) Dual-Spin vs 3-Axis Stabilization
    clean_ax(ax2, (0, 10), (0, 7.6))
    ax2.set_title("(b) Attitude Stabilization: Dual-Spin vs. 3-Axis", fontsize=9.3, fontweight="bold", color=NAVY, pad=6)

    # Left: Dual-Spin
    draw_box(ax2, 0.35, 0.45, 4.4, 6.55, "", fc=TINT_GRAY, ec=BORDER_GRAY, lw=1.1)
    ax2.text(2.55, 6.55, "Dual-Spin (HS-376)", ha="center", fontsize=7.8, fontweight="bold", color=NAVY)
    draw_box(ax2, 1.45, 1.45, 2.2, 2.4, "Spinning Drum\n(30–100 rpm)", "Gyro stiffness", fc=TINT_OCHRE, ec=OCHRE, fontsize=7.0)
    draw_box(ax2, 1.65, 4.45, 1.8, 1.15, "De-spun Ant.", "Points at Earth", fc=TINT_TEAL, ec=TEAL, fontsize=7.0)
    draw_arrow(ax2, 2.55, 3.90, 2.55, 4.42, color=NAVY, lw=1.3)
    ax2.text(2.55, 0.85, "Simple; lower power", ha="center", fontsize=6.7, color=SLATE, style="italic")

    # Right: 3-Axis Body-Stabilized
    draw_box(ax2, 5.2, 0.45, 4.45, 6.55, "", fc=TINT_NAVY, ec=NAVY, lw=1.1)
    ax2.text(7.42, 6.55, "3-Axis Stabilized", ha="center", fontsize=7.8, fontweight="bold", color=NAVY)
    draw_box(ax2, 6.42, 2.65, 2.0, 2.0, "Central Bus\n+ Wheels", "Roll / Pitch / Yaw\nReaction Wheels", fc=TINT_BURG, ec=BURGUNDY, fontsize=6.9)
    draw_box(ax2, 5.4, 3.15, 0.9, 1.0, "Solar\nWing", "", fc=TINT_OCHRE, ec=OCHRE, fontsize=6.6)
    draw_box(ax2, 8.55, 3.15, 0.9, 1.0, "Solar\nWing", "", fc=TINT_OCHRE, ec=OCHRE, fontsize=6.6)
    draw_arrow(ax2, 7.42, 4.65, 7.42, 5.55, color=TEAL, lw=1.3)
    ax2.text(7.42, 5.82, "Sun-tracking wings (Multi-kW)", ha="center", fontsize=6.4, fontweight="bold", color=TEAL)
    ax2.text(7.42, 0.85, "High accuracy & payload power", ha="center", fontsize=6.7, color=SLATE, style="italic")

    save_fig(fig, "module3", "fig_m3_bus_ttcm_aocs.png")


# ── MODULE 3b: Transponder Architectures ─────────────────────────────────────
def gen_m3_transponders():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.6, 4.5))
    fig.subplots_adjust(hspace=0.35)

    # (a) Bent-Pipe Single-Conversion 6/4 GHz Transponder
    clean_ax(ax1, (0, 14.5), (0, 3.2))
    ax1.set_title("(a) Bent-Pipe Single-Conversion 6/4 GHz Transponder (Analog Transparent Repeater)", fontsize=9.4, fontweight="bold", color=NAVY, pad=4)
    bp_blocks = [
        (0.2, 1.15, 1.65, 1.25, "RX Ant.", "6 GHz Up", TINT_GRAY, SLATE),
        (2.2, 1.15, 1.65, 1.25, "Input BPF", "5.9–6.4 GHz", TINT_TEAL, TEAL),
        (4.2, 1.15, 1.65, 1.25, "LNA", "Low Noise", TINT_NAVY, NAVY),
        (6.2, 1.15, 1.95, 1.25, "Mixer", "-2.225 GHz", TINT_BURG, BURGUNDY),
        (8.5, 1.15, 1.65, 1.25, "Out BPF", "3.7–4.2 GHz", TINT_TEAL, TEAL),
        (10.5, 1.15, 1.85, 1.25, "TWTA / HPA", "Power Amp", TINT_OCHRE, OCHRE),
        (12.7, 1.15, 1.60, 1.25, "TX Ant.", "4 GHz Down", TINT_GRAY, SLATE),
    ]
    for i, (x, y, w, h, t, s, fc, ec) in enumerate(bp_blocks):
        draw_box(ax1, x, y, w, h, t, s, fc=fc, ec=ec, fontsize=7.5)
        if i < len(bp_blocks) - 1:
            draw_arrow(ax1, x + w + 0.02, 1.77, bp_blocks[i + 1][0] - 0.02, 1.77, color=CHARCOAL, lw=1.2)
    ax1.text(7.17, 0.42, "LO = 2.225 GHz (f_down = f_up - 2.225 GHz)", ha="center", va="center",
             fontsize=7.3, fontweight="bold", color=BURGUNDY, bbox=dict(boxstyle="round,pad=0.16", fc=TINT_BURG, ec=BURGUNDY, lw=0.7))
    draw_arrow(ax1, 7.17, 0.72, 7.17, 1.12, color=BURGUNDY, lw=1.2)

    # (b) Regenerative On-Board Processing Transponder
    clean_ax(ax2, (0, 14.5), (0, 2.7))
    ax2.set_title("(b) Regenerative On-Board Processing Transponder (Separates Uplink & Downlink Noise)", fontsize=9.4, fontweight="bold", color=NAVY, pad=4)
    reg_blocks = [
        (0.2, 0.75, 2.0, 1.25, "RX + LNA", "6/14 GHz Up", TINT_NAVY, NAVY),
        (2.6, 0.75, 2.2, 1.25, "Demodulator", "Recover Bits", TINT_TEAL, TEAL),
        (5.2, 0.75, 2.8, 1.25, "Baseband Switch", "FEC Decode/Re-encode", TINT_OCHRE, OCHRE),
        (8.4, 0.75, 2.2, 1.25, "Modulator", "Clean Carrier", TINT_TEAL, TEAL),
        (11.0, 0.75, 3.2, 1.25, "Upconv. + HPA → TX", "4/12 GHz Fresh Signal", TINT_BURG, BURGUNDY),
    ]
    for i, (x, y, w, h, t, s, fc, ec) in enumerate(reg_blocks):
        draw_box(ax2, x, y, w, h, t, s, fc=fc, ec=ec, fontsize=7.5)
        if i < len(reg_blocks) - 1:
            draw_arrow(ax2, x + w + 0.02, 1.37, reg_blocks[i + 1][0] - 0.02, 1.37, color=CHARCOAL, lw=1.2)
    ax2.text(7.25, 0.18, "Advantage: Uplink thermal noise & nonlinear distortion are NOT forwarded to downlink.", ha="center",
             fontsize=7.3, color=SLATE, style="italic")

    save_fig(fig, "module3", "fig_m3_transponder_architectures.png")


# ── MODULE 4: Eclipse, Sun Transit Outage & Doppler Shift ────────────────────
def gen_m4_eclipse_doppler():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1))
    fig.subplots_adjust(wspace=0.16)

    # (a) Solar Eclipse vs Sun Transit Outage
    clean_ax(ax1, (-1.0, 10.5), (-3.5, 4.0))
    ax1.set_title("(a) Equinox Eclipse vs. Sun Transit Outage", fontsize=9.3, fontweight="bold", color=NAVY, pad=6)

    sun = Circle((0.6, 0.2), 0.95, facecolor=TINT_OCHRE, edgecolor=OCHRE, lw=1.8, zorder=4)
    ax1.add_patch(sun)
    ax1.text(0.6, 0.2, "Sun\n(~10^4 K)", ha="center", va="center", fontsize=7.0, fontweight="bold", color=OCHRE, zorder=5)

    earth = Circle((4.5, 0.2), 0.65, facecolor=TINT_TEAL, edgecolor=TEAL, lw=1.6, zorder=4)
    ax1.add_patch(earth)
    ax1.text(4.5, 0.2, "Earth", ha="center", va="center", fontsize=7.0, fontweight="bold", color=NAVY, zorder=5)

    # Umbra shadow cone behind Earth
    shadow = Polygon([[4.5, 0.85], [9.5, 0.85], [9.5, -0.45], [4.5, -0.45]], closed=True,
                     facecolor=TINT_GRAY, edgecolor=SLATE, lw=0.9, ls="--", alpha=0.8, zorder=1)
    ax1.add_patch(shadow)
    geo_arc = Circle((4.5, 0.2), 3.3, facecolor="none", edgecolor=NAVY, lw=1.4, ls="-.", zorder=2)
    ax1.add_patch(geo_arc)

    # Sat in Eclipse (right side) & Sat in Sun Transit (left between Sun and Earth)
    ax1.scatter([7.8, 1.85], [0.2, 0.2], color=[BURGUNDY, OCHRE], s=48, zorder=6)
    ax1.text(7.9, -1.35, "1. Satellite Eclipse\n(Shadow: Mar 21 / Sep 23)\nMax ≈ 69.4 min • Batteries run",
             ha="center", fontsize=6.9, fontweight="bold", color=BURGUNDY,
             bbox=dict(boxstyle="round,pad=0.16", fc=TINT_BURG, ec=BURGUNDY, lw=0.7))
    ax1.text(2.15, 3.05, "2. Sun Transit Outage\nSun aligns behind Sat\nSolar noise blinds Earth dish",
             ha="center", fontsize=6.7, fontweight="bold", color=OCHRE,
             bbox=dict(boxstyle="round,pad=0.16", fc=TINT_OCHRE, ec=OCHRE, lw=0.7), zorder=7)
    draw_arrow(ax1, 7.8, 0.2, 7.9, -0.55, color=BURGUNDY, lw=1.0)
    draw_arrow(ax1, 1.85, 0.2, 2.1, 2.15, color=OCHRE, lw=1.0)

    # (b) Doppler Frequency Shift Curve for LEO Pass
    t = np.linspace(-6, 6, 300)
    # S-curve typical of LEO overhead pass at S-band (~2.2 GHz -> ±40 kHz)
    fd = -40.0 * t / np.sqrt(t**2 + 1.4**2)
    ax2.plot(t, fd, color=NAVY, lw=2.2, label="LEO S-Band Pass (f_c ≈ 2.2 GHz)")
    ax2.axhline(0, color=SLATE, lw=0.9, ls="--")
    ax2.axvline(0, color=TEAL, lw=1.1, ls=":")
    ax2.scatter([0], [0], color=BURGUNDY, s=45, zorder=5)
    ax2.annotate("TCA (Overhead Zenith)\nf_D = 0, |df_D/dt| max", xy=(0, 0), xytext=(1.2, 16),
                 arrowprops=dict(arrowstyle="->", color=BURGUNDY, lw=1.2), fontsize=7.4, fontweight="bold", color=BURGUNDY)
    ax2.text(-3.7, 26, "Approaching (+f_D)", ha="center", fontsize=7.5, fontweight="bold", color=TEAL)
    ax2.text(3.3, -23, "Receding (-f_D)", ha="center", fontsize=7.5, fontweight="bold", color=OCHRE)
    ax2.set_title("(b) LEO Doppler Shift S-Curve (f_D = ±(v_r/c)·f_c)", fontsize=9.3, fontweight="bold", color=NAVY, pad=6)
    ax2.set_xlabel("Time Relative to Closest Approach TCA (minutes)", fontsize=8.0, fontweight="bold")
    ax2.set_ylabel("Doppler Shift f_D (kHz)", fontsize=8.0, fontweight="bold")
    ax2.set_ylim(-48, 48)
    ax2.grid(True, linestyle=":", alpha=0.45)

    save_fig(fig, "module4", "fig_m4_eclipse_sun_outage_doppler.png")


# ── MODULE 5: Cascaded Receiver Noise Temp & Link Budget ─────────────────────
def gen_m5_link_budget_noise():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.6, 4.7))
    fig.subplots_adjust(hspace=0.36)

    # (a) Cascaded Receiver Noise Temperature Chain (2022-23 Q8 / 2023-24 Q5)
    clean_ax(ax1, (0, 14.0), (0, 3.0))
    ax1.set_title("(a) Cascaded Satellite Receiver Noise Temperature Model (Friis Noise Formula)", fontsize=9.4, fontweight="bold", color=NAVY, pad=4)

    stages = [
        (0.2, 1.0, 2.2, 1.25, "Antenna + Feeder", "T_in (T_A + T_f)", TINT_GRAY, SLATE),
        (3.1, 1.0, 2.6, 1.25, "RF LNA Stage", "Gain G_RF, Temp T_RF", TINT_TEAL, TEAL),
        (6.4, 1.0, 2.6, 1.25, "Downconv. Mixer", "Gain G_M (or Loss), T_M", TINT_BURG, BURGUNDY),
        (9.7, 1.0, 2.6, 1.25, "IF Amplifier", "Gain G_IF, Temp T_IF", TINT_NAVY, NAVY),
    ]
    for i, (x, y, w, h, t, s, fc, ec) in enumerate(stages):
        draw_box(ax1, x, y, w, h, t, s, fc=fc, ec=ec, fontsize=7.6)
        if i < len(stages) - 1:
            draw_arrow(ax1, x + w + 0.04, 1.62, stages[i + 1][0] - 0.04, 1.62, color=CHARCOAL)
    draw_arrow(ax1, 12.35, 1.62, 13.7, 1.62, color=CHARCOAL)
    ax1.text(13.1, 1.95, "To Demod", ha="center", fontsize=7.2, fontweight="bold", color=NAVY)
    ax1.text(7.0, 0.35, "T_sys = T_in + T_RF + T_M/G_RF + T_IF/(G_RF·G_M)  →  High G_RF suppresses Mixer & IF noise!",
             ha="center", va="center", fontsize=7.7, fontweight="bold", color=NAVY,
             bbox=dict(boxstyle="round,pad=0.2", fc=TINT_NAVY, ec=NAVY, lw=0.8))

    # (b) Link Budget Gains vs Losses Flow
    clean_ax(ax2, (0, 14.0), (0, 3.0))
    ax2.set_title("(b) End-to-End Satellite Link Budget Signal & C/N Computation Flow (dBW / dB)", fontsize=9.4, fontweight="bold", color=NAVY, pad=4)
    lb = [
        (0.2, 0.9, 2.3, 1.35, "TX EIRP", "P_t(dBW) + G_t(dBi)", TINT_NAVY, NAVY),
        (2.9, 0.9, 2.5, 1.35, "- Free Space Loss", "-FSL = -20log(4πd/λ)", TINT_BURG, BURGUNDY),
        (5.8, 0.9, 2.4, 1.35, "- Other Losses", "Rain, Feed, Pointing", TINT_OCHRE, OCHRE),
        (8.6, 0.9, 2.3, 1.35, "+ RX Gain G_r", "η(πD/λ)^2 (dBi)", TINT_TEAL, TEAL),
        (11.3, 0.9, 2.5, 1.35, "- k·T_s·B (dBW)", "Result = (C/N) dB", TINT_NAVY, NAVY),
    ]
    for i, (x, y, w, h, t, s, fc, ec) in enumerate(lb):
        draw_box(ax2, x, y, w, h, t, s, fc=fc, ec=ec, fontsize=7.5)
        if i < len(lb) - 1:
            draw_arrow(ax2, x + w + 0.03, 1.57, lb[i + 1][0] - 0.03, 1.57, color=CHARCOAL, lw=1.2)
    ax2.text(7.0, 0.25, "(C/N)_dB = EIRP + G_r - FSL - Losses - 10log10(k·T_sys·B)   [k = -228.6 dBW/K/Hz]",
             ha="center", fontsize=7.5, color=SLATE, style="italic")

    save_fig(fig, "module5", "fig_m5_link_budget_noise.png")


# ── MODULE 6: TDMA Frame Structure & Multiple Access Comparison ──────────────
def gen_m6_fm_tdma_cdma():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.6, 4.6))
    fig.subplots_adjust(hspace=0.40)

    # (a) TDMA Frame & Burst Structure (2022-23 Q10)
    clean_ax(ax1, (0, 14.0), (0, 3.3))
    ax1.set_title("(a) TDMA Frame & Traffic Burst Structure (Reference Burst + Guard Time + Data Bursts)", fontsize=9.3, fontweight="bold", color=NAVY, pad=4)

    # Outer Frame bar
    ax1.annotate("", xy=(13.7, 2.85), xytext=(0.3, 2.85), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.3))
    ax1.text(7.0, 3.05, "One TDMA Frame Period T_f (e.g., 2 ms)", ha="center", fontsize=7.6, fontweight="bold", color=NAVY)

    draw_box(ax1, 0.3, 1.45, 2.1, 1.15, "Ref. Burst", "Sync (No Data)", fc=TINT_BURG, ec=BURGUNDY, fontsize=7.4)
    draw_box(ax1, 2.48, 1.45, 0.65, 1.15, "G", "Guard", fc=TINT_GRAY, ec=SLATE, fontsize=7.0)
    draw_box(ax1, 3.21, 1.45, 3.3, 1.15, "Traffic Burst #1", "Preamble + User Data", fc=TINT_TEAL, ec=TEAL, fontsize=7.4)
    draw_box(ax1, 6.59, 1.45, 0.65, 1.15, "G", "Guard", fc=TINT_GRAY, ec=SLATE, fontsize=7.0)
    draw_box(ax1, 7.32, 1.45, 3.3, 1.15, "Traffic Burst #2", "Preamble + User Data", fc=TINT_TEAL, ec=TEAL, fontsize=7.4)
    ax1.text(11.15, 2.02, "• • •", ha="center", va="center", fontsize=11, fontweight="bold", color=NAVY)
    draw_box(ax1, 11.65, 1.45, 2.05, 1.15, "Burst #N", "+ Guard", fc=TINT_NAVY, ec=NAVY, fontsize=7.4)

    # Burst breakdown strip at bottom
    draw_box(ax1, 3.2, 0.2, 1.85, 0.85, "CR / BTR", "Carrier/Bit Sync", fc=TINT_OCHRE, ec=OCHRE, fontsize=6.9)
    draw_box(ax1, 5.15, 0.2, 1.65, 0.85, "UW", "Unique Word", fc=TINT_OCHRE, ec=OCHRE, fontsize=6.9)
    draw_box(ax1, 6.9, 0.2, 1.8, 0.85, "SIC / Order", "Station ID", fc=TINT_OCHRE, ec=OCHRE, fontsize=6.9)
    draw_box(ax1, 8.8, 0.2, 3.6, 0.85, "Traffic Payload Data Bits", "Digitized Voice / Data Channels", fc=TINT_NAVY, ec=NAVY, fontsize=7.0)
    draw_arrow(ax1, 4.8, 1.42, 4.8, 1.08, color=SLATE, lw=1.0, ls="--")

    # (b) FDMA vs TDMA vs CDMA comparison strips
    clean_ax(ax2, (0, 14.0), (0, 2.7))
    ax2.set_title("(b) Multiple Access Resource Partitioning: FDMA vs. TDMA vs. CDMA", fontsize=9.3, fontweight="bold", color=NAVY, pad=4)
    draw_box(ax2, 0.25, 0.35, 4.2, 1.85, "FDMA (Frequency Split)",
             "Transponder BW sliced into narrow\nsub-bands per carrier • TWTA backoff req.",
             fc=TINT_OCHRE, ec=OCHRE, fontsize=7.5)
    draw_box(ax2, 4.9, 0.35, 4.2, 1.85, "TDMA (Time Slot Split)",
             "One user uses FULL BW per burst\nZero IM distortion • Digital only",
             fc=TINT_TEAL, ec=TEAL, fontsize=7.5)
    draw_box(ax2, 9.55, 0.35, 4.2, 1.85, "CDMA (Orthogonal PN Codes)",
             "All share FULL BW & FULL Time\nSpread spectrum G_p = W/R_b • Soft cap.",
             fc=TINT_NAVY, ec=NAVY, fontsize=7.5)

    save_fig(fig, "module6", "fig_m6_fm_tdma_cdma.png")


# ── MODULE 3c: Bathtub Failure Curve & Exponential Reliability ───────────────
def gen_m3_bathtub_reliability():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.8))
    fig.subplots_adjust(wspace=0.25)

    # (a) Bathtub Failure Rate Curve lambda(t)
    t = np.linspace(0.05, 10.0, 400)
    infant = 0.85 * np.exp(-2.2 * t)
    useful = 0.14 * np.ones_like(t)
    wearout = 0.008 * np.exp(0.55 * (t - 4.0)) * (t > 4.0)
    lam = infant + useful + wearout

    ax1.axvspan(0, 1.8, color=TINT_OCHRE, alpha=0.55)
    ax1.axvspan(1.8, 7.2, color=TINT_TEAL, alpha=0.45)
    ax1.axvspan(7.2, 10.0, color=TINT_BURG, alpha=0.55)
    ax1.plot(t, lam, color=NAVY, lw=2.5, zorder=4)
    ax1.plot(t, np.ones_like(t)*0.14, color=TEAL, lw=1.2, ls="--", zorder=3)
    ax1.set_xlim(0, 10); ax1.set_ylim(0, 1.15)
    ax1.set_xticks([0.9, 4.5, 8.6])
    ax1.set_xticklabels(["Burn-In / Launch", "Useful Life (GEO 15 yr)", "End-of-Life"], fontsize=7.2)
    ax1.set_yticks([]); ax1.set_ylabel("Failure Rate λ(t)", fontsize=8.0, fontweight="bold", color=NAVY)
    ax1.set_title("(a) Bathtub Probability of Failure Curve", fontsize=9.2, fontweight="bold", color=NAVY, pad=6)
    ax1.text(0.9, 0.96, "Infant\nMortality\n(Decreasing)", ha="center", fontsize=6.9, fontweight="bold", color=OCHRE)
    ax1.text(4.5, 0.72, "Constant Failure Rate\nλ(t) = λ = const.\n(Random Failures)", ha="center", fontsize=7.2, fontweight="bold", color=TEAL,
             bbox=dict(boxstyle="round,pad=0.18", fc="white", ec=TEAL, lw=0.8))
    ax1.text(8.5, 0.96, "Wear-Out\nPhase\n(Increasing)", ha="center", fontsize=6.9, fontweight="bold", color=BURGUNDY)
    for sp in ("top", "right"): ax1.spines[sp].set_visible(False)

    # (b) Exponential Reliability R(t) = exp(-lambda*t) & Redundancy Benefit
    tt = np.linspace(0, 15, 300)
    r_single = np.exp(-0.08 * tt)
    r_parallel = 1.0 - (1.0 - r_single)**2

    ax2.plot(tt, r_parallel, color=TEAL, lw=2.4, label="Parallel Redundant: R_p = 1 - (1-R)^2")
    ax2.plot(tt, r_single, color=BURGUNDY, lw=2.4, ls="--", label="Single Unit: R(t) = exp(-λt)")
    ax2.axhline(0.5, color=SLATE, lw=0.8, ls=":")
    ax2.set_xlim(0, 15); ax2.set_ylim(0, 1.05)
    ax2.set_xlabel("Operating Time t (Years in Orbit)", fontsize=8.0, fontweight="bold", color=NAVY)
    ax2.set_ylabel("Reliability R(t)", fontsize=8.0, fontweight="bold", color=NAVY)
    ax2.set_title("(b) Exponential Decay & Redundancy Gain", fontsize=9.2, fontweight="bold", color=NAVY, pad=6)
    ax2.legend(loc="lower left", fontsize=7.1, frameon=True, facecolor="white", edgecolor=BORDER_GRAY)
    ax2.grid(True, alpha=0.25, ls="--")
    for sp in ("top", "right"): ax2.spines[sp].set_visible(False)

    save_fig(fig, "module3", "fig_m3_bathtub_reliability.png")


if __name__ == "__main__":
    gen_m1_orbits_bands()
    gen_m2_kepler_orbit()
    gen_m3_bus_aocs()
    gen_m3_transponders()
    gen_m3_bathtub_reliability()
    gen_m4_eclipse_doppler()
    gen_m5_link_budget_noise()
    gen_m6_fm_tdma_cdma()
    print("[DONE] All PE-EC701B 300-DPI diagrams generated cleanly.")
