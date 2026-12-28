---
title: IM12 - T Cell Development - Detailed Notes
lecture_id: IM12
module: Immunology
system: Immunology
exam_unit: Exam 1 Unit 2 - Adaptive Immunity, MHC, Mucosal Immunity, and Immune Regulation
exam_priority: high
lecturer: Dr. Raj K. Tiwari
type: detailed-lecture-note
status: complete
source_manifest: Immunology/Other/Production/IM12 - T Cell Development/lecture-manifest.json
cssclasses:
  - study-guide
---

# IM12 — T Cell Development

> [!summary] Lecture in one minute
> - **T cells ("thymus-derived")** originate from CD34⁺ bone marrow progenitors and travel via blood to the **thymus** (a primary lymphoid organ with no afferent lymph and no antigen activation), where somatic gene recombination and thymic education produce individualized **self-restricted, self-tolerant** repertoires that persist even after thymic involution.
> - TCR structure vs. BCR: αβ TCRs (95% of T cells) resemble a membrane-bound Fab fragment stabilized by CD3 (γ, δ, ε, ζ) signaling chains—they are **never secreted**, undergo no somatic hypermutation or class switching, and recognize only processed linear peptides on self-MHC, whereas **γδ TCRs (5%)** home to epithelia and are **not MHC-restricted**.
> - **RAG1/RAG2 recombinases** assemble α-chain (**chr 14**, V–J) and β-chain (**chr 7**, D–J then V–DJ) segments flanked by heptamer (`CACAGTG`) / nonamer (`ACAAAAACC`) RSSs obeying the **12/23-bp spacer rule**, while **TdT** adds junctional N-nucleotides; complete RAG1/2 loss causes SCID (curable by bone marrow transplant) and partial RAG1/2 missense causes Omenn syndrome (erythroderma, Th2 IL-4/IL-5, high IgE, eosinophilia).
> - **Thymic selection progression:** Thymocytes mature from **double-negative (`CD4⁻CD8⁻`)** in the subcapsular zone to **double-positive (`CD4⁺CD8⁺`)** in the **cortex**, where **cortical epithelial cells** mediate positive selection (MHC restriction; ~95% die) and **Rule of 8** commitment (MHC I × CD8 = 8; MHC II × CD4 = 8), followed by **medullary dendritic cells/macrophages** mediating negative selection (central tolerance) via apoptosis of high-affinity self-reactive clones.
> - Thymic aplasia and peripheral backup: DiGeorge syndrome (`22q11.2` deletion; CATCH-22) arrests thymic epithelial differentiation causing a **SCID-like T-cell defect**; autoreactive clones escaping the thymus are restrained in the periphery by **anergy**, **CTLA-4**, and **CD4⁺CD25⁺FOXP3⁺ Tregs** (X-linked FOXP3 loss → IPEX).

> [!important] Exam & board cues
> - BCR vs. TCR rules: Both use **RAG1/RAG2** (lymphocyte-restricted) and **TdT** (immature lymphoblast marker) for V(D)J recombination; only B cells undergo **somatic hypermutation** and **class-switch recombination**—a T-cell receptor's affinity is **permanently fixed** once assembled in the thymus.
> - 12/23 RSS spacer rule: RAG1/RAG2 bind only when recombination signal sequences pair a **12-bp spacer** with a **23-bp spacer** flanking the **heptamer (`CACAGTG`)** and **nonamer (`ACAAAAACC`)** motifs.
> - RAG1/2 spectrum (SCID vs. Omenn): Complete **RAG1/RAG2 deficiency** abolishes B and T cells (**SCID**; *Candida* thrush, *Pneumocystis*, coliform diarrhea; **bone marrow transplant** restores functional RAG1/2); hypomorphic missense RAG1/2 mutations permit oligoclonal skin-homing **Th2 T cells** (IL-4, IL-5) causing **Omenn syndrome** (bright red erythroderma, eosinophilia, high IgE).
> - **DiGeorge (`22q11.2`) CATCH-22:** Defective thymic cortical epithelial differentiation blocks T-cell education (and impairs T-dependent antibody help), presenting with **C**ardiac anomalies, **A**bnormal facies, **T**hymic aplasia, **C**left palate, and **H**ypocalcemia (**22q11**).
> - Positive vs. negative selection paradox: Both test TCRs against **self-MHC + self-peptide** (no infection in the thymus), yet **cortex (epithelial cells)** yields survival at moderate/strong binding (**positive selection**) while **medulla (DCs/macrophages)** kills tight/high-affinity binders (**negative selection**) because the cellular context and affinity thresholds differ.
> - **Treg & IPEX:** CD4⁺CD25⁺FOXP3⁺ regulatory T cells suppress autoreactive effectors only when engaging the **same APC** (using **CTLA-4** and inhibitory cytokines); X-linked **FOXP3** mutation causes **IPEX** (multi-organ autoimmune endocrinopathy).

