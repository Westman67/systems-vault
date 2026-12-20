---
title: From Serology Assay and Sensitivity-Specificity to Diagnostic Accuracy and EBM Interpretation
type: integration-pathway
system: Immunology
scope: IM24
status: active
cssclasses:
  - study-guide
---

# From Serology Assay and Sensitivity-Specificity to Diagnostic Accuracy and EBM Interpretation

[[Immunology/Immunology Hub|Immunology Hub]] · [[Immunology/Lecture/IM24 Serology, Immunodiagnosis Lab, and EBM Diagnostic Accuracy - Detailed Notes|IM24 — Serology, Lab 1 & EBM]] · [[Immunology/Study Material/Study Guide/Immunology - Comprehensive Study Guide|Comprehensive Study Guide]] · [[Immunology/Lecture/Immunology - Lecture Index|Lecture Index]]

## Serologic Assay Architecture (`Lab 1` / `IM24`)

| Assay Type | Direct vs. Indirect | Mechanism & Lab 1 Example | Key Clinical Limitation |
|---|---|---|---|
| **Hemagglutination (`ABO/Rh` Blood Typing)** | Direct antigen detection on RBCs (`IgM` pentamer lattice) | Mix patient RBCs with anti-A, anti-B, anti-D reagents (`O` = universal donor RBCs; `AB` = universal RBC recipient, `plasma reversed`) | Does **not** require secondary Ab for `IgM`; **RhD⁻ mothers** need `RhIG` at `28 wk` & delivery (`IM24`) |
| **Membrane Lateral-Flow Immunoassay (`RSV`)** | **Direct (`detects viral antigen`)** | Capillary wicking across immobilized capture Ab + colloidal-gold detector Ab | **Useful in acute illness** (identifies active pathogen antigen directly rather than waiting 1–2 wk for IgM/IgG) |
| **Indirect `ELISA` (`Rubella` IgG/IgM; `Lyme` Screen)** | **Indirect (`detects patient Ab`)** | Pathogen Ag coated on plate → patient serum binds → enzyme-linked anti-human IgG/IgM produces color change | **IgM** signals acute infection vs. **IgG** immunity/prior exposure; **high sensitivity, lower specificity** (false positives require blot confirmation) |
| **Line Immunoblot / Western Blot (`Lyme` Two-Tier)** | **Indirect (`confirming specific bands`)** | Electrophoretically/band-separated antigens (`B. burgdorferi`) probed with patient serum; second tier after positive/equivocal `ELISA` | **Poor sensitivity early (<2–4 wk)** before seroconversion — **NOT useful for diagnosing acute early Lyme erythema migrans** (treat clinically!) |

## EBM Diagnostic Metrics & Prevalence Traps (`ID&HD 16` + `Other 7` / `IM24`)

- **Intrinsic Test Properties (Independent of Disease Prevalence):**
  - **Sensitivity** (`TP / [TP + FN]`): **`SNOUT`** (**high sensitivity rules OUT** when negative). Raising cutoff threshold increases specificity at the expense of lowering sensitivity (and vice versa on an **ROC curve**, where **`AUC = 1.0`** is perfect and **`0.5`** is chance).
  - **Specificity** (`TN / [TN + FP]`): **`SPIN`** (**high specificity rules IN** when positive). Even **95% specificity** creates **5% false positives (`50,000 / 1,000,000` healthy screened)**.
  - **Likelihood Ratios:** **`LR+ = Sensitivity / (1 − Specificity)`** (`>10` strongly shifts probability up); **`LR− = (1 − Sensitivity) / Specificity`** (`<0.1` strongly rules out); converts **pre-test odds × LR = post-test odds**.
- **Prevalence-Dependent Predictive Values:**
  - **↑ Prevalence → ↑ `PPV` (`TP / [TP + FP]`) & ↓ `NPV` (`TN / [TN + FN]`)**; **↓ Prevalence (general screening) → ↓ `PPV` & ↑ `NPV`**. Two-tier Lyme testing has markedly lower **PPV** in a non-endemic winter population than in an endemic Lyme clinic (`IM24`).
- **Validity vs. Reliability (`IM24`):** **Validity** = accuracy (closeness to true gold-standard status); **Reliability** = reproducibility/precision measured across raters by **Cohen `Kappa` (`κ`)** correcting for chance agreement.

## Connected Notes

- [[Immunology/Lecture/IM24 Serology, Immunodiagnosis Lab, and EBM Diagnostic Accuracy - Detailed Notes|IM24 — Serology, Immunodiagnosis Lab, and EBM Diagnostic Accuracy]]
- [[Microbiology/Microbiology Hub|Microbiology Hub]] (`MB15` Spirochetes/Lyme, `MB33` Rubella/Congenital, `MB35–36` Hepatitis & HIV serology)
