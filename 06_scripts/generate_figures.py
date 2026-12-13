import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT_DIR = r"C:\Users\ritga\.gemini\antigravity\scratch\ED_Project_Group_6L1_Report\figures"
os.makedirs(OUT_DIR, exist_ok=True)

# Clean Nature-like styling
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.titleweight": "bold",
    "axes.labelsize": 9.5,
    "axes.linewidth": 0.9,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.2,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

# Colorblind-safe Nature palette
NAVY = "#1B3B6F"
TEAL = "#008080"
AMBER = "#D97706"
CORAL = "#C84B31"
SLATE = "#4A5568"
LIGHT_BG = "#F7FAFC"
HYDROGEL_FILL = "#BEE3F8"
HYDROGEL_EDGE = "#2B6CB0"
COPPER_FILL = "#DD6B20"
COPPER_EDGE = "#9C4221"
CARBON_FILL = "#2D3748"
SUBSTRATE_FILL = "#E2E8F0"

# Experimental datasets (exact from lab PDF)
conc = np.array([10, 50, 100])
conc_labels = ["10 mM", "50 mM", "100 mM"]
R_ref = 220.0  # Ohm

# Run 1: Breadboard direct/initial LED + 220 Ohm setup
VR_1 = np.array([0.0508, 0.0536, 0.0691])  # V
Vgel_1 = np.array([2.45, 2.44, 2.42])      # V
I_1 = VR_1 / R_ref * 1e3                   # mA
Rgel_1 = Vgel_1 / (VR_1 / R_ref) / 1e3     # kOhm

# Run 2: Copper-tape planar strip setup
L_cm = np.array([2.5, 1.7, 2.3])
w_cm = np.array([1.4, 2.0, 2.0])
t_cm = np.array([0.3, 0.3, 0.2])
A_cm2 = w_cm * t_cm
L_m = L_cm * 1e-2
A_m2 = A_cm2 * 1e-4

VR_2 = np.array([0.089, 0.120, 0.160])     # V
Vgel_2 = np.array([1.80, 1.60, 1.40])      # V
I_2 = VR_2 / R_ref * 1e3                   # mA
Rgel_2_series = Vgel_2 / (VR_2 / R_ref) / 1e3  # kOhm
Rgel_2_direct = np.array([15.0, 10.0, 5.0])    # kOhm

sigma_2_series = L_m / (Rgel_2_series * 1e3 * A_m2)  # S/m
sigma_2_direct = L_m / (Rgel_2_direct * 1e3 * A_m2)  # S/m

# Ruler resolution uncertainty: +/- 0.05 cm (0.5 mm) on L, w, t
dL = 0.05
dw = 0.05
dt = 0.05
rel_unc_geom = np.sqrt((dL / L_cm)**2 + (dw / w_cm)**2 + (dt / t_cm)**2)
sigma_2_series_err = sigma_2_series * rel_unc_geom
sigma_2_direct_err = sigma_2_direct * rel_unc_geom


# ==============================================================================
# FIGURE 1: Schematics (Target EGT, Breadboard Circuit, Copper-Tape Strip Fixture)
# ==============================================================================
fig = plt.figure(figsize=(11.5, 4.0))
gs = fig.add_gridspec(1, 3, width_ratios=[1.25, 1.05, 1.15], wspace=0.18)

# Panel a: Target Planar EGT Architecture
ax = fig.add_subplot(gs[0])
ax.set_xlim(0, 10.5)
ax.set_ylim(0, 7.6)
ax.axis("off")
ax.text(0.0, 7.35, "a", fontsize=12, fontweight="bold", va="top")
ax.set_title("Target Planar EGT Architecture", pad=6)

# Substrate
ax.add_patch(FancyBboxPatch((0.4, 0.7), 9.7, 1.05, boxstyle="round,pad=0.05",
                            facecolor=SUBSTRATE_FILL, edgecolor=SLATE, lw=1.0))
ax.text(5.25, 1.22, "Glass / Cellulose Substrate", ha="center", va="center", fontsize=8.0, color="#1A202C")

