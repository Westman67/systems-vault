---
title: IM2 - Innate Immunity - Detailed Notes
lecture_id: IM2
module: Immunology
system: Immunology
exam_unit: Exam 1 Unit 1 - Innate Immunity, Lymphoid Histology, and Inflammation-Repair
exam_priority: high
lecturer: Dr. Jan Geliebter
type: detailed-lecture-note
status: complete
source_manifest: Immunology/Other/Production/IM2 - Innate Immunity/lecture-manifest.json
cssclasses: [study-guide]
---

# IM2 — Innate Immunity

> [!summary] Lecture in one minute
> - Immediate innate immunity (preformed epithelial tight junctions, mucus/cilia, lysozyme, **defensins**, complement, and resident macrophages/DCs) clears most microbes within hours, while induced innate immunity recruits **neutrophils** (absent from healthy tissue) and amplifies cytokines/interferons over days 0–4.
> - Non-TLR phagocytic receptors clear debris/microbes *without* inflammation, whereas **Toll-like receptors (TLRs)**, cytosolic **NOD2/RIG-I**, and the **NLRP3 inflammasome** sense **PAMPs** and **DAMPs** to drive **NF-κB** cytokine transcription and **caspase-1**–mediated **IL-1β** release.
> - Inside the **phagolysosome**, acidification (pH 3.5–4.0) and the **respiratory burst** (NADPH oxidase -> SOD -> MPO) kill bacteria; genetic defects cause **CGD**, **MPO/G6PD deficiency**, **Chédiak-Higashi syndrome**, **LAD-1**, and **NEMO deficiency**.
> - TNF-α, IL-1β, IL-6, and CXCL8 drive endothelial activation, **postcapillary venule** leukocyte extravasation (rolling -> tight adhesion -> diapedesis -> chemotaxis), fever, and hepatic acute-phase reactants (**CRP, MBL**); systemic spillover triggers septic shock (cytokine storm).
> - Type I interferons (IFN-α/β) from infected cells and **plasmacytoid DCs** halt viral replication and cooperate with macrophage **IL-12** to activate **NK cells**, whose balance of activating stress receptors vs. inhibitory **MHC class I** governs target lysis and DC retention.

> [!important] Exam & board cues
> - **TLR localization rule:** Surface TLRs (TLR1/2, TLR4, TLR5, TLR2/6) recognize extracellular bacterial surface PAMPs, whereas endosomal TLRs (TLR3, TLR7, TLR9) recognize intracellular **nucleic acids** (dsRNA, ssRNA, **unmethylated CpG**).
> - **TLR4/LPS signaling trap:** TLR4 does NOT directly bind LPS; LPS-binding protein transfers LPS to **CD14**, which passes it to **MD2**, and TLR4 recognizes **MD2** to trigger signaling.
> - Leukocytes exit ONLY through veins (postcapillary venules): Rolling (**P-/E-selectin** + **sialylated Lewis-X**) -> tight adhesion (**LFA-1** + **ICAM-1**, strengthened by **CXCL8**) -> diapedesis -> **N-formyl-methionine** chemotaxis; leukocytes do not crawl out of arteries.
> - Glucocorticoids target two innate checkpoints: They **upregulate IκB** (keeping NF-κB out of the nucleus) and decrease endothelial adhesion molecule expression (blunting leukocyte extravasation).
> - **Eczema–Staph loop:** Overexpressed **IL-4 and IL-13** (and ***S. aureus*** itself) downregulate epithelial **tight junctions** and skin **defensins**, predisposing atopic lesions to secondary bacterial superinfection.
> - **Post-influenza bacterial pneumonia:** Viral destruction of ciliated respiratory epithelium disables the mucociliary escalator that normally sweeps non-sterile throat flora into acidic gastric juice, exposing sterile alveoli to secondary bacterial invasion.

> [!note] Source coverage
> Synthesizes Dr. Geliebter's IM2 lecture transcript (*ID&HD 3*, Parham Ch. 2, 3, 12, 13) and student-annotated lecture slides, including Dr. Geliebter's IM3 clarification that **IL-1Ra** acts as an anti-inflammatory **receptor antagonist**.

## Immediate vs. Induced Innate Barriers

