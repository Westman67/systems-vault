---
title: IM10 - Antigen Recognition and B Cell Development - Detailed Notes
lecture_id: IM10
module: Immunology
system: Immunology
exam_unit: Exam 1 Unit 2 - Adaptive Immunity, MHC, Mucosal Immunity, and Immune Regulation
exam_priority: high
lecturer: Dr. Raj K. Tiwari
type: detailed-lecture-note
status: complete
source_manifest: Immunology/Other/Production/IM10 - Antigen Recognition and B Cell Development/lecture-manifest.json
cssclasses:
  - study-guide
---

# IM10 — Antigen Recognition and B Cell Development

> [!summary] Lecture in one minute
> - **Adaptive immunity** rests on specificity, diversity, and immunological memory; B-cell receptors (BCRs) are membrane-bound antibodies capable of recognizing intact native macromolecules (proteins, carbohydrates, lipids, repeating epitopes) without MHC presentation, whereas **effector antibodies** clear extracellular pathogens via neutralization, opsonization, and complement activation.
> - **Immunoglobulin structure** pairs two 50 kDa heavy (H) chains (μ, δ, γ, α, ε defining IgM, IgD, IgG, IgA, IgE via the **Fc** region) with two 25 kDa light (L) chains (**κ** on chr 2 or **λ** on chr 22; normal κ:λ ratio 0.2–1.7, **>1.7** diagnostic of clonal myeloma).
> - **Antigen-receptor diversity** originates in the **bone marrow** via RAG1/RAG2-mediated V(D)J somatic recombination (flanking **RSS** motifs → hairpin cleavage → palindromic **P-nucleotides** + random **TdT N-nucleotides**; ~1.56 × 10⁶ combinatorial × 3 × 10⁷ junctional), and expands 10–100× further into **billions** after antigen contact via somatic hypermutation (SHM) in CDR1–3.
> - Bone marrow B-cell maturation proceeds through two strict checkpoints—heavy-chain VDJ rearrangement tested by surrogate light chain (VpreB/λ5) in the **pre-BCR** (**BTK** required; Xq22 BTK loss → X-linked agammaglobulinemia), followed by light-chain VJ rearrangement—and eliminates self-reactive clones via **central tolerance** (**receptor editing** of L-chains, **clonal deletion**, or **anergy**).
> - Mature naive B cells co-express IgM + IgD by alternative RNA splicing, undergo **peripheral tolerance** (anergy to peripheral self-antigens; cryptic self-antigens drive **SLE**), and later irreversibly switch heavy-chain constant exons using activation-induced cytidine deaminase (AID) (AID deficiency → autosomal recessive hyper-IgM syndrome type 2 [HIGM2]).

> [!important] Exam & board cues
> - BCR vs. TCR antigen recognition: **Antibodies/BCRs** bind native continuous or conformational (discontinuous) epitopes on intact proteins, carbohydrates, lipids, and nucleic acids; **TCRs** bind only **processed linear peptides** presented on **MHC**.
> - Recombination vs. SHM vs. class switch: **RAG1/RAG2** and **TdT** act **before antigen encounter** in the bone marrow (and thymus for T cells) and defects in RAG1/RAG2 cause SCID; **somatic hypermutation** (B cells only, never T cells) and **AID-mediated isotype switching** occur only after antigen encounter in secondary lymphoid tissues.
> - Chromosomal loci & myeloma ratio: κ light chain = chromosome 2, λ light chain = chromosome 22, heavy chain = chromosome 14; serum/cellular **κ:λ ratio >1.7** signals monoclonal **multiple myeloma** proliferation.
> - Pre-BCR & BTK checkpoint: Heavy chain rearranges first (D-J in early pro-B → V-DJ in late pro-B) and pairs with surrogate light chain (VpreB + λ5) plus **Igα/Igβ**; **λ5 deficiency** or **BTK mutation (`Xq22`)** arrests development at the pre-B stage (X-linked agammaglobulinemia / Bruton agammaglobulinemia).
> - Central vs. peripheral B-cell tolerance: Multivalent self-antigen in bone marrow triggers **light-chain receptor editing** (continuous L-chain rearrangement until non-self-reactive, or **apoptosis** if exhausted); **monovalent soluble self-antigen** induces **anergy** (short half-life).
> - Alternative splicing vs. DNA excision: Co-expression of **IgM and IgD** on mature naive B cells uses **alternative RNA splicing** (reversible, Cμ and Cδ remain intact); **isotype switching** to IgG/IgA/IgE uses **AID** to nick switch (`S`) regions and permanently delete intervening constant exons as excision circles (AID defect → AR HIGM2 with recurrent bacterial infections).

