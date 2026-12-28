---
title: IM15 - Immune Regulation and Cancer Immunotherapy - Detailed Notes
lecture_id: IM15
module: Immunology
system: Immunology
exam_unit: Exam 1 Unit 2 - Adaptive Immunity, MHC, Mucosal Immunity, and Immune Regulation
exam_priority: high
lecturer: Dr. Raj K. Tiwari
type: detailed-lecture-note
status: complete
source_manifest: Immunology/Other/Production/IM15 - Immune Regulation and Cancer Immunotherapy/lecture-manifest.json
cssclasses:
  - study-guide
---

# IM15 — Immune Regulation and Cancer Immunotherapy

> [!summary] Lecture in one minute
> - Antigen presence and optimal concentration act as the primary master regulator of adaptive immunity: sub-threshold antigen is cleared silently or ignored (**immunological ignorance**), excessive persistent antigen causes **immune exhaustion**, and only optimal DC maturation + antigen dose launches productive clonal expansion (>96 h) followed by **immunological memory**.
> - Pathogen-driven effector choice and memory: Helminths require protective **Th2** responses (IL-4/IgE, IL-5/eosinophils, IL-13/mucus) rather than destructive **Th1** macrophage tissue damage; primary activation yields central memory (`CCR7⁺ CD45RO⁺`) in lymphoid organs and effector memory (`CCR7⁻ CD45RO⁺`) in tissues, while original antigenic sin explains how prior influenza memory blunts primary responses to drifted viral epitopes.
> - Cancer immune evasion: Tumors present **aberrant self** (tumor-specific mutant neoantigens [TSAs] and tumor-associated embryonic/overexpressed antigens [TAAs]) and evade immunity by downregulating **MHC I** and **NKG2D ligands**, secreting **TGF-β/IL-10/adenosine**, recruiting **Tregs**, shedding **soluble FasL**, overexpressing **mCRPs**, and displaying "don't eat me" CD47.
> - Checkpoint blockade and microbiome dependence: Blocking CTLA-4 (`ipilimumab, tremelimumab`) during priming or PD-1 (`nivolumab, pembrolizumab`) / PD-L1 (`atezolizumab, avelumab, durvalumab`) in the tumor microenvironment releases T-cell brakes; anti-CTLA-4 efficacy depends on gut commensal ***Bacteroides fragilis***.
> - Targeted & cellular cancer immunotherapies: Five clinical pillars span **monoclonal antibodies** (naked, bispecific **catumaxomab**, **ADCs** such as **gemtuzumab ozogamicin** and **T-DM1**, and **⁹⁰Y-ibritumomab**), **checkpoint inhibitors**, **cancer vaccines** (**sipuleucel-T** PAP–GM-CSF, HSP sponges), adoptive cell transfer / CAR-T (**scFv–CD28/4-1BB–CD3ζ** bypassing MHC restriction), and **cytokines**.

> [!important] Exam & board cues
> - Three antigen-dose regimes: **Low antigen** below threshold → **immunological ignorance** (or innate clearance); optimal antigen + DC maturation → productive adaptive response; very high persistent antigen → **immune exhaustion**.
> - Th2 vs. Th1 in helminths: **Th2** protects against helminths (**IL-5** recruits eosinophils for MBP/ADCC killing; **IL-4** drives **IgE** on mast cells; **IL-13** drives mucus and epithelial repair), whereas **Th1** (**IgG2a**, macrophage ROS/proteases) causes host tissue damage.
> - Central vs. effector memory T cells: Naive T cells express **CD45RA⁺ CCR7⁺**; central memory (`T_CM`) express **CD45RO⁺ CCR7⁺** (reside in lymphoid organs); effector memory (`T_EM`) express **CD45RO⁺ CCR7⁻** (patrol peripheral tissues).
> - Original antigenic sin: In serially drifting viruses such as **influenza**, pre-existing memory B cells to conserved epitopes mount a rapid secondary response that suppresses naive primary B-cell responses to new variant epitopes, allowing gradual immune escape.
> - Tumor evasion checkpoints: Tumors evade **NK cells** by repressing **MICA/NKG2D ligands**, evade **CTLs** by downregulating **MHC I** or releasing **soluble FasL**, evade **complement** via **mCRPs**, and evade **macrophages** via CD47 ("don't eat me") while promoting **FoxP3⁺ Tregs** via **TGF-β**.
> - mAb & small-molecule suffixes + CAR-T breakthrough: **`-ximab`** = chimeric human-mouse, **`-zumab`** = humanized, **`-mumab`** = fully human; small molecules (**`-ib`**) include **`-tinib`** (TKI), **`-zomib`** (proteasome), **`-ciclib`** (CDK), **`-parib`** (PARP). **CAR-T cells** fuse an antibody single-chain variable fragment (scFv, e.g., anti-CD19) directly to CD28/CD137 + CD3ζ signaling tails, enabling **MHC-independent** tumor lysis.