The innate immune system pre-exists at entry portals to eradicate or contain ~90% of infections during **days 0–4** without immunological memory. It splits into an **immediate** arm (already stationed in tissues) and an **induced** arm (recruited cytokines, acute-phase proteins, and **neutrophils**, which are absent from healthy tissue).

| Barrier Class | Mechanism & Key Components | High-Yield Clinical Correlations |
|---|---|---|
| **Mechanical** | Epithelial **tight junctions**; longitudinal airflow ("wind tunnel"); **mucociliary escalator** (glycoprotein/proteoglycan "molecular quicksand" swept from non-sterile throat to stomach acid) | **IL-4 / IL-13** in eczema and ***S. aureus*** downregulate tight junctions -> bacterial entry; **influenza** kills ciliated cells -> secondary bacterial pneumonia in sterile lungs |
| **Chemical** | Skin **fatty acids**; gastric **low pH**; tear/saliva **lysozyme** (cleaves bacterial cell wall peptidoglycan) | Tears protect open corneal surface continuously via lysozyme |
| **Microbiota** | Commensals compete for space and nutrients | Broad-spectrum antibiotics deplete normal flora -> ***C. difficile*** colitis or ***Candida*** overgrowth |
| **Antimicrobial peptides** | **Defensins** (amphipathic peptides inserting into microbial lipid bilayers to form osmotic pores; also denature toxins) | Made constitutively/inducibly by neutrophils, keratinocytes, intestinal Paneth cells; downregulated by **IL-4** in eczema |
| **Complement (preview)** | Serum/lymph cascade (**Alternative** acts first, then **Lectin / CRP** and **Classical**) -> cleaves C3 -> C3a + C3b | **C3b** covalently fixes to bacteria via thioester bond (**opsonization** + **MAC pore**); **C3a** recruits phagocytes |

## Phagocytes, NETosis, and Innate Receptors

- **Tissue macrophages:** Mature from circulating blood **monocytes**; long-lived residents present since birth that engulf microbes, release cytokines, and initiate inflammation.
- **Neutrophils (PMNs):** Most abundant circulating WBC, short-lived, absent from healthy tissues (induced responder), and form **pus** (later cleared by macrophages).
- NETosis (Neutrophil Extracellular Traps): Dying neutrophils rupture their nuclear envelope and extrude sticky chromatin/DNA webs studded with defensins to immobilize and kill bacteria and fungi extracellularly.

### Phagocytic vs. Signaling Receptors

- **Key distinction:** All non-TLR innate surface receptors trigger **phagocytosis without inflammation** (essential for silent clearance of senescent RBCs and apoptotic debris), whereas **TLRs** distinguish *dangerous* from merely *foreign* by triggering inflammatory gene transcription.
- Broadly specific phagocytic & bacterial detectors:
  - Mannose and fucose receptors: Recognize pathogen-specific carbohydrate spatial conformations absent on human surfaces.
  - **N-formyl-methionine receptor:** Detects bacterial protein synthesis (bacteria initiate translation with N-formyl-Met; humans initiate with unmodified **methionine**), guiding neutrophil chemotaxis toward live bacteria.
  - **Unmethylated CpG DNA:** Bacteria lack CpG methylation used for human epigenetic gene regulation.
  - CD14 / LPS receptor: Binds Gram-negative **lipopolysaccharide** (delivered by LPS-binding protein).

### Intracellular Killing & Phagocytic Immunodeficiencies

1. Phagosome–lysosome fusion -> phagolysosome: Acidification (**pH 3.5–4.0**, bacteriostatic/bactericidal) plus **defensins** and lysosomal enzymes. ***Mycobacterium tuberculosis*** survives by **blocking phagosome–lysosome fusion** for decades.
2. **Respiratory burst:** Consumes glucose/O₂ via **NADPH oxidase** (O₂ -> superoxide **O₂•⁻**) -> **superoxide dismutase (SOD)** -> **H₂O₂** -> **myeloperoxidase (MPO)** hypohalites, singlet oxygen, hydroxyl radicals, and toxic nitric oxide. **Catalase-positive bacteria** neutralize H₂O₂ into H₂O, exploiting host defects upstream of H₂O₂.