> [!note] Source coverage
> Synthesizes `ID&HD 6 - Antigen Recognition & B Cell Development` transcript and annotated slide deck (Dr. Raj K. Tiwari; Peter Parham, *The Immune System*, 5th ed., Ch. 4 & 6). Slide tables verified directly against rendered source pages.

---

## 1. Adaptive Immunity Tenets & Antibody Effector Functions

Adaptive immunity follows innate priming to deliver **antigen specificity**, vast **receptor diversity**, and **immunological memory** (stronger, faster secondary response). Under the **clonal selection hypothesis**, each resting B cell already displays a single-specificity surface immunoglobulin (**B-cell receptor, BCR**); antigen encounter plus T-cell help expands that clone into antibody-secreting **plasma cells** and memory B cells. Unlike thymic T-cell education, B-cell generation in the bone marrow continues throughout life (declining modestly with age).

Secreted antibodies eliminate extracellular pathogens and toxins through three core mechanisms stratified by compartment:
1. Bacterial toxins → Neutralization: High-affinity antibodies block toxin binding to host cell receptors and prevent bacterial mucosal adherence.
2. Extracellular bacteria → Opsonization: Antibody Fc tails coat bacteria to promote phagocytosis and macrophage killing.
3. Bacteria in plasma → Complement activation: Bound antibody triggers the classical complement cascade, amplifying C3b opsonization and membrane attack complex (MAC) lysis.

---

## 2. Immunoglobulin Structure, Isotypes, & Binding Complementarity

Solved by R. Porter and G. Edelman, the prototypic monomer is a Y-shaped tetramer of two identical 50 kDa heavy (H) chains disulfide-linked at a flexible **hinge region** and two identical 25 kDa light (L) chains covalently linked near the L-chain C-terminus:
- **Fab (Fragment antigen-binding):** N-terminal variable (**V_H + V_L**) and first constant domains; contains three hypervariable complementarity-determining regions (CDR1, CDR2, CDR3) that recognize the small target **epitope** (either continuous linear or discontinuous conformational) on multivalent antigens.
- **Fc (Fragment crystallizable):** C-terminal **heavy-chain constant region** (**C_H**) that determines **isotype** and effector function (FcR binding, complement fixation, placental/mucosal transport), NOT antigen specificity.
- **Greek heavy-chain designations:** **γ → IgG**, **μ → IgM**, **δ → IgD**, **α → IgA**, **ε → IgE**.
- **BCR signaling complex:** Surface immunoglobulin has a very short cytoplasmic tail and is stabilized on the membrane by non-covalently associated **Igα (CD79a)** and **Igβ (CD79b)** signaling chains (distinct from IgA/IgB isotypes).
- **Affinity:** Depends on **structural complementarity** (non-covalent fit) between the paratope and epitope; higher complementarity yields tighter binding.

---

## 3. Generation of Antibody Diversity: V(D)J Recombination & SHM

Germline DNA separates variable (**V**), diversity (**D**, heavy chain only), joining (**J**), and constant (**C**) exons. During **bone marrow** development (detectable by PCR as early as the end of the first fetal trimester), B cells assemble functional antigen receptors via **somatic gene recombination** across three chromosomal loci:

| Locus | Chromosome | V Segments | D Segments | J Segments | C Segments | Rearrangement Order |
|---|---|---|---|---|---|---|
| **κ light chain** | **Chr 2** | **31–36** | 0 | **5** | **1** | **V–J** (after H-chain success) |
| **λ light chain** | **Chr 22** | **29–33** | 0 | **4–5** | **4–5** | **V–J** (if κ fails or edits) |
| **Heavy chain (H)** | **Chr 14** | **38–46** | **23** | **6** | **9** | **D–J first**, then **V–DJ** |

- **Clinical diagnostic ratio:** Measuring **κ:λ light-chain ratio** detects monoclonal B-cell/plasma cell proliferation; the normal ratio is **0.2–1.7**, whereas a **ratio >1.7** indicates clonal **multiple myeloma** (or monoclonal gammopathy).
- Combinatorial diversity (~1.56 × 10⁶): ~40 V_H × 23 D_H × 6 J_H = **5,200 H chains**; ~30 V_L × 5 J_L = **150 L chains**; paired with κ or λ (×2) gives ~1.56 million (~2 million) baseline combinations.

### RAG1/RAG2 & Junctional Diversity (Factor of ~3 × 10⁷)