# Source and Drain
ax.add_patch(patches.Rectangle((0.6, 1.8), 2.35, 0.95, facecolor=COPPER_FILL, edgecolor=COPPER_EDGE, lw=1.0, zorder=3))
ax.text(1.775, 2.275, "Source\n(Cu / Ag)", ha="center", va="center", fontsize=7.2, color="white", fontweight="bold", zorder=4)

ax.add_patch(patches.Rectangle((7.55, 1.8), 2.35, 0.95, facecolor=COPPER_FILL, edgecolor=COPPER_EDGE, lw=1.0, zorder=3))
ax.text(8.725, 2.275, "Drain\n(Cu / Ag)", ha="center", va="center", fontsize=7.2, color="white", fontweight="bold", zorder=4)

# Carbon/Graphite Channel
ax.add_patch(patches.Rectangle((2.95, 1.8), 4.6, 0.72, facecolor=CARBON_FILL, edgecolor="black", lw=0.9, zorder=3))
ax.text(5.25, 2.16, "Graphite / Carbon Channel\n(Target: 5–30 kΩ)", ha="center", va="center", fontsize=6.7, color="white", zorder=4)

# Hydrogel Gate Electrolyte
ax.add_patch(FancyBboxPatch((2.1, 2.65), 6.3, 2.3, boxstyle="round,pad=0.1",
                            facecolor=HYDROGEL_FILL, edgecolor=HYDROGEL_EDGE, lw=1.2, alpha=0.92, zorder=2))
ax.text(5.25, 4.35, "PVA / Soluble Starch / Borax", ha="center", va="center", fontsize=7.8, fontweight="bold", color=NAVY, zorder=3)
ax.text(5.25, 3.78, "Hydrogel + NaCl (10–100 mM)", ha="center", va="center", fontsize=7.4, color=NAVY, zorder=3)
ax.text(5.25, 3.12, "Mobile Na⁺ / Cl⁻ EDL Coupling", ha="center", va="center", fontsize=7.0, style="italic", color="#2B6CB0", zorder=3)

# Top Gate Electrode
ax.add_patch(patches.Rectangle((3.15, 5.08), 4.2, 0.8, facecolor="#4A5568", edgecolor="black", lw=1.0, zorder=4))
ax.text(5.25, 5.48, "Top Gate Electrode\n($V_{\\mathrm{GS}}$ = −0.5 to +0.5 V)", ha="center", va="center", fontsize=7.0, color="white", fontweight="bold", zorder=5)

# Gate Bias arrow
ax.annotate("", xy=(5.25, 5.92), xytext=(5.25, 6.65), arrowprops=dict(arrowstyle="<-", color=NAVY, lw=1.3))
ax.text(5.25, 6.75, "Gate Bias", ha="center", va="bottom", fontsize=7.8, color=NAVY, fontweight="bold")
ax.text(5.25, 0.15, "Status: TCAD modeled; 3-terminal bench integration pending",
        ha="center", va="center", fontsize=6.8, color=CORAL, style="italic")


# Panel b: Breadboard Measurement Circuit
ax = fig.add_subplot(gs[1])
ax.set_xlim(0, 10.5)
ax.set_ylim(0, 7.6)
ax.axis("off")
ax.text(0.0, 7.35, "b", fontsize=12, fontweight="bold", va="top")
ax.set_title("Breadboard Test Circuit", pad=6)

# Outer loop lines
ax.plot([1.4, 1.4, 9.2, 9.2, 1.4], [1.4, 5.6, 5.6, 1.4, 1.4], color="#2D3748", lw=1.5, zorder=1)

# DC Supply on left
ax.add_patch(patches.Circle((1.4, 3.5), 0.92, facecolor="white", edgecolor=NAVY, lw=1.4, zorder=3))
ax.text(1.4, 3.72, "DC", ha="center", va="center", fontsize=8.2, fontweight="bold", color=NAVY, zorder=4)
ax.text(1.4, 3.22, "Supply", ha="center", va="center", fontsize=7.2, color=NAVY, zorder=4)
ax.text(0.62, 4.55, "+", fontsize=11, fontweight="bold", color=CORAL)
ax.text(0.62, 2.25, "−", fontsize=11, fontweight="bold", color=NAVY)

# Series LED on top
ax.add_patch(FancyBboxPatch((2.6, 5.05), 2.3, 1.1, boxstyle="round,pad=0.06",
                            facecolor="#FEF3C7", edgecolor=AMBER, lw=1.2, zorder=3))
