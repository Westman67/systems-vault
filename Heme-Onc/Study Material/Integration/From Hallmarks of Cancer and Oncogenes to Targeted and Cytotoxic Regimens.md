---
title: From Hallmarks of Cancer and Oncogenes to Targeted and Cytotoxic Regimens
type: integration
system: Heme-Onc
exam_unit: Unit 4 - Neoplasia, Oncology and Chemotherapy
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From Hallmarks of Cancer and Oncogenes to Targeted and Cytotoxic Regimens

[[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Study Material/Conditions/Comparator/Principles of Neoplasia and Inherited Cancer Syndromes|Neoplasia & Inherited Syndromes Comparator]] · [[Heme-Onc/Study Material/Drugs/Heme-Onc - Drug Comparator|Heme-Onc Drug Comparator]] · [[Heme-Onc/Study Material/Study Guide/Heme-Onc - Comprehensive Study Guide|Comprehensive Study Guide]]

> [!summary] Core reasoning chain (`H13`, `H16`–`H19`, `H24`–`H25`)
> Connect **hallmark molecular drivers** (constitutive growth signaling, G1/S checkpoint loss via **`RB`/`TP53`**, apoptosis evasion via **`BCL2`**, DNA repair loss via **`BRCA`/`MMR`**, angiogenesis via **`VEGF`**, and immune checkpoint evasion via **`PD-1/CTLA-4`**) directly to whether a tumor responds to **cell-cycle cytotoxic chemotherapy**, **fractionated radiation**, **synthetic-lethality targeted `-ibs`/`-mabs`**, or **checkpoint immunotherapy**.

