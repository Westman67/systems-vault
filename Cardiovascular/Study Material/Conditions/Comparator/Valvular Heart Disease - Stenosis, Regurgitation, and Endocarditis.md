---
title: Valvular Heart Disease - Stenosis, Regurgitation, and Endocarditis
type: condition-comparator
system: Cardiovascular
topic: valvular heart disease and endocarditis
status: active
cssclasses:
  - study-guide
---

# Valvular Heart Disease — Stenosis, Regurgitation, and Endocarditis

[[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] · [[Cardiovascular/Study Material/Conditions/Comparator/Cardiovascular - Condition Comparators|Condition Comparators]] · [[Cardiovascular/Study Material/Conditions/Cardiovascular - Conditions Quick HY Review|Conditions Quick HY Review]] · [[Cardiovascular/Other/Study Material/Organisms/Cardiovascular - Organisms Mentioned|Organisms Mentioned]]

> [!info] How to use this note
> - Compares native stenotic/regurgitant lesions, dynamic murmur maneuvers, infective vs. sterile endocarditis vegetations, and mechanical vs. bioprosthetic valve tradeoffs across `C13`, `C28`, `C31`, `C42`, and `C43`
> - **Solid boxes and arrows reflect taught Cardiovascular material**; *not taught* flags Step 1 connective details
> - Source-backed course comparison, not clinical guidance

## 1. Native valve lesions & hemodynamic comparison

| Lesion | Etiology & pathology | Murmur timing & radiation | Dynamic maneuver & bedside pulse | PV loop / remodeling |
|---|---|---|---|---|
| **[[Cardiovascular/Study Material/Concepts/Aortic Stenosis\|Aortic Stenosis (AS)]]** | Age-related dystrophic calcification (>70 yr), premature calcification on **bicuspid aortic valve**, rheumatic fusion | **Crescendo–decrescendo systolic ejection murmur** at RUSB radiating to **carotids**; soft/delayed A2; **S4** | **`↓` with Valsalva / standing** (less preload); **`↑` with squatting**; **pulsus parvus et tardus**; narrow pulse pressure | Pressure overload → **concentric hypertrophy** (`EDPVR` steep/stiff, high LV peak systolic pressure, ↑ESV) |
| **[[Cardiovascular/Study Material/Concepts/Aortic Regurgitation\|Chronic Aortic Regurgitation (AR)]]** | Bicuspid AV (`C43`), aortic root dilation, HTN, Marfan, endocarditis, rheumatic | **Early diastolic decrescendo murmur** (LSB/RUSB); occasional Austin Flint apical diastolic rumble | **↑↑ Pulse pressure** (`160/40`), **bounding carotids**, laterally displaced PMI; **murmur `↑` with handgrip / squatting** (higher afterload) | Volume overload → **eccentric hypertrophy**, ↑EDV, wide PV loop with loss of true isovolumetric relaxation (`C43`) |
| **Acute Aortic Regurgitation** | Infective endocarditis cusp perforation, Stanford Type A aortic dissection | **Short soft early diastolic murmur** (rapid LV–aortic pressure equilibration) | Sudden **cardiogenic shock & flash pulmonary edema** without wide pulse pressure or chronic LV dilation | Steep unprepared LV compliance curve → dramatic LVEDP spike → premature mitral closure |
| **[[Cardiovascular/Study Material/Concepts/Mitral Stenosis\|Mitral Stenosis (MS)]]** | **Rheumatic heart disease** (`Aschoff bodies` / `Anitschkow` caterpillar cells, commissural "fish-mouth" fusion) | **Opening snap (OS) + low-pitched diastolic rumble** at apex; **shorter A2–OS interval = more severe** | Left lateral decubitus expiration; **loud S1** initially; **AF risk**, **hemoptysis**, **Ortner hoarseness** (LA compresses recurrent laryngeal nerve) | LA pressure overload (`PCWP >> LVEDP`); **normal LV** (underfilled) |
| **Chronic [[Cardiovascular/Study Material/Concepts/Mitral Regurgitation\|Mitral Regurgitation (MR)]]** | **Myxomatous MVP** (chordal elongation/rupture), annular dilation (DCM), papillary dysfunction | **Holosystolic blowing murmur** at apex radiating to **axilla**; **S3** in chronic volume overload | **Murmur `↑` with handgrip / squatting** (↑SVR drives more regurgitant fraction back into LA) | LA + LV **volume overload** (eccentric LVH); EF appears **supra-normal/preserved** despite low forward SV |
| **Acute Mitral Regurgitation (`C42`)** | Acute **papillary-muscle rupture** (post-inferior MI RCA) or **chordal rupture** in infective endocarditis (`S. aureus`) | Soft/early systolic murmur (rapid LA pressure rise equalizes LV–LA) or hyperdynamic shock | **Flash pulmonary edema + cardiogenic shock** + hyperdynamic normal-size LV on TTE; emergent surgery after stabilization | Small unprepared compliant-normal LA spikes giant `v` wave on PCWP |
| **Mitral Valve Prolapse (MVP)** | **Myxomatous degeneration** of leaflets/chordae; Marfan / connective tissue association | **Mid-systolic click** followed by late systolic murmur | **Valsalva / standing moves click EARLIER** (smaller LV volume lets leaflets prolapse sooner); squatting delays click | Usually benign; predisposes to chronic MR & infective endocarditis |
| **[[Cardiovascular/Study Material/Concepts/Tricuspid Regurgitation\|Tricuspid Regurgitation (TR)]]** | Pulmonary hypertension/RV dilation or **right-sided *S. aureus* IVDU endocarditis** | Holosystolic murmur at LLSB | **Carvallo sign: `↑` with inspiration**; **giant `c-v` waves** in JVP + pulsatile liver | RV/RA volume overload; septic pulmonary emboli if IVDU |

## 2. Dynamic murmur & bedside maneuver logic

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    M{"Which murmur & maneuver shift?"}
    M -->|"↓Preload (Valsalva / Standing)<br/>makes systolic murmur LOUDER"| HCM["Obstructive HCM<br/>(MVP click also moves earlier)"]
    M -->|"↓Preload makes murmur SOFTER;<br/>↑Preload (Squat/Leg raise) LOUDER"| ASMR["Most murmurs: AS, MS, MR, AR<br/>(more forward/regurgitant volume)"]
    M -->|"↑Afterload (Sustained Handgrip)"| HG{"Response?"}
    HG -->|"LOUDER"| REG["Regurgitant / VSD lesions:<br/>MR, AR, VSD (higher SVR forces<br/>backward/L→R flow)"]
    HG -->|"SOFTER"| ST["AS (lower LV-Ao gradient)<br/>& HCM (larger LV cavity relieves LVOT)"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class M,HG dec
    class HCM,ASMR,REG,ST out
```

## 3. Infective vs. non-infective vegetations & valve choice (`C28`, `C31`, `C34`, `C42`)

| Syndrome / Lesion | Pathology & location | Key organism / trigger | Clinical / lab hallmark |
|---|---|---|---|
| **Acute Infective Endocarditis** | Large, friable, **destructive vegetations on previously normal valves**; chordal/cusp perforation (`C42`) | ***Staphylococcus aureus*** (IVDU → tricuspid; severe community native valve → acute MR/AR) | High fever, new regurgitant murmur, positive blood cultures, ring abscess, septic emboli |
| **Subacute Infective Endocarditis** | Smaller destructive/healing vegetations on **previously damaged/abnormal valves** | **Viridans streptococci** (dental), ***S. gallolyticus* (*S. bovis* — check colon cancer)**, ***Enterococcus*** (GU/GI), **HACEK** (culture-negative fastidious) | Indolent fever, weight loss, **Roth spots, Janeway lesions, Osler nodes, splinter hemorrhages**, immune-complex GN |
| **NBTE (Marantic)** | Small, **sterile** fibrin-platelet thrombi **along lines of closure**; non-destructive, easily embolizes | **Hypercoagulable state / mucin-producing adenocarcinoma** | Systemic arterial emboli + **negative blood cultures** + weight loss/malignancy |
| **Libman–Sacks Endocarditis** | Sterile warty vegetations on **both upper and lower surfaces** of mitral/tricuspid leaflets | **Systemic lupus erythematosus (SLE)** / antiphospholipid | Autoimmune serologies, negative cultures |
| **Mechanical vs. Bioprosthetic (`C31`)** | Mechanical (tilting/bileaflet pyrolytic carbon) vs. porcine/bovine pericardial bioprosthesis | **Mechanical = high durability (>20 yr), lifelong [[Cardiovascular/Study Material/Drugs/Warfarin\|Warfarin]] required (NO DOACs!)**; **Bioprosthetic = no chronic anticoagulation, degenerates in ~10–15 yr** | Choose bioprosthetic if anticoagulation unsafe/pregnancy desired/older age; choose mechanical in younger patients without anticoagulation barriers |
| **SAVR vs. TAVR & TEER (`C31`)** | Surgical vs. transcatheter valve therapy | **TAVR**: calcific AS across surgical risk spectrum (percutaneous femoral); **TEER** (MitraClip): symptomatic severe MR | Balance anatomy, longevity, and surgical risk |

## 4. Related

[[Cardiovascular/Lecture/C28 Native Valvular Disease Pathology - Detailed Notes|C28 Valve Pathology]] · [[Cardiovascular/Lecture/C31 Lipids, Hypertension and Valvular Disease - Detailed Notes|C31 Valve Repair]] · [[Cardiovascular/Lecture/C42 Cardiology Case Discussion 3 - Detailed Notes|C42 Case 5 (Acute MR/IE)]] · [[Cardiovascular/Lecture/C43 Mystery Patient Case Discussion - Detailed Notes|C43 Mystery Patient (Chronic AR)]] · [[Cardiovascular/Study Material/Concepts/Aortic Stenosis|Aortic Stenosis]] · [[Cardiovascular/Study Material/Concepts/Mitral Stenosis|Mitral Stenosis]] · [[Cardiovascular/Other/Study Material/Organisms/Cardiovascular - Organisms Mentioned|Organisms Mentioned]]
