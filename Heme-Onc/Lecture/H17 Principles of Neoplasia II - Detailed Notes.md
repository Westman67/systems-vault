---
title: H17 Principles of Neoplasia II - Detailed Notes
lecture_id: H17
module: Heme-Onc
system: Heme-Onc
exam_unit: Unit 4 - Neoplasia, Oncology and Chemotherapy
exam_priority: high
lecturer: Patrick Lento, M.D.
type: detailed-lecture-note
status: complete
source_manifest: Heme-Onc/Other/Production/H17 - Principles of Neoplasia II/lecture-manifest.json
cssclasses:
  - study-guide
---

# H17 — Principles of Neoplasia II

> [!summary] Lecture in one minute
> - Carcinomas (~90% of adult cancers) split morphologically into **adenocarcinomas** (glands, papillary fronds, or **mucin / signet-ring cells**) and **squamous cell carcinomas** (**keratin pearls** and **desmosomes** / cytokeratin IHC), whereas sarcomas form mesenchymal matrices (unmineralized osteoid in **osteosarcoma**) and spread early hematogenously.
> - Driver mutations corrupt four targets — **proto-oncogenes** (1 mutated allele = gain-of-function; **RAS ~30%**, MYC, HER2, BCR-ABL, BCL2), **tumor suppressor genes** (2 hits = loss-of-function; **TP53 >75%**, RB, APC, PTEN, BRCA1/2, MLH1/MSH2), apoptosis genes, and DNA repair genes.
> - Malignant progression requires clonal selection, **Warburg aerobic glycolysis** (basis of **FDG-PET**), immune evasion (**PD-L1** engaging **PD-1** on CD8⁺ T cells; **TGF-β**), **HIF-1α/VHL-driven VEGF angiogenesis** (at **1–2 mm**), and **EMT** (invasion + **desmoplastic stromal reaction**).
> - **Stage (TNM)** outweighs histologic **grade** for prognosis; **paraneoplastic syndromes** reflect ectopic mediators *not* native to the tissue of origin, while molecular profiling guides imatinib, trastuzumab, bevacizumab, erlotinib, tamoxifen, and checkpoint inhibitors.

> [!important] Exam & board cues
> - Translocation rule (Dr. Lento): Memorize translocations that are diagnostic or have targeted therapies — **`t(9;22)` (*BCR-ABL*, CML → imatinib)**, **`t(14;18)` (*BCL2* near IgH, follicular lymphoma → evades apoptosis)**, and **`t(8;14)` (*MYC* near IgH, Burkitt lymphoma → hyperproliferation)**.
> - Two genetic paths to colon cancer: Classic **adenoma-carcinoma sequence** (**APC loss → β-catenin nuclear proliferation → KRAS → late TP53 loss**; germline = **FAP**, colectomy before age 30) vs. **HNPCC/Lynch syndrome** (**MLH1/MSH2** mismatch repair defect → invades without a prominent exophytic polyp stage).
> - Paraneoplastic trap: **RCC making EPO** is *NOT* classically paraneoplastic because normal kidney makes EPO; **HCC making EPO** or **squamous lung cancer making PTHrP** *is* paraneoplastic.
> - Bone mets mnemonic: **"BLT with a Kosher Pickle"** — **B**reast, **L**ung, **T**hyroid, **K**idney, **P**rostate. Pair lung → adrenals/brain (chest CT includes adrenals) and colon → liver.

---

## 1. Histopathology of Major Malignant Lineages

- Adult malignancy breakdown: **Carcinomas (~90%)** > **Leukemias/Lymphomas (~10%)** > **Sarcomas (rare)** (osteosarcoma shows a bimodal age curve: <30 yr at bone metaphysis sparing the epiphyseal plate, plus a secondary peak at 40–60 yr from prior radiation/bone disease).
- Adenocarcinoma diagnostic criteria:
  - Glandular or papillary architecture (fibrovascular cores lined by malignant epithelium) or **mucin production** (extracellular or intracellular).
  - **Signet-ring cells:** Intracellular mucin vacuole pushes a hyperchromatic nucleus to the periphery; marks poorly differentiated, aggressive, metastasis-prone adenocarcinoma (always reported even when focal).
  - Gross growth can combine exophytic (polypoid intraluminal) and endophytic (mural infiltrating, serosa-puckering) components.
- Squamous Cell Carcinoma (SCC) diagnostic criteria:
  - **Keratinization** (pink cytoplasm or extracellular **keratin pearls**) and/or **intercellular bridges (desmosomes)**.
  - Poorly differentiated SCC lacking pearls/bridges is confirmed with **cytokeratin IHC** or EM desmosomes.
