---
title: IM1 - Elements of the Immune System - Detailed Notes
lecture_id: IM1
module: Immunology
system: Immunology
exam_unit: Exam 1 Unit 1 - Innate Immunity, Lymphoid Histology, and Inflammation-Repair
exam_priority: high
lecturer: Dr. Jan Geliebter
type: detailed-lecture-note
status: complete
source_manifest: Immunology/Other/Production/IM1 - Elements of the Immune System/lecture-manifest.json
cssclasses: [study-guide]
---

# IM1 — Elements of the Immune System

> [!summary] Lecture in one minute
> - The immune system must distinguish **danger** (PAMPs and DAMPs) from harmless **foreign** antigens (such as food and commensal microbiota) and tightly regulate responses so they are hard to initiate and easy to terminate.
> - **Innate immunity** (days 0–4) provides rapid, non-specific germline defense (~200 broad receptors, no memory) that clears ~90% of infections, triggers inflammation, and primes **adaptive immunity** (after day 4), which rearranges receptors for billions of specificities and generates memory.
> - **Primary lymphoid organs** (bone marrow, thymus) educate naive lymphocytes to distinguish self from non-self, whereas **secondary lymphoid organs** (lymph nodes, spleen, MALT) concentrate antigens and recirculating lymphocytes for clonal expansion.
> - Adaptive immunity amplifies rare antigen-specific clones (~1 in 10,000–100,000) roughly 10⁶-fold over ~12 days, shifting from low-affinity primary **IgM** to high-affinity secondary **IgG** (plus **IgA** and **IgE**) with rapid recall.
> - Biological **sex** shapes immune strength, **autoimmunity** (females ~80% of cases; **SLE 9:1**), viral control, and immune checkpoint inhibitor (ICI) toxicity through X-chromosome inactivation (**XCI**) escape/skewing and sex steroid regulation of **AIRE**, **Tregs**, and **BAFF**.

> [!important] Exam & board cues
> - Systemic vs. mucosal default: Unless a question explicitly specifies the **mucosal immune system**, assume it refers to the **systemic** immune system.
> - Pregnancy = semi-allogeneic graft: A fetus expresses 50% non-host paternal antigens; pregnant patients have physiologic immune modulation and must NEVER receive live vaccines.
> - **Antigen vs. immunogen:** Every immunogen is an antigen, but small peptides, **haptens**, and most food proteins are **antigens without immunogenicity** unless paired with an **adjuvant**.
> - **Epitopes:** An antibody recognizes a ~6–amino-acid **epitope (determinant)** that may be **continuous** (linear) or **discontinuous (conformational)**.
> - **Iatrogenic immunodeficiency:** Therapeutic anti-cytokine biologics (e.g., **anti-IL-23** risankizumab/Skyrizi) and immunosuppressants predispose to opportunistic **fungal infections** and **reactivation tuberculosis** — screen for latent TB before starting therapy.
> - **Sex-linked immune traps:** Escape from XCI (**TLR7**, **UTX/KDM6A**, **CD40L**) and estrogen-mediated suppression of thymic **AIRE** increase female autoimmunity, while **androgens** upregulate **AIRE** and **FOXP3+ Tregs** and suppress **BAFF**.

> [!note] Source coverage
> Synthesizes Dr. Geliebter's IM1 lecture transcript and annotated slide notes, the Block 1 high-yield factor/disease reference sheet (*All Relevant Factors*), and the assigned review article (*Sex Differences in Immunity*, Wilkinson et al., *Annu. Rev. Immunol.* 2022).

## Recognition, Regulation, and the Microbiota

