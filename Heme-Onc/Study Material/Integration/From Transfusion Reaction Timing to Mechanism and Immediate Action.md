---
title: From Transfusion Reaction Timing to Mechanism and Immediate Action
type: integration
system: Heme-Onc
exam_unit: Unit 2 - Hemostasis, Thrombosis and Transfusion
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From Transfusion Reaction Timing to Mechanism and Immediate Action

[[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Study Material/Conditions/Comparator/Transfusion Medicine and Blood Product Reactions|Transfusion Medicine Comparator]] · [[Heme-Onc/Study Material/Drugs/Hematopoietic Growth Factors and Transfusion Adjuncts|Growth Factors & Transfusion Adjuncts]] · [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23 Transfusion Medicine]]

> [!summary] Core reasoning chain (`H23`)
> On Step 1 / NBME transfusion vignettes, **ALWAYS stop the transfusion first**, then triage by **(1) time of onset (`minutes`, `1–6 h`, `days–weeks`)**, **(2) fever vs. no fever**, **(3) hemolysis (`DAT+`, hemoglobinuria, bilirubin) vs. pulmonary (`BNP/JVP`) markers**, and tie each immune or physical mechanism directly to **immediate resuscitation** and **future product modification (`leukoreduced`, `washed`, `irradiated`, `Rh/Kell phenotyped`)**.

## 1. End-to-end transfusion reaction localization & action flow

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    S["Any New Fever, Hypotension, Flank Pain,<br/>Dyspnea, or Urticaria After Transfusion Starts"] --> A["1. STOP TRANSFUSION IMMEDIATELY<br/>Keep IV open w/ 0.9% NS · Check Vitals + Bag Label"]
    A --> B{"Onset & Dominant Syndrome?"}
    B -->|"Minutes + Fever, Flank Pain,<br/>Pink Urine/Plasma, DIC"| M1["Acute Hemolytic (AHTR)<br/>Preformed IgM + Complement (Clerical ABO error)<br/>Aggressive IV NS · DAT+ & Clerical Recheck"]
    B -->|"Seconds–Minutes, NO Fever:<br/>Wheeze/Shock vs Hives only"| M2["IgA-Deficient Anti-IgA Anaphylaxis vs Urticaria<br/>Shock → IM Epinephrine (Future: Washed RBCs)<br/>Mild Hives Only → Diphenhydramine"]
    B -->|"1–6 h Fever: Clear Plasma/DAT−<br/>vs Shock/High Rigors (Platelets)"| M3["FNHTR (Stored WBC cytokines) → Acetaminophen;<br/>Future: Leukoreduced<br/>Sepsis → Patient + Bag Cultures + Broad IV Abx"]
    B -->|"≤6 h Acute Dyspnea +<br/>Bilateral CXR Infiltrates"| M4["TRALI (Normal BNP/JVP; Donor Anti-HLA/HNA Abs)<br/>→ O2/Ventilation (NO Diuretics!)<br/>TACO (↑BNP, ↑JVP, HTN, S3) → IV Furosemide + Upright"]
    B -->|"Days–Weeks Post-Transfusion"| M5["3–14 d Dropping Hb + DAT+ → DHTR (IgG anamnestic)<br/>1–4 wk Fever, Rash, Diarrhea, Pancytopenia → TA-GVHD<br/>(Prevent ONLY w/ Gamma Irradiation!)"]
    classDef act fill:#fde8e8,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class A act
    class S,B dec
    class M1,M2,M3,M4,M5 out
