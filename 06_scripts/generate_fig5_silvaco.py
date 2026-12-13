import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

SIM_DIR = r"C:\Users\ritga\.gemini\antigravity\scratch\ED_Project_Group_6L1_Report\silvaco_sim\ed lab sim"
OUT_DIR = r"C:\Users\ritga\.gemini\antigravity\scratch\ED_Project_Group_6L1_Report\figures"
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.titleweight": "bold",
    "axes.labelsize": 9.5,
    "axes.linewidth": 0.9,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.0,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

NAVY = "#1B3B6F"
TEAL = "#008080"
AMBER = "#D97706"
CORAL = "#C84B31"
SLATE = "#4A5568"


def load_silvaco_log(filename):
    vg, id_abs = [], []
    with open(os.path.join(SIM_DIR, filename), "r") as f:
        for line in f:
            if line.startswith("d "):
                vals = [float(x) for x in line.split()[1:]]
                vg.append(vals[0])
                id_abs.append(abs(vals[8]) * 1e9)  # nA/um
    vg = np.array(vg)
    id_nA = np.array(id_abs)
    # Forward-difference transconductance on midpoints for exact local slope
    vg_mid = 0.5 * (vg[:-1] + vg[1:])
    gm_nS = np.abs(np.diff(id_nA) / np.diff(vg))
    return vg, id_nA, vg_mid, gm_nS


vg10, id10, vm10, gm10 = load_silvaco_log("EGT_10mM_Transfer.log")
vg50, id50, vm50, gm50 = load_silvaco_log("EGT_50mM_Transfer.log")
vg100, id100, vm100, gm100 = load_silvaco_log("EGT_100mM_Transfer.log")

# ==============================================================================
# FIGURE 5: Real Silvaco Victory Device TCAD Results & Direct TCAD-vs-Lab Alignment
# ==============================================================================
fig, axes = plt.subplots(1, 3, figsize=(11.2, 3.6), constrained_layout=True)

# Panel a: Transfer Characteristics |I_D| vs V_GS at V_DS = -0.5 V
ax = axes[0]
ax.plot(vg10, id10, "o-", color=SLATE, lw=1.8, ms=4.2, label="10 mM ($\\varepsilon_{\\mathrm{eff}}=35$)")
ax.plot(vg50, id50, "s-", color=TEAL, lw=1.9, ms=4.2, label="50 mM ($\\varepsilon_{\\mathrm{eff}}=80$)")
ax.plot(vg100, id100, "^-", color=CORAL, lw=2.0, ms=4.6, label="100 mM ($\\varepsilon_{\\mathrm{eff}}=140$)")
ax.axvline(0, color="#CBD5E0", ls=":", lw=1.0)
ax.annotate("Accumulation\n($|I_D|$ max: 13.23)", xy=(-0.5, 13.23), xytext=(-0.48, 8.95),
            fontsize=7.3, color=CORAL, fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.0, connectionstyle="arc3,rad=0.12"))
ax.annotate("Depletion\n($|I_D|$ min: 7.50)", xy=(0.5, 7.50), xytext=(-0.08, 7.45),
            fontsize=7.3, color=NAVY, fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.0))
ax.set_xlabel("Gate Voltage, $V_{\\mathrm{GS}}$ (V)")
ax.set_ylabel("Drain Current, $|I_D|$ (nA $\\mu$m$^{-1}$)")
ax.set_xlim(-0.54, 0.54)
ax.set_ylim(7.0, 14.0)
ax.grid(axis="y", ls=":", alpha=0.5)
ax.legend(frameon=False, loc="upper right", fontsize=7.5)
ax.set_title("a   TCAD Transfer Curves ($V_{\\mathrm{DS}}=-0.5$ V)", loc="left", pad=8)

# Panel b: Extracted Transconductance g_m = |dI_D/dV_GS| vs V_GS
ax = axes[1]
ax.plot(vm10, gm10, "o-", color=SLATE, lw=1.8, ms=4.2, label="10 mM ($g_{m,\\max}=10.33$)")
ax.plot(vm50, gm50, "s-", color=TEAL, lw=1.9, ms=4.2, label="50 mM ($g_{m,\\max}=14.46$)")
ax.plot(vm100, gm100, "^-", color=CORAL, lw=2.0, ms=4.6, label="100 mM ($g_{m,\\max}=18.08$)")
ax.annotate("+75.0% peak $g_m$\n(10 → 100 mM)", xy=(-0.475, 18.08), xytext=(-0.22, 12.6),
            fontsize=7.5, color=CORAL, fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.1))