ax.text(3.75, 5.6, "Indicator\nLED", ha="center", va="center", fontsize=7.6, fontweight="bold", color="#92400E", zorder=4)

# Hydrogel Block on top right
ax.add_patch(FancyBboxPatch((5.55, 5.0), 3.0, 1.2, boxstyle="round,pad=0.06",
                            facecolor=HYDROGEL_FILL, edgecolor=HYDROGEL_EDGE, lw=1.3, zorder=3))
ax.text(7.05, 5.6, "Hydrogel\n($R_{\\mathrm{gel}}$)", ha="center", va="center", fontsize=7.8, fontweight="bold", color=NAVY, zorder=4)

# V_gel voltmeter indicator
ax.plot([5.9, 5.9, 8.2, 8.2], [6.22, 6.65, 6.65, 6.22], color=HYDROGEL_EDGE, lw=1.0, ls="--")
ax.text(7.05, 6.72, "$V_{\\mathrm{gel}}$ (DMM)", ha="center", va="bottom", fontsize=7.6, color=HYDROGEL_EDGE, fontweight="bold")

# 220 Ohm Resistor on bottom
ax.add_patch(FancyBboxPatch((3.3, 0.9), 4.0, 1.0, boxstyle="round,pad=0.06",
                            facecolor="#EDF2F7", edgecolor=SLATE, lw=1.2, zorder=3))
ax.text(5.3, 1.4, "$R_{\\mathrm{ref}} = 220\\ \\Omega$", ha="center", va="center", fontsize=8.0, fontweight="bold", color="#1A202C", zorder=4)

# V_R voltmeter indicator
ax.plot([3.7, 3.7, 6.9, 6.9], [0.88, 0.45, 0.45, 0.88], color=TEAL, lw=1.0, ls="--")
ax.text(5.3, 0.05, "$V_R$ (DMM) → $I = V_R / 220\\ \\Omega$", ha="center", va="bottom", fontsize=7.6, color=TEAL, fontweight="bold")

# Current arrow
ax.annotate("", xy=(9.2, 2.75), xytext=(9.2, 4.25), arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.6))
ax.text(9.5, 3.5, "$I$", ha="left", va="center", fontsize=9.5, fontweight="bold", color=CORAL)


# Panel c: Planar Copper-Tape Strip Fixture (Run 2)
ax = fig.add_subplot(gs[2])
ax.set_xlim(0, 10.5)
ax.set_ylim(0, 7.6)
ax.axis("off")
ax.text(0.0, 7.35, "c", fontsize=12, fontweight="bold", va="top")
ax.set_title("Planar Copper-Tape Fixture (Run 2)", pad=6)

# Petri dish lid outline
ax.add_patch(FancyBboxPatch((0.5, 1.25), 9.4, 4.7, boxstyle="round,pad=0.2",
                            facecolor="#F8FAFC", edgecolor="#A0AEC0", lw=1.1, ls="--"))
ax.text(5.2, 5.55, "Insulating Petri Dish Lid Support", ha="center", va="center", fontsize=7.6, color=SLATE)

# Hydrogel Strip
ax.add_patch(FancyBboxPatch((1.4, 2.5), 7.6, 2.05, boxstyle="round,pad=0.05",
                            facecolor=HYDROGEL_FILL, edgecolor=HYDROGEL_EDGE, lw=1.3, zorder=2))
ax.text(5.2, 3.52, "Hydrogel Strip\n($A = w \\cdot t$)", ha="center", va="center", fontsize=7.8, fontweight="bold", color=NAVY, zorder=3)

# Copper tape wrapped at both ends
ax.add_patch(patches.Rectangle((1.15, 2.25), 1.4, 2.55, facecolor=COPPER_FILL, edgecolor=COPPER_EDGE, lw=1.2, alpha=0.94, zorder=4))
ax.text(1.85, 3.52, "Cu\nPad", ha="center", va="center", fontsize=7.6, color="white", fontweight="bold", zorder=5)

ax.add_patch(patches.Rectangle((7.85, 2.25), 1.4, 2.55, facecolor=COPPER_FILL, edgecolor=COPPER_EDGE, lw=1.2, alpha=0.94, zorder=4))
ax.text(8.55, 3.52, "Cu\nPad", ha="center", va="center", fontsize=7.6, color="white", fontweight="bold", zorder=5)