> [!note] Source coverage
> Synthesizes `ID&HD 19 - Regulation of the Immune Response and Cancer Immunotherapy` transcript, faculty study guide/defect matrix, and annotated slide deck (Dr. Raj K. Tiwari; Peter Parham, *The Immune System*, 5th ed., Ch. 10, 11 & 17). Embedded Treg diagram verified against vault media (`Regulatory-T-Cells.webp`).

---

## 1. Antigen Thresholds, Effector Choice, & Immunological Memory

Although cytokines fine-tune immune differentiation, presence and optimal concentration of antigen govern whether an adaptive response turns on or off:
- **Innate–adaptive handoff:** Immediate ubiquitous innate defenses act within **0–4 h**, induced innate recruitment spans **4–96 h**, and only when antigen surpasses an **activation threshold** do mature **dendritic cells** trigger adaptive clonal expansion (>96 h), clearance, and **immunological memory**.
- **Concentration extremes:** Too little antigen produces **immunological ignorance**; excessive chronic antigen drives **immune exhaustion**.
- **Pathogen-tailored polarization:**
  - **Intracellular bacteria/protozoa:** Require **Th1** responses (*M. leprae* tuberculoid vs. Th2 lepromatous; *Leishmania*).
  - **Intestinal helminths:** **Th2** mediates **protective** expulsion—**IL-5** recruits/activates **eosinophils** (major basic protein + ADCC), **IL-4/IL-3/IL-9** drive **IgE** and mast-cell degranulation (histamine, TNF-α, MMCP), and **IL-13** promotes mucus and epithelial repair—whereas a **Th1** response (**IgG2a**, macrophage hyperactivation) inflicts collateral host damage and fibrosis.

### Primary vs. Secondary Responses, Memory Subsets, & Original Antigenic Sin

| Parameter | Primary Response (Unimmunized) | Secondary Response (Immunized) |
|---|---|---|
| **Antigen-specific B-cell frequency** | 1 : 10⁴ – 1 : 10⁵ | 1 : 10² – 1 : 10³ (~100-fold higher) |
| **Predominant antibody isotype** | IgM > IgG | **IgG, IgA** (isotype-switched) |
| **Antibody affinity & SHM** | **Low** affinity, **low** SHM | **High** affinity, **high** SHM |

- Memory T-cell pools: Activated naive T cells (**CD45RA⁺ CCR7⁺**) generate short-lived effectors (most die via Fas–FasL; defect → **ALPS**) plus quiescent **CD45RO⁺** memory pools: central memory (`T_CM`) retain **CCR7** to remain in secondary lymphoid tissue, whereas effector memory (`T_EM`) lose **CCR7** and migrate into **peripheral tissues**. Memory lifespan varies markedly by pathogen (decades for some viruses vs. annual drift/waning in influenza and SARS-CoV-2).
- Original antigenic sin (influenza): When a host immunized against epitopes `A-B-C-D` encounters drifted virus `A-B-C-E` (and later `A-X-Y-Z`), pre-existing secondary memory responses to shared epitopes inhibit naive primary responses to the variant epitopes, letting mutable viruses gradually erode protection until a completely novel strain triggers a de novo primary response.

---

## 2. Cancer Antigens & Tumor Immune Evasion

Unlike microbes, cancer antigens are aberrant self, arising through multi-step loss of **tumor suppressors** (`APC, DCC, p53`), activation of **oncogenes** (`RAS`), genomic instability, or **oncogenic viruses** (**HPV** cervical cancer/warts, **HBV** HCC, **EBV** Burkitt/nasopharyngeal carcinoma, **HHV-8** and **HIV-1** Kaposi sarcoma). Seven cancer hallmarks culminate in **immune evasion**:

- Two tumor antigen classes: Tumor-specific antigens (TSAs) derive from mutated cellular proteins (neoantigens) or viral proteins; tumor-associated antigens (TAAs) reflect reactivated embryonic genes or overexpressed normal self-proteins chaperoned by heat-shock proteins (HSPs) into DCs for T-cell cross-presentation.

![[Immunology/Other/Media/Regulatory-T-Cells.webp|720]]

*Mechanisms of Treg suppression exploited by tumors: CTLA-4 blockade of CD80/CD86–CD28, inhibitory cytokines (TGF-β, IL-10, IL-35), IL-2 consumption, CD39/CD73 adenosine generation, granzyme B/perforin lysis, and DC IDO induction.*

| Immune Evasion Strategy | Molecular Mechanism | Immune Effector Evaded |
|---|---|---|
| **Hide identity** | Repress tumor antigens or downregulate MHC class I | **CD8⁺ CTLs** |
| **Hide stress** | Repress **NKG2D ligands** (e.g., **MICA**) | **NK cells** and CTLs |
| **Inactivate immunocytes** | Secrete **TGF-β, IL-10**; accumulate **adenosine**; recruit **FoxP3⁺ Tregs** | CTLs, CD4⁺ helpers, DCs |
| **Avoid apoptosis** | Upregulate **IAPs** (caspase inhibition) and **FasL resistance** | Cytotoxic lymphocytes |
| **Counterattack immunocytes** | Release **soluble FasL** to trigger T-cell apoptosis | CTLs and NK cells |
| **Detoxify & neutralize complement** | Enzymatically detoxify H₂O₂ / PGE₂; overexpress **mCRPs** | Macrophages, NK cells, **complement** |
| **Block phagocytosis** | Upregulate surface CD47 ("don't eat me" signal) | **Macrophages** / phagocytes |

---

## 3. Five Pillars of Cancer Immunotherapy & Drug Nomenclature

### Naming Conventions (Monoclonal Antibodies & Small Molecules)

| Suffix / Sub-stem | Meaning / Target | Clinical Examples |
|---|---|---|
| **`-mab`** | Monoclonal antibody | Sub-stems: `-ci(r)-` circulatory, `-li(m)-` immune, `-t(u)-` tumor |
| **`-ximab` / `-zumab` / `-mumab`** | Chimeric / humanized / fully human | Chimeric (`rituximab`), humanized (`trastuzumab`), human (`ipilimumab, nivolumab`) |
| **`-tinib` / `-zomib` / `-ciclib` / `-parib`** | Small-molecule inhibitors (`-ib`) | Tyrosine kinase (`-tinib`), proteasome (`-zomib`), CDK (`-ciclib`), PARP (`-parib`) |

### Immune Checkpoint Inhibitors & The Gut Microbiome

T-cell activation requires MHC–TCR + CD28–B7, but tumors prematurely upregulate inhibitory brakes (**CTLA-4** in lymph nodes; PD-1 / PD-L1 in peripheral tumor beds) to drive T-cell anergy and exhaustion:

| Checkpoint Agent | Target | Year Approved (US) | Key Clinical Indications & Notes |
|---|---|---|---|
| **Ipilimumab** (IgG1; + **tremelimumab**) | **CTLA-4** | **2011** | **Metastatic melanoma**; prevents CTLA-4 from outcompeting CD28 for B7 |
| **Nivolumab** (IgG4) | **PD-1** | **2014** | Melanoma, **NSCLC, SCLC** (2018), RCC, bladder cancer; **+ ipilimumab** in melanoma |
| **Pembrolizumab** (lambrolizumab) | **PD-1** | **2014** | Melanoma, **NSCLC**, **HNSCC** (2016), SCLC |
| **Atezolizumab** (MPDL3280A) | **PD-L1** | **2016** | Urothelial/bladder cancer, NSCLC (risk of immune **pneumonitis** & irAEs) |
| **Avelumab** / **Durvalumab** (MEDI4736) | **PD-L1** | **2017** | Merkel cell/urothelial; Stage III/IV NSCLC (durvalumab) |