Somatic recombination is **not random**: RAG1 and RAG2 recombinases (expressed exclusively in lymphocytes) bind conserved recombination signal sequences (RSS)—heptamer and nonamer motifs separated by 12-bp or 23-bp spacers—flanking V, D, and J segments:
1. **RAG1/RAG2 cleavage:** Cuts dsDNA at the gene-segment/RSS border, generating closed **DNA hairpins** on coding ends and blunt double-strand breaks on RSS ends.
2. **Signal joint:** Ubiquitous NHEJ DNA repair proteins (Ku, DNA-PKcs, Artemis, XRCC4–DNA ligase IV) join the excised RSS ends into a closed circular **signal joint** (no further role).
3. **P-nucleotides:** Asymmetric nicking of the DNA hairpins creates short **palindromic P-nucleotides** at D-J, V-DJ, and V-J junctions.
4. **N-nucleotides (TdT):** Terminal deoxynucleotidyl transferase (TdT)—a key marker of immature B and T lymphoblasts—adds non-templated random **N-nucleotides** to cleaved ends; exonucleases trim unpaired bases and DNA polymerase/ligase seal the **coding joint**.
5. **Pathology link:** Complete loss of **RAG1 or RAG2** abolishes both BCR and TCR assembly, causing severe combined immunodeficiency (SCID).

### Post-Antigen Diversification: Somatic Hypermutation (SHM)

- Occurs only in mature B cells (never T cells) and only after antigen encounter in secondary lymphoid tissues (yielding higher-affinity antibodies ~2 weeks post-immunization).
- Introduces point mutations concentrated in CDR1, CDR2, and especially CDR3, amplifying diversity another 10–100-fold into the billions and driving **affinity maturation**.

---

## 4. Bone Marrow Maturation, Checkpoints, & Tolerance

| Stage | Heavy-Chain Gene | Light-Chain Gene | Surface Ig & Key Signals | Checkpoint / Clinical Defect |
|---|---|---|---|---|
| **Stem cell / Progenitor** | Germline | Germline | Absent; binds stromal **VCAM-1** (via **VLA-4**), **SCF–Kit**, **IL-7R** | Commit to B lineage |
| **Early pro-B cell** | **D–J rearranging** | Germline | Absent; **RAG1/2** and **TdT** active | — |
| **Late pro-B cell** | **V–DJ rearranging** | Germline | Absent; allelic exclusion begins | Failure on both alleles → apoptosis |
| **Large pre-B cell** | **VDJ rearranged** | Germline | **μ heavy chain** transiently at surface with surrogate L-chain (VpreB + λ5) + Igα/Igβ (**pre-BCR**) | **1st Checkpoint:** Tests productive H-chain; **λ5 loss** → B-cell deficiency; **BTK (`Xq22`)** required → **XLA** |
| **Small pre-B cell** | VDJ rearranged | **V–J rearranging** | Intracellular μ chain; continuous L-chain rearrangement until productive | Failure to pair with μ → apoptosis |
| **Immature B cell** | VDJ rearranged | VJ rearranged | **Surface IgM** expressed | 2nd Checkpoint + Central Tolerance: Tested against marrow self-antigens |
| **Mature naive B cell** | VDJ rearranged | VJ rearranged | Surface IgM + IgD (via **alternative RNA splicing**) | Enters blood/lymphatics → **peripheral tolerance** |

### Central & Peripheral Tolerance

- Central tolerance (bone marrow):
  - **Multivalent self-antigen engagement:** Triggers **receptor editing**—immature B cells reactivate light-chain V–J rearrangement to swap in a new L-chain and test a fresh BCR. If successive edits remain self-reactive and rearrangements exhaust, the cell undergoes **apoptosis (clonal deletion)**.
  - **Monovalent/soluble self-antigen engagement:** Induces **clonal anergy** (unresponsive B cells with very short circulating half-life).
- Peripheral tolerance (circulation & tissues):
  - Immature B cells passing marrow selection compete for entry into secondary lymphoid follicles to become mature naive B cells. Those encountering tissue-restricted self-antigens (absent from marrow) in the periphery before follicle entry become **anergic and short-lived**.
  - **Cryptic self-antigens:** Autoreactive mature B clones escaping tolerance can react when normally hidden intracellular antigens become exposed, driving autoimmune conditions such as systemic lupus erythematosus (SLE).

---

## 5. Isotype Switching (Class Switch Recombination) & Therapeutic mAbs

In the heavy-chain constant locus 3′ to VDJ, **Cμ and Cδ** lie closest and are co-expressed by **alternative RNA splicing** to yield naive IgM⁺IgD⁺ B cells. Following antigen activation and T-cell help, B cells switch from IgM/IgD to IgG, IgA, or IgE while preserving the exact same antigen-specific VDJ variable region:
- **Mechanism:** Activation-induced cytidine deaminase (AID) targets conserved **switch (S) regions** (e.g., Sμ and Sγ1), introducing nicks on both DNA strands so intervening constant-region exons loop out as **excision circles** (lost upon division) and the chosen downstream C exon (e.g., Cγ1) joins VDJ directly.
- **Clinical correlate:** **AID deficiency** blocks class-switch recombination, causing autosomal recessive hyper-IgM syndrome type 2 (HIGM2) with elevated/normal IgM, absent IgG/IgA/IgE, and recurrent bacterial infections.