| Immunodeficiency | Molecular / Cellular Defect | Hallmarks & Infection Profile |
|---|---|---|
| **Chronic granulomatous disease (CGD)** | **NADPH oxidase** deficiency | Failed respiratory burst -> chronic infections by **catalase-positive** bacteria & fungi (*S. aureus, Serratia, Aspergillus*) |
| **G6PD / MPO deficiency** | ↓ NADPH regeneration (G6PD) or ↓ hypohalite generation (MPO) | Defective oxidative killing; persistent bacterial/fungal infections |
| **Chédiak-Higashi syndrome** | Defective lysosomal trafficking protein (*LYST*) | Phagosomes never fuse with lysosomes -> giant granules, recurrent pyogenic infections, multi-organ damage |
| **Leukocyte adhesion deficiency 1 (LAD-1)** | Absent **LFA-1 (CD18)** integrin | Defective tight adhesion/transmigration -> widespread encapsulated bacterial infections, **no pus**, delayed cord separation |
| **NEMO deficiency** | Defective **IKKγ (NEMO)** regulatory subunit | Blunted **NF-κB** activation -> impaired inflammatory cytokine production & recurrent infections |

## Pattern Recognition, NF-κB, and the Inflammasome

- **PAMPs vs. DAMPs:** **PAMPs** are conserved microbial molecules absent from humans (peptidoglycan, **teichoic/lipoteichoic acid** [Gram+], **LPS** [Gram-], bacterial flagellin, viral dsRNA, unmethylated CpG). **DAMPs** are endogenous molecules displaced by tissue injury (e.g., **extracellular ATP**, uric acid, free DNA).

| PRR Family & Compartment | Representative Receptors | Ligands / PAMPs & Key Output |
|---|---|---|
| **Cell-surface TLRs** | TLR1/2, TLR2/6, TLR4 (+ CD14/MD2), TLR5 | Triacyl/diacyl lipopeptides, **LPS** (via MD2), **flagellin** -> **NF-κB** cytokines |
| **Endosomal TLRs** | **TLR3, TLR7, TLR9** | Viral **dsRNA** (TLR3), viral **ssRNA** (**TLR7**, 2× expression in females), **unmethylated CpG** (TLR9) -> NF-κB + type I IFNs |
| **Cytosolic NODs** | **NOD2** | Bacterial **muramyl dipeptide** (peptidoglycan fragment; used as **vaccine adjuvant**) -> **NF-κB** |
| **Cytosolic RNA helicases** | **RIG-I (CARD domains)** | Cytoplasmic viral **dsRNA** -> **type I IFNs** |

- NF-κB regulation & steroid pharmacology: In resting cells, **IκB** retains **NF-κB** in the cytoplasm. TLR/NOD signaling activates **IKK (IκB kinase)** — a negative regulator of a negative regulator (**= positive regulator**) — which phosphorylates IκB for degradation, freeing NF-κB to transcribe inflammatory cytokines. **Glucocorticoids** upregulate **IκB** (and reduce endothelial adhesion molecules) to suppress inflammation.
- NLRP3 inflammasome & positive feedback: Intracellular DAMP entry (e.g., **extracellular ATP**) triggers oligomerization of NLRP3 + adaptor + procaspase-1 -> active **caspase-1** cleaves pro-IL-1β -> active IL-1β. Secreted IL-1β binds IL-1R1 to stimulate further IL-1β synthesis (a **vicious cycle** if unregulated). **IL-1Ra (receptor antagonist)** blocks IL-1R1 clinically (e.g., arthritis) to short-circuit this loop.

## Cytokines, Extravasation, Acute Phase, and Septic Shock

- Core innate cytokines & chemokines:
  - **TNF-α & IL-1β:** Activate vascular endothelium -> **vasodilation** + **increased permeability** -> fluid/protein/cell efflux -> cardinal signs (redness/heat from blood flow, swelling from fluid, pain from nerve irritation).
  - **IL-6:** Induces **fever** (hypothalamic setpoint elevation; enhances host immunity and slows bacterial replication) + stimulates hepatic **acute-phase proteins**.
  - **CXCL8 (IL-8):** Recruits **neutrophils** from bone marrow storage pools and blood into tissue.
  - **CXCL2:** Recruits **monocytes**.
  - **IL-12:** Activates **NK cells**.

### Postcapillary Venule Leukocyte Extravasation (4 Steps)

