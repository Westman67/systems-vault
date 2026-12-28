---
title: IM13 - T Cell-Mediated Immunity - Detailed Notes
lecture_id: IM13
module: Immunology
system: Immunology
exam_unit: Exam 1 Unit 2 - Adaptive Immunity, MHC, Mucosal Immunity, and Immune Regulation
exam_priority: high
lecturer: Dr. Raj K. Tiwari
type: detailed-lecture-note
status: complete
source_manifest: Immunology/Other/Production/IM13 - T Cell-Mediated Immunity/lecture-manifest.json
cssclasses:
  - study-guide
---

# IM13 — T Cell-Mediated Immunity

> [!summary] Lecture in one minute
> - Naive T-cell priming takes place in secondary lymphoid T-cell zones when a **dendritic cell** (or other professional APC: macrophages, B cells) supplies **Signal 1** (processed linear peptide on self-MHC engaging TCR–CD3 + CD4/CD8) and **Signal 2** (B7 [CD80/CD86] engaging CD28), stabilized by **LFA-1–ICAM-1** adhesion; Signal 1 without Signal 2 induces irreversible clonal anergy.
> - **TCR signal transduction** flows from CD45 → Fyn/Lck phosphorylation of CD3 ITAMs → ZAP-70 → LAT → PLCγ cleaving PIP₂ into **IP₃** (↑intracellular Ca²⁺ → calcineurin → NFAT dephosphorylation → IL-2) and **DAG** (**PKCθ/NF-κB** and **MAPK/AP-1**), creating prime targets for cyclosporine, tacrolimus, sirolimus, azathioprine, and corticosteroids.
> - Checkpoint & contraction brakes: **CTLA-4** binds B7 with 20-fold higher affinity than CD28 to terminate activation (preventing **TGN1412-style cytokine storm**), while **Fas–FasL (CD95) apoptosis** clears spent effectors (Fas/FasL defects → Autoimmune Lymphoproliferative Syndrome [ALPS]).
> - Five CD4⁺ effector subsets differentiate under polarizing cytokines and master transcription factors—**Th1 (`T-bet`)**, **Th2 (`GATA3`)**, **Th17 (`RORγt`)**, **Tfh (`Bcl-6`)**, and **Treg (`FoxP3`)**—controlling intracellular bacteria/granulomas, helminths, fungal/neutrophil defense, germinal-center antibody refinement (CD40L + linked recognition), and peripheral suppression.
> - CD8⁺ cytotoxic T lymphocytes (CTLs) kill virus-infected or tumor cells bearing MHC I + peptide via polarized release of perforin, granzymes, granulysin, and serglycin (inducing apoptosis) plus **FasL–Fas** engagement.

> [!important] Exam & board cues
> - What T cells see: Anything presented to an αβ T cell must be a processed linear protein peptide bound to MHC; intact polysaccharides, lipids, or native proteins cannot activate TCRs directly.
> - Adjuvants & B7 logic: **Tissue dendritic cells** constitutively express low MHC and gain high MHC + B7 on migrating to lymph nodes, whereas **macrophages** require **microbial products (PAMPs)** to induce **B7**—the mechanistic basis of **vaccine adjuvants** and self vs. infectious discrimination.
> - CTLA-4 affinity & TGN1412 warning: CTLA-4 binds B7 20× tighter than CD28; bypassing this brake with the **anti-CD28 superagonist TGN1412** triggered an acute **cytokine storm** within 90 minutes (hypotension, pulmonary infiltrates, ARDS, renal failure, DIC), illustrating why negative regulation is vital.
> - **ALPS (Fas/FasL failure):** Defective **Fas (CD95)–FasL** apoptosis prevents post-infection elimination of effector T cells, producing lymphadenopathy, splenomegaly, autoimmune hemolytic anemia, and autoimmune hepatitis.
> - Th1 vs. Th2 leprosy discriminator: ***Mycobacterium leprae*** produces **tuberculoid leprosy** under a **Th1** cell-mediated response vs. **lepromatous leprosy** (abundant multibacillary skin nodules secreting **IL-4, IL-5, IL-10**) under a **Th2** response; intracellular ***Listeria*** escapes endocytic vesicles into cytosol, requiring **CD8⁺ CTL lysis** before fresh macrophages clear bacteria.
> - **Immunosuppressant targets:** **Cyclosporine & tacrolimus** inhibit **calcineurin** (blocking **NFAT** and **IL-2** transcription); **sirolimus (rapamycin)** inhibits **mTOR** (blocking IL-2 signaling response); **corticosteroids** inhibit **NF-κB** (suppressing both B and T cells); **azathioprine** blocks lymphocyte proliferation.