# Inner gap dimension L
ax.annotate("", xy=(2.58, 1.9), xytext=(7.82, 1.9), arrowprops=dict(arrowstyle="<->", color=CORAL, lw=1.4))
ax.text(5.2, 1.68, "Inner Gap $L$ (1.7–2.5 cm)", ha="center", va="top", fontsize=7.6, color=CORAL, fontweight="bold")

# Width dimension w
ax.annotate("", xy=(9.55, 2.5), xytext=(9.55, 4.55), arrowprops=dict(arrowstyle="<->", color=TEAL, lw=1.3))
ax.text(9.72, 3.52, "$w$", ha="left", va="center", fontsize=8.8, color=TEAL, fontweight="bold")

# Alligator clips text
ax.text(1.85, 4.92, "Clip 1", ha="center", va="bottom", fontsize=7.4, color=COPPER_EDGE, fontweight="bold")
ax.text(8.55, 4.92, "Clip 2", ha="center", va="bottom", fontsize=7.4, color=COPPER_EDGE, fontweight="bold")
ax.text(5.2, 0.55, "Thickness $t$ = 0.2–0.3 cm; flat contact prevents gel tearing",
        ha="center", va="center", fontsize=7.1, color=SLATE, style="italic")

fig.savefig(os.path.join(OUT_DIR, "fig1_architecture_setups.png"), bbox_inches="tight")
plt.close(fig)


# ==============================================================================
# FIGURE 2: Electrical Response Across NaCl Concentrations (Run 1 & Run 2)
# ==============================================================================
fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.4), constrained_layout=True)

# Panel a: Circuit Current I (mA)
ax = axes[0]
ax.plot(conc, I_1, "o--", color=SLATE, lw=1.7, ms=6.5, label="Run 1: Direct breadboard")
ax.plot(conc, I_2, "s-", color=NAVY, lw=2.0, ms=6.8, label="Run 2: Copper-tape pads")
for x, y1, y2 in zip(conc, I_1, I_2):
    ax.annotate(f"{y1:.3f}", (x, y1), textcoords="offset points", xytext=(0, -13), ha="center", fontsize=7.5, color=SLATE)
    ax.annotate(f"{y2:.3f}", (x, y2), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=7.5, color=NAVY, fontweight="bold")
ax.set_xticks(conc)
ax.set_xticklabels(conc_labels)
ax.set_xlabel("NaCl Concentration (mM)")
ax.set_ylabel("Circuit Current, $I$ (mA)")
ax.set_ylim(0.12, 0.85)
ax.grid(axis="y", ls=":", alpha=0.5)
ax.legend(frameon=False, loc="upper left")
ax.set_title("a   Circuit Current vs. Salinity", loc="left", pad=8)

# Panel b: Voltage Drop Across Hydrogel V_gel (V)
ax = axes[1]
ax.plot(conc, Vgel_1, "o--", color=SLATE, lw=1.7, ms=6.5, label="Run 1: Direct breadboard")
ax.plot(conc, Vgel_2, "s-", color=TEAL, lw=2.0, ms=6.8, label="Run 2: Copper-tape pads")
for x, y1, y2 in zip(conc, Vgel_1, Vgel_2):
    ax.annotate(f"{y1:.2f} V", (x, y1), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=7.5, color=SLATE)
    ax.annotate(f"{y2:.2f} V", (x, y2), textcoords="offset points", xytext=(0, -13), ha="center", fontsize=7.5, color=TEAL, fontweight="bold")
ax.set_xticks(conc)
ax.set_xticklabels(conc_labels)
ax.set_xlabel("NaCl Concentration (mM)")
ax.set_ylabel("Hydrogel Voltage Drop, $V_{\\mathrm{gel}}$ (V)")
ax.set_ylim(1.15, 2.75)
ax.grid(axis="y", ls=":", alpha=0.5)
ax.legend(frameon=False, loc="center right")
ax.set_title("b   Hydrogel Voltage Drop", loc="left", pad=8)

