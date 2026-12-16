---
title: From Mixing Study and Platelets to Hemostasis Localization
type: integration
system: Heme-Onc
exam_unit: Unit 2 - Hemostasis, Thrombosis and Transfusion
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From Mixing Study and Platelets to Hemostasis Localization

[[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Study Material/Conditions/Comparator/Hemostasis, Coagulopathies, and Thrombophilia|Hemostasis & Thrombophilia Comparator]] · [[Heme-Onc/Study Material/Study Guide/Heme-Onc - Comprehensive Study Guide|Comprehensive Study Guide]]

> [!summary] Core diagnostic chain (`H7`–`H9`, `H26`)
> Combine **bleeding phenotype** (`mucocutaneous` vs. `deep tissue`), **`Platelets + PT + aPTT`**, **`50:50` mixing study**, and **schistocyte smear** to distinguish platelet adhesion/aggregation defects, microangiopathic destruction (`TTP/HUS/DIC`), isolated factor deficiencies, and circulating inhibitors.

## 1. Hemostasis localization flowchart

![[Heme-Onc/Other/Media/Mixing-Study.webp|740]]

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    B{"Clinical Bleeding Pattern"}
    B -->|"Petechiae, purpura, epistaxis, menorrhagia<br/>(Primary: Platelets / vWF)"| P{"Platelet count & Schistocytes?"}
    P -->|"↓↓Plt, Normal smear, ↑Megakaryocytes"| ITP["ITP (anti-GpIIb/IIIa)<br/>Child: observe/IVIG/steroids"]
    P -->|"↓↓Plt + SCHISTOCYTES (MAHA)"| TMA["TTP (ADAMTS13, CNS/fever) → PLASMAPHERESIS!<br/>vs HUS (E. coli O157:H7 AKI)<br/>vs DIC (↑PT/↑aPTT/↓Fibrinogen/↑D-dimer)"]
    P -->|"Normal Plt (↑bleeding time / abnormal Ristocetin)"| VWF["vWD (#1 inherited: DDAVP) vs<br/>Bernard–Soulier (GpIb, giant Plt) vs<br/>Glanzmann (GpIIb/IIIa, normal Ristocetin)"]
    B -->|"Hemarthrosis, deep hematoma, delayed bleed<br/>(Secondary: Coagulation Factors)"| S{"PT & aPTT + 50:50 Mix"}
    S -->|"Isolated ↑aPTT + CORRECTS"| HEM["Hemophilia A (VIII) or B (IX) (X-linked)<br/>(Note: ↑aPTT fails to correct if Lupus Anticoagulant or Factor VIII inhibitor!)"]
    S -->|"↑PT early → ↑aPTT"| VITK["Vitamin K Def / Warfarin (II, VII, IX, X)<br/>vs Liver Disease (normal Factor VIII!)"]
    S -->|"ALL routine labs NORMAL + delayed bleed"| FXIII["Factor XIII Deficiency<br/>(5M urea clot lysis) → Cryo / FXIII"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef act fill:#fde8e8,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class B,P,S dec
    class TMA act
    class ITP,VWF,HEM,VITK,FXIII out
```

## 2. Critical exam discriminators

1. **TTP (`ADAMTS13` deficiency) is an immediate emergency (`H8`, `H9`, `H26`):** Normal `PT/aPTT/fibrinogen` separates TTP from **DIC**, while CNS/fever separates TTP from diarrheal STEC-**HUS**. **Start plasmapheresis (`PEX`) + steroids immediately and NEVER transfuse platelets** (feeds microvascular thrombi!).
2. **`Factor VIII` separates Liver Failure from `DIC` (`H9`):** Because endothelial cells synthesize **Factor VIII** (unlike hepatocyte-made II, V, VII, IX, X, XI), **liver failure preserves `Factor VIII`** (`↓V & VII`), whereas **consumptive `DIC` depletes ALL factors (`↓VIII, ↓V, ↓↓Fibrinogen, ↑↑D-dimer`)**.
3. **Lupus Anticoagulant (`APS`) is prothrombotic despite `↑aPTT` (`H9`, `H10`):** Phospholipid-binding antibodies slow the in vitro `aPTT` reagent and **fail to correct on `50:50` mixing**, yet clinically trigger **arterial/venous clots + recurrent miscarriages**.

## Related Lectures & Notes

- [[Heme-Onc/Lecture/H7 Coagulation Cascades - Detailed Notes|H7 Coagulation]] · [[Heme-Onc/Lecture/H8 Primary Hemostasis Disorders - Detailed Notes|H8 Primary Hemostasis]] · [[Heme-Onc/Lecture/H9 Secondary Hemostasis Disorders - Detailed Notes|H9 Secondary Hemostasis]] · [[Heme-Onc/Study Material/Conditions/Comparator/Hemostasis, Coagulopathies, and Thrombophilia|Hemostasis Comparator]]
