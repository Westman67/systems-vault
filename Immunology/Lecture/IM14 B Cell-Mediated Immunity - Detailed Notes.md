---
title: IM14 - B Cell-Mediated Immunity - Detailed Notes
lecture_id: IM14
module: Immunology
system: Immunology
exam_unit: Exam 1 Unit 2 - Adaptive Immunity, MHC, Mucosal Immunity, and Immune Regulation
exam_priority: high
lecturer: Dr. Raj K. Tiwari
type: detailed-lecture-note
status: complete
source_manifest: Immunology/Other/Production/IM14 - B Cell-Mediated Immunity/lecture-manifest.json
cssclasses:
  - study-guide
---

# IM14 — B Cell-Mediated Immunity

> [!summary] Lecture in one minute
> - Lymph-node homing and activation: Immature naive B cells enter lymph nodes via **CCL21** (stromal cells) and **CCL19** (DCs) and enter primary follicles via **CXCL13** from follicular dendritic cells (FDCs); simultaneous **BCR cross-linking** (**Syk** on **Igα/Igβ ITAMs**) and complement co-receptor (`CR2–CD19–CD81`) binding to `C3d` amplifies signaling **1,000–10,000-fold**.
> - T-dependent (TD) protein responses require Signal 1 (BCR) + Signal 2 (`CD40–CD40L` + Tfh cytokines) at the T–B boundary / mantle zone via **linked recognition** (CD40L loss → X-linked Hyper-IgM syndrome), differentiating activated B cells into antibody-factory **plasma cells** (abundant RER, lost surface Ig) and memory B cells.
> - Germinal center refinement: Class-switch recombination initiates largely during early T–B contact prior to GC entry, whereas somatic hypermutation (SHM) in **CDR3** drives **affinity maturation** inside the germinal center; high-affinity **centrocytes** capture FDC antigen, present to **Tfh cells**, upregulate anti-apoptotic **Bcl-xL**, and survive, while low-affinity clones undergo **apoptosis**.
> - T-independent (TI) responses use minor B-1 cells (~5%)—TI-1 mitogens (LPS via BCR + TLR4) and TI-2 repeating polysaccharides (via BCR + CR2 + TLR9 + BAFF/APRIL)—yielding low-affinity **IgM** that is poor in children <2 years unless converted into a TD conjugate vaccine (*H. influenzae* type b).
> - Isotype-specific functions & transport: **Pentameric IgM** (10 binding sites, first responder, potent complement activation), dimeric secretory IgA (mucosal defense), **IgG1–4** (FcRn / Brambell receptor endothelial recycling and **transplacental transfer**, opsonization, ADCC, toxin/viral neutralization), and **IgE** (**FcεRI** mast-cell sensitization).

> [!important] Exam & board cues
> - Chemokine lymph-node GPS: **CCL21** (stromal) recruits naive B cells to **HEVs**; **CCL19** (DCs) draws them into the node; **CXCL13** (FDCs) guides them into **primary follicles** (and FDCs tether intact antigen via **CR2** for B-cell sampling).
> - B-cell co-receptor synergy (1,000–10,000×): CR1 + Factor I cleaves pathogen-bound C3b → iC3b → C3d, which binds **CR2 (CD21)** complexed with **CD19** (signaling) and **CD81** (hepatitis C receptor), dropping the antigen threshold by **1,000–10,000-fold**.
> - Cytokine class-switch rules: **IL-4** induces IgG1, IgG4, IgE (and inhibits IgM/IgG3); **IFN-γ** induces **IgG2a/IgG3** (and inhibits IgE/IgG1); TGF-β (+ IL-10) induces **IgA** (and IgG2b); **IL-5** augments **IgA** production; **IL-21** promotes plasma-cell differentiation and GC function.
> - Hyper-IgM vs. CSR timing: **CD40L deficiency** prevents T–B Signal 2, blocking germinal center formation and isotype switching (high/normal IgM, low IgG/IgA/IgE, opportunistic infections such as *Pneumocystis* and *Cryptosporidium*). Per Roco et al. (2019), CSR begins during initial T–B conjugation before GC entry, while SHM dominates inside the GC (independent of direct T-cell contact during mutation itself).
> - TI-2 deficiency under age 2: Infants <2 years old have immature **B-1 cells** and cannot mount protective IgM to encapsulated **TI-2 polysaccharide** pathogens (*H. influenzae*, *S. pneumoniae*); conjugating polysaccharide to a **protein toxoid** recruits **Tfh help**, driving isotype switching to IgG and memory.
> - Brambell receptor (FcRn): Endothelial and placental **FcRn** binds **IgG** (two FcRn per IgG) at acidic endosomal pH to prevent lysosomal degradation and releases intact IgG at neutral/basic extracellular pH—explaining IgG's long serum half-life and maternal-fetal placental transfer.

