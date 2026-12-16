---
title: Acute and Chronic Leukemias and Myeloproliferative Neoplasms
type: condition-comparator
system: Heme-Onc
topic: leukemias and myeloproliferative neoplasms
status: active
cssclasses:
  - study-guide
---

# Acute and Chronic Leukemias and Myeloproliferative Neoplasms

[[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Study Material/Conditions/Comparator/Heme-Onc - Condition Comparators|Condition Comparators]] · [[Heme-Onc/Study Material/Conditions/Heme-Onc - Conditions Quick HY Review|Conditions Quick HY Review]] · [[Heme-Onc/Study Material/Integration/From Cytogenetics and Morphology to Hematologic Malignancy Therapy|Heme Malignancy Integration]]

> [!info] How to use this note
> - Separates **acute (`≥20% blasts`) vs. chronic leukemias** (`H14`, `H20`) and contrasts the BCR-ABL-positive **CML** against classic **Philadelphia-negative MPNs (`PV, ET, PMF`)** and reactive **leukemoid reaction** (`H22`)

## 1. Acute & chronic leukemias compared (`H14`, `H20`)

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    L{"Leukocytosis / Cytopenia / Marrow Biopsy"}
    L -->|"≥20% Blasts (Acute onset: fever,<br/>bleeding, bone pain, fatigue)"| AC{"Myeloid vs Lymphoid lineage?"}
    AC -->|"MPO+, Auer rods,<br/>CD13 / CD33 / CD117"| AML["AML (Older adults)<br/>Check t(15;17) PML-RARA (APL)!<br/>DIC emergency → ATRA + Arsenic"]
    AC -->|"TdT+, MPO-"| ALL["ALL (Children B-ALL #1; Adolescent T-ALL mediastinal)<br/>CHECK CNS & TESTES!<br/>t(12;21) good vs t(9;22) Ph+"]
    L -->|"Mature-appearing cells (<20% blasts)"| CH{"Predominant cell & key driver"}
    CH -->|"Mature B-lymphocytes + smudge cells<br/>(CD5+, CD19+, CD20+, CD23+)"| CLL["CLL / SLL (Most common adult leukemia)<br/>Autoimmune warm AIHA · Richter to DLBCL<br/>BTKi (ibrutinib/acalabrutinib) / venetoclax"]
    CH -->|"Hair-like projections, pancytopenia + massive spleen,<br/>dry tap (TRAP+, BRAF V600E)"| HCL["Hairy Cell Leukemia<br/>Cladribine (2-CdA) curative response!"]
    CH -->|"All myeloid maturity stages (bands/metamyelocytes),<br/>basophilia, ↓LAP, t(9;22) BCR-ABL"| CML["CML<br/>TKIs (Imatinib / Dasatinib)<br/>Watch blast crisis!"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class AC,CH,L dec
    class AML,ALL,CLL,HCL,CML out
```

| Disorder | Typical age & smear | Cytogenetics & immunophenotype | Clinical hallmark & key treatment |
|---|---|---|---|
| **B-ALL (`~85%`) & T-ALL (`~15%`)** | **Children `#1` cancer (`B-ALL`, Down syndrome risk)** vs. **teen male (`T-ALL` thymic mass)**; high-NC immature lymphoblasts | **`TdT+` (marker of ALL!)**, `MPO−`; B-ALL (`CD10/CALLA+, CD19, CD20`); **`t(12;21)` ETV6-RUNX1 = favorable**, **`t(9;22)` Ph+ = poor** | **Bone pain, hepatosplenomegaly, lymphadenopathy, CNS/testicular sanctuary relapse (`give intrathecal MTX!`)**; **T-ALL** → SVC obstruction / stridor (`CD2–CD8`); multi-agent chemo + **Tumor Lysis prophylaxis** (`allopurinol/rasburicase`) |
| **Acute Myeloid Leukemia (`AML`)** | **Median age ~65–70 yr** (prior **alkylators/radiation/MDS**, Down syndrome `AMKL M7`); myeloblasts | **`MPO+` (`Auer rods`!)**, `CD13, CD33, CD117, CD34`; **M5 monocytic** infiltrates **gums (`gingival hyperplasia`)**; myeloid sarcoma mass | **`"7 + 3"` (`cytarabine + anthracycline`)**, **FLT3** (`midostaurin`) / **IDH1/2** (`ivosidenib/enasidenib`) targeted; watch neutropenic sepsis |
| **Acute Promyelocytic Leukemia (`APL`)** | Abnormal hypergranular promyelocytes with **multiple Auer rods ("faggot cells")** | **`t(15;17)` → `PML::RARA` fusion** retinoic-acid receptor block | **Life-threatening DIC medical emergency!** Start **ATRA (`all-trans retinoic acid`) + Arsenic trioxide** IMMEDIATELY (differentiation without heavy chemo → watch *differentiation syndrome* fever/effusions → steroids!) |
| **CLL / SLL** | **Most common adult leukemia (`~70 yr`)**; fragile mature lymphocytes forming **smudge cells** on smear | **Co-expresses `CD5+` AND `CD23+`** (`+ CD19, CD20 weak`; **Mantle cell is `CD5+ CD23− Cyclin D1+`**!) | Often asymptomatic incidental lymphocytosis; hypogammaglobulinemia (infections `#1` death), warm AIHA, **Richter transformation → DLBCL**; **BTK inhibitors (`ibrutinib/zanubrutinib`) / BCL-2i (`venetoclax`) + obinutuzumab** |
| **Hairy Cell Leukemia (`HCL`)** | Middle-aged men; lymphocytes with **fine hair-like cytoplasmic projections** | **`BRAF V600E` (~100%)**, **`TRAP+`**, `CD11c+, CD25+, CD103+` | **Massive splenomegaly + pancytopenia/monocytopenia + marrow fibrosis (`dry tap`, NO lymphadenopathy!)**; **`Cladribine` (`purine analog`)** induces durable remission |

## 2. Myeloproliferative neoplasms (`CML` vs. `PV` vs. `ET` vs. `PMF` vs. `Leukemoid Reaction`, `H22`)

![[Heme-Onc/Other/Media/CML.webp|760]]

| Entity | Genetic driver & key lab | Smear & bone marrow | Distinguishing symptoms & first-line |
|---|---|---|---|
| **CML** | **`t(9;22)` Philadelphia chromosome → `BCR-ABL1` constitutive tyrosine kinase**; **`↓↓LAP` (`leukocyte alkaline phosphatase`) score!** | Marked leukocytosis (often `>100k`) spanning **every neutrophil maturation step** + **basophilia & eosinophilia**; hypercellular marrow | Splenomegaly, night sweats, **left shift without toxic granulation**; **Tyrosine kinase inhibitors (`imatinib`, `dasatinib/nilotinib`)**; untreated → **accelerated / blast crisis (`AML` ~2/3 or `ALL` ~1/3)** |
| **Leukemoid Reaction** *(Benign mimic!)* | Reactive neutrophil surge to **severe infection / trauma / steroids / G-CSF**; **`NO t(9;22)`** | **`↑↑LAP` score**, **toxic granulation, Döhle bodies**, rarely `>50–100k` or basophilia | Treat underlying infection/inflammation — NOT a neoplasm! |
| **Polycythemia Vera (`PV`)** | **`JAK2 V617F` (`95–98%`)** or exon 12; **`↓Serum EPO` (autonomous RBC production — vs. ↑EPO in hypoxia/RCC/smoking secondary erythrocytosis!)** | ↑↑Hb/Hct (`often >16.5/49 M, >16/48 F`), **trilineage hyperplasia** (↑WBC & ↑Plt too!) | **Aquagenic pruritus (`mast-cell histamine` after warm shower!)**, **erythromelalgia** (burning red hands/feet), plethora, **Budd–Chiari/arterial thrombosis**, **gout**; **Phlebotomy (`target Hct <45%`) + low-dose aspirin** ± **[[Heme-Onc/Study Material/Drugs/Hematopoietic Growth Factors and Transfusion Adjuncts\|hydroxyurea]] / ruxolitinib** |
| **Essential Thrombocythemia (`ET`)** | **`JAK2 V617F` (~50–60%), `CALR` (~20–25%), `MPL` (~3–5%)**; rule out reactive iron-deficiency/post-splenectomy thrombocytosis | **Isolated sustained platelets (`≥450k`, often >1,000k)** + large hyperlobated marrow megakaryocytes | Microvascular headaches/erythromelalgia, paradoxical thrombosis **or bleeding** when extreme (`>1.5M` consumes HMW vWF — acquired vWD!); **low-dose aspirin** + hydroxyurea if high risk |
| **Primary Myelofibrosis (`PMF`)** | **`JAK2` (~60%), `CALR` (~25%), `MPL` (~5–10%)** → megakaryocytes secrete **PDGF & TGF-β** stimulating marrow fibroblasts | **`Teardrop RBCs` (`dacrocytes`)**, **leukoerythroblastic smear (`nucleated RBCs + immature granulocytes`)**, **marrow reticulin/collagen fibrosis → `DRY TAP`!** | **Massive splenomegaly (`extramedullary hematopoiesis`)**, early satiety, hypercatabolic B symptoms; **Ruxolitinib (`JAK1/2 inhibitor`)**; **allo-HSCT** only curative option |

![[Heme-Onc/Other/Media/Imatinib.webp|740]]

## 3. Related

[[Heme-Onc/Lecture/H14 Pathology of Malignant Hematology - Detailed Notes|H14 Malignant Heme Path]] · [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes|H20 Leukemias & Lymphomas]] · [[Heme-Onc/Lecture/H22 Myeloproliferative Neoplasms - Detailed Notes|H22 MPNs]] · [[Heme-Onc/Study Material/Conditions/Comparator/Lymphomas and Plasma Cell Dyscrasias|Lymphomas & Plasma Cell Comparator]] · [[Heme-Onc/Study Material/Drugs/Targeted Small-Molecule and Monoclonal Antibody Therapies|Targeted & mAb Therapies]]
