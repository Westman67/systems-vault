---
title: H14 Pathology of Malignant Hematology - Detailed Notes
lecture_id: H14
module: Heme-Onc
system: Heme-Onc
exam_unit: Unit 3 - Hematologic Malignancies
exam_priority: high
lecturer: J. Weisberger, M.D.
type: detailed-lecture-note
status: complete
source_manifest: Heme-Onc/Other/Production/H14 - Pathology of Malignant Hematology/lecture-manifest.json
cssclasses:
  - study-guide
---

# H14 — Pathology of Malignant Hematology

> [!summary] Lecture in one minute
> - Hematologic neoplasms divide by lineage (myeloid vs lymphoid) and maturation: acute leukemias show **maturation arrest** (blasts **≥20%**), whereas MDS (ineffective hematopoiesis → cytopenias/dysplasia) and MPNs (effective unregulated hematopoiesis → cytoses) retain maturation (<20% blasts).
> - Diagnostic evaluation pairs morphology with flow cytometry (FSC size, SSC granularity), FISH (`2R2G` normal vs `1R1G2F` translocation), RT-PCR (**≤0.01%** sensitivity for fusion transcripts/MRD), and NGS (driver vs passenger mutations); **lymphoid clonality alone does not prove malignancy**.
> - **Auer rods** and **MPO+** define myeloid blasts (AML/APL), whereas **TdT+** and **MPO−** define lymphoid blasts (ALL/LBL); **CD34+** marks immature blasts across both lineages.
> - Mature B-cell lymphomas map to normal trizonal lymph node compartments: **CD5+ CD23+** (CLL/SLL), **CD5+ CD23−** with **`t(11;14)`** (mantle cell), **CD10+ BCL2+** (follicular), and CD5− CD10− (marginal zone/MALT), distinct from **CD30+ CD15+ Reed-Sternberg cells** in Hodgkin lymphoma and **CD138+ CD20−** myeloma.

> [!important] Exam & board cues
> - CD markers to memorize: CD3 (pan-T), CD4 (helper T / HIV target), **CD5** (pan-T + aberrant in CLL/SLL & mantle cell), CD8 (cytotoxic/suppressor T), **CD20** (pan-B / rituximab target), **CD30** (Reed-Sternberg cell), CD33 (pan-myeloid), **CD34** (non-lineage blast marker), CD117 (AML/APL/GIST), **CD138** (plasma cells).
> - Slide 33 lecturer correction: CLL/SLL is **CD5+ CD23+** (the slide erroneously printed `CD23-`); mantle cell lymphoma is **CD5+ CD23−**.
> - **Auer rods** are crystalline accumulations of MPO-rich lysosomes; finding even one establishes acute myeloid leukemia.
> - CML **`t(9;22)` (*BCR::ABL1*)** was the first discovered genetic link to human cancer (Peter Nowell, 1960); **imatinib** turned it into a chronic manageable disorder monitored by **RT-PCR** for major molecular response (MMR).
> - Follicular hyperplasia vs follicular lymphoma: Reactive follicles show a **"starry sky"** pattern of **tingible-body macrophages** clearing apoptosed **BCL2−** B cells; follicular lymphoma forms monotonous back-to-back **BCL2+** follicles and **paratrabecular marrow aggregates**.

---

## Hematopoietic Differentiation & Acute vs Chronic Framework

- A pluripotent hematopoietic stem cell (HSC) branches into two lineages:
  - Myeloid lineage: Unidirectional differentiation through morphologically distinct stages: **blast → promyelocyte → myelocyte → metamyelocyte → band → neutrophil** (plus monocytes, eosinophils, basophils, RBCs, and megakaryocytes whose cytoplasmic fragments form platelets).
  - Lymphoid lineage: Antigen-driven differentiation into B cells (named for the avian bursa of Fabricius), T cells (thymus), and NK cells.
- Acute vs chronic myeloid neoplasms:
  - Normal bone marrow: **≤3% blasts** (1–3% baseline; peripheral neutrophils circulate only ~8 hours, requiring continuous marrow regeneration).
  - Acute neoplasms (AML, ALL): Maturation arrest blocks differentiation into mature end cells, expanding **blasts to ≥20%** (or promyelocytes in APL) and causing marrow failure.
  - Chronic myeloid neoplasms (MDS, MPNs): **<20% blasts** (typically 1–19%); clones overproliferate while retaining the capacity to mature (higher blast counts such as 15% carry greater acute transformation risk than 3–5%).