# Panel c: Hydrogel Resistance R_gel (kOhm) across all 3 measurement modalities
ax = axes[2]
ax.plot(conc, Rgel_2_direct, "^-", color=CORAL, lw=2.0, ms=7.0, label="Run 2: Direct ohmmeter")
ax.plot(conc, Rgel_1, "o--", color=SLATE, lw=1.7, ms=6.5, label="Run 1: Series $V_{\\mathrm{gel}}/I$")
ax.plot(conc, Rgel_2_series, "s-", color=NAVY, lw=2.0, ms=6.8, label="Run 2: Series $V_{\\mathrm{gel}}/I$")
for x, yd, y1, y2 in zip(conc, Rgel_2_direct, Rgel_1, Rgel_2_series):
    ax.annotate(f"{yd:.1f}", (x, yd), textcoords="offset points", xytext=(5, 5), ha="left", fontsize=7.3, color=CORAL, fontweight="bold")
    ax.annotate(f"{y1+1e-9:.2f}", (x, y1), textcoords="offset points", xytext=(0, -13 if x == 50 else 6), ha="center", fontsize=7.2, color=SLATE)
    ax.annotate(f"{y2+1e-9:.2f}", (x, y2), textcoords="offset points", xytext=(0, -13), ha="center", fontsize=7.3, color=NAVY, fontweight="bold")
ax.set_xticks(conc)
ax.set_xticklabels(conc_labels)
ax.set_xlabel("NaCl Concentration (mM)")
ax.set_ylabel("Hydrogel Resistance, $R_{\\mathrm{gel}}$ (k$\\Omega$)")
ax.set_ylim(0, 17.5)
ax.grid(axis="y", ls=":", alpha=0.5)
ax.legend(frameon=False, loc="upper right")
ax.set_title("c   Hydrogel Resistance Decay", loc="left", pad=8)

fig.savefig(os.path.join(OUT_DIR, "fig2_electrical_response.png"), bbox_inches="tight")
plt.close(fig)


# ==============================================================================
# FIGURE 3: Apparent Ionic Conductivity, Geometry Factor, & Contact Resistance Model
# ==============================================================================
fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.5), constrained_layout=True)

# Panel a: Apparent ionic conductivity with propagated ruler uncertainty
ax = axes[0]
x_pos = np.arange(len(conc))
width = 0.34
b1 = ax.bar(x_pos - width/2, sigma_2_series, width, yerr=sigma_2_series_err, capsize=3.5,
            color=NAVY, alpha=0.9, edgecolor="black", lw=0.6, label="Series $V_{\\mathrm{gel}}/I$")
b2 = ax.bar(x_pos + width/2, sigma_2_direct, width, yerr=sigma_2_direct_err, capsize=3.5,
            color=CORAL, alpha=0.88, edgecolor="black", lw=0.6, label="Direct ohmmeter")
for rect, err in zip(b1, sigma_2_series_err):
    h = rect.get_height()
    ax.text(rect.get_x() + rect.get_width()/2, h + err + 0.012, f"{h:.3f}", ha="center", va="bottom", fontsize=7.3, fontweight="bold", color=NAVY)
for rect, err in zip(b2, sigma_2_direct_err):
    h = rect.get_height()
    ax.text(rect.get_x() + rect.get_width()/2, h + err + 0.012, f"{h:.3f}", ha="center", va="bottom", fontsize=7.3, fontweight="bold", color=CORAL)
ax.set_xticks(x_pos)
ax.set_xticklabels(conc_labels)
ax.set_xlabel("NaCl Concentration")
ax.set_ylabel("Apparent Conductivity, $\\sigma_{\\mathrm{app}}$ (S m$^{-1}$)")
ax.set_ylim(0, 0.43)
ax.grid(axis="y", ls=":", alpha=0.5)
ax.legend(frameon=False, loc="upper left")
ax.set_title("a   Apparent Ionic Conductivity", loc="left", pad=8)

# Panel b: Geometric Factor A/L (cm) highlighting why 50 mM dips
ax = axes[1]
AL_cm = A_cm2 / L_cm  # cm
colors_bar = [TEAL, AMBER, TEAL]
bars = ax.bar(x_pos, AL_cm, width=0.5, color=colors_bar, alpha=0.88, edgecolor="black", lw=0.7)
for rect, Lc, Ac in zip(bars, L_cm, A_cm2):
    h = rect.get_height()
    ax.text(rect.get_x() + rect.get_width()/2, h + 0.012,
            f"{h:.3f} cm\n(L={Lc:.1f}, A={Ac:.2f})", ha="center", va="bottom", fontsize=7.0, color="#1A202C")