## 1. End-to-end carcinogenesis to therapeutic lever flow

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["Tumor Biology Assessment<br/>Morphology + Growth Fraction + Driver Assay"] --> B{"Dominant Hallmark / Vulnerability?"}
    B -->|"High Growth Fraction /<br/>Rapid Cycling (ALL, Burkitt, Testicular)"| B1["Cell-Cycle Specific + Alkylators<br/>S-phase (MTX, 5-FU, Ara-C) · M-phase (Vinca/Taxane)<br/>Prophylaxis: Hydration + Allopurinol/Rasburicase (TLS!)"]
    B -->|"Gain-of-Function Kinase /<br/>Amplified Receptor (BCR-ABL, HER2, JAK2)"| B2["Targeted Small Molecules / mAbs<br/>Imatinib (BCR-ABL), Ruxolitinib (JAK2),<br/>Trastuzumab (HER2), Rituximab (CD20 — check HBV!)"]
    B -->|"DNA Repair Defect / Apoptotic Block<br/>(BRCA HRD, MSI-high MMR, BCL2)"| B3["Precision Exploits<br/>BRCA → PARP inhibitor (Olaparib)<br/>Lynch MSI-H → PD-1 Pembrolizumab<br/>CLL BCL2 → Venetoclax"]
    B -->|"Localized Gross Tumor Bed<br/>(Spares distant organs / radiosensitive)"| B4["Surgery + Fractionated Radiation<br/>4 Rs (Repair, Repopulation, Redistribution G2/M,<br/>Reoxygenation) ± Brachytherapy"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class A,B dec
    class B1,B2,B3,B4 out
```

![[Heme-Onc/Other/Media/Cell-Cycle-Inhibitor-Locations.webp|740]]

## 2. Connecting oncogenic mechanism to modality & toxicity trap

| Hallmark / lesion (`H13`, `H16`–`H17`, `H24`) | Canonical driver & inherited correlate | Precision vs. cytotoxic modality (`H19`, `H25`) | High-yield clinical trap & rescue |
|---|---|---|---|
| **G1/S checkpoint loss & uncontrolled proliferation** | **`RB1`** loss (`retinoblastoma → osteosarcoma`), **`TP53`** loss (`Li-Fraumeni SBLA`), **`RAS/RAF`** GTPase activation | Rapidly cycling tumors (`leukemia, lymphoma, testicular, choriocarcinoma`) hit by **S-phase antimetabolites** (`MTX, 5-FU, Ara-C, 6-MP`) + **M-phase** (`vincristine, paclitaxel`) | Slow-growing solid carcinomas (`10%` growth fraction) respond poorly to chemo alone; **avoid diagnostic/therapeutic radiation in `RB1` & `Li-Fraumeni TP53`** (`↑secondary sarcoma`)! |
| **Defective DNA damage repair (`HRD` / `MMR`)** | **`BRCA1/2`** (`HBOC`) · **`MLH1/MSH2` (`Lynch MSI-H`)** · Ionizing radiation double-strand breaks | **Cisplatin/carboplatin** + **Alkylators (`cyclophosphamide`)** cross-link DNA across all phases; **`PARP` inhibitors (`olaparib`)** kill `BRCA`-deficient cells (`synthetic lethality`); **Lynch `MSI-H` → `PD-1` pembrolizumab** | **`Cyclophosphamide`** is an inactive **prodrug** needing hepatic CYP activation (`H25`); **`Acrolein` → hemorrhagic cystitis** prevented by **hydration + `Mesna`**; **`Cisplatin`** requires aggressive **NS hydration + `amifostine`** |
| **Evasion of apoptosis & receptor tyrosine kinase addiction** | **`t(14;18) BCL2`** (Follicular), **`t(9;22) BCR-ABL`** (CML/Ph+ ALL), **`HER2`** amplification, **`RET` (`MEN2`)** | **`Imatinib / Dasatinib`** (`BCR-ABL`), **`Venetoclax`** (`BCL2` mimic), **`Trastuzumab`** (`HER2`), **`Rituximab`** (`CD20`) + **`CHOP`** | **Anthracyclines (`doxorubicin`) + `Trastuzumab`** both risk cardiomyopathy (`Dexrazoxane` prevents anthracycline free-radical injury); **`Rituximab`** can reactivate **latent `HBV`**! |
| **Tumor angiogenesis & hypoxia** | **`VHL` loss → `↑HIF-1α` → `↑VEGF`** (`RCC`) · Hypoxic tumor cores resist radiation | **`Bevacizumab`** (anti-VEGF mAb) · **Fractionated XRT** exploits **`4 Rs`** (**reoxygenation** supplies `O₂` for permanent free-radical DNA breaks; normal tissues **repair** between fractions) | **`Bevacizumab`** causes **hypertension, impaired wound healing, GI perforation, hemorrhage/clots**; **hypoxic cores** need radiosensitizing `O₂`/fractionation (`G2/M` redistribution) |
| **T-cell immune checkpoint escape** | Tumor **`PD-L1`** engages **`PD-1`** (`effector exhaustion`); stromal **`CTLA-4`** blocks priming | **`Pembrolizumab / Nivolumab` (`PD-1`)**, **`Atezolizumab` (`PD-L1`)**, **`Ipilimumab` (`CTLA-4`)** — especially **Lynch `MSI-high`**, melanoma, NSCLC | **Immune-related adverse events (`irAEs`)**: autoimmune **colitis, hypophysitis (`CTLA-4`), thyroiditis, pneumonitis, myocarditis** → treat promptly with **high-dose corticosteroids** |

![[Heme-Onc/Other/Media/VEGF-Inhibitors.webp|720]]

## 3. Clinical decision checkpoints (`H16`, `H18`–`H19`, `H24`–`H25`)

1. **Grading vs. staging dictates therapy intensity (`H17`, `H18`):** Microscopic **grade** reflects histologic differentiation (`anaplasia, mitoses, loss of polarity`), whereas **`TNM` clinical/pathologic stage** is the strongest predictor of prognosis and separates **curative localized/adjuvant therapy** from **systemic palliation**.
2. **Preserve organ function with multimodality local control (`H16`, `H19`):** Dr. Halperin's Grasso module pediatric rhabdomyosarcoma cases demonstrate why **induction systemic chemotherapy + custom brachytherapy** (`inside-out` fractionated radioactive implant) cures local tumor while avoiding cystectomy/vaginectomy, hand amputation, or external-beam fibrosis/bone growth arrest.
3. **Rule out Pheochromocytoma before thyroidectomy in `RET` `MEN2` (`H24` → Endo overlap):** Prophylactic childhood total thyroidectomy prevents medullary thyroid carcinoma in `MEN2A/2B`, but plasma/urine metanephrines must always clear pheochromocytoma first (**α-blockade before β-blockade**) — see **[[Endo/Study Material/Integration/MEN Syndromes and Neuroendocrine Tumor Pathways|Endo MEN Integration]]**.

## Related Lectures & Notes

- [[Heme-Onc/Lecture/H13 Principles of Neoplasia I - Detailed Notes|H13 Neoplasia I]] · [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes|H16 Clinical Oncology]] · [[Heme-Onc/Lecture/H17 Principles of Neoplasia II - Detailed Notes|H17 Neoplasia II]] · [[Heme-Onc/Lecture/H18 Clinical Oncology Cases and Q&A - Detailed Notes|H18 Oncology Cases]] · [[Heme-Onc/Lecture/H19 Introduction to Radiation Oncology - Detailed Notes|H19 Radiation Oncology]] · [[Heme-Onc/Lecture/H24 Inherited Cancer Predisposition Syndromes - Detailed Notes|H24 Inherited Cancer Syndromes]] · [[Heme-Onc/Lecture/H25 Cancer Chemotherapy and Pharmacology of Malignancy - Detailed Notes|H25 Cancer Chemotherapy]]
- [[Heme-Onc/Study Material/Drugs/Antimetabolites and Cell-Cycle S-Phase Chemotherapy|Antimetabolites & S-Phase]] · [[Heme-Onc/Study Material/Drugs/Alkylating Agents and Platinum Compounds|Alkylators & Platinums]] · [[Heme-Onc/Study Material/Drugs/Microtubule, Topoisomerase, and Antitumor Antibiotic Agents|Microtubules, Topo & Antibiotics]] · [[Heme-Onc/Study Material/Drugs/Targeted Small-Molecule and Monoclonal Antibody Therapies|Targeted -ibs & -mabs]]