---

## Diagnostic Methodologies in Hematopathology

| Method | Acquisition / Read Depth | Sensitivity | Primary Diagnostic & Monitoring Role |
|---|---:|---:|---|
| Light microscopy | Morphologic review | Qualitative | Blast %, Auer rods, dysplasia, lymph node architecture, Reed-Sternberg cells |
| Flow cytometry | 20,000 events | **0.1–0.5%** | 10–12 color surface/cytoplasmic immunophenotyping, light-chain clonality, acute leukemia/B-NHL |
| FISH | 500 nuclei | **0.5%** | DNA probes for aneuploidy & translocations (**2R2G** normal; **1R1G2F** fusion) |
| NGS | 40,000 reads | VAF 0.5–1% | Somatic driver vs passenger mutations; RNA→cDNA fusions; filters germline polymorphisms (≥1%) |
| RT-PCR | 40 cycles (~1 trillion amplicons) | **≤0.01%** | Most sensitive assay; detects RNA fusions (*BCR::ABL1*, *IGH::CCND1*) & tracks **MRD / MMR** |
| Cytogenetic karyotyping | 20 metaphases | 2/20 (10%) | Global chromosome survey; needs ≥2 identical abnormal metaphases to define a clone |

### Practical Principles & Genomic Caveats

- Flow cytometry: Requires viable cells in liquid suspension (blood, marrow aspirate, or disaggregated lymph node) and assumes population homogeneity.
  - **Forward scatter (FSC)** measures cell size; **side scatter (SSC)** measures internal complexity/granularity (neutrophils show high SSC from MPO granules; lymphocytes show low SSC).
  - **CD45** (pan-hematopoietic antigen present on nearly all hematopoietic cells except plasma cells) vs SSC separates neutrophils, monocytes, lymphocytes, and blasts (**dim/negative CD45**).
- FISH: Patient DNA is heat-denatured and hybridized with fluorescent probes. Normal diploid nuclei yield 2 red and 2 green signals (2R2G); a balanced translocation brings red and green probes together into **1R1G2F** (2 yellow fusion signals).
- PCR & NGS: PCR cycles DNA up to ~90°C using thermostable *Taq* polymerase extending 5′→3′. NGS shears DNA into a flow-cell library, sequences labeled nucleotides across tens of thousands of reads, and aligns against the reference human genome (`hg`).
- Genomic interpretation caveats:
  - DNA testing detects germline variants (e.g., *BRCA*, Lynch) and acquired somatic mutations: **driver mutations** confer selective growth or anti-apoptotic advantage, whereas **passenger mutations** accumulate secondarily without driving growth.
  - RNA testing (RT-PCR, RNA-NGS) detects post-transcriptional oncogenic fusions (*BCR::ABL1*, *IGH::CCND1*).
  - Lymphoid clonality ≠ malignancy: Reactive immune responses normally generate clonal or oligoclonal lymphocyte expansion to clear antigen before dying off. Once a malignant clone is established, its signature tracks **minimal residual disease (MRD)** for treatment stratification.

---

## High-Yield CD Markers & Lineage Stains

| Marker | Primary Specificity & Clinical Significance |
|---|---|
| CD3 | Pan-T-cell marker |
| CD4 | T-helper cells (HIV receptor) |
| **CD5** | Pan-T-cell marker; aberrantly expressed on B-cell **CLL/SLL** and **mantle cell lymphoma** |
| CD8 | Cytotoxic/suppressor T cells |
| **CD10** | **Germinal center** B-cell marker (follicular lymphoma, Burkitt lymphoma, subset DLBCL, B-ALL) |
| CD13, CD33 | Pan-myeloid antigens (AML) |
| **CD15, CD30** | Activation antigens on **Reed-Sternberg cells** in Classic Hodgkin lymphoma |
| CD19, **CD20**, CD22 | B-cell markers; **CD20** is the pan-B target of **rituximab** |
| **CD23** | **Positive in CLL/SLL**, **negative in mantle cell lymphoma** (key CD5+ discriminator) |
| **CD34** | Immature **blast marker** — not lineage-specific (positive in AML and ALL) |
| CD45 | Pan-hematopoietic antigen (dim/negative on blasts; **absent on plasma cells**) |
| CD117 (KIT) | Expressed in AML, APL, and GIST; TKI target |
| **CD138** (Syndecan) | **Plasma cells** (CD20−, CD45−, CD138+) |
| **MPO vs TdT** | **MPO+ / TdT− / Auer rods** = myeloid (AML/APL); **MPO− / TdT+** = lymphoid blasts (ALL/LBL) |