### Monoclonal Antibodies Highlighted in Lecture

| Antibody | Format | Target Antigen | Clinical Disease / Application | Approved |
|---|---|---|---|---|
| **Muromonab** | Mouse | **CD3** | Organ transplant rejection | 1986 |
| **Capromab** | Mouse | **PSMA** | Prostate cancer diagnosis | 1996 |
| **Blinatumomab** | Mouse (bispecific) | **CD19** (× CD3) | Precursor **B-cell ALL** | 2014 |
| **Rituximab** | Chimeric (`-ximab`) | **CD20** | **B-cell non-Hodgkin lymphoma** | 1997 |
| **Basiliximab** | Chimeric (`-ximab`) | **IL-2 receptor (CD25)** | Acute **kidney transplant rejection** prophylaxis | 1998 |
| **Brodalumab** | Human | **IL-17 receptor** | **Plaque psoriasis** | 2017 |
| **Trastuzumab** | Humanized (`-zumab`) | **HER2** | Metastatic **breast cancer** | 1998 |
| **Alemtuzumab** | Humanized (`-zumab`) | **CD52** | **B-cell CLL** | 2001 |
| **Omalizumab** | Humanized (`-zumab`) | **IgE** | Moderate-to-severe **persistent asthma** | 2003 |
| **Adalimumab** | Fully human (`-mumab`) | **TNF** | **Rheumatoid arthritis** | 2002 |
| **Ipilimumab** | Fully human (`-mumab`) | **CTLA-4** | **Metastatic melanoma** | 2011 |
| **Sarilumab** | Fully human (`-mumab`) | **IL-6 receptor** | **Rheumatoid arthritis** | 2017 |

---

## Lecture Slide Visuals

| ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - Diagram (p3).webp\|340]] | ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - Diagram (p3) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM10 · ID&HD 6 - Antigen Recognition & B Cell Development, p. 3* | *Lecture Slides, IM10 · ID&HD 6 - Antigen Recognition & B Cell Development, p. 3* |

| ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - Diagram (p5).webp\|340]] | ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - Diagram (p6).webp\|340]] |
|---|---|
| *Lecture Slides, IM10 · ID&HD 6 - Antigen Recognition & B Cell Development, p. 5* | *Lecture Slides, IM10 · ID&HD 6 - Antigen Recognition & B Cell Development, p. 6* |

| ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - Diagram (p6) (2).webp\|340]] | ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - Diagram (p7).webp\|340]] |
|---|---|
| *Lecture Slides, IM10 · ID&HD 6 - Antigen Recognition & B Cell Development, p. 6* | *Lecture Slides, IM10 · ID&HD 6 - Antigen Recognition & B Cell Development, p. 7* |

| ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - Diagram (p11).webp\|340]] | ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - Diagram (p12).webp\|340]] |
|---|---|
| *Lecture Slides, IM10 · ID&HD 6 - Antigen Recognition & B Cell Development, p. 11* | *Lecture Slides, IM10 · ID&HD 6 - Antigen Recognition & B Cell Development, p. 12* |

| ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - Diagram (p14).webp\|340]] | ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - Diagram (p15).webp\|340]] |
|---|---|
| *Lecture Slides, IM10 · ID&HD 6 - Antigen Recognition & B Cell Development, p. 14* | *Lecture Slides, IM10 · ID&HD 6 - Antigen Recognition & B Cell Development, p. 15* |

## Navigation

- [[Immunology/Immunology Hub|Immunology Hub]]
- [[Immunology/Lecture/Lecture Index|Lecture Index]]
- [[Immunology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Immunology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Immunology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]

## Lecture visuals

> [!example]- Source lecture pages
> ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - p3.webp|720]]
> *ID&HD 6 - Antigen Recognition & B Cell Development.pdf, PDF p. 3*
>
> ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - p14.webp|720]]
> *ID&HD 6 - Antigen Recognition & B Cell Development.pdf, PDF p. 14*
>
> ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - p9.webp|720]]
> *ID&HD 6 - Antigen Recognition & B Cell Development.pdf, PDF p. 9*
>
> ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - p6.webp|720]]
> *ID&HD 6 - Antigen Recognition & B Cell Development.pdf, PDF p. 6*
>
> ![[Immunology/Other/Media/IM10/ID&HD 6 - Antigen Recognition & B Cell Development - p13.webp|720]]
> *ID&HD 6 - Antigen Recognition & B Cell Development.pdf, PDF p. 13*