> [!note] Source coverage
> Synthesizes `ID&HD 17 - T Cell-Mediated Immunity` transcript, faculty handout/MCQs, and annotated slide deck (Dr. Raj K. Tiwari; Peter Parham, *The Immune System*, 5th ed., Ch. 8). Embedded diagrams verified against vault media (`B-T-Cell-Activation.webp`, `T-Cell-Differentiation.webp`, `T-Cell-Effector-Secretions.webp`).

---

## 1. Professional APCs, Two-Signal Activation, & Tolerance Checkpoints

Mature naive T cells recirculate continuously through **T-cell zones (paracortex)** of draining secondary lymphoid organs, scanning **MHC–peptide complexes** displayed by professional antigen-presenting cells (**APCs**). Transient low-affinity **LFA-1–ICAM-1** adhesion brings T-cell and APC membranes into apposition; cognate TCR–MHC recognition induces a high-affinity conformational shift in **LFA-1**, prolonging contact into an immunological synapse.

| APC Type | Antigen Uptake | MHC Class II Expression | B7 Co-Stimulator Delivery | Typical Antigens Presented | Location |
|---|---|---|---|---|---|
| **Dendritic cells** (most potent for naive T cells) | **Macropinocytosis & phagocytosis** (+++), viral infection | Low in tissues → **high** in lymphoid tissues | **Constitutive** on mature lymphoid DCs (++++) | Peptides, viral antigens, allergens | Ubiquitous (skin/tissues → draining LN) |
| **Macrophages** | **Phagocytosis** (+++) | **Inducible** by bacteria & cytokines (− to +++) | **Inducible** by microbial products (− to +++) | Particulate antigens, intra/extracellular pathogens | Lymphoid tissue, connective tissue, body cavities |
| **B cells** | **Antigen-specific surface Ig** (++++) | **Constitutive**; rises on activation (+++ to ++++) | **Inducible** (− to +++) | Soluble antigens, toxins, viruses | Lymphoid tissue, peripheral blood |

### Two-Signal Model, Adjuvants, Anergy, & Checkpoint Contraction

1. **Signal 1 (Specificity):** **TCR–CD3** binds **MHC–peptide** while **CD4** or **CD8** co-receptors bind non-polymorphic MHC domains to stabilize the interaction.
2. **Signal 2 (Co-stimulation):** **CD28** on the T cell engages B7-1 (CD80) / B7-2 (CD86) on the professional APC. Bidirectional crosstalk upregulates **CD40L** on activated CD4⁺ T cells (engaging **CD40** on APCs/B cells) and **4-1BB / 4-1BBL** to sustain **CD8⁺** activation.
   - **Adjuvant principle:** Microbial components induce MHC II and B7 on macrophages, explaining why whole-organism vaccines or protein antigens mixed with **microbial adjuvants** drive vigorous adaptive immunity using smaller antigen doses.
   - **Clonal anergy:** Antigen presentation (**Signal 1 alone**) by non-professional parenchymal cells lacking B7 renders the T cell **anergic**—alive but functionally unresponsive even if later exposed to the same antigen on a professional APC. This serves as the major **peripheral tolerance** mechanism against tissue-specific self-antigens.
3. Negative regulation & contraction:
   - **CTLA-4:** Induced on activated T cells and expressed on **CD4⁺CD25⁺FOXP3⁺ Tregs**; binds B7 with 20-fold greater affinity than CD28 to shut down Signal 2. **Tregs** require simultaneous engagement on the **same APC** to suppress adjacent autoreactive T cells.
   - TGN1412 clinical lesson (NEJM 2006): A **CD28 superagonist** monoclonal antibody bypassing normal regulation triggered acute **cytokine storm** in all 6 healthy volunteers within **90 minutes** (fever, diarrhea, hypotension, arrhythmias → pulmonary infiltrates, ARDS, renal failure, DIC within 12–16 h), proving why unopposed CD28 agonism is catastrophic.
   - Fas–FasL contraction & ALPS: Once infection clears, activated effector T cells express **Fas (CD95)** and **FasL**, triggering caspase-mediated apoptosis. Inherited defects in **Fas/FasL** cause Autoimmune Lymphoproliferative Syndrome (ALPS)—persistent effector accumulation producing lymphadenopathy, splenomegaly, autoimmune hemolytic anemia, thrombocytopenia, and autoimmune hepatitis.

![[Immunology/Other/Media/B-T-Cell-Activation.webp|720]]

*Two-signal T-cell activation (Signal 1 TCR/MHC + Signal 2 B7/CD28) on the left and cognate B-cell help (MHC II/TCR + CD40/CD40L + cytokines) on the right.*

---

## 2. TCR Signal Transduction & Immunosuppressive Drug Targets

