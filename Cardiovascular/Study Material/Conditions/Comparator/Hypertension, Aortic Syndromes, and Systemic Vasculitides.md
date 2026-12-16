---
title: Hypertension, Aortic Syndromes, and Systemic Vasculitides
type: condition-comparator
system: Cardiovascular
topic: hypertension aortic disease and vasculitis
status: active
cssclasses:
  - study-guide
---

# Hypertension, Aortic Syndromes, and Systemic Vasculitides

[[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] · [[Cardiovascular/Study Material/Conditions/Comparator/Cardiovascular - Condition Comparators|Condition Comparators]] · [[Cardiovascular/Study Material/Conditions/Cardiovascular - Conditions Quick HY Review|Conditions Quick HY Review]] · [[Cardiovascular/Study Material/Integration/Hypertension - Measurement to Mechanism and Drug Selection|HTN Integration]] · [[Cardiovascular/Study Material/Integration/Vasculitis - Vessel Size to Diagnosis and Treatment|Vasculitis Integration]]

> [!info] How to use this note
> - Unifies primary/secondary/emergency hypertension (`C25`, `C26`, `C31`, `C35`, `C41`), arteriolosclerosis and aneurysms/aortic dissection (`C14`, `C33`, `C37`), and large/medium/small-vessel vasculitides (`C33`)
> - Source-backed course comparisons, not clinical guidance

## 1. Hypertension patterns, targets & secondary clues (`C31`, `C35`, `C41`)

| Phenotype / Cause | Diagnostic clue & confirmatory test | First-line / key principle |
|---|---|---|
| **Primary HTN (`~90–95%`)** | Elevated properly measured clinic BP confirmed out of office (`ABPM/HBPM`); **`<130/80 mmHg`** treatment threshold/target in `C31`/`C41` framework | Lifestyle (**DASH diet, ↓Na⁺, exercise, wt loss**) + **Thiazide / ACEI or ARB / DHP CCB** (never ACEI+ARB together) |
| **White-Coat vs. Masked HTN (`C35`)** | **White-coat**: ↑office BP, normal ABPM/HBPM; **Masked**: normal office BP, ↑ABPM/HBPM (higher CVD risk than white-coat); **non-dipper**: loss of normal 10–20% nocturnal BP drop | Screen **nocturnal non-dipping** & **masked HTN** with **24-hour ambulatory BP (`ABPM`)** |
| **Hypertensive Urgency vs. Emergency (`C31`)** | Markedly ↑BP (`>180/120`): **Urgency = NO acute end-organ damage** (oral meds over 24–48 h; avoid sudden drop!); **Emergency = encephalopathy, ACS, pulmonary edema, AKI, aortic dissection** | Emergency: **IV nicardipine/clevidipine or labetalol/esmolol** controlled lowering (`≤20–25%` MAP in 1st hour, EXCEPT dissection lower rapidly SBP <120!) |
| **Primary Aldosteronism** | Resistant HTN + unprovoked **↓K⁺**, metabolic alkalosis; **↑aldosterone / ↓renin** (`ARR >20–30`) | Adrenal CT → surgery (adenoma) or **spironolactone/eplerenone** (bilateral hyperplasia) |
| **Renovascular HTN (Atherosclerosis vs. FMD)** | **Elderly smoker**: proximal ostial atherosclerosis; **Young woman (20–40)**: **fibromuscular dysplasia ("string of beads")**; abdominal bruit, **AKI after starting ACEI/ARB** (bilateral RAS) | Duplex US / CTA; medical therapy ± angioplasty (FMD responds well) |
| **Pheochromocytoma** | Episodic triad: **headache, diaphoresis, palpitations** + paroxysmal HTN; ↑plasma/urine **metanephrines** | **α-blocker (phenoxybenzamine) FIRST** before β-blocker (`unopposed α` crisis trap!) → resection |
| **Coarctation / OSA** | **Coarctation**: upper-extremity HTN + ↓femoral pulses + rib notching; **OSA**: obesity, snoring, daytime sleepiness | Coarctation repair; OSA **CPAP + weight loss** |

## 2. Arteriolosclerosis, aortic aneurysms & acute dissection (`C14`, `C33`, `C37`)

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    D{"Acute tearing/ripping chest pain radiating to back<br/>± pulse deficit or wide mediastinum"}
    D -->|"CTA confirms intimal flap<br/>IMMEDIATE Anti-Impulse FIRST!"| TX["1. IV Beta-Blocker FIRST (esmolol / labetalol)<br/>target HR <60, reduce dP/dt<br/>2. THEN add IV Nicardipine/Nitroprusside if SBP >120"]
    TX -->|"Stanford Type A<br/>(involves Ascending Aorta)"| SURG["EMERGENT CARDIAC SURGERY<br/>Risk: tamponade, acute AR, coronary occlusion"]
    TX -->|"Stanford Type B<br/>(distal to Left Subclavian)"| MED["Medical BP/HR control<br/>TEVAR if malperfusion, rupture, or refractory"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef act fill:#fde8e8,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class D dec
    class TX,SURG act
    class MED out
```

| Condition | Pathology & key risk factors | Clinical hallmark & management rule |
|---|---|---|
| **Hyaline vs. Hyperplastic Arteriolosclerosis** | **Hyaline**: homogeneous pink protein insudation (benign HTN, DM); **Hyperplastic**: **"onion-skin"** concentric SMC proliferation + fibrinoid necrosis (**malignant HTN** `>180/120` + papilledema/renal failure) | Both narrow arteriolar lumen → benign nephrosclerosis vs. acute "flea-bitten" malignant nephrosclerosis |
| **True vs. Pseudoaneurysm** | **True aneurysm**: dilation involving **all 3 wall layers** (intima/media/adventitia); **Pseudoaneurysm**: wall defect/rupture contained solely by adventitia/surrounding clot | Pseudoaneurysm requires urgent repair due to high rupture hazard |
| **Infrarenal AAA vs. Thoracic Aortic Aneurysm** | **AAA**: **atherosclerosis + HTN + smoking** (inferior to renal arteries; `>95%`); **Thoracic**: **HTN + cystic medial degeneration (Marfan `FBN1`, bicuspid AV)**, tertiary syphilis (*endarteritis of vasa vasorum*, "tree-bark") | Screen men 65–75 who ever smoked with one-time abdominal US; **repair AAA at `≥5.5 cm` (men) / `≥5.0 cm` (women) or rapid growth (`>0.5 cm/6 mo`)** |
| **Aortic Dissection (`C37`)** | Intimal tear splits **tunica media** (HTN #1, Marfan/Ehler–Danlos, bicuspid AV, trauma/cocaine) | **ALWAYS IV β-blocker BEFORE vasodilator** (vasodilator alone triggers reflex tachycardia ↑`dP/dt` propagating tear!); **Type A = surgery**, **Type B = medical / TEVAR** |

## 3. Systemic vasculitides (Syllabus Core Focus + Compendium, `C14`, `C33`)

| Vessel size | Syndrome | Pathology & key serology/clue | Clinical presentation & first-line |
|---|---|---|---|
| **Large** | **Giant Cell (Temporal) Arteritis** | Granulomatous panarteritis of carotid branches; **older women (>50)**, **PMR** association, **↑↑ESR/CRP** | **Unilateral headache, jaw claudication**, scalp tenderness, **irreversible monocular vision loss (AION)** → **Start high-dose steroids IMMEDIATELY (before biopsy!)** |
| **Large** | **Takayasu Arteritis** | Granulomatous thickening of aortic arch & major branches; **young Asian women (<40)** | **"Pulseless disease"**, unequal arm BPs/weak radial pulses, carotid bruits, claudication |
| **Medium** | **Polyarteritis Nodosa (PAN)** | Transmural **fibrinoid necrosis** (all stages coexist); **microaneurysms ("string of beads") on angiography**; **HBV (`~30%`)**; **SPARES LUNGS** | **Mononeuritis multiplex**, mesenteric ischemia/abdominal pain, renal HTN (avoid kidney biopsy due to aneurysm bleed!), **ANCA-negative** |
| **Medium** | **Kawasaki Disease** | Mucocutaneous lymph node syndrome in **children `<5 yr`** | **CRASH & Burn**: Conjunctivitis (bilateral nonpurulent), Rash, Adenopathy (cervical), Strawberry tongue, Hand/foot erythema/desquamation + **fever ≥5 d** → **IVIG + high-dose aspirin** (prevent **coronary aneurysms**) |
| **Medium/Small** | **Buerger Disease (Thromboangiitis Obliterans)** | Segmental thrombosing inflammation extending to contiguous veins/nerves; **heavy young male smokers** | Digital/toe ischemia, **Raynaud**, superficial thrombophlebitis, **ulceration/autoamputation** → **Smoking cessation is the ONLY definitive arrest** |
| **Small (Pulmonary–Renal / ANCA+)** | **GPA (Wegener) / MPA / EGPA** | **GPA**: necrotizing granulomas + **`c-ANCA / PR3`** (saddle-nose/sinus + lungs + RPGN); **MPA**: pauci-immune **`p-ANCA / MPO`** (no granulomas); **EGPA (Churg–Strauss)**: asthma + eosinophilia + `p-ANCA` | Links directly to [[Pulmonary/Study Material/Conditions/Comparator/Pulmonary Vascular Disease - PE, Pulmonary Hypertension, and Pulmonary-Renal Syndromes\|Pulmonary Vascular & Renal]] & [[Renal/Study Material/Integration/From Nephritic Urine to Glomerular Biopsy\|Renal GN Integration]] |
| **Small (Immune Complex)** | **IgA Vasculitis (HSP) / Mixed Cryoglobulinemia** | **HSP**: children post-URI, palpable purpura + arthralgia + GI pain/intussusception + IgA nephritis; **Cryoglobulinemia**: **HCV** association, palpable purpura + low complement | Avoid steroids/immunosuppression unless severe organ involvement; treat HCV in cryoglobulinemia |

## 4. Related

[[Cardiovascular/Lecture/C14 Vascular Pathology - Detailed Notes|C14 Vascular Pathology]] · [[Cardiovascular/Lecture/C33 Hypertension, Aneurysm, Dissection and Vasculitis Pathology - Detailed Notes|C33 Aneurysm & Vasculitis]] · [[Cardiovascular/Lecture/C35 Practical Management of Hypertension - Detailed Notes|C35 Practical HTN]] · [[Cardiovascular/Lecture/C37 Aortic Disease and Clinical Decision Making - Detailed Notes|C37 Aortic Disease]] · [[Cardiovascular/Lecture/C41 Hypertension Problem-Solving Exercise - Detailed Notes|C41 HTN Cases]] · [[Cardiovascular/Study Material/Integration/Vasculitis - Vessel Size to Diagnosis and Treatment|Vasculitis Integration]]
