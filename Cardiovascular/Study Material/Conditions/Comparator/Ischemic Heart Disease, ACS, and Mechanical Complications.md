---
title: Ischemic Heart Disease, ACS, and Mechanical Complications
type: condition-comparator
system: Cardiovascular
topic: ischemic heart disease and acute coronary syndromes
status: active
cssclasses:
  - study-guide
---

# Ischemic Heart Disease, ACS, and Mechanical Complications

[[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] · [[Cardiovascular/Study Material/Conditions/Comparator/Cardiovascular - Condition Comparators|Condition Comparators]] · [[Cardiovascular/Study Material/Conditions/Cardiovascular - Conditions Quick HY Review|Conditions Quick HY Review]] · [[Cardiovascular/Study Material/Integration/Ischemic Heart Disease - Supply Demand to Reperfusion|Ischemic Heart Disease Integration]]

> [!info] How to use this note
> - Contrasts chronic coronary syndromes, UA/NSTEMI/STEMI pathways (`C12`, `C17`, `C27`, `C34`), MI histologic evolution, post-MI mechanical complications, and PCI vs. CABG revascularization (`C17`, `C37`)
> - Source-backed course comparisons, not clinical guidance

## 1. Coronary & ischemic syndromes compared

| Syndrome | Plaque & vascular mechanism | Symptoms, ECG & troponin | Primary diagnostic / management rule |
|---|---|---|---|
| **Stable Angina** | Fixed **≥70%** luminal stenosis (`≥50%` left main); **thick fibrous cap, few inflammatory cells** | Substernal demand chest pressure (>2–5 min) provoked by exertion/cold, **relieved by rest/NTG**; transient ST depression; **normal troponin** | Demand-blunting therapy (**[[Cardiovascular/Study Material/Drugs/Beta Blockers\|β-blocker]] first-line**, SL/long-acting nitrates, CCB, high-intensity statin, aspirin); CABG for **left main / 3-vessel / proximal LAD + DM (`LIMA → LAD`)** (`C17`, `C37`) |
| **Vasospastic (Prinzmetal) Angina** | Focal **coronary smooth-muscle vasospasm** (often near minor plaque; smoking/cocaine trigger) | **Rest angina** (often nocturnal/early morning), **transient ST elevation**, normal or minimally elevated troponin | **CCBs (first-line) + long-acting [[Cardiovascular/Study Material/Drugs/Organic Nitrates\|nitrates]]**; **avoid nonselective β-blockers** (unopposed α1 vasoconstriction) |
| **Unstable Angina (UA)** | **Vulnerable plaque** disruption (**thin fibrous cap, large lipid core, macrophages/MMPs**) + non-occlusive platelet thrombus | Rest, new-onset, or crescendo chest pain; transient ST depression/T-wave inversion; **serial troponins negative** | Dual antiplatelet therapy + anticoagulation (heparin) + ischemia-guided vs. early invasive angiography |
| **NSTEMI** | Partial/subendocardial coronary occlusion causing **subendocardial necrosis** (most vulnerable to ↓perfusion) | Prolonged ischemic pain, ST depression / T-wave inversion; **positive cardiac troponin (rise/fall)** | **Early invasive angiography (`<24–72 h`)** if high risk; DAPT + UFH/enoxaparin + statin + β-blocker (**NO fibrinolytics — harmful/ineffective**) |
| **STEMI** | Complete acute plaque rupture + occlusive thrombus → **transmural ischemia & necrosis** | Persistent crushing pain, **territorial ST elevation** (or **new LBBB / Sgarbossa**), hyperacute T waves → **Q waves**; **positive troponin** | **Emergent primary PCI** (`door-to-balloon ≤90 min` or ≤120 min transfer); give **fibrinolytics (`alteplase/tenecteplase`)** only if PCI delayed >120 min and no bleeding contraindication |
| **SCAD (Spontaneous Coronary Dissection)** | Non-atherosclerotic **intimal tear / intramural hematoma** compressing coronary lumen (young/middle-aged women, fibromuscular dysplasia, peripartum) | Mimics STEMI/NSTEMI without atherosclerosis risk factors | Angiography ± conservative medical healing when stable (`C17`) |

## 2. ECG localization & coronary arterial supply

| STEMI leads | Myocardial wall | Culprit artery & special hazard |
|---|---|---|
| **V1–V2** | Septal | **Proximal LAD** → bundle-branch block / VSD |
| **V3–V4 (V1–V4)** | Anterior | **LAD** → pump failure, LV aneurysm, free-wall rupture |
| **I, aVL, V5–V6** | Lateral / high lateral | **LCx** (or diagonal branch of LAD) |
| **II, III, aVF** | Inferior | **RCA (~85% right-dominant)** → **AV block** (`C40`), **RV infarction** (V4R ST↑ → preload-sensitive, avoid nitrates!), **posteromedial papillary muscle rupture** |
| **V7–V9 (V1–V3 tall R + ST↓)** | Posterior | **LCx or RCA posterior descending** |

## 3. Myocardial infarction histologic timeline & mechanical complications (`C12`, `C34`)

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart LR
    T0["0–4 h: Reversible → irreversible injury<br/>Wavy fibers at border<br/>Risk: Ventricular fibrillation"]
    T1["4–24 h: Early coagulative necrosis<br/>Hypereosinophilic myocytes + edema<br/>Risk: Arrhythmia"]
    T2["1–3 days: Neutrophil peak<br/>Loss of nuclei/striations<br/>Risk: Fibrinous Pericarditis"]
    T3["3–7 days: Macrophage phagocytosis<br/>Soft yellow myocardium (weakest)<br/>Risk: Free-wall Rupture, VSD, Papillary Rupture"]
    T4["1–2 wk → >2 mo: Granulation tissue<br/>Type III → Type I collagen scar<br/>Risk: Dressler syndrome, True LV Aneurysm"]
    T0 --> T1 --> T2 --> T3 --> T4
    classDef st fill:#f3f4f6,stroke:#4b5563,color:#111827,stroke-width:1.5px
    class T0,T1,T2,T3,T4 st
```

| Post-MI complication | Peak window | Mechanism & bedside clue | Key diagnostic step |
|---|---|---|---|
| **Sudden cardiac death (VF)** | **0–24 h** | Reentrant electrical instability around ischemic zone | Immediate defibrillation / ACLS; chronic β-blocker lowers mortality |
| **Post-MI Fibrinous Pericarditis** | **1–3 days** | Epicardial inflammation overlying transmural infarct | Pleuritic pain + **pericardial friction rub**; treat symptoms without systemic steroids/heavy NSAIDs when healing |
| **LV Free-Wall Rupture** | **3–7 days** (up to 14 d) | Macrophage-softened necrotic wall tears into pericardium | Sudden PEA/shock, **hemopericardium + cardiac tamponade** (`C38`) |
| **Interventricular Septal Rupture (VSD)** | **3–7 days** | Septal macrophage softening creates L→R shunt | New **harsh holosystolic murmur at LLSB + thrill** + acute RV/biventricular failure |
| **Papillary Muscle Rupture → Acute MR** | **3–7 days** | **Posteromedial papillary muscle** (single blood supply from **PDA/RCA**, unlike dual-supplied anterolateral) | Sudden dyspnea, **flash pulmonary edema**, new apical systolic murmur + huge PCWP `v` wave |
| **True vs. False LV Aneurysm** | **>2 wk – months** | **True aneurysm**: outward bulging of **thin scarred full wall** (anterior apex) vs. **Pseudoaneurysm**: contained rupture by pericardium alone (high rupture risk) | True: persistent ST↑, mural thrombus/stroke risk; Pseudo: emergent surgery |
| **Dressler Syndrome** | **Weeks – months** | Autoimmune pericarditis against exposed myocardial neoantigens | Fever, pleuritic pain, ↑ESR/CRP, pericardial effusion → **NSAIDs + colchicine** |

## 4. Related

[[Cardiovascular/Lecture/C12 Cardiovascular Pathology 1 - Heart Failure, Atherosclerosis and MI - Detailed Notes|C12 MI Pathology]] · [[Cardiovascular/Lecture/C17 Ischemia and Coronary Artery Disease - Detailed Notes|C17 Ischemia & CAD]] · [[Cardiovascular/Lecture/C27 Cardiology Case Discussion 1 - Detailed Notes|C27 Case 1 (STEMI/HFrEF)]] · [[Cardiovascular/Lecture/C34 Cardiovascular Pathology Case-Based Correlation Exercise - Detailed Notes|C34 Case Exercise]] · [[Cardiovascular/Study Material/Concepts/Vulnerable Plaque|Vulnerable Plaque]] · [[Cardiovascular/Study Material/Concepts/Complications of Myocardial Infarction|MI Complications]]