> [!note] Source coverage
> Synthesizes `ID&HD 18 - B Cell-Mediated Immunity` transcript and annotated slide deck (Dr. Raj K. Tiwari; Peter Parham, *The Immune System*, 5th ed., Ch. 4, 6 & 9). Slide tables and embedded diagrams verified against source pages and vault media (`Lymph-Node-Structure.webp`, `B-T-Cell-Activation.webp`, `Hyper-IgM-Syndrome.webp`, `Immune-Response-to-Vaccines.webp`).

---

## 1. Lymph-Node B-Cell Trafficking, Activation, & Co-Receptor Signaling

Adaptive humoral responses require the organized microarchitecture of secondary lymphoid organs (lymph nodes, spleen, Peyer's patches), where CD20⁺ B-cell follicles sit adjacent to CD3⁺ T-cell paracortical zones.

- Chemokine homing cascade:
  1. Immature naive B cells exit bone marrow and are attracted to high endothelial venules (HEVs) by stromal **CCL21**.
  2. Dendritic-cell **CCL19** draws B cells across HEVs into the lymph-node parenchyma.
  3. Follicular dendritic cells (FDCs) secrete **CXCL13**, guiding B cells into primary lymphoid follicles where FDC cytokines (**BAFF**) and CR2-tethered intact antigens drive final maturation into recirculating naive B cells.
- BCR signaling & C3d amplification:
  - Antigen cross-linking of surface Ig allows Blk, Fyn, or Lyn kinases to phosphorylate **Igα/Igβ ITAMs**, recruiting and activating **Syk** kinase to trigger nuclear transcriptional changes.
  - 1,000–10,000× co-receptor boost: Pathogen-bound **C3b** is cleaved by CR1 + Factor I into **iC3b** and **C3d**. The B-cell co-receptor complex (**CR2 [CD21]**, **CD19** signaling subunit, and **CD81** [also an **HCV** entry receptor]) binds **C3d**, generating a massive synergistic activation signal.
- Plasma-cell terminal differentiation: Activated B cells differentiate into **plasma cells**—dedicated antibody factories stuffed with abundant rough endoplasmic reticulum (RER) that lose surface Ig expression and can no longer divide.

![[Immunology/Other/Media/Lymph-Node-Structure.webp|720]]

*Lymph node architecture showing afferent lymphatics, primary and secondary (germinal-center) cortical B-cell follicles, paracortical T-cell zones with HEVs, and medullary cords/sinuses.*

---

## 2. T-Dependent Activation, Germinal Centers, & Affinity Maturation

**T-dependent (TD) antigens** are **proteins** that cannot drive full B-cell differentiation, class switching, or memory without cognate T-cell help:

1. Boundary migration & cognate conjugate: Antigen-activated B cells migrate from the primary follicle to the T–B boundary / mantle zone while DC-primed CD4⁺ T cells differentiate into **Tfh cells**. Using **linked recognition**, the B cell internalizes native antigen via its BCR (even a non-protein or viral coat epitope) and presents a processed carrier peptide on MHC II to the Tfh TCR.
2. Two signals for B cells: **Signal 1** = BCR cross-linking by antigen; **Signal 2** = **CD40L** (on Tfh) engaging **CD40** (on B cell) plus **polarized local secretion** of **IL-4, IL-5**, and **IL-21** directed by cytoskeletal **talin** and Golgi reorientation into the narrow synaptic cleft.
3. Primary vs. secondary expansion: Initial expansion of activated B cells occurs in **medullary cords** (primary focus), whereas **secondary expansion** inside primary follicles creates **germinal centers (GCs)** (dark zone, light zone, mantle zone).

![[Immunology/Other/Media/B-T-Cell-Activation.webp|720]]

*Cognate T–B cell cooperation: B cell presents processed peptide on MHC class II to a helper T cell, receiving Signal 2 via CD40–CD40L engagement and locally secreted cytokines (including IL-4).*

### Class Switching vs. Somatic Hypermutation & Centrocyte Selection

- Temporal nuance (Roco et al., *Immunity* 2019): Ig class-switch recombination (CSR) actually begins predominantly during the initial T–B interaction prior to GC formation and declines once B cells enter the GC and begin rapid **somatic hypermutation (SHM)**.
- SHM & affinity maturation: Starting in primary follicles and surging inside the **germinal center** (independent of direct T-cell contact during mutation), **AID** introduces point mutations in **CDR3** of V_H and V_L. Resulting **centrocytes** compete for limited antigen displayed on FDCs:
  - **High-affinity BCR:** Captures and cross-links FDC antigen, presents peptide to **Tfh cells**, receives **CD40–CD40L** help, upregulates anti-apoptotic **Bcl-xL**, and differentiates into **long-lived plasma cells** (driven by **IL-10** in T-cell help models) or **memory B cells** (driven by **IL-4**).
  - Low-affinity / self-altered BCR: Fails to cross-link antigen or summon Tfh survival signals and **dies by apoptosis**.
- **Functional payoff:** SHM yields **high-affinity neutralizing IgG** capable of blocking bacterial **toxins** (preventing receptor endocytosis) and **viral entry** at picomolar concentrations.

![[Immunology/Other/Media/Hyper-IgM-Syndrome.webp|720]]

*X-linked Hyper-IgM syndrome (CD40L deficiency): loss of T-dependent Signal 2 prevents germinal center formation and class-switch recombination, yielding elevated IgM, low IgG/IgA/IgE, and recurrent opportunistic infections.*

---

## 3. Cytokine Regulation of Isotype Switching

Cytokines secreted by Tfh, Th1, Th2, and mucosal T cells bind **specific promoter regions** upstream of heavy-chain switch (`S`) regions to direct **AID-mediated DNA recombination**:

| Cytokine | Mouse / Classic Paradigm | Human B-Cell Isotype Switch / Secretion Effect |
|---|---|---|
| **IL-4** | Induces **IgG1, IgE**; inhibits **IgM, IgG3, IgG2a** | Switches to **IgG1, IgG4, IgE** (activates switch-region transcription) |
| **IL-5** | Augments **IgA** production | Supports terminal IgA secretion |
| **IL-10** | — | Switches to **IgG1, IgG3**; with TGF-β induces IgA |
| **IL-13** | — | Switches to **IgG1, IgG4, IgE** |
| **IL-15** | — | Induces **IgG1, IgG3, IgE** secretion |
| **IL-21** | — | Switches to **IgG1, IgG3, IgA1**; drives **plasma-cell differentiation** (IgM/IgG/IgA/IgE); synergizes with IL-4 |
| **IFN-γ** | Induces **IgG3, IgG2a**; inhibits **IgM, IgG1, IgE** | **IFN-α / IFN-β** inhibit IL-4-induced IgE secretion; Th1 IFN-γ promotes opsonizing IgG |
| **TGF-β** | Induces **IgG2b, IgA**; inhibits **IgM, IgG3** | With IL-10 induces switch to IgA (mucosal immunity) |

---

## 4. T-Independent Antigens & Conjugate Vaccine Design

About ~5% of human B cells belong to the **B-1 subset**, which responds to non-protein **T-independent (TI) antigens** without T-cell help:

| Feature | TI-1 Antigens | TI-2 Antigens |
|---|---|---|
| **Prototypes** | **LPS** (bacterial lipopolysaccharide; **B-cell mitogen**) | **Repeating polysaccharide capsules** (*H. influenzae*, *S. pneumoniae*) |
| **Co-signaling** | **BCR + TLR4** | BCR + CR2 co-receptor + TLR9 (plus **BAFF / APRIL** for limited switching) |
| **Antibody quality** | Polyspecific, IgM only, low affinity (no SHM, no class switch) | **Antigen-specific IgM**, low affinity, minimal class switching; poor before age 2 |
| **Clinical correlate** | Polyclonal B-cell activation at high concentration | Encapsulated pyogenic bacteria resist phagocytosis in infants; solved by **conjugate vaccines** |

![[Immunology/Other/Media/Immune-Response-to-Vaccines.webp|720]]

*Plain polysaccharide (TI-2) vaccines fail in children under 2 years due to immature B-1 responses, whereas conjugating polysaccharide to a carrier protein converts the response to T-dependent (IgG + memory).*

---

## 5. Immunoglobulin Isotype Effector Matrix & Fc Transport

| Function / Property | IgM | IgD | IgG1 | IgG2 | IgG3 | IgG4 | IgA | IgE |
|---|---|---|---|---|---|---|---|---|
| **Neutralization** | **+** | **−** | **+++** | **+++** | **+++** | **+++** | **+++** | **−** |
| **Opsonization** | **−** | **−** | **+++** | **\*** | **++** | **+** | **+** | **−** |
| **NK-cell sensitization (ADCC)** | **−** | **−** | **++** | **−** | **++** | **−** | **−** | **−** |
| **Mast-cell sensitization** | **−** | **−** | **+** | **−** | **+** | **−** | **−** | **+++** |
| **Complement activation** | **+++** | **−** | **++** | **+** | **+++** | **−** | **+** | **−** |
| **Epithelial transport** | **+** | **−** | **−** | **−** | **−** | **−** | **+++ (dimer)** | **−** |
| **Placental transport (FcRn)** | **−** | **−** | **+++** | **+** | **++** | **++** | **−** | **−** |
| **Extravascular diffusion** | **+/−** | **−** | **+++** | **+++** | **+++** | **+++** | **++ (monomer)** | **+** |
| **Mean serum level (mg/mL)** | **1.5** | **0.03** | **9** | **3** | **1** | **0.5** | **2.5** | **5 × 10⁻⁵** |

*\*IgG2 has minimal opsonizing capacity (depends on FcγR polymorphism; depicted as asterisk on course table).*

- **IgM:** First isotype secreted post-infection; pentamer with J chain provides **10 antigen-binding sites** (high **avidity** for repeating epitopes) and allows a single bound IgM molecule to initiate classical complement fixation.
- Dimeric secretory IgA (sIgA): Bound by **J chain** + **secretory component**; highest total body production, acid/protease-resistant in gut and stomach, **first-line mucosal defense** neutralizing viruses and bacteria; also transferred to infants via **breast milk**.
- IgG & FcRn (Brambell receptor): Endothelial cells internalize serum IgG by fluid-phase endocytosis; **acidic endosomal pH** promotes **IgG–FcRn** binding (2 FcRn per IgG), rescuing IgG from lysosomal degradation and releasing it at **basic/neutral extracellular pH** into interstitial tissue and across the **placenta** to the fetus.
- **IgE:** Lowest serum level (`5 × 10⁻⁵ mg/mL`) because most IgE sits bound tightly to **FcεRI** on resting **mast cells**; multivalent allergen cross-linking triggers immediate **histamine** degranulation and allergic inflammation.

---

## Lecture Slide Visuals

| ![[Immunology/Other/Media/IM14/ID&HD 18 - B Cell-Mediated Immunity - Diagram (p5).webp\|340]] | ![[Immunology/Other/Media/IM14/ID&HD 18 - B Cell-Mediated Immunity - Diagram (p6).webp\|340]] |
|---|---|
| *Lecture Slides, IM14 · ID&HD 18 - B Cell-Mediated Immunity, p. 5* | *Lecture Slides, IM14 · ID&HD 18 - B Cell-Mediated Immunity, p. 6* |

| ![[Immunology/Other/Media/IM14/ID&HD 18 - B Cell-Mediated Immunity - Diagram (p8).webp\|340]] | ![[Immunology/Other/Media/IM14/ID&HD 18 - B Cell-Mediated Immunity - Diagram (p8) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM14 · ID&HD 18 - B Cell-Mediated Immunity, p. 8* | *Lecture Slides, IM14 · ID&HD 18 - B Cell-Mediated Immunity, p. 8* |

| ![[Immunology/Other/Media/IM14/ID&HD 18 - B Cell-Mediated Immunity - Diagram (p9).webp\|340]] | ![[Immunology/Other/Media/IM14/ID&HD 18 - B Cell-Mediated Immunity - Diagram (p9) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM14 · ID&HD 18 - B Cell-Mediated Immunity, p. 9* | *Lecture Slides, IM14 · ID&HD 18 - B Cell-Mediated Immunity, p. 9* |

| ![[Immunology/Other/Media/IM14/ID&HD 18 - B Cell-Mediated Immunity - Diagram (p10).webp\|340]] | ![[Immunology/Other/Media/IM14/ID&HD 18 - B Cell-Mediated Immunity - Diagram (p11).webp\|340]] |
|---|---|
| *Lecture Slides, IM14 · ID&HD 18 - B Cell-Mediated Immunity, p. 10* | *Lecture Slides, IM14 · ID&HD 18 - B Cell-Mediated Immunity, p. 11* |

| ![[Immunology/Other/Media/IM14/ID&HD 18 - B Cell-Mediated Immunity - Diagram (p11) (2).webp\|340]] | ![[Immunology/Other/Media/IM14/ID&HD 18 - B Cell-Mediated Immunity - Diagram (p12).webp\|340]] |
|---|---|
| *Lecture Slides, IM14 · ID&HD 18 - B Cell-Mediated Immunity, p. 11* | *Lecture Slides, IM14 · ID&HD 18 - B Cell-Mediated Immunity, p. 12* |

## Navigation

- [[Immunology/Immunology Hub|Immunology Hub]]
- [[Immunology/Lecture/Lecture Index|Lecture Index]]
- [[Immunology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Immunology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Immunology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