- Microbiome checkpoint discovery (Vétizou et al., *Science* 2015): Same-strain mice from different vendors diverged completely in **anti-CTLA-4** tumor response until **co-housing** (fecal microbiota transfer) restored anti-tumor efficacy—proving that gut commensal *Bacteroides* species (especially *B. fragilis*-specific T-cell responses) are required for optimal CTLA-4 blockade.

### Naked mAbs, Bispecifics, ADCs, Vaccines, & CAR-T Therapy

| Modality | Representative Agents | Mechanism of Action | Target / Clinical Use |
|---|---|---|---|
| **Naked mAbs (Signaling / ADCC / CDC)** | Trastuzumab / pertuzumab (IgG1), cetuximab / panitumumab, **bevacizumab**, rituximab / ofatumumab, **dinutuximab** | Inhibit **ERBB2 (HER2)**, **EGFR**, or **VEGF**; mediate NK **FcγRIII ADCC** & **CDC** | Breast cancer (HER2⁺), CRC/HNSCC/NSCLC, **CD20⁺ NHL/CLL**, GD2⁺ neuroblastoma |
| **Bispecific / trifunctional mAbs** | **Catumaxomab**, **blinatumomab** | Cross-link tumor antigen and CD3⁺ T cell (trifunctional also recruits **FcR⁺ NK/macrophages**) | EpCAM × CD3 adenocarcinomas (catumaxomab); CD19 × CD3 B-ALL (blinatumomab) |
| **Antibody–drug conjugates (ADCs)** | **Gemtuzumab ozogamicin**, trastuzumab emtansine (T-DM1), **brentuximab vedotin**, **enfortumab vedotin** | Targeted antibody delivers cytotoxic payload (**ozogamicin** DNA cleavage; DM1 / auristatin tubulin block) | **CD33⁺ AML** (first FDA ADC), **HER2⁺ breast**, **CD30⁺ HL/ALCL**, **bladder (nectin-4/1)** |
| **Radioimmunotherapy** | **⁹⁰Y-ibritumomab** | Anti-CD20 delivers **Yttrium-90** β-radiation directly to lymphoma B cells | Follicular non-Hodgkin lymphoma |
| **Therapeutic cancer vaccines** | **Sipuleucel-T**, **HSP-peptide vaccines** | Patient monocytes pulsed ex vivo with **PAP–GM-CSF** fusion → mature DCs activate anti-prostate T cells | Metastatic castration-resistant **prostate cancer** |
| **Adoptive cell transfer (TILs & CAR-T)** | Autologous TILs (+ IL-2); **anti-CD19 CAR-T** (**axicabtagene ciloleucel**) | **CAR** fuses extracellular **anti-CD19 scFv** to intracellular CD28 / CD137 (4-1BB) + CD3ζ → **MHC-independent** lysis post-lymphodepletion | **Melanoma (TILs)**; CD19⁺ B-cell NHL/ALL; watch for **IL-6/IFN-γ/IL-15 CRS** (days 2–6) |

---

## 4. Key Regulatory Immune Defects (Course Reference Matrix)

- AIRE deficiency (APECED / APS-1): Failure of thymic medullary AIRE-mediated self-antigen presentation during **negative selection** causes multi-organ autoimmunity and chronic mucocutaneous candidiasis.
- ALPS (Fas mutation): Dominant defect in **Fas/FasL** contraction yields splenomegaly, lymphadenopathy, and autoimmune cytopenias/hepatitis.
- AID / UNG deficiency (HIGM2): Blocks class-switch recombination; CD40L deficiency blocks cognate T-cell help; CIITA deficiency causes MHC class II Bare Lymphocyte Syndrome; LAD (CD18) impairs leukocyte extravasation; C5–C9 / Factor I defects predispose to *Neisseria*; HANE (C1-INH deficiency) triggers C2a/bradykinin edema.

---

## Lecture Slide Visuals

| ![[Immunology/Other/Media/IM15/Most important regulator of immune - Slide Figure (p2).webp\|340]] | ![[Immunology/Other/Media/IM15/ID&HD 19 - Regulation of the Immune Response and Cancer - Slide Figure (p3).webp\|340]] |
|---|---|
| *Lecture Slides, IM15 · Most important regulator of immune, p. 2* | *Lecture Slides, IM15 · ID&HD 19 - Regulation of the Immune Response and Cancer Immunotherapy, p. 3* |