- Mesenchymal sarcomas: Look for matrix production or necrosis — osteosarcoma lays down **pink unmineralized osteoid (type I collagen)**; leiomyosarcoma shows hemorrhage and **geographic necrosis** distinguishing it from a whorled benign leiomyoma.

---

## 2. Molecular Carcinogenesis: Initiation, Selection, and Drivers

- Multi-step clonal progression: Solid tumors often carry 10,000–20,000 mutations at diagnosis; only causal **drivers** propel transformation (others are passengers).
  - Tumor initiation: Irreversible, non-lethal genotoxic DNA hit (or **DNA adduct** from alkylators, acetaldehyde, cigarette toxins, aflatoxin, vinyl chloride, nitrosamines, heavy metals). Must precede promotion.
  - Promoters: Non-mutagenic proliferative drivers (hormones, growth factors, chronic inflammation) expanding latent initiated cells.
  - Clonal selection & evolution: Ongoing mutations yield resistant subclones explaining tumor heterogeneity (primary vs. met genetics may diverge) and chemotherapy relapse.
- Oncogenic viruses (Dr. Lento's mechanisms):
  - HPV (DNA): Viral **E6** degrades **p53**; **E7** inactivates **RB** → loss of G1/S arrest.
  - HBV (DNA): Early viral integration disrupts host DNA sequence/expression.
  - HCV (RNA): Does not integrate; drives **chronic hepatic inflammation → cirrhosis → HCC**.
  - HIV: Causes profound **immunosuppression**, impairing immune surveillance (also note EBV, HHV-8, HTLV-1).

![[Heme-Onc/Other/Media/G1-Checkpoint.webp]]

![[Heme-Onc/Other/Media/Apoptosis.webp]]

### Oncogenes vs. Tumor Suppressor Genes

| Feature | Oncogenes (Mutated Proto-Oncogenes) | Tumor Suppressor Genes ("Gatekeepers") |
|---|---|---|
| Alleles Needed | **1 allele** sufficient (dominant gain-of-function) | **Both alleles** inactivated (**two-hit** loss-of-function) |
| Car Analogy | Stuck **gas pedal** | Failed **brakes** (permits genomic instability) |
| Normal Function | Growth factor receptors, signal transduction, transcription, anti-apoptosis | Cell-cycle checkpoint arrest (p53, RB), DNA repair (BRCA1/2, MLH1/MSH2), apoptosis |
| Classic Examples & Mechanisms | Point mutation: **RAS** (~30% of cancers; loses **GTPase** → constitutively "on")<br>Translocation: **`t(9;22)` BCR-ABL**, **`t(14;18)` BCL2**, **`t(8;14)` MYC**<br>Amplification: **HER2/neu** (20–30% breast), MYC, EGFR | **TP53 ("guardian of the genome", >75% of cancers):** induces **p21** (inhibits CDK/DNA pol → arrest), DNA repair, apoptosis, & **thrombospondin-1** (anti-angiogenic)<br>**RB:** holds E2F off until CDK4/6-Cyclin D phosphorylation<br>**APC:** corrals **β-catenin** to block nuclear proliferation<br>PTEN, BRCA1/2, MLH1/MSH2 |

![[Heme-Onc/Other/Media/Imatinib.webp]]

### Two Genetic Pathways to Colorectal Carcinoma

1. Classic Adenoma–Carcinoma Sequence (~70% sporadic; germline = **FAP**):
   - Biallelic **APC** loss → free **β-catenin** enters the nucleus to drive proliferation → **KRAS** mutation (polyp growth) → late **TP53** loss (invasive carcinoma).
   - FAP: Inherited germline *APC* hit → hundreds–thousands of polyps; **colectomy before age 30** prevents inevitable CRC.
2. **HNPCC / Lynch Syndrome** (DNA mismatch repair pathway):
   - Mutations in **MLH1 / MSH2** → flat/endophytic invasive carcinoma arising **without** a prominent exophytic polyp stage.

---

## 3. Metabolic Reprogramming, Immune Evasion, Angiogenesis, and Spread

- **Warburg Effect (Aerobic Glycolysis):** Cancer cells upregulate glucose transporters and glycolytic enzymes to run glycolysis *even with abundant O₂*, shunting pyruvate carbons into biosynthetic pathways for proliferation. Basis of **FDG-PET** imaging.

![[Heme-Onc/Other/Media/PD-1-or-PD-L1.webp]]

- Immune Surveillance & Evasion:
  - 1st line of defense: Intrinsic cell-cycle/DNA-repair checkpoints; 2nd line: **NK cells** and **cytotoxic CD8⁺ T cells**.
  - Tumor evasion: Overexpression of **PD-L1** engages **PD-1** on CD8⁺ T cells (exhaustion/apoptosis); secretion of **TGF-β** suppresses antitumor immunity.
- Angiogenesis: Beyond **1–2 mm**, diffusion fails → hypoxia stabilizes **HIF-1α** (normally degraded via **VHL** protein) → stimulates **VEGF** → sprouts leaky neovessels supporting growth and hematogenous escape.

![[Heme-Onc/Other/Media/VEGF-Inhibitors.webp]]

### Invasion, Metastatic Routes, and Tropisms

- **Epithelial-to-Mesenchymal Transition (EMT):** Discohesion (loss of E-cadherin) → ECM breakdown (matrix metalloproteinases / collagenase) → diapedesis into thin-walled veins or lymphatics → distant extravasation.
- **Desmoplastic reaction:** Dense collagenous stromal "wound-repair" response around invasive carcinoma; explains the rock-hard palpability of breast cancers (often present years before becoming palpable).
- Spread pathways & organ tropisms:
  - Lymphatic (carcinomas first): Spreads sequentially to the **sentinel lymph node**, then drains back into venous blood.
  - Hematogenous (sarcomas + select carcinomas like RCC): Frequent lung/liver mets (25–50% of osteosarcomas have mets at diagnosis).
  - Body cavity seeding: Classically ovarian carcinoma across peritoneum.
  - Organ tropisms: Lung → **adrenals, brain**; Colon → **liver**; Bone → **BLT-KP** (Breast, Lung, Thyroid, Kidney, Prostate).

---

## 4. Clinical Manifestations & Paraneoplastic Syndromes

Local symptoms reflect anatomy (central airway mass causing dyspnea/wheezing, or left lung tumor invading the **recurrent laryngeal nerve** under the aortic arch → **hoarseness**). Systemic manifestations include fever, cachexia, hypercoagulability, infection risk, distant mets, and **paraneoplastic syndromes** (remote effects caused by ectopic mediators *not* indigenous to the tissue of origin):

| Paraneoplastic Syndrome | Classic Malignancy | Mediator / Mechanism |
|---|---|---|
| Hypercalcemia | **Squamous cell lung carcinoma** | **PTHrP** (PTH-like substance) |
| Cushing syndrome | **Small cell lung carcinoma (SCLC)** | Ectopic **ACTH** |
| SIADH (hyponatremia) | **Small cell lung carcinoma (SCLC)** | Ectopic **ADH** |
| Hypoglycemia | Select sarcomas | Insulin-like substance |
| Polycythemia | **Hepatocellular carcinoma (HCC)** *(RCC making native EPO is not classically paraneoplastic)* | Ectopic **EPO** |
| Myasthenic / Neuromuscular | **Small cell lung carcinoma (SCLC)** | Immunologic (autoantibodies) |
| Acanthosis nigricans | **Gastric** & other GI carcinomas | Epidermal growth factor (**EGF**) receptor stimulation |

---

## 5. Diagnosis, Grade vs. Stage (TNM), and Targeted Therapy

- Gold standard: **Histologic morphology** on adequate tissue biopsy/excision (always supply clinical history; **cytology/FNA/Pap** lacks architecture and **cannot verify invasion**).
- Pathologist deliverables beyond molecular genetics: Confirm/exclude malignancy, assign grade, verify resection margins ("no ink on tumor"), assess lymphovascular invasion and depth of invasion, and evaluate neoadjuvant treatment response (target **≥90% tumor necrosis** after chemo/RT).
- Tumor markers (e.g., PSA): Poor standalone screening/diagnostic tests, but valuable to track treatment response and recurrence.
- **Stage vs. Grade:** **Stage** (anatomic spread via **TNM**: Tumor size/invasion, Nodes N0–N3, Metastases M0 vs. M1) **typically outweighs grade** for prognosis and therapy selection.
- Precision oncology & targeted agents taught in H17:
  - Tamoxifen (1990): First targeted therapy; **ER antagonist** in ER⁺ breast cancer.
  - **Trastuzumab (Herceptin):** Anti-**HER2/neu** mAb (overexpressed in 20–30% of breast cancers); blocks signaling and recruits **NK-cell ADCC**.
  - **Imatinib (Gleevec):** **BCR-ABL** tyrosine kinase inhibitor in CML (`t(9;22)`).
  - Bevacizumab (Avastin): Anti-**VEGF** mAb inhibiting angiogenesis.
  - Erlotinib (Tarceva): Small-molecule **EGFR** tyrosine kinase inhibitor.
  - Checkpoint inhibitors & CAR-T: Anti-**PD-1/PD-L1** antibodies restore CD8⁺ T-cell killing; adoptive CAR-T therapy engineers T-cell receptors against tumor surface antigens.

---

## Lecture Slide Visuals

| ![[Heme-Onc/Other/Media/H17/Distinctive features of Adenocarcinoma - Histology (p4).webp\|340]] | ![[Heme-Onc/Other/Media/H17/Distinctive features of Adenocarcinoma - Histology (p4) (2).webp\|340]] |
|---|---|
| *Lecture Slides, H17 · Distinctive features of Adenocarcinoma, p. 4* | *Lecture Slides, H17 · Distinctive features of Adenocarcinoma, p. 4* |

| ![[Heme-Onc/Other/Media/H17/Normal Colon - Histology (p5).webp\|340]] | ![[Heme-Onc/Other/Media/H17/Growth characteristics seen grossly Exophytic vs. Endophytic - Diagram (p6).webp\|340]] |
|---|---|
| *Lecture Slides, H17 · Normal Colon, p. 5* | *Lecture Slides, H17 · Growth characteristics seen grossly: Exophytic vs. Endophytic, p. 6* |

| ![[Heme-Onc/Other/Media/H17/Distinctive features of Squamous Cell Carcinoma - Histology (p7).webp\|340]] | ![[Heme-Onc/Other/Media/H17/Distinctive features of Squamous Cell Carcinoma - Histology (p7) (2).webp\|340]] |
|---|---|
| *Lecture Slides, H17 · Distinctive features of Squamous Cell Carcinoma, p. 7* | *Lecture Slides, H17 · Distinctive features of Squamous Cell Carcinoma, p. 7* |

| ![[Heme-Onc/Other/Media/H17/Osteosarcoma - Histology (p8).webp\|340]] | ![[Heme-Onc/Other/Media/H17/Leiomyoma vs. Leiomyosarcoma - Histology (p9).webp\|340]] |
|---|---|
| *Lecture Slides, H17 · Osteosarcoma, p. 8* | *Lecture Slides, H17 · Leiomyoma vs. Leiomyosarcoma, p. 9* |

| ![[Heme-Onc/Other/Media/H17/Leiomyoma vs. Leiomyosarcoma - Gross (p9).webp\|340]] | ![[Heme-Onc/Other/Media/H17/Mechanisms of activation of oncogenes - EM (p30).webp\|340]] |
|---|---|
| *Lecture Slides, H17 · Leiomyoma vs. Leiomyosarcoma, p. 9* | *Lecture Slides, H17 · Mechanisms of activation of oncogenes, p. 30* |

| ![[Heme-Onc/Other/Media/H17/Colonic Polyps (aka Colonic Adenomas) - Gross (p41).webp\|340]] | ![[Heme-Onc/Other/Media/H17/Desmoplastic Reaction - Histology (p48).webp\|340]] |
|---|---|
| *Lecture Slides, H17 · Colonic Polyps (aka Colonic Adenomas), p. 41* | *Lecture Slides, H17 · Desmoplastic Reaction, p. 48* |

| ![[Heme-Onc/Other/Media/H17/Clinical Manifestations - Diagram (p49).webp\|340]] | ![[Heme-Onc/Other/Media/H17/Limitations of Histopathology - Histology (p58).webp\|340]] |
|---|---|
| *Lecture Slides, H17 · Clinical Manifestations, p. 49* | *Lecture Slides, H17 · Limitations of Histopathology, p. 58* |

| ![[Heme-Onc/Other/Media/H17/Limitations of Histopathology - Histology (p58) (2).webp\|340]] | ![[Heme-Onc/Other/Media/H17/Targeted Therapy in Breast Cancer - Histology (p66).webp\|340]] |
|---|---|
| *Lecture Slides, H17 · Limitations of Histopathology, p. 58* | *Lecture Slides, H17 · Targeted Therapy in Breast Cancer, p. 66* |

## Navigation

- [[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Lecture/Lecture Index|Lecture Index]]
- [[Heme-Onc/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]] · [[Heme-Onc/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]] · [[Heme-Onc/Study Material/Conditions/Comparator/Principles of Neoplasia and Inherited Cancer Syndromes|Principles of Neoplasia and Inherited Cancer Syndromes]] · [[Heme-Onc/Study Material/Drugs/Drug Comparator|Drug Comparator]]
- Related: [[Heme-Onc/Lecture/H13 Principles of Neoplasia I - Detailed Notes|H13 Principles of Neoplasia I]] · [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes|H16 Introduction to Clinical Oncology]] · [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes|H20 Leukemias and Lymphomas]] · [[Heme-Onc/Lecture/H24 Inherited Cancer Predisposition Syndromes - Detailed Notes|H24 Inherited Cancer Predisposition Syndromes]] · [[Heme-Onc/Lecture/H25 Cancer Chemotherapy and Pharmacology of Malignancy - Detailed Notes|H25 Cancer Chemotherapy and Pharmacology of Malignancy]] · [[Heme-Onc/Lecture/H26 Hematology and Oncology NBME Review and Neoplasia TBL - Detailed Notes|H26 Hematology and Oncology NBME Review and Neoplasia TBL]]