---

## Myeloid Neoplasms: MDS, MPNs, and Acute Leukemias

| Category | Maturation & Marrow Mechanism | Peripheral Blood & Marrow Hallmarks | Key Genetics & Trajectory |
|---|---|---|---|
| Myelodysplastic Neoplasms (MDS) | Intact maturation attempts with **ineffective hematopoiesis** (precursors die in marrow) | **Cytopenias** (anemia, thrombocytopenia, pancytopenia) + **dysplasia** (multinucleated/trilobed normoblasts, nuclear budding, open chromatin); blasts <20% | Unbalanced chromosomal gains/losses + somatic mutations; genetic instability → AML evolution |
| CML (*BCR::ABL1*+ MPN) | Effective, unregulated proliferation with **full maturation** | Leukocytosis spanning blast → myelocyte → metamyelocyte → band → neutrophil, basophilia/eosinophilia, thrombocytosis, **unilobar megakaryocytes** | **Philadelphia chromosome `t(9;22)` (*BCR::ABL1*)**; untreated progresses to **blast crisis** (80% AML, 20% ALL) |
| Non-CML MPNs (PV, ET, PMF) | Effective proliferation with megakaryocytic hyperplasia | ET: clustered/abutting large megakaryocytes without fibrosis.<br>PV/PMF: hypercellular marrow (loss of `100 − age` fat) → **swirling fibrosis** & extramedullary hematopoiesis (splenic megakaryocyte syncytia) | Point missense drivers: ***JAK2*, *MPL* (*MPL515*), *CALR***; median OS **ET (~20 yr) > PV (~13–18 yr) > PMF (~6 yr)** |
| Acute Myeloid Leukemia (AML) | **Maturation arrest** at blast stage (or promyelocyte in APL) | **≥20% myeloblasts**, MPO+, Auer rods, CD13+, CD33+, CD34+, CD117+, HLA-DR+ | De novo or secondary to MDS/MPN; MPAL (mixed phenotype) expresses both myeloid & lymphoid antigens |

### Chronic Myeloid Leukemia (`t(9;22)`) & TKI Therapy

- Discovered in 1960 by Peter Nowell at the University of Pennsylvania, the **Philadelphia chromosome `t(9;22)`** fuses *BCR* and *ABL1* into an unregulated tyrosine kinase driving three hallmarks: (1) increased cellular proliferation, (2) resistance to apoptosis, and (3) genetic instability.
- **Imatinib** (first-generation TKI, approved 2000) competitively occupies the BCR-ABL1 kinase domain to prevent substrate phosphorylation (e.g., GRB-2, SHC), converting CML from fatal blast crisis into a chronic disease monitored by RT-PCR for MMR.

![[Heme-Onc/Other/Media/CML.webp]]

![[Heme-Onc/Other/Media/Imatinib.webp]]

### Acute Leukemias: AML vs Precursor B-ALL

- AML (**MPO+ / TdT−**): CD13+, CD33+, CD34+, CD117+, HLA-DR+; morphologically ranges from AML with minimal maturation (sheets of blasts, minimal MPO) to AML with maturation (cytoplasmic MPO positivity alongside maturing bands/neutrophils). APL arrests at hypergranular promyelocytes with abundant Auer rods.
- Precursor B-ALL (**MPO− / TdT+**): Dim CD45, CD34+, CD19+, CD22+, CD10+, dim CD20. Terminal deoxynucleotidyl transferase (TdT) normally modifies light/variable receptor chains to generate antigenic diversity in immature lymphoid precursors, making it specific for lymphoid blasts rather than mature B cells or myeloblasts.

---

## Lymphoid Architecture & Non-Hodgkin Lymphomas

- Lymph nodes function as dynamic "subway stations" organized around a trizonal lymphoid follicle surrounded by paracortical T-cell zones:
  1. Germinal Center (GC): **CD10+**, **BCL2−** (antigen-selected B cells undergo somatic hypermutation and clonal amplification; unselected B cells apoptose and are engulfed by tingible-body macrophages).
  2. Mantle Zone: Dark cuff of **CD5+ CD10−** B cells ringing the GC.
  3. Marginal Zone: Outer halo of **CD5− CD10−** B cells with paler, more abundant cytoplasm.