ax.set_xticks(x_pos)
ax.set_xticklabels(conc_labels)
ax.set_xlabel("NaCl Concentration")
ax.set_ylabel("Contact Weighting Factor, $A/L$ (cm)")
ax.set_ylim(0, 0.46)
ax.grid(axis="y", ls=":", alpha=0.5)
ax.annotate("2.1× larger $A/L$ amplifies\n$R_c$ penalty in $\\sigma_{\\mathrm{app}}$",
            xy=(1, 0.353), xytext=(1.0, 0.415), ha="center", fontsize=7.2, color="#92400E", fontweight="bold")
ax.set_title("b   Strip Aspect Ratio ($A/L$)", loc="left", pad=8)

# Panel c: Analytical Contact Resistance Sensitivity Model (Run 2 Series)
ax = axes[2]
Rc_values = [0.0, 1.0, 1.6]  # kOhm
styles = [("o-", SLATE, "$R_c = 0\\ \\mathrm{k}\\Omega$ (uncorrected)"),
          ("s--", TEAL, "$R_c = 1.0\\ \\mathrm{k}\\Omega$ (model)"),
          ("D-", NAVY, "$R_c = 1.6\\ \\mathrm{k}\\Omega$ (model)")]
for Rc, (st, col, lbl) in zip(Rc_values, styles):
    R_bulk = (Rgel_2_series - Rc) * 1e3
    sigma_corr = L_m / (R_bulk * A_m2)
    ax.plot(conc, sigma_corr, st, color=col, lw=1.8, ms=6.0, label=lbl)
ax.set_xticks(conc)
ax.set_xticklabels(conc_labels)
ax.set_xlabel("NaCl Concentration (mM)")
ax.set_ylabel("Intrinsic Bulk $\\sigma_{\\mathrm{bulk}}$ (S m$^{-1}$)")
ax.set_ylim(0, 2.15)
ax.grid(axis="y", ls=":", alpha=0.5)
ax.legend(frameon=False, loc="upper left", fontsize=7.4)
ax.text(42, 1.15, "Analytical model:\n$\\sigma_{\\mathrm{bulk}} = \\frac{L}{(R_{\\mathrm{gel}} - R_c)A}$\nrestores monotonic trend",
        fontsize=7.2, style="italic", color=SLATE, ha="center",
        bbox=dict(boxstyle="round,pad=0.25", fc="#F7FAFC", ec="#CBD5E0", lw=0.7))
ax.set_title("c   Contact-Resistance Sensitivity", loc="left", pad=8)

fig.savefig(os.path.join(OUT_DIR, "fig3_conductivity_geometry_model.png"), bbox_inches="tight")
plt.close(fig)


# ==============================================================================
# FIGURE 4: Multi-Observable Correlation & Silvaco TCAD / Bench Integration Map
# ==============================================================================
fig = plt.figure(figsize=(11.4, 3.8))
gs = fig.add_gridspec(1, 2, width_ratios=[1.05, 1.1], wspace=0.42)

# Panel a: Normalized multi-observable response vs NaCl concentration
ax = fig.add_subplot(gs[0])
norm_I2 = I_2 / I_2[0]
norm_G_series = (1.0 / Rgel_2_series) / (1.0 / Rgel_2_series[0])
norm_G_direct = (1.0 / Rgel_2_direct) / (1.0 / Rgel_2_direct[0])
qual_score = np.array([1.0, 2.0, 3.0])

ax.plot(conc, norm_G_direct, "^-", color=CORAL, lw=2.0, ms=7, label="Direct Conductance $G/G_{10\\,\\mathrm{mM}}$ (3.00×)")
ax.plot(conc, norm_G_series, "s-", color=NAVY, lw=2.0, ms=6.5, label="Series Conductance $G/G_{10\\,\\mathrm{mM}}$ (2.31×)")
ax.plot(conc, norm_I2, "o--", color=TEAL, lw=1.8, ms=6.5, label="Circuit Current $I/I_{10\\,\\mathrm{mM}}$ (1.80×)")