- **Core immune mandate:** Defend against bacteria, viruses, fungi, parasites, and continuous breach attempts by endogenous **microbiota** (e.g., gut *E. coli*, oral/throat flora). Patients with severe immunodeficiencies routinely succumb to opportunistic infections from their own flora rather than exotic pathogens.
- **Bidirectional microbiota conditioning:** Commensals are required to calibrate immunity before birth. Maternal gut microbiota produce short-chain fatty acids (SCFAs) that cross into maternal blood and condition the fetal GI tract toward tolerance so the newborn does not mount destructive inflammation upon first postnatal colonization and feeding.
- **Danger vs. foreignness:** Foreign molecules (e.g., dietary cucumber or egg) are tolerated unless accompanied by danger signals. Immune activation requires:
  1. **Recognition** via broadly specific innate receptors (classes of microbes) or narrowly specific adaptive receptors (strain-specific epitopes).
  2. **Regulation** via soluble cytokines, chemokines, surface coreceptors, and inhibitory checkpoints so responses remain hard to start, easy to stop, preventing allergy, autoimmunity, and **cytokine storm** (as in severe COVID-19 lung injury).

## Innate vs. Adaptive Immunity

| Feature | Innate Immunity | Adaptive Immunity |
|---|---|---|
| Onset & timing | Immediate & induced; **days 0–4** | Slow primary response; **after day 4** (peak ~12 d) |
| Receptors | Fixed, **germline-encoded** (~100–200 max) | **Somatic gene rearrangement** (**V(D)J** heavy, **VJ** light) |
| Specificity | Broad classes (e.g., LPS, dsRNA, LTA) | Narrowly specific (~billions of clones; strain-specific) |
| Memory / upgrade | **None** (identical response on re-exposure) | **Yes** (faster, higher-titer, higher-affinity recall) |
| Key cells | Macrophages, neutrophils (PMNs), DCs, **NK cells (CD56+)** | **B cells (CD19/20)** -> **plasma cells (CD138+)**; CD4+ / CD8+ T cells |
| Soluble effectors | Cytokines, interferons, complement, CRP/MBL | Antibodies (IgM, IgG, IgA, IgE) |
| Evolutionary scope | All multicellular organisms (invertebrates) | **Vertebrates only**; depends on innate priming |

![[Immunology/Other/Media/Primary-Immune-Response.webp|720]]

*Primary immune response sequence: phagocytic uptake and antigen presentation to T cells drive cytotoxic T-cell killing alongside B-cell differentiation into antibody-secreting plasma cells and long-lived memory cells.*

### Antigens, Immunogens, Adjuvants, and Failures

- **Antigen vs. immunogen:** An **antigen** binds an antibody or TCR; an **immunogen** induces an adaptive response. Small peptides, **haptens**, and dietary antigens require an **adjuvant** (danger signal) to become immunogenic (e.g., subunit HPV vaccine proteins require adjuvants to elicit protective antibodies).
- Immune dysregulation & evasion categories:
  - **Pathogen/tumor immune evasion:** Co-evolution under selective pressure (antigenic variation, checkpoint exploitation).
  - **Immunodeficiency:** Genetic (primary) or acquired (HIV/AIDS, iatrogenic anti-cytokine biologics/immunosuppressants).
  - **Collateral damage:** Overwhelming acute inflammation (septic shock / cytokine storm).
  - **Hypersensitivity/Allergy:** Inappropriate response to harmless antigens (pollen, peanuts; driven strongly by **IL-4 / IgE**).
  - **Autoimmunity & transplantation:** Self-tissue attack vs. physiological alloreactivity against transplanted grafts and **graft-versus-host disease (GVHD)**.
- **Checkpoint pharmacology:** Tumor cells and chronic pathogens exploit negative T-cell regulators (**CTLA-4**, **PD-1**). Blocking a negative regulator acts as a **positive regulator** (e.g., **ipilimumab/tremelimumab** [anti-CTLA-4], **nivolumab/lambrolizumab** [anti-PD-1], first-line in melanoma and other solid tumors). Conversely, autoimmune/allergic overactivation is treated by inhibiting cytokines (**anti-IL-4**, anti-IL-23) or stimulating negative checkpoints.

## Hematopoietic Lineages, Lymphoid Organs, and Trafficking