- Flow cytometry clonality: Normal polyclonal B cells show an approximately 50:50 to 60:40 **kappa:lambda** ratio; **light-chain restriction** (pure kappa or pure lambda) marks a monoclonal B-cell population.
- Causes of lymphomagenesis: Decreased immune surveillance (HIV, post-transplant immunosuppression, primary immunodeficiency), chronic/primary antigenic stimulation, infectious agents, germline/somatic mutations, and secondary inflammation. Roughly 80% of lymphomas are B-cell (~77 WHO 5th-edition entities).

### Major B-Cell Lymphomas & Pathologic Discriminators

| Entity | Origin & Immunophenotype | Defining Translocation / Mechanism | Pathologic & Clinical Hallmarks |
|---|---|---|---|
| CLL / SLL | Naive/mature B cell; **CD20+, CD5+, CD23+** *(Slide 33 typo corrected)* | Same clonal tumor (blood = CLL; node = SLL; often both) | Monotonous small lymphocytes with pale proliferation centers; fragile cells smear into **smudge / ghost / basket cells** |
| Mantle Cell Lymphoma (MCL) | Mantle zone; **CD20+, CD5+, CD23−, BCL1+** | **`t(11;14)` (*IGH::CCND1*)** → Cyclin D1 (BCL1) overexpression | Markedly expanded mantle cuff around CD5− germinal center; monotonous small lymphocytes |
| Follicular Lymphoma (FL) | Germinal center; **CD20+, CD10+, BCL6+, BCL2+** | **`t(14;18)` (*IGH::BCL2*)** → anti-apoptotic BCL2 overexpression | Back-to-back monotonous follicles lacking tingible-body macrophages ("forever cells"); **paratrabecular marrow aggregates** |
| DLBCL | GC or activated B cell; CD20+, CD10± | De novo or transformation from FL/MALT; *MYC/BCL2/BCL6* rearrangements | **Most common adult lymphoma**; diffuse effacement (centroblastic, immunoblastic, anaplastic, T-cell-rich variants); extranodal spleen masses |
| Marginal Zone / MALT | Marginal zone; **CD20+, CD5−, CD10−** | Chronic antigenic drive (gastric ***H. pylori***, ocular, salivary, thyroid, lung, skin) | ~1/3 of lymphomas are extranodal; colonized nodes look "flipped inside out" (marginal inside, mantle outside); splenic MZL shows **miliary** nodules + **villous/spiky lymphocytes**; early *H. pylori* MALT regresses with **antibiotics** |
| Burkitt / High-Grade BCL | Germinal center; CD20+, CD5−, CD10+ | ***MYC*** (± **double/triple hit** *MYC/BCL2/BCL6*) | Rapid turnover creates malignant **"starry sky"** pattern; endemic (**EBV**, Africa) vs sporadic (US, e.g., ovarian/abdominal) vs HIV-associated |

![[Heme-Onc/Other/Media/Apoptosis.webp]]

- Reactive follicular hyperplasia vs follicular lymphoma: Reactive follicles proliferate rapidly and undergo normal apoptosis via BAX/BAK-mediated mitochondrial cytochrome *c* release, yielding **tingible-body macrophages ("starry sky")** and **BCL2−** germinal centers. In follicular lymphoma, **`t(14;18)` BCL2 overexpression** inhibits intrinsic apoptosis, producing indolent "forever cells" lacking starry-sky macrophages and forming paratrabecular B-cell aggregates in bone marrow.

---

## Hodgkin Lymphoma, Lugano Staging, and Plasma Cell Myeloma

### Hodgkin Lymphoma (HL)

- Diagnosed by **histology and immunohistochemistry** (rather than molecular assays), occurring primarily in lymph nodes with a **bimodal age distribution** (ages 15–25 and elderly).
- Diagnostic cell: **Reed-Sternberg (RS) cell** — large **binucleate ("owl's eyes")** B-cell variant expressing **CD30+, CD15+**, and variably B-cell transcription markers (PAX5, BCL6, MUM1). RS cells secrete cytokines that recruit a dense reactive inflammatory background (plasma cells, neutrophils, macrophages).
- Four subtypes in **prognostic order (best → worst)**:
  1. Lymphocyte Predominance (NLPHL)
  2. Classical HL — **Nodular Sclerosis** (most common; pink collagenous fibrosis bands dividing nodes into nodules; nodal only)
  3. Classical HL — Mixed Cellularity
  4. Classical HL — Lymphocyte Depletion