1. **Kinase cascade:** **CD45** phosphatase removes an inhibitory phosphate to activate **Fyn** (Src family), which phosphorylates **CD3 ITAMs**. **ZAP-70** docks onto doubly phosphorylated ζ-chain ITAMs and is phosphorylated/activated by co-receptor-bound **Lck**.
2. **Second messengers:** Activated ZAP-70 recruits **LAT** and **PLCγ**, cleaving PIP₂ into **IP₃** and **DAG**:
   - IP₃ → Ca²⁺ → Calcineurin → NFAT: IP₃ raises **intracellular Ca²⁺** (the hallmark measure of T-cell activation), activating the phosphatase **calcineurin**, which dephosphorylates **NFAT** for nuclear translocation and **IL-2 transcription** (the primary T-cell growth/differentiation cytokine).
   - DAG → PKCθ / MAPK: Activates **NF-κB** and **AP-1**, driving proliferation and effector gene expression alongside NFAT.

| Immunosuppressive Drug | Molecular Target / Pathway Blocked | Functional Immune Consequence |
|---|---|---|
| **Cyclosporine** | Inhibits **calcineurin** phosphatase | Blocks **NFAT** dephosphorylation and **IL-2** transcription |
| **Tacrolimus (FK506)** | Binds **FKBP**, inhibits **calcineurin** | Blocks **NFAT** dephosphorylation and **IL-2** transcription |
| **Sirolimus (Rapamycin)** | Inhibits **mTOR** downstream of IL-2R | Prevents T-cell proliferative **response to IL-2** |
| **Azathioprine** | Purine antimetabolite | Inhibits **lymphocyte proliferation** |
| **Corticosteroids** | Inhibits **NF-κB** transcription factor | Suppresses both T-cell and B-cell inflammatory functions |

---

## 3. CD4⁺ Effector Subsets & Linked Recognition

Polarizing cytokines from innate APCs induce lineage-defining transcription factors that commit naive CD4⁺ T cells into five functional classes:

| Subset | Inducing Cytokines | Master TF | Characteristic Cytokines | Core Host Defense & Clinical Correlate |
|---|---|---|---|---|
| **Th1** | **IL-12, IFN-γ** | **T-bet** | **IFN-γ, IL-2**, TNF-α, GM-CSF, LT | Macrophage activation (**IFN-γ + CD40L**), **IgG1** opsonizing Ab, **granulomas** (*M. tuberculosis*), **tuberculoid leprosy** |
| **Th2** | **IL-4** | **GATA3** | **IL-4, IL-5**, IL-10, IL-13, TGF-β | **Helminths/parasites** (eosinophils, mast cells, **IgE**), general B-cell help, **lepromatous leprosy**, allergies |
| **Th17** | **IL-6, TGF-β, IL-23** | **RORγt** | **IL-17, IL-22**, IL-21, IL-26 | **Enhances neutrophil recruitment** against fungi & extracellular bacteria; double-edged sword in **autoimmunity** |
| **Tfh** | **IL-6, IL-21** | **Bcl-6** | **IL-21**, IFN-γ (plus IL-4) | **Germinal center formation**, B-cell activation, **isotype switching**, and **affinity maturation** (**CD40L–CD40**) |
| **Treg** | **TGF-β** (+ IL-2) | **FoxP3** | **TGF-β, IL-10, IL-35** | Suppresses effector T cells and prevents autoimmunity (FOXP3 loss → IPEX) |

![[Immunology/Other/Media/T-Cell-Differentiation.webp|720]]

*Naive CD4+ T-cell differentiation into Th1 (T-bet), Th2 (GATA3), Th17 (RORgt), Tfh (Bcl-6), and Treg (Foxp3) subsets, showing polarizing cytokines and clinical consequences of selective subset loss.*

![[Immunology/Other/Media/T-Cell-Effector-Secretions.webp|720]]

*Effector cytokine signatures across helper T-cell lineages alongside thymic (tTreg), peripheral (pTreg), and FoxP3-negative Tr1 regulatory subsets.*

### Th1 Macrophage Activation, Granulomas, & Linked Recognition

- **Th1 coordinated clearance:** **IFN-γ + CD40L** activate infected macrophages to kill intravesicular bacteria; **FasL / LT-α** kills chronically infected macrophages to release hidden bacteria for fresh macrophages; **IL-2** expands T cells; **IL-3 + GM-CSF** drives marrow macrophage output; **TNF-α + LT-β** activates endothelium for **diapedesis**; **CCL2** recruits monocytes/macrophages to tissue.
- Intracellular escape (*Listeria*) & containment (*M. tuberculosis*): ***Listeria monocytogenes*** escapes endocytic vesicles into the cytosol, evading macrophage killing; clearance requires **CD8⁺ CTL lysis** of the host cell followed by fresh macrophage phagocytosis (high risk in pregnant women, neonates, and immunosuppressed hosts). Slow-growing ***M. tuberculosis*** resists killing, forming **granulomas** (epithelioid cells, multinucleated giant cells, and T-cell cuff) representing an uneasy host–pathogen homeostasis.
- Linked recognition & *H. influenzae* vaccine: Naive B cells bind the **polysaccharide capsule** of *H. influenzae* type b via their BCR, internalize the **polysaccharide–protein toxoid conjugate**, and present toxoid-derived peptides on MHC II to **Tfh cells**. Young children (<2 yr) lack mature **B-1 cells** for T-independent polysaccharide responses, so this linked cognate interaction (`CD40–CD40L` + cytokines) enables high-affinity **anti-polysaccharide IgG** production.

