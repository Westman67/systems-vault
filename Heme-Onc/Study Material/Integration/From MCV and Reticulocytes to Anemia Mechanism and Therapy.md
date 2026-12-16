---
title: From MCV and Reticulocytes to Anemia Mechanism and Therapy
type: integration
system: Heme-Onc
exam_unit: Unit 1 - Benign Hematology and Bone Marrow Failure
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From MCV and Reticulocytes to Anemia Mechanism and Therapy

[[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Study Material/Conditions/Comparator/Anemias and Bone Marrow Failure Syndromes|Anemias & BMF Comparator]] · [[Heme-Onc/Study Material/Study Guide/Heme-Onc - Comprehensive Study Guide|Comprehensive Study Guide]]

> [!summary] Core diagnostic chain (`H2`–`H6`, `H11`, `H15`)
> Never memorize anemia lists in isolation: determine **`MCV`** (kinetic/morphologic bucket) and **corrected `Reticulocyte Index`** (marrow output), verify the peripheral smear + rectal/GI bleeding check (`H11`), confirm iron/B12/hemolysis/marrow chemistry, and match treatment to the exact pathophysiologic block.

## 1. End-to-end reasoning flow

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["↓Hb (<13.5 M NBME / <12 F)<br/>Check Rectal/GI bleed history + MCV"] --> B{"MCV Bucket"}
    B -->|"<80 Microcytic<br/>(↓Heme or ↓Globin)"| B1["IDA (↓Ferritin, ↑TIBC) vs<br/>ACD (↑Hepcidin/Ferritin, ↓TIBC) vs<br/>Thalassemia (Mentzer <13) vs<br/>Sideroblastic (Ringed, ↑Fe)"]
    B -->|"80–100 Normocytic<br/>Split by Retic Index"| B2["RI ≥2%: Hemolysis (↑LDH, ↑Bili, ↓Hapto)<br/>DAT+ (Warm IgG / Cold IgM) vs DAT−<br/>(HS, G6PD, Sickle, PNH, MAHA)"]
    B -->|">100 Macrocytic"| B3["Hypersegmented PMNs?<br/>Yes → B12 (↑MMA/HCY, SACD)<br/>vs Folate (Nml MMA) vs MTX/HU<br/>No → EtOH, Liver, Hypothyroid"]
    B2 -->|"RI <2% Hypoproliferative"| B4["Early IDA/ACD, ↓EPO CKD,<br/>Aplastic (fatty marrow) vs MDS<br/>(dysplasia) vs Fanconi/DBA"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class A,B dec
    class B1,B2,B3,B4 out
```

## 2. Stepwise clinical checkpoints & exam traps

1. **Always check the Reticulocyte Index BEFORE assuming normocytic anemia isn't hemolysis:** Acute blood loss or compensated hemolysis can sit at `MCV 85–102` (reticulocytes themselves are larger!) — a raised **reticulocyte index (`≥2%`)**, **↑indirect bilirubin**, **↑LDH**, and **↓haptoglobin** immediately pivot the workup to **[[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4 Hemolysis]]**.
2. **NBME iron cutoffs vs. hepcidin biology (`H3`):** **Ferritin `<20` (men) / `<10` (women)** in NBME items indicates depleted marrow iron stores (**IDA**); conversely, inflammatory IL-6 raises **hepcidin**, trapping iron inside macrophages (`↑ferritin + ↓TIBC = ACD`) and also blunting oral iron gut absorption.
3. **Physical exam & GI cancer rule (`H11`):** Every older adult or postmenopausal patient with **new IDA needs GI evaluation (rectal/FOBT/colonoscopy)** — right-sided colon adenocarcinoma bleeds occultly before obstructing!
4. **Never treat uncharacterized macrocytic anemia with folate alone (`H5`):** Folate corrects megaloblastic RBC morphology while allowing irreversible **B12 `subacute combined degeneration` (`dorsal columns + lateral corticospinal`)** to worsen — always check **serum B12 and `MMA` (`↑only in B12`)** first.
5. **Pancytopenia + hypoproliferation requires bone marrow biopsy (`H6`):** Fat-replaced hypocellular marrow without blasts/fibrosis/splenomegaly confirms **aplastic anemia** (`allo-HSCT` in young fit patients vs. `horse ATG + cyclosporine + eltrombopag`), whereas hypercellular dysplasia points to **`MDS`** (`<20%` blasts) and thumb/renal anomalies signal **Fanconi (`chromosomal breakage`)** or **Diamond–Blackfan (`pure RBC, ↑ADA`)**.

## Related Lectures & Notes

- [[Heme-Onc/Lecture/H2 Approach to the Hematology Patient and Labs - Detailed Notes|H2 Labs]] · [[Heme-Onc/Lecture/H3 Anemia I - Microcytic Anemias and Iron Metabolism - Detailed Notes|H3 Microcytic]] · [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4 Hemolytic]] · [[Heme-Onc/Lecture/H5 Anemia III - Macrocytic and Megaloblastic Anemias - Detailed Notes|H5 Macrocytic]] · [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes|H6 Bone Marrow Failure]] · [[Heme-Onc/Lecture/H11 Hematology Review and Anemia Case Study - Detailed Notes|H11 Case Study]]