1. **Rolling:** Activated venular endothelium expresses **P-selectin** and **E-selectin**, which form weak, reversible bonds with leukocyte **sialylated Lewis-X (sLeˣ)** carbohydrate ligands ("stepping on the brake" against shear flow).
2. **Tight adhesion:** Endothelial ECM-bound **CXCL8** signals leukocyte **LFA-1** integrin to shift from low-affinity to high-affinity binding to endothelial **ICAM-1**.
3. **Diapedesis (transmigration):** Tightly arrested leukocytes squeeze between adjacent endothelial cells without disrupting vessel integrity (venules only, never arteries).
4. **Chemotaxis:** Leukocytes migrate up soluble gradients (**CXCL8**, **N-formyl-Met**) to the infection focus.

### Containment vs. Septic Shock & Acute-Phase Opsonins

- **Localized containment:** Platelet adhesion and microvascular coagulation **occlude local capillaries** to trap bacteria out of the bloodstream; interstitial fluid, bacteria, and antigen-bearing DCs instead drain through **lymphatics** to regional **lymph nodes** to initiate adaptive immunity.
- Septic shock (cytokine storm): If bacteria enter systemic circulation (spleen/liver), global TNF-α/IL-1β release triggers widespread vasodilation, systemic edema, disseminated microvascular occlusion/coagulation, vascular collapse, and multiorgan failure (**~250,000 US deaths/year**, poor pharmacologic reversibility once established).
- Acute-phase opsonins (IL-6–driven, liver-made): Before antibodies appear, **mannose-binding lectin (MBL)** and **C-reactive protein (CRP)** directly opsonize microbes for phagocytosis AND activate complement (C3 -> C3b/C3a). **CRP** serves as a clinical inflammation biomarker (normal **<1**, e.g., **10** during acute infection falling to **1** at discharge).

## Antiviral Interferons and Natural Killer Cells

- Type I interferons (IFN-α, IFN-β): Virus sensing via endosomal **TLR3/7/9** or cytosolic **RIG-I** induces **IFN-β** (autocrine/paracrine) and **IFN-α**; plasmacytoid dendritic cells (pDCs) act as specialized "interferon factories." Functions:
  - Induce cell-intrinsic antiviral state (suppress viral RNA transcription/replication via Mx, PKR, IFIT pathways).
  - Activate macrophages and dendritic cells.
  - Activate **NK cells** (synergizing with macrophage **IL-12**).
- Immune evasion & species contrast: **Bats** constitutively express diverse interferon genes, tolerating lethal zoonotic viruses asymptomatically. Conversely, **SARS-CoV-2** blocks TLRs, cytosolic RNA sensors, **STAT**, and **IRFs**, delaying early IFN control and permitting unchecked early viral replication.
- NK cell activation balance: NK cells integrate **activating stress receptors** against inhibitory receptors recognizing self MHC class I (downregulated on virus-infected or stressed cells).
- **DC–NK gating checkpoint:** Why do tissue DCs not needlessly trigger adaptive immunity during trivial infections? Strongly activated NK cells kill virus-infected DCs locally to keep responses contained; only when antigen-loaded DCs outnumber local NK killing capacity do they migrate via lymphatics to lymph nodes to prime T cells.

## Lecture Slide Visuals

| ![[Immunology/Other/Media/IM2/DC = dendritic cells - Slide Figure (p2).webp\|340]] | ![[Immunology/Other/Media/IM2/downregulate - Slide Figure (p3).webp\|340]] |
|---|---|
| *Lecture Slides, IM2 · DC = dendritic cells, p. 2* | *Lecture Slides, IM2 · downregulate, p. 3* |

| ![[Immunology/Other/Media/IM2/responses - Slide Figure (p7).webp\|340]] | ![[Immunology/Other/Media/IM2/Will kill bacteria - Slide Figure (p8).webp\|340]] |
|---|---|
| *Lecture Slides, IM2 · responses, p. 7* | *Lecture Slides, IM2 · Will kill bacteria, p. 8* |

| ![[Immunology/Other/Media/IM2/Cell walls is a big one - Slide Figure (p10).webp\|340]] | ![[Immunology/Other/Media/IM2/Here TLR4 is causing a - Slide Figure (p12).webp\|340]] |
|---|---|
| *Lecture Slides, IM2 · Cell walls is a big one, p. 10* | *Lecture Slides, IM2 · Here TLR4 is causing a, p. 12* |