```

## 2. Diagnostic separators, blood-bank lab logic & prevention rules (`H23`)

| Clinical branch / concept | Causal pathophysiology (`H23`) | Key bedside & lab separator | Immediate action & future prevention |
|---|---|---|---|
| **Pretransfusion `Type & Screen` vs. `Crossmatch`** | **Type & Screen (`~60 min`)** confirms recipient **ABO/Rh (`forward` RBCs + `reverse` serum)** and screens **non-ABO alloantibodies**; negative screen permits **3-min electronic crossmatch** | Emergency **Group O uncrossmatched** carries a real risk of **non-ABO hemolytic transfusion reactions (`14%` of transfusion deaths per FDA data!)** | Give **Group O-negative** to emergent unknown childbearing females (`prevent anti-D HDFN`); chronically transfused **sickle cell patients receive `Rh + Kell` phenotyped units** |
| **Acute Hemolytic (`AHTR`) vs. Delayed Hemolytic (`DHTR`)** | **AHTR**: preformed **`IgM`** (`Type II`, classical complement MAC) destroys donor RBCs intravascularly · **DHTR**: anamnestic **`IgG`** against minor antigen (`Kidd, Rh, Duffy`) causes splenic **extravascular** clearance `3–14 d` later | **AHTR**: minutes, **flank pain, hemoglobinuria, DIC, pink plasma** · **DHTR**: days 3–14, dropping Hb, **spherocytes, ↑indirect bili, `DAT+`**, positive antibody screen | **AHTR**: stop immediately, **vigorous `0.9% NS` diuresis** to protect tubules + clerical check · **DHTR**: supportive + antigen-negative phenotyped RBCs |
| **Anaphylaxis vs. Mild Allergic** | **`IgA` deficiency (`~1:700`)** with preformed **`anti-IgA`** antibodies (shock/stridor/wheeze **without fever**) vs. benign mast-cell IgE vs. donor soluble proteins | **Absence of fever** separates anaphylaxis from AHTR/FNHTR/TRALI | Anaphylaxis → **`IM Epinephrine`**; prevent with **Washed RBCs** or **IgA-deficient donor plasma**; mild isolated hives → **diphenhydramine** (`may cautiously resume`) |
| **`TRALI` vs. `TACO` *(Top FDA Causes of Fatality!)*** | **TACO (`#1` FDA fatality)**: hydrostatic volume overload in CHF/CKD/elderly · **TRALI (`#2` FDA fatality)**: donor **`anti-HLA / anti-HNA`** antibodies (often multiparous female donors) prime pulmonary neutrophils → capillary leak (**ARDS**) | Both show **acute hypoxemia + bilateral infiltrates `≤6 h`**; **TACO has `↑BNP, ↑JVP, HTN, S3, crackles`**; **TRALI has `normal/low BNP & JVP` ± fever/hypotension** | **TACO** → **stop/slow infusion + upright position + `IV Furosemide`** · **TRALI** → **`O₂`/mechanical ventilation, DO NOT diurese**, notify blood bank to defer donor! |
| **`FNHTR` vs. Bacterial Sepsis** | **FNHTR**: cytokines from stored donor leukocytes or recipient anti-HLA Abs · **Sepsis**: contaminated product — **platelets (`20–24 °C` room temp ×5 d!) carry the HIGHEST bacterial risk** (Gram+ skin *Staph* / Gram− *Yersinia* in cold RBCs) | Both cause **fever + chills `1–6 h`**; **sepsis produces rigors, severe hypotension/shock** | **FNHTR** → **acetaminophen** once AHTR/sepsis excluded, future **Leukoreduced** units (`also stops CMV & HLA alloimmunization!`) · **Sepsis** → culture **patient AND blood bag**, start broad **IV antibiotics** |
| **Transfusion-Associated `GVHD` (`TA-GVHD`)** | Viable **donor T-lymphocytes** attack host skin, GI mucosa, liver, **AND host bone marrow** (unlike HSCT-GVHD which spares host marrow!) | **`1–4 weeks`**: fever, maculopapular rash, watery diarrhea, `↑LFTs` + **profound PANCYTOPENIA (`>90% fatal`)** | **Irreversible once started → prevent strictly with Gamma/X-ray Irradiation** for **SCID, Hodgkin lymphoma, HSCT, intrauterine/neonatal exchange, and blood-relative directed donors!** |

## 3. Component selection & special modification quick card (`H23`)

1. **Component dosing benchmarks (`H23`):** `1 unit pRBC` ≈ **↑Hb `1 g/dL`** (`Hct ~3%`); `1 apheresis platelet unit` ≈ **↑Plt `30–50k`** (`contraindicated in TTP & HIT!`); **`FFP`** provides **all soluble clotting factors** (match ABO forward compatibility — **Group `AB`** is the universal plasma donor); **`Cryoprecipitate`** concentrates **Fibrinogen, Factor VIII, vWF, Factor XIII, Fibronectin** (`DIC fibrinogen <100 mg/dL`).
2. **Three modifications tested by vignette (`H23`):**
   - **Leukoreduced** → prevents **FNHTR**, **CMV transmission**, and **HLA alloimmunization**.
   - **Irradiated** → kills **donor T-cells** to prevent fatal **TA-GVHD** (`SCID`, Hodgkin, HSCT, blood-relative donors).
   - **Washed** → removes **donor IgA/plasma proteins** (`IgA` deficiency anaphylaxis or refractory severe urticaria).

## Related Lectures & Notes

- [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23 Introduction to Transfusion Medicine]] · [[Heme-Onc/Study Material/Conditions/Comparator/Transfusion Medicine and Blood Product Reactions|Transfusion Medicine Comparator]]
- [[Heme-Onc/Study Material/Drugs/Hematopoietic Growth Factors and Transfusion Adjuncts|Growth Factors & Transfusion Adjuncts]] · [[Pulmonary/Study Material/Conditions/Comparator/Pleural Disorders, Hypoxemia Mechanisms, and Acute Respiratory Failure|Pulmonary ARDS / Acute Respiratory Failure]]