- Myeloid vs. lymphoid differentiation (from CD34+ HSC):
  - **Common myeloid progenitor:** Mast cells (allergy), **dendritic cells** and **macrophages** (phagocytosis and T-cell regulation), and **polymorphonuclear granulocytes (PMNs)** — neutrophils, eosinophils, basophils.
  - Common lymphoid progenitor (driven by IL-7): **B cells** (differentiate into **plasma cells**), **T cells** (**CD4+** regulatory/helper across 5 subsets; **CD8+** cytotoxic), and innate **NK cells (CD56+)**.
- Primary vs. secondary lymphoid organs:
  - Primary (Bone Marrow & Thymus): Lymphocyte maturation and self-tolerance education (**naive** = mature receptor, antigen-inexperienced). B cells mature in bone marrow; T-cell progenitors home to the **thymus** to become naive CD4+ or CD8+ T cells.
  - Secondary (Lymph Nodes, Spleen, Adenoids, Tonsils, Appendix, Peyer's Patches): Sites of pathogen encounter, T-helper subset polarization, and clonal expansion (causing painful **swollen lymph nodes** against their fibrous capsule).
- Recirculation & chemokine guidance: Because only ~1 in 10,000–100,000 lymphocytes matches a given pathogen, naive lymphocytes circulate continuously through secondary organs ("daisy-chaining" from node to node or returning via efferent lymphatics to blood). Tissue-resident **dendritic cells** capture antigen at infection sites and migrate via lymphatics to draining nodes.
  - Chemokine axes (CC vs. CXC ligands/receptors): **IL-8 (CXCL8)** -> **CXCL8R** drives neutrophil chemotaxis; **CCL19/CCL21** -> **CCR7** guide naive/memory cells across high endothelial venules (**HEVs**) into lymph nodes (loss of CCR7 releases mucosal effector cells); **CXCL13** recruits B cells to follicles. **CD45RO** marks quiescent memory T cells.

## Receptors, Antibodies, and Clonal Amplification

- Innate pattern recognition & bacterial signatures: Broad innate receptors promote phagocytosis (complement receptors, mannose/fucose receptors) or inflammatory signaling (**TLRs**, cytosolic **NOD2**). Key targets: **TLR4 (+ CD14)** -> **LPS** (Gram-negatives); **TLR9** -> **unmethylated CpG** DNA (human CpG is methylated); **N-formyl methionine** receptors detect bacterial N-terminal protein synthesis (human proteins start with unmodified **methionine**).
- Antibody structure & isotypes: Y-shaped molecule with variable **antigen-binding (Fab)** tips and a constant **Fc** tail determining receptor binding (mast cell FcεRI vs. macrophage FcγR) and function. B-cell surface **IgD** and **IgM** act as BCRs; secreted antibodies are soluble effectors.

| Isotype | Form | Primary Roles & High-Yield Features |
|---|---|---|
| **IgM** | Monomer (BCR) / Pentamer | **First antibody** in primary response; **low affinity**; activates complement |
| **IgG** | Monomer | Dominant in late primary and **secondary response**; **high affinity**; **opsonization**, neutralization, complement; **FcγRIIB1** feedback inhibits naive B cells to suppress IgM |
| **IgA** | Dimer (secretory) | **Mucosal immunity** (saliva, tears, GI/respiratory secretions); transported across epithelium via polymeric Ig receptor (pIgR) |
| **IgE** | Monomer | **Helminth/parasite defense** and **allergy**; binds **FcεRI** on mast cells/basophils |
| **IgD** | Monomer | Naive **B-cell receptor (BCR)** |

- **Antibody effector functions:**
  1. **Neutralization:** Blocks viral entry receptors or bacterial toxins (diphtheria, tetanus), forming complexes cleared by phagocytes.
  2. **Opsonization:** Dual coating with **IgG Fc** and **C3b** bridges pathogen to macrophage **Fc receptors** and **CR1**, accelerating phagocytosis dramatically compared to unopsonized bacteria.
  3. **Complement activation** (via classical pathway) & **B-cell coreceptor signaling:** **C3d** (from Factor I + CR1 cleavage of C3b) binds **CR2** complexed with **CD19** (signaling) and **CD81** (also HCV entry factor) to lower B-cell activation threshold.
- Clonal expansion & primary vs. secondary kinetics: Naive B/T cells divide every **~8 hours (3×/day)** -> 10 doublings = **1,000×** in 3.3 days -> **~10⁶-fold** by **day 12**. Primary responses peak slowly (~10 µg/mL low-affinity **IgM** at day 12), leaving a dangerous window against rapidly dividing bacteria. Memory pools shift precursor frequency from ~1:100,000 to **1:100–1:1,000**, driving ~1,000 µg/mL high-affinity IgG within 2 days on re-exposure/vaccination.

## Core Cytokines, CD4+ Subsets, and Signaling Reference

- **CD4+ T-helper polarization:** Dendritic cells present antigen to naive CD4+ T cells; local cytokines dictate lineage commitment, and differentiated T cells secrete their own polarizing cytokines in a **positive feedback loop** (protective if appropriate, autoimmune/allergic if dysregulated).

![[Immunology/Other/Media/T-Cell-Effector-Secretions.webp|600]]

*CD4+ T-helper and regulatory subsets: polarizing cytokines, master transcription factors, and signature secreted cytokines.*

| Subset | Polarizing Cytokines | Transcription Factor | Secreted Cytokines | Primary Immune Function |
|---|---|---|---|---|
| **Th1** | **IL-12, IFN-γ** | **T-bet** | **IFN-γ, IL-2** | Activates **macrophages** against intracellular pathogens; autoimmunity |
| **Th2** | **IL-4** | **GATA3** | **IL-4, IL-5, IL-13** | Parasite defense (eosinophils via **IL-5**, mast cells via **IL-3/IL-9**, epithelial repair/mucus via **IL-13**); allergy/eczema |
| **Th17** | **IL-6, TGF-β, IL-23** | **RORγt** | **IL-17, IL-22/23** | Neutrophil recruitment, extracellular bacteria/fungi; autoimmunity |
| **Tfh** | **IL-6, IL-21** | **Bcl-6** | **IL-21, IL-4** | Germinal center B-cell help, class switching (**CD40–CD40L**) |
| **Treg** | **TGF-β, IL-2** | **FOXP3** | **IL-10, TGF-β** | Suppresses effector T cells (**CD25+**, **CTLA-4** blocks CD28–B7); prevents autoimmunity |

- Essential signaling & surface markers (*All Relevant Factors*):
  - **NF-κB pathway:** **IκB** sequesters NF-κB in cytoplasm; **IKK** degrades IκB to trigger IL-1/IL-8/type I IFN transcription (**glucocorticoids** upregulate IκB). Cytosolic **NOD2** (muramyl dipeptide) signals via RIPK2 -> TAK1 -> NF-κB. **NLRP3 inflammasome** cleaves pro-IL-1β via positive feedback (blocked by **IL-1Ra**).
  - **Antiviral IFNs:** Endosomal **TLR7** and cytosolic **RIG-I/MDA5** induce **IRF3/NF-κB -> IFN-α/β**, triggering Mx proteins, 2'-5' oligoadenylate synthetase, PKR, and IFIT proteins (halting viral translation) and activating **NK cells** (and DCs/macrophages). **SARS-CoV-2** shields RNA to blunt RIG-I/MDA5/TLR7 sensing and delay early type I/III IFNs.
  - **Key CD markers:** **CD34** (HSC); **CD10/CD19/CD20/CD1** (ALL/B-cell panels; **CD19/CD20** B cells, **CD138** plasma cells); **CD4** (binds **MHC II** on APCs: DCs, macrophages, B cells) vs. **CD8** (binds **MHC I** on all nucleated cells); **CD28** (T-cell costimulation with **B7 [CD80/86]**) vs. **CTLA-4**; **CD40–CD40L** (class switching); CD4α4β7 vs. mucosal αEβ7 (binds epithelial E-cadherin); **cytokeratins** (thymoma epithelial marker).
  - Complement & vascular summary: **C3a/C4a** (mast cell histamine), **C5a** (histamine + **neutrophil chemotaxis** alongside **LTB4** and **IL-8**), **C3b** (opsonization + **RBC CR1** immune-complex clearance), **C5b–9** (MAC), regulated by **C1-INH**, **Factor H/I**, **C4BP**, **CD55 (DAF)**, **MCP**, and **CD59**. **Bradykinin** drives pain, vasodilation, and permeability (unopposed in **hereditary angioedema**). **Selectins** (margination/rolling) -> ICAM-1 (CD54) / LFA-1 (CD18) (adhesion) -> **PECAM-1** (diapedesis).

### High-Yield Clinical Prototypes Introduced in IM1

| Disorder | Molecular Defect | Core Clinical & Diagnostic Features |
|---|---|---|
| **PNH** | Acquired *PIGA* mutation -> loss of GPI anchor (↓ CD55, ↓ CD59) | Complement-mediated intravascular hemolysis (dark morning urine), unusual venous thrombosis, aplastic anemia/AML risk |
| **CGD** | **NADPH oxidase** defect (X-linked *CYBB*/gp91phox or AR) | Failed respiratory burst -> recurrent **catalase-positive** bacterial/fungal infections (*S. aureus, Serratia, Aspergillus*), granulomas |
| **SCID** | X-linked **IL-2Rγ**, **ADA**, *RAG*, or *JAK3* defects | Profound T/B (± NK) failure -> FTT, chronic diarrhea, thrush, severe opportunistic infections, absent thymic shadow |
| **Omenn syndrome** | Hypomorphic *RAG* V(D)J defect ("leaky SCID") | Oligoclonal Th2-skewed autoreactive T cells -> erythroderma, desquamation, eosinophilia, **↑↑ IgE**, ↓ IgG/IgA/IgM |
| **Bruton XLA** | X-linked **BTK** mutation (pre-B block) | Absent mature B cells/all Ig classes after **~6 mo** (maternal IgG wanes); encapsulated bacteria & enteroviruses; **absent tonsils/nodes** |
| **DiGeorge** | **22q11.2 deletion** (3rd/4th pharyngeal pouches) | **CATCH-22**: Conotruncal cardiac defects, Abnormal facies, **Thymic aplasia** (↓ T cells, viral/fungal infections), Cleft palate, **Hypocalcemia** |
| **IPEX** | X-linked **FOXP3** mutation -> **absent Tregs** | Neonatal male triad: intractable **autoimmune enteropathy**, **endocrinopathy** (T1DM, thyroiditis), severe **eczema** |
| **APECED (APS-1)** | **AIRE** mutation -> failed thymic negative selection | Multiorgan autoimmunity + anti–type I IFN autoantibodies (severe COVID-19 risk) |
| **NEMO (EDA-ID)** | X-linked *IKBKG* mutation -> impaired **NF-κB** activation | Pyogenic + mycobacterial infections + **ectodermal dysplasia** (conical/missing teeth, sparse hair, hypohidrosis) |
| **Chédiak-Higashi** | AR **LYST** defect -> failed phagolysosome fusion | Giant neutrophil granules, recurrent pyogenic infections, NK dysfunction, **partial oculocutaneous albinism**, neuropathy, bleeding |
| **LAD-1** | AR **CD18 (LFA-1)** defect -> failed adhesion/diapedesis | Recurrent infections **without pus**, poor wound healing, delayed umbilical cord separation, marked blood neutrophilia |
| **Hereditary angioedema** | AD **C1-INH** deficiency -> excess **bradykinin** | Non-pitting, non-pruritic edema (skin, GI cramps, laryngeal airway); **unresponsive to antihistamines/steroids/epinephrine**; worsened by ACEi/estrogen |
| **Factor H / I deficiency** | Unchecked alternative **C3bBb** -> C3 depletion | Recurrent otitis media & abscesses from encapsulated bacteria |
| **SLE** | Loss of B/T tolerance + type I IFN + defective XCI | Young woman with malar rash, arthritis, oral ulcers, serositis, nephritis; **ANA, anti-dsDNA, anti-Sm**; **↓ C3/C4** in flares; **anti-NMDAR** link to ovarian teratoma |

## Sex Differences in Immunity (Wilkinson et al., 2022)

- **Sex vs. gender:** **Sex** is biological (46XX/46XY chromosomes, gonads, estrogens/androgens); **gender** is a socially constructed determinant affecting healthcare behavior, smoking, and exposures. The Four Core Genotypes (FCG) mouse (autosomal *Sry* translocation yielding XX/XY with testes or ovaries) separates X-chromosome dosage from gonadal hormones: XX complement alone increases autoimmunity independent of gonads.
- **Epidemiology:** Females mount stronger innate (**pDC IFN-α**) and adaptive responses (higher neutralizing vaccine/viral antibody titers, robust memory CD8+ T cells, lower HBV/HCV/dengue loads) — but account for ~80% of US autoimmunity (MS/RA/scleroderma **2–3:1**; SLE **9:1**).

### Chromosomal and Hormonal Mechanisms

- **X-chromosome inactivation (XCI) abnormalities:** Normally, **Xist** lncRNA coats one X chromosome in *cis* (recruiting Polycomb proteins and matrix anchors **CIZ1** and **hnRNPU**) to form a silent Barr body. Female bias arises via three mechanisms:
  1. Escape from XCI (~23% of X genes): Genes lacking functional Y homologs show biallelic overexpression — **TLR7** (B cells/pDCs/monocytes -> heightened type I IFN, class switching, CD27+ plasma cells; also elevated in **47,XXY Klinefelter syndrome**), **UTX (KDM6A)** (histone demethylase driving Th17 *Rorc* & Tfh cells; Y-homolog *UTY* has attenuated activity; altered in 45,X Turner syndrome), and **CD40LG** (demethylated/biallelic in SLE B/T cells; *CD40LG* duplication causes early-onset male autoimmunity).
  2. **Defective XCI maintenance:** SLE B and T cells show missing/mislocalized **Xist** and downregulated **CIZ1/hnRNPU**, derepressing X-linked immune genes.
  3. **Skewed XCI:** Preferential silencing of one parental X (increases with age and smoking; linked to scleroderma, RA, autoimmune thyroiditis) may create a thymic-vs-peripheral self-antigen mismatch.
- Sex hormone effects on central & peripheral tolerance:
  - **Thymic AIRE:** **Androgens** bind androgen-response elements in the **AIRE** promoter, driving higher male mTEC tissue-specific antigen expression and more efficient **negative selection**; **estrogen** downregulates **AIRE** via promoter CpG methylation.
  - **T cells & Tregs:** T-cell **ERα** promotes CD4+ activation and pathogenic **Th1/Th17** subsets while limiting **Tregs**. Conversely, **androgens** directly acetylate the **FOXP3** locus, expand IL-33–producing stromal/mast cells -> ILC2s (shifting Th17 -> Th2 in EAE), and suppress B-cell survival by downregulating **BAFF** (castration or hypogonadism/Klinefelter raises B cells/IgG, reversed by testosterone).
  - **Microbiome–hormone axis:** Male NOD mice resist T1DM under specific-pathogen-free (not germ-free) housing; male-to-female cecal microbiota transfer raises serum testosterone and protects females via androgen receptor signaling.

### SARS-CoV-2 and Cancer Immunotherapy (ICIs)

- **COVID-19 sex disparity:** Meta-analysis (>3.1M patients, 46 countries) showed higher male ICU admission (**OR 2.84**) and death (**OR 1.39**). While **ACE2** is X-linked (estradiol downregulates airway ACE2, IFN-α upregulates it) and androgens induce **TMPRSS2**, healthy lungs show equal protein levels. Outcome divergence reflects stronger female **TLR7/pDC IFN-α2**, activated CD38+HLA-DR+ T cells, **Tfh/BCL6+ germinal centers**, and UTX-supported antibody affinity maturation, whereas severe COVID-19 men had 5.22× higher odds of neutralizing anti–type I IFN autoantibodies (analogous to **APS-1/AIRE** patients) and higher **LPS-driven TNF-α** from neutrophils/monocytes.
- Immune checkpoint inhibitors & IrAEs: After accounting for chemotherapy combinations, tumor mutational burden (predictive in males for melanoma/bladder/RCC/lung) vs. T-cell infiltration/GEP (predictive in females with NSCLC), and confounding smoking vs. female *EGFR/ALK* mutations, ICIs benefit both sexes similarly (Conforti HR 0.72 M vs 0.86 F; Wallis/Ye showed no significant overall sex difference). **Immune-related adverse events (IrAEs)** (~30% monotherapy, ~60% dual anti-CTLA-4 + anti-PD-1) show largely **equal sex incidence** (skin, GI, rheumatologic) driven by T cells and **TNF-α** without autoantibodies — except **thyroiditis** (female-predominant) and **ICI hypophysitis** (**1:4 F:M male-predominant**, opposite spontaneous 2:1 F:M lymphocytic hypophysitis).

## Lecture Slide Visuals

| ![[Immunology/Other/Media/IM1/ID&HD 2 - Elements of the Immune System - Diagram (p6).webp\|340]] | ![[Immunology/Other/Media/IM1/ID&HD 2 - Elements of the Immune System - Diagram (p6) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM1 · ID&HD 2 - Elements of the Immune System, p. 6* | *Lecture Slides, IM1 · ID&HD 2 - Elements of the Immune System, p. 6* |

| ![[Immunology/Other/Media/IM1/ID&HD 2 - Elements of the Immune System - Diagram (p11).webp\|340]] | ![[Immunology/Other/Media/IM1/ID&HD 2 - Elements of the Immune System - Diagram (p15).webp\|340]] |
|---|---|
| *Lecture Slides, IM1 · ID&HD 2 - Elements of the Immune System, p. 11* | *Lecture Slides, IM1 · ID&HD 2 - Elements of the Immune System, p. 15* |

| ![[Immunology/Other/Media/IM1/ID&HD Other 1 All Relevant Factors - Diagram (p4).webp\|340]] | ![[Immunology/Other/Media/IM1/ID&HD Other 1 All Relevant Factors - Diagram (p6).webp\|340]] |
|---|---|
| *Lecture Slides, IM1 · ID&HD Other 1 All Relevant Factors, p. 4* | *Lecture Slides, IM1 · ID&HD Other 1 All Relevant Factors, p. 6* |

| ![[Immunology/Other/Media/IM1/ID&HD Other 1 All Relevant Factors - Diagram (p6) (2).webp\|340]] | ![[Immunology/Other/Media/IM1/ID&HD Other 1 All Relevant Factors - Diagram (p7).webp\|340]] |
|---|---|
| *Lecture Slides, IM1 · ID&HD Other 1 All Relevant Factors, p. 6* | *Lecture Slides, IM1 · ID&HD Other 1 All Relevant Factors, p. 7* |

| ![[Immunology/Other/Media/IM1/ID&HD Other 1 All Relevant Factors - Diagram (p8).webp\|340]] | ![[Immunology/Other/Media/IM1/ID&HD Other 1 All Relevant Factors - Diagram (p9).webp\|340]] |
|---|---|
| *Lecture Slides, IM1 · ID&HD Other 1 All Relevant Factors, p. 8* | *Lecture Slides, IM1 · ID&HD Other 1 All Relevant Factors, p. 9* |

## Mnemonics

> Added from external reference libraries (First Aid 2023, GuruPrep); not part of the lecture. Trust the lecture where they differ. Full lists: [[Immunology/Study Material/Mnemonics|Mnemonics]].

- **Hot T-bone stEAK** (Cytokines): IL-1 fever, IL-2 T cells, IL-3 bone marrow, IL-4 IgE, IL-5 IgA, IL-6 acute phase. *(First Aid p.127, Immunology)*

## Navigation

- [[Immunology/Immunology Hub|Immunology Hub]]
- [[Immunology/Lecture/Lecture Index|Lecture Index]]
- [[Immunology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Immunology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Immunology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
