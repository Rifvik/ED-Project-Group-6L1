# Group 6L1 — Printed Organic Transistor Sensors (Biodegradable Hydrogel-Gated EGT)

Complete project repository containing all **original course inputs & Nature-style `.docx` template, verified benchtop experimental data, Silvaco Victory Device TCAD simulation deck/logs/screenshots, 300-DPI plots, verified DOI references, and draft report** for Group 6L1 at **BITS Pilani, Dubai Campus** (Supervisor: **Prof. Nilesh Goel**).

> **For Claude / Report Authoring:** Read [`CLAUDE.md`](CLAUDE.md) and [`01_original_inputs/deliverables_email_and_rules.md`](01_original_inputs/deliverables_email_and_rules.md) first. The exact official Word template is at [`01_original_inputs/BITS_Pilani_Nature_Report_Template.docx`](01_original_inputs/BITS_Pilani_Nature_Report_Template.docx).

## Repository Structure

```text
.
├── CLAUDE.md                                   # Repo guide & strict integrity/formatting instructions for Claude
├── README.md                                   # Complete project summary & verified numbers
├── 01_original_inputs/
│   ├── BITS_Pilani_Nature_Report_Template.docx # Official Nature-style Word report template
│   ├── ED_Project_Lab_Log.pdf                  # Original benchtop measurement log PDF
│   └── deliverables_email_and_rules.md         # Deliverables email to Prof. Nilesh Goel + LMS/DOI rules
├── 02_experimental_data/
│   ├── run1_breadboard_data.csv                # Breadboard LED + 220 Ω sense resistor data
│   ├── run2_copper_tape_data.csv               # Copper-tape planar strips: L, w, t, V_R, V_gel, R_gel, σ_app
│   ├── silvaco_vs_lab_comparison.csv           # Quantitative TCAD vs. benchtop scaling comparison
│   ├── deliverables_audit.csv                  # Honest deliverable readiness audit
│   └── verified_references_with_DOIs.csv       # 10 Crossref-verified references with working DOI URLs
├── 03_silvaco_tcad/
│   ├── 6L1_1.in                                # Silvaco Victory Device input deck
│   ├── EGT_10mM_Transfer.log                   # 10 mM NaCl (ε_eff = 35) transfer log
│   ├── EGT_50mM_Transfer.log                   # 50 mM NaCl (ε_eff = 80) transfer log
│   ├── EGT_100mM_Transfer.log                  # 100 mM NaCl (ε_eff = 140) transfer log
│   ├── EGT_10mM_Structure.str                  # Structure file
│   ├── EGT_50mM_Depleted_Plus0p5V.str          # Depleted structure file
│   ├── silvaco_transfer_curves_and_gm.csv      # Parsed CSV of V_GS, |I_D|, and g_m
│   └── screenshots/                            # 6 original Victory Visual screenshots
├── 04_figures/
│   ├── fig1_architecture_setups.png            # Target EGT, breadboard circuit & Cu-tape fixture
│   ├── fig2_electrical_response.png            # Current, V_gel & R_gel across Run 1 & Run 2
│   ├── fig3_conductivity_geometry_model.png    # σ_app, A/L aspect ratio & contact-resistance model
│   ├── fig4_multimodal_deliverables.png        # Multi-observable scaling & deliverable roadmap
│   ├── fig5_silvaco_tcad_alignment.png         # Silvaco I_D–V_GS, g_m & TCAD-vs-Lab overlay
│   └── silvaco_structure_noborder.png          # Clean cropped Victory Visual 2D cross-section
├── 05_draft_reports/
│   ├── Group_6L1_Printed_Organic_Transistor_Sensors_Report_With_TCAD.docx
│   └── Group_6L1_Printed_Organic_Transistor_Sensors_Report.md
└── 06_scripts/
    ├── generate_figures.py
    ├── generate_fig5_silvaco.py
    └── verified_refs.json
```

---

## Verified Quantitative Summary

### 1. Hydrogel Formulation (Actual Lab Recipe)
- **PVA:** `9.0 wt/v%`
- **Soluble Starch:** `2.5 wt/v%` *(substituted for unavailable PVP)*
- **Sodium Borate Decahydrate (Borax):** `1.0 wt/v%` *(reversible borate–diol crosslinker; glycerol was planned in the deliverables email but not logged in the final batch)*
- **NaCl Doping:** `10 mM`, `50 mM`, `100 mM` *(human eccrine sweat salinity range)*
- **Observed Texture (Hofmeister salting-out effect):** `Soft` (10 mM) → `Bit firm` (50 mM) → `Most firm` (100 mM)