### Lugano Lymphoma Staging (HL & NHL)

| Stage / Modifier | Anatomical Extent |
|---|---|
| Stage I / IE | Single lymph node region (I) or single extralymphatic site/organ such as spleen (IE) |
| Stage II / IIE | ≥2 lymph node regions on the **same side of the diaphragm** (or nodes + contiguous organ IIE) |
| Stage III | Lymph nodes on **both sides of the diaphragm** (± spleen) |
| Stage IV | Widely disseminated into ≥1 extranodal organ (e.g., **bone marrow** involvement) |
| A / B / Bulky | A = no systemic symptoms; **B** = fever, weight loss, night sweats; Bulky = large chest/mediastinal tumor |

### Plasma Cell Myeloma & MGUS Spectrum

- Marrow-based (not nodal) proliferation of pleomorphic plasma cells / plasmablasts (**CD20−, CD45−, CD138+**) above normal 1–4% (≤5%) baseline.
- Diagnostic hallmarks:
  - **SPEP M-spike:** Clonal immunoglobulin migrates as a sharp narrow peak in the gamma region (unlike a broad polyclonal smear), subtyped by immunofixation (most commonly IgG).
  - **Rouleaux ("stack of coins"):** Positively charged (cationic) IgG coats RBCs, neutralizing their negative **zeta potential** so erythrocytes clump on peripheral smears.
  - **"Punched-out" lytic lesions** (e.g., calvarium, long bones) → pathologic fractures.
- MGUS prevalence & progression: **~3% of older adults** carry MGUS; roughly two-thirds never progress, while **~1/3 progress** through smoldering myeloma to overt multiple myeloma.

---


> [!tip]- Clinical pattern supplement (External: FA Cases)
> Added from external study material (First Aid Cases), not part of the lecture. Trust the lecture where they differ.
>
> - **Hodgkin lymphoma subtype histology cues:** nodular sclerosis (most common, young women, good prognosis) shows fibrous bands dividing nodes into nodules with lacunar cells. Lymphocyte-predominant shows lymphohistiocytic "popcorn cells." Lymphocyte-depleted (least common, HIV/elderly, poor prognosis) shows plentiful Reed-Sternberg cells with scant lymphocytes. *(FA Cases HO p.60)*

## Lecture Slide Visuals

| ![[Heme-Onc/Other/Media/H14/Myelodysplastic Neoplasms – Cytopenias and Dysplasia, multiple - Histology (p19).webp\|340]] | ![[Heme-Onc/Other/Media/H14/Trizonal Lymphoid Follicle in Spleen - Histology (p27).webp\|340]] |
|---|---|
| *Lecture Slides, H14 · Myelodysplastic Neoplasms – Cytopenias and Dysplasia, multiple subtypes based on blast count,, p. 19* | *Lecture Slides, H14 · Trizonal Lymphoid Follicle in Spleen, p. 27* |

| ![[Heme-Onc/Other/Media/H14/Chronic Lymphocytic Leukemia Small Lymphocytic Lymphoma (CD5+) - Histology (p37).webp\|340]] | ![[Heme-Onc/Other/Media/H14/Follicular Lymphoma – CD10+ BCL2+ BCL6+ - Histology (p40).webp\|340]] |
|---|---|
| *Lecture Slides, H14 · Chronic Lymphocytic Leukemia Small Lymphocytic Lymphoma (CD5+), p. 37* | *Lecture Slides, H14 · Follicular Lymphoma – CD10+ BCL2+ BCL6+, p. 40* |

| ![[Heme-Onc/Other/Media/H14/Follicular Lymphoma – CD10+ BCL2+ BCL6+ - Histology (p40) (2).webp\|340]] | ![[Heme-Onc/Other/Media/H14/Histologic Differences between Follicular Hyperplasia and - Histology (p42).webp\|340]] |
|---|---|
| *Lecture Slides, H14 · Follicular Lymphoma – CD10+ BCL2+ BCL6+, p. 40* | *Lecture Slides, H14 · Histologic Differences between Follicular Hyperplasia and Follicular Lymphoma, p. 42* |

| ![[Heme-Onc/Other/Media/H14/Splenic Marginal Zone Lymphoma (CD5 - CD10 - ) - Histology (p45).webp\|340]] | ![[Heme-Onc/Other/Media/H14/Splenic Marginal Zone Lymphoma (CD5 - CD10 - ) - Histology (p45) (2).webp\|340]] |
|---|---|
| *Lecture Slides, H14 · Splenic Marginal Zone Lymphoma (CD5 - CD10 - ), p. 45* | *Lecture Slides, H14 · Splenic Marginal Zone Lymphoma (CD5 - CD10 - ), p. 45* |