ax.set_xlabel("Gate Voltage, $V_{\\mathrm{GS}}$ (V)")
ax.set_ylabel("Transconductance, $g_m$ (nS $\\mu$m$^{-1}$)")
ax.set_xlim(-0.54, 0.54)
ax.set_ylim(2.0, 20.5)
ax.grid(axis="y", ls=":", alpha=0.5)
ax.legend(frameon=False, loc="upper right", fontsize=7.3)
ax.set_title("b   TCAD Transconductance Scaling", loc="left", pad=8)

# Panel c: Direct Normalized Alignment — Silvaco TCAD vs Benchtop Hydrogel Experiments
ax = axes[2]
conc = np.array([10, 50, 100])
conc_labels = ["10 mM", "50 mM", "100 mM"]

tcad_gm_norm = np.array([gm10[0], gm50[0], gm100[0]]) / gm10[0]          # 1.00, 1.40, 1.75
tcad_dId_norm = np.array([id10[0]-id10[-1], id50[0]-id50[-1], id100[0]-id100[-1]]) / (id10[0]-id10[-1])  # 1.00, 1.09, 1.15
lab_I2_norm = np.array([0.405, 0.545, 0.727]) / 0.405                     # 1.00, 1.35, 1.80
lab_G2_norm = np.array([1/4.449, 1/2.933, 1/1.925]) / (1/4.449)           # 1.00, 1.52, 2.31

ax.plot(conc, lab_G2_norm, "D:", color=AMBER, lw=1.7, ms=5.8, label="Lab Run 2 Series $G$ (2.31×)")
ax.plot(conc, lab_I2_norm, "s-", color=NAVY, lw=2.2, ms=6.5, label="Lab Run 2 Current $I$ (1.80×)")
ax.plot(conc, tcad_gm_norm, "^--", color=CORAL, lw=2.2, ms=6.8, label="TCAD Peak $g_m$ (1.75×)")
ax.plot(conc, tcad_dId_norm, "o-.", color=TEAL, lw=1.7, ms=5.8, label="TCAD $\\Delta I_D$ (1.15×)")

for x, yl, yt in zip(conc, lab_I2_norm, tcad_gm_norm):
    if x == 50:
        ax.annotate(f"{yl:.2f}×", (x, yl), textcoords="offset points", xytext=(8, -12), fontsize=7.3, color=NAVY, fontweight="bold")
        ax.annotate(f"{yt:.2f}×", (x, yt), textcoords="offset points", xytext=(-30, 7), fontsize=7.3, color=CORAL, fontweight="bold")
    elif x == 100:
        ax.annotate(f"{yl:.2f}×", (x, yl), textcoords="offset points", xytext=(-22, 7), fontsize=7.3, color=NAVY, fontweight="bold")
        ax.annotate(f"{yt:.2f}×", (x, yt), textcoords="offset points", xytext=(6, -12), fontsize=7.3, color=CORAL, fontweight="bold")

ax.set_xticks(conc)
ax.set_xticklabels(conc_labels)
ax.set_xlabel("NaCl Concentration (mM)")
ax.set_ylabel("Normalized Response ($X / X_{10\\,\\mathrm{mM}}$)")
ax.set_ylim(0.85, 2.55)
ax.grid(axis="y", ls=":", alpha=0.5)
ax.legend(frameon=False, loc="upper left", fontsize=7.2)
ax.set_title("c   TCAD vs. Lab Sensitivity Alignment", loc="left", pad=8)

fig.savefig(os.path.join(OUT_DIR, "fig5_silvaco_tcad_alignment.png"), bbox_inches="tight")
plt.close(fig)

# Also update Fig. 4b text so it reflects that Silvaco TCAD is now VERIFIED & INTEGRATED!
print("Generated Fig. 5 successfully!")
