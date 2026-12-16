---
title: Transfusion Medicine and Blood Product Reactions
type: condition-comparator
system: Heme-Onc
topic: transfusion medicine and reactions
status: active
cssclasses:
  - study-guide
---

# Transfusion Medicine and Blood Product Reactions

[[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Study Material/Conditions/Comparator/Heme-Onc - Condition Comparators|Condition Comparators]] · [[Heme-Onc/Study Material/Conditions/Heme-Onc - Conditions Quick HY Review|Conditions Quick HY Review]] · [[Heme-Onc/Study Material/Integration/From Transfusion Reaction Timing to Mechanism and Immediate Action|Transfusion Integration]] · [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23 Transfusion Medicine]]

> [!info] How to use this note
> - Summarizes ABO/Rh compatibility (`forward` vs. `reverse` typing), component therapy (`pRBC`, `FFP`, `Cryo`, `Platelets`), special product modifications (**leukoreduced, irradiated, washed**), and rapid differential of acute and delayed transfusion reactions (`H23`)

## 1. ABO/Rh compatibility & special product modifications (`H23`)

| Concept / Product | Key content & mechanism | Specific indications & classic rules |
|---|---|---|
| **ABO Forward vs. Reverse Typing** | **RBCs have ~350 antigens**; naturally occurring **`IgM` anti-A / anti-B** form against missing antigens without prior exposure | **Group O (`universal RBC donor`, has anti-A & anti-B plasma)** · **Group AB (`universal plasma donor`, lacks anti-A/B)**; **Group O-neg** for emergent unknown females (`avoid anti-D Rh alloimmunization → HDFN!`) |
| **Packed RBCs (`pRBC`)** | 1 unit raises **Hb ~`1 g/dL`** (`Hct ~3%`) | Symptomatic anemia / acute hemorrhage (restrictive threshold often `<7 g/dL` stable; `<8` ACS) |
| **Platelets** | 1 apheresis unit raises **platelets ~`30–50k`** (room-temperature shaken **5–7 d shelf life** → **HIGHEST bacterial sepsis risk!**) | Active bleed or `<10k` prophylaxis (`<50k` surgery/invasive, `<100k` neuro/eye); **CONTRAINDICATED in `TTP` & `HIT`!** |
| **Fresh Frozen Plasma (`FFP`)** | Contains **all soluble clotting factors** | Massive transfusion, liver failure bleeding, rapid warfarin reversal when `4F-PCC` unavailable (**match ABO forward compatibility!**) |
| **Cryoprecipitate (`Cryo`)** | Cold-insoluble precipitate rich in **Fibrinogen, Factor VIII, vWF, Factor XIII, Fibronectin** | **DIC / hypofibrinogenemia (`<100 mg/dL`)**, Factor XIII deficiency, uremic/vWD salvage |
| **Leukoreduced** | Filters donor WBCs before storage | Prevents **FNHTR**, **CMV transmission** (immunocompromised/pregnancy), and **HLA alloimmunization** |
| **Irradiated (`γ / X-ray`)** | Inactivates viable donor T-lymphocytes without harming RBCs/platelets | Prevents **fatal TA-GVHD** (`SCID`, Hodgkin lymphoma, HSCT recipients, directed **blood-relative donations**, intrauterine/neonatal exchange!) |
| **Washed** | Removes residual donor plasma IgA/proteins | **`IgA` deficiency (`anti-IgA` anaphylaxis)** or severe recurrent allergic urticaria |