> [!note] Source coverage
> Synthesizes `ID&HD 15 - T Cell Development` transcript, faculty handout/review questions, and annotated slide deck (Dr. Raj K. Tiwari; Peter Parham, *The Immune System*, 5th ed., Ch. 5 & 7). Embedded diagrams verified against vault media (`DiGeorge-Syndrome.webp`, `SCID-Pathophysiology.webp`).

---

## 1. T-Cell Receptor Structure, Classes, & Gene Rearrangement

Unlike B cells (which mature continuously in the bone marrow and secrete antibodies), **T cells** derive from CD34⁺ bone marrow stem cells, migrate via the bloodstream to the **thymus**, and mediate **cellular immunity**—every effector interaction occurs strictly across a direct two-cell synapse.

- TCR vs. Antibody comparison:
  - Resembles a single membrane-bound **Fab** fragment: an **α chain** (light-chain analog) disulfide-linked to a **β chain** (heavy-chain analog), each possessing variable (**V**) and constant (**C**) domains.
  - Key differences from BCR: **No Fc domain**; **always membrane-bound** (never soluble); short cytoplasmic tail incapable of independent signaling; and no somatic hypermutation or class switching (receptor affinity never changes post-thymus).
  - **TCR complex:** αβ chains associate with invariant CD3 polypeptides (γ, δ, ε, and ζ homodimer), which stabilize surface expression and deliver intracellular signal transduction via **ITAMs**.
- Two TCR lineages (from a common double-negative progenitor):
  - αβ T cells (~95%): Circulate through secondary lymphoid organs and recognize processed linear peptides presented on self-MHC.
  - γδ T cells (~5%): Home to skin, reproductive tract, and mucosal epithelia; **not MHC-restricted** and do not undergo classical thymic MHC education.

### Germline Loci, RSS 12/23 Rule, & Clinical Clonality

| Chain | Chromosome | Germline Segments | Recombination Order | Diversity Generated |
|---|---|---|---|---|
| **TCR α** | **Chr 14** | **70–80 Vα**, **61 Jα**, Cα | **Vα–Jα** (after β-chain checkpoint) | Pairs with β chain → **~10⁸ TCR clones** |
| **TCR β** | **Chr 7** | **52 Vβ**, **Dβ1/Dβ2**, Jβ1 (×6) / Jβ2 (×7), Cβ1/Cβ2 | **Dβ–Jβ first**, then **Vβ–DJβ** | Combinatorial + **RAG1/2 P-nucleotides** + **TdT N-nucleotides** |

- Recombination signal sequences (RSS): Non-random V(D)J recombination requires conserved **heptamer (`CACAGTG`)** and **nonamer (`ACAAAAACC`)** motifs separated by 12-bp or 23-bp spacers (**12/23 rule**: spatial geometry permits RAG1/RAG2 synapsis only between a 12-spacer and a 23-spacer RSS).
- **Lymphocyte-restricted machinery:** **RAG1 and RAG2** exist exclusively in developing lymphocytes (whereas NHEJ repair enzymes are ubiquitous), and **TdT** serves as an immunohistochemical marker of immature T and B lymphoblasts.
- Diagnostic clonality (Southern blot / PCR): Because each T-cell clone carries a unique V(D)J rearrangement, **Southern blot** analysis of peripheral T-cell DNA detects extra discrete non-germline bands indicating a proliferating monoclonal T-cell leukemia or lymphoma.

---

## 2. Lineage Markers & Hematologic Malignancies

| Lineage / Stage | Cell Type | Characteristic Surface / Cellular Markers | Location | Associated Malignancy |
|---|---|---|---|---|
| **Hematopoietic stem cell** | Stem cell | **CD34** | Bone marrow | — |
| **B-cell progenitor** | Lymphoid progenitor | **CD10, CD19, CD20** | Bone marrow | Common ALL (c-ALL / B-ALL) |
| **Thymic stroma** | Cortical/medullary epithelial cell | **Cytokeratins** | Thymus | **Thymoma** (non-lymphoid stromal tumor) |
| **Immature thymocyte** | Cortical thymocyte | **CD1** | Thymus | **T-cell ALL (T-ALL)** |
| **Mature T cell** | Circulating/tissue T cell | CD3/TCR, CD4 or CD8 | Periphery | Sézary syndrome, adult T-cell leukemia (ATLL), mycosis fungoides, CLL, T-PLL |

---

## 3. Thymus Architecture, Surface Markers, & DiGeorge Syndrome