### 2. Benchtop Electrical Results (`R_ref = 220 Ω`)
| Run / Metric | 10 mM NaCl | 50 mM NaCl | 100 mM NaCl | Trend (10 → 100 mM) |
| :--- | :---: | :---: | :---: | :---: |
| **Run 1 — Breadboard `V_R` / `I`** | `50.8 mV` / `0.231 mA` | `53.6 mV` / `0.244 mA` | `69.1 mV` / `0.314 mA` | **+35.9%** (`Dim → Brightest` LED) |
| **Run 1 — `V_gel` / `R_gel`** | `2.45 V` / `10.61 kΩ` | `2.44 V` / `10.01 kΩ` | `2.42 V` / `7.71 kΩ` | **−27.3%** |
| **Run 2 — Strip `L × w × t` (cm)** | `2.5 × 1.4 × 0.3` | `1.7 × 2.0 × 0.3` | `2.3 × 2.0 × 0.2` | `A/L`: `0.168`, `0.353`, `0.174 cm` |
| **Run 2 — Cu-Tape `V_R` / `I`** | `0.089 V` / `0.405 mA` | `0.120 V` / `0.545 mA` | `0.160 V` / `0.727 mA` | **+79.5%** (`1.00× → 1.35× → 1.80×`) |
| **Run 2 — `V_gel` / Series `R_gel`** | `1.80 V` / `4.45 kΩ` | `1.60 V` / `2.93 kΩ` | `1.40 V` / `1.93 kΩ` | **−56.7%** (`G`: `2.31×`) |
| **Run 2 — Direct DMM `R_gel`** | `15.0 kΩ` | `10.0 kΩ` | `5.0 kΩ` | **−66.7%** (`3.00×` drop) |
| **Run 2 — Series `σ_app` (S/m)** | `0.134 ± 0.023` | `0.097 ± 0.017` | `0.299 ± 0.075` | **2.23×** *(50 mM dip from 2.1× `A/L`)* |
| **Run 2 — Direct `σ_app` (S/m)** | `0.040 ± 0.007` | `0.028 ± 0.005` | `0.115 ± 0.029` | **2.88×** |

### 3. Silvaco Victory Device TCAD Results (`6L1_1.in`, `V_DS = −0.5 V`, `V_GS = −0.5 to +0.5 V`)
| NaCl Regime | `ε_eff` / `C_g` | `|I_D(−0.5 V)|` | `|I_D(+0.5 V)|` | `ΔI_D` (`ON:OFF`) | Peak `g_m` (`−0.50..−0.45 V`) | Lab Run 2 `I` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **10 mM** | `35` / `0.620 μF/cm²` | `12.94 nA/μm` | `7.98 nA/μm` | `4.96` (`1.62`) | `10.33 nS/μm` (`1.00×`) | `0.405 mA` (`1.00×`) |
| **50 mM** | `80` / `1.417 μF/cm²` | `13.04 nA/μm` | `7.63 nA/μm` | `5.42` (`1.71`) | `14.46 nS/μm` (`1.40×`) | `0.545 mA` (`1.35×`) |
| **100 mM** | `140` / `2.479 μF/cm²` | `13.23 nA/μm` | `7.50 nA/μm` | `5.73` (`1.76`) | `18.08 nS/μm` (`1.75×`) | `0.727 mA` (`1.80×`) |

- **Key Physical Insights:**
  1. **TCAD-to-Lab Scaling Match:** Silvaco peak transconductance `g_m,max` (`+75.0%`, `1.00× → 1.40× → 1.75×`) tracks Run 2 lab circuit current (`+79.5%`, `1.00× → 1.35× → 1.80×`) within ~4%.
  2. **50 mM `σ_app` Dip Resolved:** Because `σ_app⁻¹ = σ_bulk⁻¹ + R_c (A/L)`, the 2.1× larger aspect ratio `A/L` of the 50 mM strip (`0.353 cm` vs. `0.168`/`0.174 cm`) amplifies fixed Cu/gel contact resistance `R_c`; subtracting `R_c ≈ 1.0–1.6 kΩ` restores a strictly monotonic intrinsic conductivity curve.
  3. **Direct DMM vs. Series `R_gel` Gap (~3×):** Low-voltage ohmmeter probing is dominated by EDL polarization and Cu oxidation, whereas `1.4–1.8 V` DC bias exceeds water/copper Faradaic thresholds (`>1.23 V`).
  4. **Why TCAD Peak `g_m` (+75%) Beats `ΔI_D` (+15.5%):** Positive-`V_GS` depletion saturates at semiconductor depletion capacitance, while negative-`V_GS` accumulation couples directly through `C_g`.