| ![[Immunology/Other/Media/IM2/IL-1B induces - Slide Figure (p14).webp\|340]] | ![[Immunology/Other/Media/IM2/ATP should never be outside cell so it’s a DAMP which - Slide Figure (p15).webp\|340]] |
|---|---|
| *Lecture Slides, IM2 · IL-1B induces, p. 14* | *Lecture Slides, IM2 · ATP should never be outside cell so it’s a DAMP which, p. 15* |

| ![[Immunology/Other/Media/IM2/Can short circuit certain - Slide Figure (p16).webp\|340]] | ![[Immunology/Other/Media/IM2/Leukocytes only adhere to surface of veins, they do not crawl out - Slide Figure (p17).webp\|340]] |
|---|---|
| *Lecture Slides, IM2 · Can short circuit certain, p. 16* | *Lecture Slides, IM2 · Leukocytes only adhere to surface of veins, they do not crawl out of a, p. 17* |

| ![[Immunology/Other/Media/IM2/ID&HD 3 - Innate Immunity - Slide Figure (p19).webp\|340]] | ![[Immunology/Other/Media/IM2/ID&HD 3 - Innate Immunity - Slide Figure (p21).webp\|340]] |
|---|---|
| *Lecture Slides, IM2 · ID&HD 3 - Innate Immunity, p. 19* | *Lecture Slides, IM2 · ID&HD 3 - Innate Immunity, p. 21* |

| ![[Immunology/Other/Media/IM2/Don’t memorize chart - Slide Figure (p22).webp\|340]] | ![[Immunology/Other/Media/IM2/ID&HD 3 - Innate Immunity - Slide Figure (p23).webp\|340]] |
|---|---|
| *Lecture Slides, IM2 · Don’t memorize chart, p. 22* | *Lecture Slides, IM2 · ID&HD 3 - Innate Immunity, p. 23* |

| ![[Immunology/Other/Media/IM2/MHC complexes are inhibitory - Slide Figure (p24).webp\|340]] | ![[Immunology/Other/Media/IM2/ID&HD 3 - Innate Immunity - Slide Figure (p25).webp\|340]] |
|---|---|
| *Lecture Slides, IM2 · MHC complexes are inhibitory, p. 24* | *Lecture Slides, IM2 · ID&HD 3 - Innate Immunity, p. 25* |

## Mnemonics

> Added from external reference libraries (First Aid 2023, GuruPrep); not part of the lecture. Trust the lecture where they differ. Full lists: [[Immunology/Study Material/Mnemonics|Mnemonics]].

- **Hot T-bone stEAK** (Cytokines): IL-1 fever, IL-2 T cells, IL-3 bone marrow, IL-4 IgE, IL-5 IgA, IL-6 acute phase. *(First Aid p.127, Immunology)*
- **Interfere** (Interferons): Inhibit viral replication. *(First Aid p.128, Immunology)*

## Navigation

- [[Immunology/Immunology Hub|Immunology Hub]]
- [[Immunology/Lecture/Lecture Index|Lecture Index]]
- [[Immunology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Immunology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Immunology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]

## Lecture visuals

> [!example]- Source lecture pages
> ![[Immunology/Other/Media/IM2/ID&HD 3 - Innate Immunity - p13.webp|720]]
> *ID&HD 3 - Innate Immunity.pdf, PDF p. 13*
>
> ![[Immunology/Other/Media/IM2/ID&HD 3 - Innate Immunity - p9.webp|720]]
> *ID&HD 3 - Innate Immunity.pdf, PDF p. 9*
>
> ![[Immunology/Other/Media/IM2/ID&HD 3 - Innate Immunity - p5.webp|720]]
> *ID&HD 3 - Innate Immunity.pdf, PDF p. 5*
>
> ![[Immunology/Other/Media/IM2/ID&HD 3 - Innate Immunity - p18.webp|720]]
> *ID&HD 3 - Innate Immunity.pdf, PDF p. 18*
>
> ![[Immunology/Other/Media/IM2/ID&HD 3 - Innate Immunity - p4.webp|720]]
> *ID&HD 3 - Innate Immunity.pdf, PDF p. 4*
