---
title: From Cytogenetics and Morphology to Hematologic Malignancy Therapy
type: integration
system: Heme-Onc
exam_unit: Unit 3 - Hematologic Malignancies
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From Cytogenetics and Morphology to Hematologic Malignancy Therapy

[[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Study Material/Conditions/Comparator/Acute and Chronic Leukemias and Myeloproliferative Neoplasms|Leukemias & MPNs Comparator]] · [[Heme-Onc/Study Material/Conditions/Comparator/Lymphomas and Plasma Cell Dyscrasias|Lymphomas & Plasma Cell Comparator]] · [[Heme-Onc/Study Material/Study Guide/Heme-Onc - Comprehensive Study Guide|Comprehensive Study Guide]]

> [!summary] Core diagnostic chain (`H14`, `H20`–`H22`)
> Modern hematopathology (`H14`) diagnoses malignancy using **four integrated pillars (`morphology + immunophenotype/flow + cytogenetics/FISH + molecular NGS`)**, directly driving life-saving targeted interventions (`ATRA`, `imatinib`, `rituximab`, `ruxolitinib`, `bortezomib`, and `TLS` prophylaxis).

## 1. Lineage & cytogenetic decision map

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    M["Abnormal Blood / Marrow / Node"] --> B1{"Blasts ≥20%?"}
    B1 -->|"Yes + Auer rods / MPO+"| AML["AML ('7+3')<br/>Check t(15;17) PML::RARA → ATRA + As2O3!"]
    B1 -->|"Yes + TdT+ / MPO-"| ALL["ALL (Child B-ALL t(12;21) good; t(9;22) poor)<br/>CNS Intrathecal MTX + TLS Prophylaxis"]
    B1 -->|"No (<20% blasts): Mature / Clonal"| C1{"Dominant Compartment?"}
    C1 -->|"Granulocytes + ↑↑Basos + ↓↓LAP"| CML["CML: t(9;22) BCR-ABL → Imatinib"]
    C1 -->|"↑RBC (↓EPO) / ↑Plt / Fibrosis"| MPN["PV (JAK2) → Phleb+ASA<br/>ET → ASA/HU · PMF (teardrops) → Ruxolitinib"]
    C1 -->|"Node / Spleen B-cell Clones"| LYM["Hodgkin (CD15/30 RS) → ABVD<br/>Burkitt t(8;14) · Follicular t(14;18) · Mantle t(11;14)<br/>DLBCL → R-CHOP · CLL (CD5/23+) · HCL (BRAF)"]
    C1 -->|"Plasma Cells ≥10% + CRAB"| MM["Multiple Myeloma (Bortezomib + Lenalidomide + Dara)<br/>vs Waldenström (IgM → Plasmapheresis)<br/>vs AL Amyloid (Congo red)"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class B1,C1 dec
    class AML,ALL,CML,MPN,LYM,MM out
```

## 2. Mechanism-to-treatment locks (`H14`, `H20`–`H22`)

1. **Always check APL (`t(15;17)`) in new AML with bleeding (`H20`):** Coagulopathy (`DIC`) kills within hours — starting **`ATRA` + arsenic trioxide** immediately releases the `PML::RARA` differentiation block (`watch differentiation syndrome` → dexamethasone!).
2. **`CD5+ CD23+` (`CLL`) vs. `CD5+ CD23−` (`Mantle Cell` `t(11;14)`) (`H14`, `H20`):** One flow-cytometry marker separates an indolent leukemic disorder (`CLL`) from an aggressive lymphoma invading GI polyps (`Mantle cell`).
3. **`LAP` score & `JAK2/EPO` separate benign vs. clonal proliferations (`H22`):** **↓↓`LAP` + `t(9;22)` = CML** (vs. `↑↑LAP` leukemoid reaction); **↓`EPO` + `JAK2 V617F` = PV** (vs. `↑EPO` COPD/altitude/RCC).
4. **Preventing organ catastrophes:** Rapid high-turnover lysis (**Burkitt `t(8;14)` / `ALL` / `venetoclax`**) needs **`allopurinol` or `rasburicase`**; **IgM Waldenström hyperviscosity** needs **emergent plasmapheresis**; **Multiple Myeloma** needs **whole-body low-dose CT / PET-CT** (bone scans miss pure lytic lesions!) + hydration to protect tubules from **Bence–Jones casts**; **AL amyloid** requires immunofixation + **Congo red** BEFORE cardiac therapy (`H21`).

## Related Lectures & Notes

- [[Heme-Onc/Lecture/H14 Pathology of Malignant Hematology - Detailed Notes|H14 Malignant Heme Path]] · [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes|H20 Leukemias & Lymphomas]] · [[Heme-Onc/Lecture/H21 Plasma Cell Dyscrasias - Detailed Notes|H21 Plasma Cell Dyscrasias]] · [[Heme-Onc/Lecture/H22 Myeloproliferative Neoplasms - Detailed Notes|H22 MPNs]] · [[Heme-Onc/Study Material/Drugs/Targeted Small-Molecule and Monoclonal Antibody Therapies|Targeted & mAb Therapies]]
