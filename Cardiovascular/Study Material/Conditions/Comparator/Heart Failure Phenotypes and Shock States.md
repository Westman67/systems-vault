---
title: Heart Failure Phenotypes and Shock States
type: condition-comparator
system: Cardiovascular
topic: heart failure phenotypes and hemodynamic shock
status: active
cssclasses:
  - study-guide
---

# Heart Failure Phenotypes and Shock States

[[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] · [[Cardiovascular/Study Material/Conditions/Comparator/Cardiovascular - Condition Comparators|Condition Comparators]] · [[Cardiovascular/Study Material/Conditions/Cardiovascular - Conditions Quick HY Review|Conditions Quick HY Review]] · [[Cardiovascular/Study Material/Integration/Heart Failure - From Hemodynamics to Drug Targets|Heart Failure Integration]] · [[Cardiovascular/Study Material/Drugs/Cardiovascular - Drug Comparator|Drug Comparator]]

> [!info] How to use this note
> - Contrasts HFrEF vs. HFpEF, ACC/AHA `A–D` vs. NYHA `I–IV`, Guyton cardiac/vascular curve mechanics (`C4`), Swan–Ganz RHC hemodynamics (`C15`, `C24`), and the four shock classes (`C15`, `C38`)
> - Source-backed course comparisons across `C4`, `C12`, `C15`, `C22`, `C24`, `C37`, and `C38`, not clinical guidance

## 1. Heart failure phenotypes & staging (`C12`, `C15`, `C22`, `C24`)

| Dimension | HFrEF (Systolic Dysfunction) | HFpEF (Diastolic Dysfunction) | High-Output Heart Failure |
|---|---|---|---|
| **EF & PV loop** | **LVEF `≤40%`** (`41–49%` = HFmrEF); **downward/rightward `ESPVR` shift** (↓contractility, ↑↑ESV & ↑EDV) | **LVEF `≥50%`** with symptomatic congestion; **upward/steep `EDPVR` shift** (impaired relaxation/stiffness → ↑EDP at normal/low EDV) | High cardiac output fails to match supranormal peripheral demand or AV shunting (`EF` normal/high) |
| **Remodeling & causes** | **Eccentric hypertrophy** (sarcomeres added **in series**); **CAD/prior MI**, DCM (alcohol, doxorubicin, myocarditis, genetic `TTN`), chronic AR/MR | **Concentric hypertrophy** (sarcomeres added **in parallel**); **longstanding HTN**, **AS**, aging, obesity/DM, HCM, **amyloidosis/restrictive** | Severe anemia, **hyperthyroidism**, **AV fistula**, Paget bone disease, **wet beriberi (thiamine)**, sepsis |
| **Bedside & exam** | **`S3` gallop** (rapid filling into dilated LV), laterally displaced PMI | **`S4` gallop** (atrial kick into stiff noncompliant LV), sustained PMI | Bounding pulses, wide pulse pressure, warm extremities (initially), venous congestion |
| **Key therapy rule (`C22`, `C24`)** | **4 Mortality Pillars (GDMT):** **ARNI (or ACEI/ARB) + Evidence-based β-blocker + MRA + SGLT2i**; add **loops** only for congestion; **ICD (`EF ≤35%`) / CRT (`LBBB QRS ≥150 ms`)** | **SGLT2 inhibitor** + diuretics (`loops`) for congestion + aggressive **BP, AF, obesity & ischemia control** | **Treat the underlying high-output driver** (avoid routine arterial vasodilators that worsen hypotension) |

- **ACC/AHA Stages (`A–D`) vs. NYHA Classes (`I–IV`):** **ACC/AHA** is unidirectional structural progression (**A** at risk, **B** structural/pre-HF, **C** clinical HF symptoms, **D** refractory/advanced needing mechanical support/transplant); **NYHA** (`I` no limitation → `IV` symptoms at rest) fluctuates dynamically with treatment.
- **Forrester / Stevenson clinical congestion–perfusion quadrants:** **"Warm & dry"** (compensated) → **"Warm & wet"** (congestion predominates → IV loop diuretics/vasodilators) → **"Cold & wet"** (low CI + high PCWP → inotropes ± mechanical support + diuresis) → **"Cold & dry"** (low CI + low/normal PCWP → cautious preload challenge before pressors).

## 2. Hemodynamic shock profiles (Swan–Ganz / RHC, `C15`, `C37`, `C38`)

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    S{"Hypotension + end-organ hypoperfusion<br/>(↑lactate, oliguria, altered mentation)"}
    S -->|"Cold extremities, ↑SVR"| C1{"Check PCWP & RA"}
    C1 -->|"↓RA, ↓PCWP, ↓CO"| HYPO["Hypovolemic Shock<br/>Hemorrhage / dehydration → Fluid/blood"]
    C1 -->|"↑RA, ↑↑PCWP, ↓↓CO"| CARD["Cardiogenic Shock<br/>Massive MI, acute MR/VSD, decompensated HFrEF<br/>Inotropes / IABP / revascularize"]
    C1 -->|"↑↑RA, ↓/normal PCWP (or equalized), ↓↓CO"| OBST["Obstructive Shock<br/>Tamponade (equalized), massive PE (↑PVR),<br/>tension pneumothorax → Relieve obstruction"]
    S -->|"Warm initially, ↓↓SVR, ↑CO (early)"| DIST["Distributive Shock<br/>Sepsis / anaphylaxis / neurogenic (↓HR in neurogenic!)<br/>Fluids + Norepinephrine / source control"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class S,C1 dec
    class HYPO,CARD,OBST,DIST out
```

| Shock / State | Preload (`RA` / `PCWP`) | Pump (`CO` / `CI`) | Afterload (`SVR`) | Mixed venous O₂ (`SvO2`) | Classic scenario |
|---|---|---|---|---|---|
| **Hypovolemic** | **↓ RA, ↓ PCWP** | **↓** | **↑↑** (compensatory) | **↓** (↑extraction) | GI bleed, trauma hemorrhage, severe burns/dehydration |
| **Cardiogenic** (`SCAI A–E`) | **↑ RA, ↑↑ PCWP** | **↓↓** (`CI <2.2`) | **↑↑** | **↓↓** | Anterior STEMI (>40% LV), acute MR/VSD, end-stage HFrEF |
| **Obstructive — Tamponade** | **↑↑ RA ≈ RV diastolic ≈ PCWP** (equalization) | **↓↓** | **↑↑** | **↓↓** | Rapid pericardial effusion (`C38`), free-wall rupture; **pulsus paradoxus** |
| **Obstructive — Massive PE** | **↑↑ RA, ↑ RV, ↓/normal PCWP** | **↓↓** | **↑↑ SVR & ↑↑ PVR** | **↓↓** | Sudden hypoxia + tachycardia + RV strain after DVT (`Pulmonary P26`) |
| **Distributive — Septic** | **↓ / normal** | **↑ (early) / ↓ (late)** | **↓↓** | **↑** (impaired extraction/shunting) | Warm skin early, wide pulse pressure, bacteremia |
| **Distributive — Neurogenic** | **↓** (venous pooling) | **↓** | **↓↓** | **↓** | High spinal cord injury → hypotension **+ paradoxical bradycardia** |

## 3. Guyton cardiac & vascular function shifts (`C4`)

| Physiologic intervention | Cardiac function curve | Vascular return curve | Steady-state `CO` & `RAP` |
|---|---|---|---|
| **↑ Contractility** (sympathetic / inotrope) | Shifts **up/left** | Unchanged | **↑ CO, ↓ RAP** |
| **Volume infusion / venoconstriction** | Unchanged | Shifts **right/up (`↑MSFP`)** | **↑ CO, ↑ RAP** |
| **↑ Arterial resistance (`↑TPR`) alone** | Shifts **down/right** (higher afterload) | Slight ↓ slope / unchanged MSFP | **↓ CO, ↑ RAP** |
| **AV fistula / Exercise hyperemia (`↓TPR`)** | Shifts **up** (sympathetic + lower afterload) | Steeper venous slope (**↓ RVR**) + ↑MSFP | **↑↑ CO**, RAP minimal change |

## 4. Related

[[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4 Cardiac Output & Guyton]] · [[Cardiovascular/Lecture/C15 Heart Failure Introduction and Pathophysiology - Detailed Notes|C15 HF Pathophysiology & Shock]] · [[Cardiovascular/Lecture/C22 Pharmacologic Treatment of Heart Failure - Detailed Notes|C22 HF Pharm]] · [[Cardiovascular/Lecture/C24 Heart Failure Management - Detailed Notes|C24 HF Management]] · [[Cardiovascular/Study Material/Concepts/Cardiogenic Shock|Cardiogenic Shock]] · [[Cardiovascular/Study Material/Concepts/Right Heart Catheterization|Right Heart Catheterization]]