| ![[Immunology/Other/Media/IM15/ID&HD 19 - Regulation of the Immune Response and Cancer - Slide Figure (p4).webp\|340]] | ![[Immunology/Other/Media/IM15/Lifespan of memory B cell is - Slide Figure (p5).webp\|340]] |
|---|---|
| *Lecture Slides, IM15 · ID&HD 19 - Regulation of the Immune Response and Cancer Immunotherapy, p. 4* | *Lecture Slides, IM15 · Lifespan of memory B cell is, p. 5* |

| ![[Immunology/Other/Media/IM15/Cancer antigens are aberrant self - Slide Figure (p6).webp\|340]] | ![[Immunology/Other/Media/IM15/ID&HD 19 - Regulation of the Immune Response and Cancer - Slide Figure (p7).webp\|340]] |
|---|---|
| *Lecture Slides, IM15 · Cancer antigens are aberrant self, p. 6* | *Lecture Slides, IM15 · ID&HD 19 - Regulation of the Immune Response and Cancer Immunotherapy, p. 7* |

| ![[Immunology/Other/Media/IM15/ID&HD 19 - Regulation of the Immune Response and Cancer - Slide Figure (p8).webp\|340]] | ![[Immunology/Other/Media/IM15/Tumor produces a tumor suppressing - Slide Figure (p9).webp\|340]] |
|---|---|
| *Lecture Slides, IM15 · ID&HD 19 - Regulation of the Immune Response and Cancer Immunotherapy, p. 8* | *Lecture Slides, IM15 · Tumor produces a tumor suppressing, p. 9* |

| ![[Immunology/Other/Media/IM15/Cancer - Slide Figure (p10).webp\|340]] | ![[Immunology/Other/Media/IM15/ID&HD 19 - Regulation of the Immune Response and Cancer - Slide Figure (p11).webp\|340]] |
|---|---|
| *Lecture Slides, IM15 · Cancer, p. 10* | *Lecture Slides, IM15 · ID&HD 19 - Regulation of the Immune Response and Cancer Immunotherapy, p. 11* |

| ![[Immunology/Other/Media/IM15/Inhibitors prevent T cell activation, need to inhibit - Slide Figure (p12).webp\|340]] | ![[Immunology/Other/Media/IM15/ID&HD 19 - Regulation of the Immune Response and Cancer - Slide Figure (p13).webp\|340]] |
|---|---|
| *Lecture Slides, IM15 · Inhibitors prevent T cell activation, need to inhibit, p. 12* | *Lecture Slides, IM15 · ID&HD 19 - Regulation of the Immune Response and Cancer Immunotherapy, p. 13* |

| ![[Immunology/Other/Media/IM15/ID&HD 19 - Regulation of the Immune Response and Cancer - Slide Figure (p15).webp\|340]] | ![[Immunology/Other/Media/IM15/T cells CANNOT be transferred but B cells can - Slide Figure (p16).webp\|340]] |
|---|---|
| *Lecture Slides, IM15 · ID&HD 19 - Regulation of the Immune Response and Cancer Immunotherapy, p. 15* | *Lecture Slides, IM15 · T cells CANNOT be transferred but B cells can, p. 16* |

| ![[Immunology/Other/Media/IM15/ID&HD 19 - Regulation of the Immune Response and Cancer - Slide Figure (p21).webp\|340]] | ![[Immunology/Other/Media/IM15/ID&HD 19 - Regulation of the Immune Response and Cancer - Slide Figure (p28).webp\|340]] |
|---|---|
| *Lecture Slides, IM15 · ID&HD 19 - Regulation of the Immune Response and Cancer Immunotherapy, p. 21* | *Lecture Slides, IM15 · ID&HD 19 - Regulation of the Immune Response and Cancer Immunotherapy, p. 28* |

## Navigation

- [[Immunology/Immunology Hub|Immunology Hub]]
- [[Immunology/Lecture/Lecture Index|Lecture Index]]
- [[Immunology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Immunology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Immunology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