ax2 = ax.twinx()
ax2.spines["top"].set_visible(False)
ax2.plot(conc, qual_score, "D:", color=AMBER, lw=1.7, ms=6.5, label="Firmness & LED Rank")
ax2.set_yticks([1, 2, 3])
ax2.set_yticklabels(["Soft /\nDim", "Bit firm /\nModerate", "Most firm /\nBrightest"])
ax2.tick_params(axis="y", colors="#92400E", labelsize=7.8)
ax2.set_ylim(0.7, 3.45)

ax.set_xticks(conc)
ax.set_xticklabels(conc_labels)
ax.set_xlabel("NaCl Concentration (mM)")
ax.set_ylabel("Normalized Enhancement ($X / X_{10\\,\\mathrm{mM}}$)")
ax.set_ylim(0.7, 3.45)
ax.grid(axis="y", ls=":", alpha=0.5)
lines1, labels1 = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax.legend(lines1 + lines2, labels1 + labels2, frameon=False, loc="upper left", fontsize=7.4)
ax.set_title("a   Coupled Electrical, Optical & Mechanical Scaling", loc="left", pad=8)

# Panel b: Benchmark Workflow / TCAD-to-Experiment Deliverable Integration Map
ax = fig.add_subplot(gs[1])
ax.set_xlim(0, 10.2)
ax.set_ylim(0, 7.6)
ax.axis("off")
ax.set_title("b   Experiment-to-TCAD Deliverable Alignment", loc="left", pad=8)

boxes = [
    (0.3, 5.45, 9.6, 1.6, "#E6FFFA", TEAL, "Deliverable 1 — Solid-State Hydrogel Gate [MET*]",
     "PVA (9%) + Soluble Starch (2.5%) + Borax (1%) + NaCl (10 / 50 / 100 mM)\nPeelable strips; Hofmeister stiffening (Soft → Bit firm → Most firm)"),
    (0.3, 3.3, 9.6, 1.6, "#FEF3C7", AMBER, "Deliverable 2 — Planar EGT Fixture [PARTIAL]",
     "Completed: 2-terminal planar Cu-tape test fixture on Petri lid\nPending: Graphite/carbon channel (5–30 kΩ) + 3-terminal gate lamination"),
    (0.3, 1.15, 9.6, 1.6, "#EBF8FF", NAVY, "Deliverable 3 — Electrical & Salinity Sensitivity [VERIFIED*]",
     "Bench: $I\\uparrow$ (0.405→0.727 mA, 1.80×), $R_{\\mathrm{gel}}\\downarrow$ (15→5 kΩ), LED$\\uparrow$\nTCAD: Silvaco ±0.5 V $I_D$–$V_{\\mathrm{GS}}$ & $g_{m,\\max}$ (10.3→18.1 nS/μm, 1.75×)"),
]

for x, y, w, h, fc, ec, title_txt, body_txt in boxes:
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1",
                                facecolor=fc, edgecolor=ec, lw=1.3))
    ax.text(x + 0.25, y + h - 0.38, title_txt, ha="left", va="center", fontsize=7.9, fontweight="bold", color="#1A202C")
    ax.text(x + 0.25, y + 0.54, body_txt, ha="left", va="center", fontsize=7.2, color="#2D3748", linespacing=1.38)

# Downward connectors
for y_top, y_bot in [(5.4, 4.96), (3.25, 2.81)]:
    ax.annotate("", xy=(5.1, y_bot), xytext=(5.1, y_top), arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.4))

ax.text(5.1, 0.35, "*Substituted soluble starch for PVP and borax crosslinker in place of glycerol plasticizer.",
        ha="center", va="center", fontsize=6.8, style="italic", color=SLATE)

fig.savefig(os.path.join(OUT_DIR, "fig4_multimodal_deliverables.png"), bbox_inches="tight")
plt.close(fig)

print("All 4 figures generated successfully in:", OUT_DIR)
for fn in sorted(os.listdir(OUT_DIR)):
    p = os.path.join(OUT_DIR, fn)
    print(f" - {fn}: {os.path.getsize(p)/1024:.1f} KB")