## 2. Transfusion reactions triage & comparator (`H23`)

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    TR{"New fever, hypotension, dyspnea, flank pain,<br/>or rash DURING / AFTER transfusion → STOP TRANSFUSION FIRST!"}
    TR -->|"Within minutes: fever, flank pain, ↑Hb-uria,<br/>DIC/ooze, hypotension/shock"| AHTR["Acute Hemolytic Reaction (AHTR)<br/>ABO clerical error (Type II IgM + Complement)<br/>DAT+, Clerical check, IV fluids + pressors"]
    TR -->|"Minutes: urticaria/wheeze/hypotension<br/>(no fever)"| AL{"Severity & IgA status?"}
    AL -->|"Mild hives/pruritus only"| URT["Allergic Reaction<br/>Diphenhydramine (may resume if mild)"]
    AL -->|"Shock, bronchospasm, laryngeal edema"| ANA["Anaphylaxis (often IgA deficiency + anti-IgA!)<br/>IM Epinephrine · Future: Washed / IgA-def donor"]
    TR -->|"1–6 h: Fever/chills/rigors (no hemolysis)"| FEB{"Sepsis vs cytokines?"}
    FEB -->|"Mild temp ↑ only, hemolysis negative"| FNHTR["FNHTR (Donor WBC cytokines / Abs)<br/>Acetaminophen · Future: Leukoreduced"]
    FEB -->|"High fever, rigors, shock (esp. Platelets)"| BAC["Bacterial Contamination / Sepsis<br/>Blood cultures BOTH patient & bag + Broad IV Abx"]
    TR -->|"Within 6 h: Acute Respiratory Distress"| RESP{"JVP / BNP / volume status?"}
    RESP -->|"Normal BNP/JVP, fever, bilateral infiltrates (non-cardiogenic)"| TRALI["TRALI (Donor anti-HLA/HNA Abs neutrophil priming)<br/>O2/vent support; notify blood bank!"]
    RESP -->|"↑BNP, ↑JVP, crackles, HTN, S3 (volume overload)"| TACO["TACO (Circulatory Overload)<br/>Stop/slow + IV Furosemide + upright O2"]
    classDef act fill:#fde8e8,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class TR act
    class AL,FEB,RESP dec
    class AHTR,URT,ANA,FNHTR,BAC,TRALI,TACO out
```

| Reaction | Immune / mechanism | Onset & hallmark presentation | Lab / CXR clue & immediate step |
|---|---|---|---|
| **Acute Hemolytic (`AHTR`)** | **ABO clerical mismatch**: recipient preformed `IgM` activates complement → **intravascular hemolysis** | **Immediate (`minutes`)**: fever, chills, **flank/back pain**, hemoglobinuria, hypotension, **DIC** | **STOP transfusion**, maintain **NS IV fluids/urine output**, **DAT+**, pink plasma/urine, recheck clerical tags |
| **Anaphylactic** | Recipient **`anti-IgA` Abs (`IgA` deficiency `1:700`)** react with donor plasma IgA | **Seconds–minutes**: hypotension, bronchospasm, angioedema **WITHOUT fever** | **IM Epinephrine** + airway support; future **Washed RBCs / IgA-deficient plasma** |
| **FNHTR** *(Most common acute)* | Cytokines released by stored donor leukocytes OR recipient anti-HLA Abs | **1–6 h**: **fever (`≥1 °C`) + chills/rigors**, **NO hemolysis** | Rule out AHTR (`DAT−`, clear plasma) & sepsis; antipyretics; **leukoreduced products prevent** |
| **TRALI vs. TACO** | **TRALI**: donor **anti-HLA/anti-neutrophil (`HNA`) Abs** activate pulmonary neutrophils (multiparous donors) · **TACO**: hydrostatic volume overload | Both `≤6 h` acute dyspnea + **bilateral pulmonary infiltrates** | **TRALI (`non-cardiogenic`)**: **normal/low BNP & JVP**, often febrile, **NEVER diurese** → O₂/ventilation · **TACO (`cardiogenic`)**: **↑BNP, ↑JVP, S3, HTN** → **IV Furosemide + upright!** |
| **Delayed Hemolytic (`DHTR`)** | Anamnestic **`IgG`** against minor RBC antigen (`Kidd, Rh, Duffy`) missed on prior screen | **3–14 days**: dropping Hb, mild fever, **indirect hyperbilirubinemia, spherocytes, `DAT+`** (`extravascular`) | Supportive + phenotyped antigen-negative units |
| **TA-GVHD** | Viable **donor T-lymphocytes** attack immunocompromised/HLA-similar host tissues **+ host bone marrow** | **1–4 weeks**: fever, erythroderma, watery diarrhea, liver LFTs + **PROFOUND PANCYTOPENIA (`>90% fatal!`)** | **Prevention ONLY: Irradiate blood products!** |

## 3. Related

[[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23 Transfusion Medicine]] · [[Heme-Onc/Study Material/Drugs/Hematopoietic Growth Factors and Transfusion Adjuncts|Growth Factors & Transfusion Adjuncts]] · [[Pulmonary/Study Material/Conditions/Comparator/Pleural Disorders, Hypoxemia Mechanisms, and Acute Respiratory Failure|Pulmonary ARDS / TRALI Overlap]]
