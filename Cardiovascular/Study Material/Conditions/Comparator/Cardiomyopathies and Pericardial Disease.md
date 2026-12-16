---
title: Cardiomyopathies and Pericardial Disease
type: condition-comparator
system: Cardiovascular
topic: cardiomyopathies and pericardial disease
status: active
cssclasses:
  - study-guide
---

# Cardiomyopathies and Pericardial Disease

[[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] · [[Cardiovascular/Study Material/Conditions/Comparator/Cardiovascular - Condition Comparators|Condition Comparators]] · [[Cardiovascular/Study Material/Conditions/Cardiovascular - Conditions Quick HY Review|Conditions Quick HY Review]] · [[Cardiovascular/Study Material/Integration/Cardiomyopathy Patterns - Structure to Hemodynamics|Cardiomyopathy Integration]]

> [!info] How to use this note
> - Separates primary/infiltrative cardiomyopathies (`C21`, `C37`, `C42`) and discriminates acute pericarditis, pericardial effusion, cardiac tamponade, and constrictive pericarditis (`C38`) vs. restrictive cardiomyopathy
> - Source-backed course comparisons across `C12`, `C21`, `C37`, `C38`, and `C42`, not clinical guidance

## 1. Cardiomyopathies comparison (`C21`, `C37`, `C42`)

| Phenotype | Genetics & etiology | Gross / histology & key clue | Physiology, maneuver & management |
|---|---|---|---|
| **Dilated Cardiomyopathy (DCM)** | **Idiopathic/familial (`TTN` truncin)**, **chronic alcohol**, **doxorubicin** (free-radical myocyte damage — *dexrazoxane* iron chelator protection), **coxsackievirus B myocarditis**, **Chagas (*T. cruzi*)**, hemochromatosis, wet beriberi, **peripartum** | **4-chamber dilation**, thin/flabby walls, eccentric remodeling | **Systolic dysfunction (`↓EF`)**, **`S3` gallop**, displaced diffuse PMI, secondary functional MR/TR → **quadruple HFrEF GDMT + ICD (`EF ≤35%`) / CRT** |
| **Hypertrophic Cardiomyopathy (HCM, `C21`, `C42`)** | Autosomal dominant **sarcomere mutations (`MYH7` β-myosin heavy chain, `MYBPC3`)** | **Asymmetric septal hypertrophy**, **myocyte disarray + interstitial fibrosis**, **systolic anterior motion (SAM)** of anterior mitral leaflet causing dynamic LVOT obstruction + late MR | **Diastolic stiffness (`S4`), preserved/hyperdynamic EF**; **murmur `↑` with ↓preload (Valsalva/standing)**, `↓` with squatting/handgrip; treat with **β-blockers / non-DHP CCB / mavacamten** (myosin inhibitor); **avoid vasodilators, loop overdiuresis & digoxin**; ICD for SCD risk; myectomy/alcohol septal ablation if refractory (`C42`) |
| **Cardiac Amyloidosis (`Restrictive`, `C21`, `C37`)** | **ATTR** (wild-type older men or variant transthyretin; **carpal tunnel + lumbar spinal stenosis** clues!) vs. **AL light-chain** (plasma-cell dyscrasia, **macroglossia, periorbital purpura**) | Apple-green birefringence on **Congo red**; stiff non-compliant walls (`biventricular thickening + low-voltage QRS mismatch!`) | **Equalized/steep diastolic pressures, biatrial enlargement**; diagnose via **serum/urine immunofixation + free light chains** FIRST to exclude AL, then **⁹⁹ᵐTc-PYP bone-avid scan** for ATTR (`C37`) |
| **Other Restrictive (Hemochromatosis / Sarcoid / EMF)** | Iron overload (cirrhosis, "bronze diabetes", restrictive + dilated), noncaseating granulomas (heart block/VT), Loeffler eosinophilic/tropical endomyocardial fibrosis | **Prussian blue iron**; septal granulomas; endomyocardial scarring/thrombus | Dip-and-plateau "square-root" diastolic trace; preserved/mildly reduced EF with severe diastolic failure |
| **Takotsubo (Stress) Cardiomyopathy** | Intense emotional/physical catecholamine surge (often postmenopausal women) | Transient **apical ballooning** + basal hyperkinesis **without** obstructive CAD on angiography | Mimics anterior STEMI + elevated troponin; usually recovers with supportive care |
| **ARVC (Arrhythmogenic RV)** | Desmosomal mutations (`plakophilin` / `desmoplakin`) | **Fibrofatty replacement of RV free wall** | Epsilon waves (`ECG`), **exercise-triggered VT/sudden death** |

## 2. Pericardial disease discriminator (`C38` + `C21`)

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    P{"Elevated venous pressure / pericardial clues"}
    P -->|"Positional pleuritic pain (better leaning forward),<br/>friction rub, diffuse concave STE + PR depression"| AP["Acute Pericarditis<br/>NSAID + Colchicine (± steroids)<br/>Check vs STEMI & myopericarditis (↑TnI)"]
    P -->|"Hypotension + ↑JVP + muffled heart sounds (Beck)<br/>Rapid accumulation (50–200 mL)"| TP["Cardiac Tamponade<br/>Pulsus paradoxus >10 mmHg<br/>Blunted/absent Y descent<br/>Urgent Pericardiocentesis"]
    P -->|"Chronic calcification/thickened pericardium,<br/>Pericardial knock, dip-and-plateau"| CP["Constrictive Pericarditis<br/>Prominent Y descent +<br/>Kussmaul sign + Ventricular interdependence"]
    P -->|"Biatrial dilation, thick walls, low-voltage ECG,<br/>↑ATTR-PYP / amyloid"| RCM["Restrictive Cardiomyopathy<br/>Normal pericardium,<br/>respiratory concordance (no interdependence)"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class P dec
    class AP,TP,CP,RCM out
```

| Feature | Acute Pericarditis | Cardiac Tamponade | Constrictive Pericarditis | Restrictive Cardiomyopathy |
|---|---|---|---|---|
| **Timeline / mechanics** | Acute pericardial inflammation (viral/idiopathic, post-MI, uremia, SLE) | **Rate of accumulation > absolute volume** (`50–200 mL` rapid vs. `1–2 L` slow!) compresses all chambers | Fibrotic/calcified rigid pericardial shell blocks total cardiac filling | Rigid/infiltrated myocardium restricts ventricular filling |
| **ECG clue** | **Diffuse concave-up ST elevation + PR depression** (reciprocals in aVR/V1); normal troponin unless myopericarditis | **Low voltage + electrical alternans** (swinging heart) | Non-specific T-wave / AF / low voltage | **Low voltage despite thick LV walls** (amyloid) + conduction block |
| **JVP waveform** | Normal unless tamponade develops | **Prominent `x` descent, blunted/absent `y` descent** | **Sharp rapid `x` AND `y` descents (`M`/`W` shape)** | Elevated `a`/`v`, deep `y` |
| **Kussmaul sign (`↑` JVP on inspiration)** | Absent | Uncommon (**pulsus paradoxus >10 mmHg dominates**) | **Classic / more typical (`C38`)** + pericardial **knock** | May be present |
| **Echo / cath key** | Small or absent effusion | **Diastolic RA/RV collapse**, swinging heart, **↑RV/↓LV with inspiration** | Septal bounce, **discordant** RV/LV systolic pressures on inspiration (interdependence), **calcified pericardium** | **Concordant** RV/LV respiratory pressures; thick walls; abnormal PYP/Congo red |
| **Management pearl** | **NSAIDs + Colchicine** (avoid anticoagulation in hemopericardium/dissection/post-MI rupture risk!) | **Emergent pericardiocentesis** (diagnostic + therapeutic); **volume resuscitation transiently; avoid diuretics/vasodilators** | Diuretics for congestion; definitive **pericardiectomy** | Treat underlying cause (e.g., **tafamidis** for ATTR, AL chemotherapy, phlebotomy/chelation for iron) |

## 3. Related

[[Cardiovascular/Lecture/C21 Cardiomyopathies - Detailed Notes|C21 Cardiomyopathies]] · [[Cardiovascular/Lecture/C37 Aortic Disease and Clinical Decision Making - Detailed Notes|C37 ATTR Amyloidosis]] · [[Cardiovascular/Lecture/C38 Diseases of the Pericardium - Detailed Notes|C38 Pericardial Disease]] · [[Cardiovascular/Lecture/C42 Cardiology Case Discussion 3 - Detailed Notes|C42 Case 6 (Obstructive HCM)]] · [[Cardiovascular/Study Material/Concepts/Cardiac Amyloidosis|Cardiac Amyloidosis]] · [[Cardiovascular/Study Material/Concepts/Jugular Venous Pulse|Jugular Venous Pulse]]