---

## 4. CD8⁺ Cytotoxic T Cells & Cytokine Storm Therapy

- **Polarized target lysis:** Upon recognizing MHC class I + peptide on a virus-infected or tumor cell, the CD8⁺ CTL reorients its cytoskeleton and secretory apparatus directly toward the contact synapse and delivers **lytic granules**:
  - **Perforin:** Polymerizes to form **pores** in the target membrane.
  - **Granzymes:** **Serine proteases** that enter via pores and activate caspases/nucleases, inducing **apoptosis** (NOT necrosis).
  - **Granulysin & serglycin:** Additional cytotoxic granule proteins, supplemented by **IFN-γ, LT, IL-2** and **FasL–Fas** death-receptor engagement.
- Pathologic cytokine storm (e.g., severe SARS-CoV-2): Uncontrolled crosstalk among CD4⁺, CD8⁺, γδ T cells, macrophages, neutrophils, DCs, and endothelium (including **inflammasome** activation) causes capillary leak, DIC, ARDS, multi-organ failure, and death. Targeted biologics/inhibitors block key nodes: tocilizumab / sarilumab / siltuximab (IL-6/IL-6R), **anakinra / canakinumab** (IL-1), baricitinib / ruxolitinib / tofacitinib (JAK), **emapalumab** (IFN-γ), **adalimumab** (TNF-α), **corticosteroids**, and **colchicine**.

---

## Lecture Slide Visuals

| ![[Immunology/Other/Media/IM13/ID&HD 17 - T Cell-Mediated Immunity - Diagram (p4).webp\|340]] | ![[Immunology/Other/Media/IM13/ID&HD 17 - T Cell-Mediated Immunity - Diagram (p4) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM13 · ID&HD 17 - T Cell-Mediated Immunity, p. 4* | *Lecture Slides, IM13 · ID&HD 17 - T Cell-Mediated Immunity, p. 4* |

| ![[Immunology/Other/Media/IM13/ID&HD 17 - T Cell-Mediated Immunity - Diagram (p5).webp\|340]] | ![[Immunology/Other/Media/IM13/ID&HD 17 - T Cell-Mediated Immunity - Diagram (p5) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM13 · ID&HD 17 - T Cell-Mediated Immunity, p. 5* | *Lecture Slides, IM13 · ID&HD 17 - T Cell-Mediated Immunity, p. 5* |

| ![[Immunology/Other/Media/IM13/ID&HD 17 - T Cell-Mediated Immunity - Diagram (p6).webp\|340]] | ![[Immunology/Other/Media/IM13/ID&HD 17 - T Cell-Mediated Immunity - Diagram (p6) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM13 · ID&HD 17 - T Cell-Mediated Immunity, p. 6* | *Lecture Slides, IM13 · ID&HD 17 - T Cell-Mediated Immunity, p. 6* |

| ![[Immunology/Other/Media/IM13/ID&HD 17 - T Cell-Mediated Immunity - Diagram (p8).webp\|340]] | ![[Immunology/Other/Media/IM13/ID&HD 17 - T Cell-Mediated Immunity - Diagram (p9).webp\|340]] |
|---|---|
| *Lecture Slides, IM13 · ID&HD 17 - T Cell-Mediated Immunity, p. 8* | *Lecture Slides, IM13 · ID&HD 17 - T Cell-Mediated Immunity, p. 9* |

| ![[Immunology/Other/Media/IM13/ID&HD 17 - T Cell-Mediated Immunity - Diagram (p10).webp\|340]] | ![[Immunology/Other/Media/IM13/ID&HD 17 - T Cell-Mediated Immunity - Diagram (p14).webp\|340]] |
|---|---|
| *Lecture Slides, IM13 · ID&HD 17 - T Cell-Mediated Immunity, p. 10* | *Lecture Slides, IM13 · ID&HD 17 - T Cell-Mediated Immunity, p. 14* |

## Navigation

- [[Immunology/Immunology Hub|Immunology Hub]]
- [[Immunology/Lecture/Lecture Index|Lecture Index]]
- [[Immunology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Immunology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Immunology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