The thymus is a primary lymphoid organ divided into subcapsular cortex, cortex, corticomedullary junction, and medulla (containing **Hassall's corpuscles**). Progenitor T cells enter and mature T cells exit solely via blood vessels (venules)—the thymus receives no afferent lymph and serves only T-cell education, never antigen activation (which occurs in secondary lymphoid organs).

- Dual cellular origins in the thymus: Thymic cortical and medullary epithelial cells are of **thymic stromal origin**, whereas thymocytes, dendritic cells, and macrophages are of **bone marrow origin**.
- DiGeorge syndrome (`22q11.2` deletion): Loss of **22q11** impairs thymic cortical epithelial differentiation, preventing T-cell maturation (**SCID-like cellular deficiency** plus impaired T-dependent B-cell antibody help). Remember **CATCH-22**: **C**ardiac abnormalities, **A**bnormal facies, **T**hymic aplasia, **C**left palate, **H**ypocalcemia (parathyroid hypoplasia).

![[Immunology/Other/Media/DiGeorge-Syndrome.webp|720]]

*DiGeorge syndrome (22q11.2 deletion): thymic aplasia/hypoplasia causes severe T-cell deficiency alongside conotruncal cardiac defects, cleft palate, abnormal facies, and parathyroid hypocalcemia.*

### RAG1/2 SCID vs. Omenn Syndrome

- SCID (complete RAG1/2 defect): Non-functional B and T cells cause severe infancy infections—oral thrush (*Candida albicans*), ***Pneumocystis* pneumonia**, and **coliform bacillus diarrhea**. Overall SCID is 3× more common in males (due to X-linked common γ-chain SCID); **bone marrow transplantation** rescues RAG-deficient infants by supplying donor stem cells with functional **RAG1/2**.
- Omenn syndrome (partial RAG1/2 activity): Missense **RAG1/2** mutations retain leaky recombination; oligoclonal T cells home to skin and recruit eosinophils/inflammation via a **Th2 phenotype (IL-4, IL-5)**, producing bright red erythroderma, eosinophilia, and markedly elevated IgE.

![[Immunology/Other/Media/SCID-Pathophysiology.webp|720]]

*Severe combined immunodeficiency overview: ADA and X-linked IL2Rγ/JAK3 pathways shown alongside clinical hallmarks (Candida thrush, pneumonia, diarrhea, absent thymic shadow, low TRECs, BMT rescue) shared with RAG1/2-deficient SCID.*

---

## 4. Thymic Education: Double-Negative → Double-Positive → Positive & Negative Selection

### Surface Marker Transitions

| Stage | Location | Key Surface & Intracellular Phenotype | Molecular Event |
|---|---|---|---|
| **Uncommitted progenitor** | Marrow → subcapsular entry | **CD34⁺, CD44⁺**, CD2⁻, CD5⁻, CD127⁻, CD1a⁻, **CD4⁻CD8⁻**, RAG⁻ | Enters thymus via venules |
| **Committed double-negative (DN)** | Subcapsular zone | CD34⁻, CD44⁻, CD2⁺, CD5⁺, CD127⁺ (IL-7R), CD1a⁺, **CD4⁻CD8⁻**, **RAG⁺, TdT⁺** | Rearranges **β chain** first (pre-TCR checkpoint) → proliferates; commits to αβ vs. γδ |
| **Double-positive (DP)** | **Thymic cortex** | CD3⁺ αβ TCR⁺, CD4⁺ CD8⁺ (RAG turns back on for **α-chain** rearrangement) | **Positive selection** on cortical epithelial cells; **Rule of 8** commitment |
| **Single-positive (SP)** | **Medulla / corticomedullary junction** | **CD3⁺ TCR⁺**, either **CD4⁺CD8⁻** OR **CD4⁻CD8⁺** | **Negative selection** on DCs/macrophages; mature naive cells exit in blood venules |

### Positive Selection, Rule of 8, & Negative Selection

| Selection Step | Thymic Zone & Presenting Cell | Signal Tested | Fate by TCR Affinity | Outcome |
|---|---|---|---|---|
| **Positive selection** | **Cortex** — **thymic cortical epithelial cells** (MHC I & II + self-peptide) | Can TCR engage host MHC? | Moderate/strong binding → survives & proliferates (~5%); weak/no binding → apoptosis (~95%) | **MHC restriction** + **Rule of 8**: MHC I interaction → **CD8⁺** (`1×8=8`); MHC II interaction → **CD4⁺** (`2×4=8`) |
| **Negative selection** | **Medulla** — **dendritic cells & macrophages** (MHC I & II + self-peptide) | Is TCR dangerously self-reactive? | **Tight/high-affinity self-binding → apoptosis**; **moderate binding → survives** | **Central tolerance** (eliminates autoreactive T-cell clones) |

- Resolving the thymic selection paradox: Both steps present **self-peptides on self-MHC** in the absence of infection; they do not cancel each other out because **cell context** (cortical epithelial cells vs. medullary professional APCs) and **affinity thresholds** differ—only intermediate-affinity clones fall into the survival window between death by neglect (cortex) and clonal deletion (medulla).
- **Mature thymic output:** Cells leaving the thymus via blood venules are mature (not yet activated), naive, self-MHC-restricted, self-tolerant, single-positive (`CD4⁺` or `CD8⁺`) T lymphocytes.

---

## 5. Peripheral Tolerance Backup & Regulatory T Cells

Central tolerance is incomplete because tissue-restricted self-proteins may be absent from the thymus. Three complementary mechanisms prevent autoimmunity:
1. **Thymic negative selection** (central deletion of high-affinity self-reactive clones).
2. **Clonal anergy** (encountering Signal 1 peptide–MHC on non-professional parenchymal cells lacking **B7/CD28** Signal 2).
3. Regulatory T cells (`CD4⁺ CD25⁺ FOXP3⁺` Tregs) and **CTLA-4**:
   - Tregs suppress autoreactive effector T cells via inhibitory cytokines (**TGF-β, IL-10**) and **CTLA-4**, and require co-engagement with the same antigen-presenting cell as the target autoreactive cell.
   - **IPEX syndrome:** Mutation of the **X-linked `FOXP3` gene** eliminates functional Tregs, causing severe autoimmune polyendocrinopathy and hormonal/enteropathic autoimmunity.
   - *Therapeutic implication:* Conversely, tumors exploit Tregs and **CTLA-4 / PD-1** checkpoints to suppress anti-tumor T cells recognizing aberrant self-peptides—the mechanistic foundation of **checkpoint inhibitor immunotherapy**.

---

## Lecture Slide Visuals

| ![[Immunology/Other/Media/IM12/ID&HD 15 - T Cell Development - Diagram (p2).webp\|340]] | ![[Immunology/Other/Media/IM12/ID&HD 15 - T Cell Development - Diagram (p3).webp\|340]] |
|---|---|
| *Lecture Slides, IM12 · ID&HD 15 - T Cell Development, p. 2* | *Lecture Slides, IM12 · ID&HD 15 - T Cell Development, p. 3* |

| ![[Immunology/Other/Media/IM12/ID&HD 15 - T Cell Development - Diagram (p4).webp\|340]] | ![[Immunology/Other/Media/IM12/ID&HD 15 - T Cell Development - Diagram (p4) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM12 · ID&HD 15 - T Cell Development, p. 4* | *Lecture Slides, IM12 · ID&HD 15 - T Cell Development, p. 4* |

| ![[Immunology/Other/Media/IM12/ID&HD 15 - T Cell Development - Diagram (p5).webp\|340]] | ![[Immunology/Other/Media/IM12/ID&HD 15 - T Cell Development - Diagram (p6).webp\|340]] |
|---|---|
| *Lecture Slides, IM12 · ID&HD 15 - T Cell Development, p. 5* | *Lecture Slides, IM12 · ID&HD 15 - T Cell Development, p. 6* |

| ![[Immunology/Other/Media/IM12/ID&HD 15 - T Cell Development - Diagram (p8).webp\|340]] | ![[Immunology/Other/Media/IM12/ID&HD 15 - T Cell Development - Diagram (p8) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM12 · ID&HD 15 - T Cell Development, p. 8* | *Lecture Slides, IM12 · ID&HD 15 - T Cell Development, p. 8* |

| ![[Immunology/Other/Media/IM12/ID&HD 15 - T Cell Development - Diagram (p12).webp\|340]] | ![[Immunology/Other/Media/IM12/ID&HD 15 - T Cell Development - Diagram (p13).webp\|340]] |
|---|---|
| *Lecture Slides, IM12 · ID&HD 15 - T Cell Development, p. 12* | *Lecture Slides, IM12 · ID&HD 15 - T Cell Development, p. 13* |

## Mnemonics

> Added from external reference libraries (First Aid 2023, GuruPrep); not part of the lecture. Trust the lecture where they differ. Full lists: [[Immunology/Study Material/Mnemonics|Mnemonics]].

- **B = Bone marrow;** **T = Thymus** (B vs T cells): Sites of lymphocyte maturation. *(First Aid p.115, Immunology)*
- **Th = third pouch;** **mature medulla** (Thymus): Thymus derived from third pharyngeal pouch; more mature T cells in medulla. *(First Aid p.117, Immunology)*
- **CATCH-22** (DiGeorge syndrome): Cardiac defects, Abnormal facies, Thymic hypoplasia, Cleft palate, Hypocalcemia; 22q11 deletion. *(First Aid p.135, Immunology)*

## Navigation

- [[Immunology/Immunology Hub|Immunology Hub]]
- [[Immunology/Lecture/Lecture Index|Lecture Index]]
- [[Immunology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Immunology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Immunology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
