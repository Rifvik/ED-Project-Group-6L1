# CLAUDE.md — Context & Instructions for Report Generation (Group 6L1)

This repository contains **all verified project files, raw measurements, Silvaco Victory Device TCAD simulations, original course template, figures, and Crossref-verified references** for **Group 6L1 (Printed Organic Transistor Sensors)** at BITS Pilani, Dubai Campus (Supervisor: Prof. Nilesh Goel).

## Where Everything Lives
- **Exact Word Report Template:** `01_original_inputs/BITS_Pilani_Nature_Report_Template.docx`
- **Professor Rules & Deliverables Email:** `01_original_inputs/deliverables_email_and_rules.md`
- **Original Lab Log PDF:** `01_original_inputs/ED_Project_Lab_Log.pdf`
- **Clean Experimental CSVs:** `02_experimental_data/` (`run1_breadboard_data.csv`, `run2_copper_tape_data.csv`, `silvaco_vs_lab_comparison.csv`, `deliverables_audit.csv`, `verified_references_with_DOIs.csv`)
- **Silvaco Victory Device Files:** `03_silvaco_tcad/` (`6L1_1.in`, `EGT_10mM/50mM/100mM_Transfer.log`, `.str` files, parsed `silvaco_transfer_curves_and_gm.csv`, and 6 Victory Visual screenshots in `screenshots/`)
- **300-DPI Figures:** `04_figures/` (`fig1` through `fig5` + cropped `silvaco_structure_noborder.png`)
- **Reference Draft Report:** `05_draft_reports/` (both `.docx` and `.md`)
- **Plotting Scripts & Crossref Metadata:** `06_scripts/`

## Strict Integrity & Formatting Rules
1. **Never fabricate data.** All benchtop readings, dimensions, and Silvaco transfer values must come strictly from `02_experimental_data/` and `03_silvaco_tcad/`.
2. **Template compliance:** A4 page size, 12-pt Times New Roman, 1-inch margins, 1.15 line spacing, Nature-style sections (~2,500–3,000 words main text), remove student submission checklist before final export.
3. **Hyperlinks:** Every reference in References MUST include its verified clickable DOI URL (`https://doi.org/...` — 10 verified DOIs provided in `02_experimental_data/verified_references_with_DOIs.csv`). Include working supplementary link slots in Supplementary Information.
4. **Transparent Deliverable Audit:** Document accurately that (a) soluble starch (2.5 wt/v%) substituted for unavailable PVP and borax (1 wt/v%) was used without logged glycerol; (b) 2-terminal copper-tape planar strip testing was completed while full 3-terminal graphite-channel lamination remains pending; (c) benchtop salinity transduction and Silvaco Victory Device ±0.5 V `I_D–V_GS` / `g_m` sweeps are verified and quantitatively aligned (`g_m,max` +75.0% vs. Run 2 current +79.5%).