| ![[Heme-Onc/Other/Media/H14/Extranodal Lymphoma of MALT type (mucosal - associated lymphoid - Histology (p46).webp\|340]] | ![[Heme-Onc/Other/Media/H14/Extranodal Lymphoma of MALT type (mucosal - associated lymphoid - Histology (p46) (2).webp\|340]] |
|---|---|
| *Lecture Slides, H14 · Extranodal Lymphoma of MALT type (mucosal - associated lymphoid tissue) associated with H., p. 46* | *Lecture Slides, H14 · Extranodal Lymphoma of MALT type (mucosal - associated lymphoid tissue) associated with H., p. 46* |

| ![[Heme-Onc/Other/Media/H14/MALT transforming to DLBCL - Histology (p48).webp\|340]] | ![[Heme-Onc/Other/Media/H14/Burkitt Lymphoma Leukemia - Histology (p49).webp\|340]] |
|---|---|
| *Lecture Slides, H14 · MALT transforming to DLBCL, p. 48* | *Lecture Slides, H14 · Burkitt Lymphoma Leukemia, p. 49* |

| ![[Heme-Onc/Other/Media/H14/Burkitt Lymphoma Leukemia - Histology (p49) (2).webp\|340]] | ![[Heme-Onc/Other/Media/H14/Hodgkin Lymphoma - Histology (p50).webp\|340]] |
|---|---|
| *Lecture Slides, H14 · Burkitt Lymphoma Leukemia, p. 49* | *Lecture Slides, H14 · Hodgkin Lymphoma, p. 50* |

| ![[Heme-Onc/Other/Media/H14/Classical Hodgkin Lymphoma – Reed Sternberg cells and variants - Histology (p51).webp\|340]] | ![[Heme-Onc/Other/Media/H14/Plasma Cell Myeloma marrow - based clonal proliferation of plasma - Histology (p52).webp\|340]] |
|---|---|
| *Lecture Slides, H14 · Classical Hodgkin Lymphoma – Reed Sternberg cells and variants, p. 51* | *Lecture Slides, H14 · Plasma Cell Myeloma marrow - based clonal proliferation of plasma cells, p. 52* |

## Mnemonics

> Added from external reference libraries (First Aid 2023, GuruPrep); not part of the lecture. Trust the lecture where they differ. Full lists: [[Heme-Onc/Study Material/Mnemonics|Mnemonics]].

- **Three Ts** (Adult T-cell leukemia/lymphoma): HTLV-1 endemic regions: Tokyo/Japan, Togo/West Africa, Trinidad/Caribbean. *(GuruPrep p.335, Hematology)*
- **Flower cell** (Adult T-cell leukemia/lymphoma): Multilobulated nuclei on peripheral smear. *(GuruPrep p.335, Hematology)*
- **2 owl eyes × 15 = 30** (Hodgkin lymphoma): Reed-Sternberg CD15+, CD30+. *(First Aid p.455, Hematology and oncology)*
- **Owl eyes** (Hodgkin lymphoma): Reed-Sternberg nucleoli. *(First Aid p.455, Hematology and oncology)*

## Navigation

- [[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]]
- [[Heme-Onc/Lecture/Lecture Index|Lecture Index]]
- [[Heme-Onc/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
- [[Heme-Onc/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Heme-Onc/Study Material/Conditions/Comparator/Acute and Chronic Leukemias and Myeloproliferative Neoplasms|Acute and Chronic Leukemias and Myeloproliferative Neoplasms]]
- [[Heme-Onc/Study Material/Conditions/Comparator/Lymphomas and Plasma Cell Dyscrasias|Lymphomas and Plasma Cell Dyscrasias]]
- [[Heme-Onc/Study Material/Drugs/Drug Comparator|Drug Comparator]]
- Sibling notes: [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes|H20 — Leukemias and Lymphomas]] · [[Heme-Onc/Lecture/H21 Plasma Cell Dyscrasias - Detailed Notes|H21 — Plasma Cell Dyscrasias]] · [[Heme-Onc/Lecture/H22 Myeloproliferative Neoplasms - Detailed Notes|H22 — Myeloproliferative Neoplasms]]
