---
title: IM16 - Mucosal Immunity - Detailed Notes
lecture_id: IM16
module: Immunology
system: Immunology
exam_unit: Exam 1 Unit 2 - Adaptive Immunity, MHC, Mucosal Immunity, and Immune Regulation
exam_priority: high
lecturer: Dr. Jan Geliebter
type: detailed-lecture-note
status: complete
source_manifest: Immunology/Other/Production/IM16 - Mucosal Immunity/lecture-manifest.json
cssclasses:
  - study-guide
---

# IM16 — Mucosal Immunity

> [!summary] Lecture in one minute
> - Mucosal dominance & non-inflammatory mandate: Thin permeable mucosae (the small intestine has 200× the surface area of skin) house 75% of the body's lymphocytes, 75% of total antibodies (as secretory IgA), and 80% of plasma cells, yet must clear pathogens and restrain commensals (preventing **SIBO**) **without destructive inflammation** that would impair digestion, absorption, or gas exchange.
> - **Innate physical-chemical barriers:** **Goblet-cell mucins** (>1 MDa polyanionic **sialic-acid** polymers) act as molecular quicksand that binds **cationic defensins** (e.g., **Paneth-cell HD5/HD6**) and **IgM/sIgA** while **~2-day epithelial turnover** flushes trapped microbes; mucosal TLR stimulation releases defensins rather than inflammatory cytokines.
> - GALT inductive vs. effector compartments: **M (microfold) cells** over mucus-free **Peyer's patches** (small intestine) and **isolated lymphoid follicles** transcytose luminal bacteria/food antigens (**GP2, PrP^C**) to **IL-10-producing DCs**, driving Tfh → IgM → dimeric sIgA; **lamina propria** effectors and IELs (1 per 7–10 enterocytes) stay locked in mucosa by **α4β7–MAdCAM-1 / CCL25** and **αEβ7–E-cadherin**.
> - Non-inflammatory sIgA & silenced intestinal macrophages: **TGF-β** programs incoming monocytes into **intestinal macrophages** that phagocytose and kill bacteria without B7, FcRs, CD14, CR3/4, respiratory burst, or NF-κB; **basolateral pIgR** transcytoses **J-chain dimeric sIgA**, which neutralizes toxins/pathogens without fixing complement or opsonizing.
> - Oral tolerance, IgA deficiency, & microbiome: M cells → CD103⁺ DCs → mesenteric lymph nodes → FoxP3⁺ Tregs enforce **oral tolerance** to food; **selective IgA deficiency** (most common PID) is often asymptomatic in industrialized nations due to **IgM compensation** and **breast-milk sIgA**; **commensal SCFAs** (including maternal SCFAs crossing the placenta) and vitamin K precursors are indispensable for GALT development and checkpoint-inhibitor efficacy.

> [!important] Exam & board cues
> - Systemic vs. mucosal immunization: Intramuscular ("shot in the arm") vaccination generates strong **systemic IgG** but **poor mucosal sIgA**; mucosal surfaces face hundreds of daily microbial encounters and rely on pre-positioned local effectors.
> - Mucosal TLR & macrophage rewiring: Unlike systemic macrophages, mucosal epithelial TLR signaling triggers α-defensin release (not cytokine storm), and **TGF-β-conditioned intestinal macrophages** downregulate B7, CD14, Fc receptors, CR3/CR4, and NF-κB—making them expert phagocytes, NOT professional APCs.
> - **GALT homing switch:** Naive lymphocytes use **CCR7** (`CCL21/CCL19`) to enter HEVs; lymphocytes activated in MALT **lose CCR7**, gain **α4β7 integrin** (**binds MAdCAM-1** on lamina propria vessels via **CCL25**), and intraepithelial CD8⁺ T cells switch to **αEβ7 (CD103)** binding **E-cadherin** ("what happens in the mucosa stays in the mucosa").
> - pIgR vs. FcRn transport: Basolateral **poly-Ig receptor (pIgR)** binds the **J chain** of **dimeric IgA** (and pentameric IgM), releasing luminal **sIgA** capped with the **secretory piece** (which protects against gut proteases and neutralizes intracellular endosomal/LP antigens en route). **FcRn** transports **IgG** across mucosa (limited inflammation due to scarce luminal complement/phagocytes) and across the **placenta** (while breast milk provides sIgA).
> - **Oral tolerance pathway:** Dietary proteins cross **M cells**, are captured by CD103⁺ lamina propria DCs that migrate to **mesenteric lymph nodes**, and differentiate antigen-specific CD4⁺ T cells into **FoxP3⁺ Tregs** suppressing food allergies.
> - Germ-free mouse & IgA-deficiency benchmarks: **Selective IgA deficiency** elevates mucosal **IgM-secreting cells** (**11% → 64%** gastric; **18% → 75%** small intestine) and increases chronic lung disease; **germ-free mice** develop enlarged cecum, hypoplastic Peyer's patches/MLNs/ILFs, reduced sIgA, impaired CD8/Th17 activity, and poor checkpoint response—proving "no commensals = no functional mucosal immune system."

> [!note] Source coverage
> Synthesizes `ID&HD 20 - Mucosal Immunity` transcript and annotated slide deck (Dr. Jan Geliebter, modified from Dr. Carl Hamby). Slide data and mucosal IgA correlate verified against rendered source pages and vault media (`Celiac-Disease-IgA.webp`).

---

## 1. Systemic vs. Mucosal Design & Innate Defenses

The mucosal immune system lines the GI tract, respiratory airways, conjunctiva, oral/nasal cavities, mammary glands, and urogenital tract—dynamic, thin, permeable barriers required for gas exchange, nutrient absorption, sensation, and reproduction. Because the small intestine alone has ~200× the surface area of skin and contacts trillions of **commensal microbes** plus foreign (non-dangerous) dietary macromolecules, mucosal regulation must be hard to start and easy to stop, eliminating pathogens and preventing small intestinal bacterial overgrowth (SIBO) without causing collateral tissue scarring.

### Antimicrobial Peptides (Defensins) & Mucins

- **Defensins:** Amphipathic, **positively charged** peptides that insert via electrostatic attraction into microbial lipid bilayers to form **pores** and **denature bacterial toxins** (e.g., *C. difficile*, *V. cholerae*, diphtheria, *S. aureus* PVL, *N. gonorrhoeae*, anthrax lethal factor).
  - **Paneth cells** residing at the base of intestinal crypts between villi are the major gut source (producing **HD5 and HD6** alongside lysozyme).
  - **TLR contrast:** In intestinal crypts/epithelia, TLR engagement triggers α-defensin secretion rather than inflammatory cytokines; conversely, **IL-4** in eczema downregulates defensins.
- **Mucins (Goblet cells):**
  - Secreted mucins (**7 genes**, plus 12 non-crosslinking "picket-fence" membrane-bound genes and 1 dual gene) contain **cysteine-rich terminal domains** forming >1 MDa disulfide-linked polymers and are **>70% glycosylated** on Ser/Thr residues with negatively charged glycans ending in **sialic acid**.
  - Polyanionic trap & washout: Negative sialic-acid surfaces hydrate the barrier and bind positively charged **defensins**, while terminal cysteines and glycans retain IgM and dimeric sIgA in "molecular quicksand." Complete gut epithelial turnover every ~2 days continuously flushes trapped pathogens, toxins, and excess commensals (explaining why a dry mouth/throat overnight predisposes to infection).

---

## 2. GALT Architecture, M Cells, & Mucosal Lymphocyte Homing

| Compartment | Anatomical Structures | Cellular Composition & Function |
|---|---|---|
| **Inductive compartment** | **Peyer's patches** (small intestine only; unencapsulated, B-cell GCs + T zones) & **isolated lymphoid follicles** (mostly B cells) | Overlain by **mucus-free follicle-associated epithelium** with **M cells**; initiates **muted, non-inflammatory** IgA adaptive responses |
| **Effector compartment** | **Lamina propria** (connective tissue) + **surface epithelium (IELs)** | Houses constitutively activated plasma cells (sIgA), effector/memory CD4⁺ & CD8⁺ T cells, DCs, mast cells, eosinophils (1 IEL per 7–10 epithelial cells) |
| **Systemic bridge** | Mesenteric lymph nodes (MLNs) | Technically systemic LN architecture; intercepts pathogens that breach gut epithelium |

- **"In-your-face" surveillance:**
  1. **Microfold (M) cells:** Positioned over Peyer's patches without mucus, defensins, or lysozyme, M cells use broad receptors (**glycoprotein-2 [GP2]**, cellular prion protein [PrP^C]) to actively **transcytose** luminal microbes and food antigens in vesicles to subepithelial **dendritic cells**.
  2. **Transepithelial DC sampling:** Lamina propria DCs directly extend dendrites between epithelial tight junctions to sample luminal contents.
  3. **IL-10 bias:** Antigen-loaded mucosal DCs secrete **IL-10** (preventing inflammatory Th1/Th17 polarization) and direct **Tfh cells** to drive B-cell IgM → dimeric sIgA class switching.
- Mucosal homing & retention: Naive lymphocytes use **CCR7** (`CCL21/CCL19`) to enter HEVs. Once activated in MALT, effectors **downregulate CCR7** and upregulate **α4β7 integrin**, which binds endothelial **MAdCAM-1** in response to **CCL25** from lamina propria; CD8⁺ intraepithelial lymphocytes (IELs) then switch to **αEβ7 (CD103)** to anchor onto epithelial **E-cadherin**.

---

## 3. Silenced Intestinal Macrophages, Secretory IgA, & Waldeyer's Ring

| Feature | Systemic Macrophage | Intestinal Lamina Propria Macrophage |
|---|---|---|
| **Phagocytosis & bacterial killing** | High (+++) | Preserved / high (+++) (rapidly clears microbes & apoptotic debris) |
| **MHC class II** | Inducible | **Expressed** |
| **B7 (CD80/86) & APC priming** | Inducible (professional APC) | **Absent** (NOT a professional APC) |
| **FcRs (CD89, CD16/32/64), CD14, CR3/CR4** | Present | **Absent** |
| **TLR1/3–9 → NF-κB & respiratory burst** | Strong inflammatory cytokines (IL-1/12/23) | **Blocked / silenced** (local **TGF-β** from epithelium/stroma/mast cells reprograms arriving monocytes) |

- Dimeric sIgA transcytosis (`pIgR`): Lamina propria plasma cells secrete **J-chain-linked dimeric IgA** (and pentameric IgM). Basolateral **poly-Ig receptor (pIgR)** binds the **J chain**, internalizes the complex across the enterocyte (neutralizing intracellular endosomal/LP antigens during transit), and cleaves at the apical face, leaving the **secretory piece** attached to shield sIgA from gastric/intestinal proteases.
- **Non-inflammatory effector profile:** **sIgA cannot opsonize** for macrophage uptake and **poorly activates complement**; instead, it coats commensals and pathogens in the mucus layer so they remain soluble and wash out cleanly. Blood **IgG** enters mucosa via **FcRn** (the same receptor mediating placental maternal-fetal IgG transfer, whereas breast milk supplies sIgA), yet rarely triggers mucosal inflammation because luminal complement and phagocytes are scarce.
- **Waldeyer's ring:** Adenoids, palatine tonsils, and lingual tonsils encircle the oral/airway portal to generate neutralizing **sIgA**.

---

## 4. Oral Tolerance, Selective IgA Deficiency, & Commensal Microbiota

- **Oral tolerance:** Soluble food proteins cross **M cells** and are captured by CD103⁺ lamina propria dendritic cells, which migrate to **mesenteric lymph nodes** and drive antigen-specific naive T cells into FoxP3⁺ regulatory T cells (Tregs) that suppress systemic/mucosal allergy to dietary antigens.
- **Selective IgA deficiency:** The most common primary immunodeficiency. Breast-milk sIgA protects neonates; adults in sanitized regions are often asymptomatic due to **compensatory mucosal IgM** (percentage of IgM⁺ plasma cells rises from **11% → 64%** in gastric mucosa and **18% → 75%** in small intestine, plus elevated IgG/IgD), though **chronic respiratory disease** is more frequent from airborne particulates.

![[Immunology/Other/Media/Celiac-Disease-IgA.webp|720]]

*Mucosal immune architecture in celiac disease (villous atrophy, crypt hyperplasia, CD8+ intraepithelial lymphocytosis, CD4+ lamina propria activation, and plasma-cell IgA secretion): illustrates why selective IgA deficiency causes false-negative IgA serologic screening.*

- Commensals are essential ("no commensals = no immune system"):
  - Metabolic & niche protection: Synthesize **menaquinone (vitamin K)**, ferment plant fibers into short-chain fatty acids (SCFAs), detoxify luminal toxins, and **crowd out pathogens** to prevent virulent emergence.
  - **Maternal–fetal priming:** Maternal microbiota SCFAs cross the placenta to condition the fetal gut into an immunosuppressed, tolerant baseline prior to birth.
  - **Germ-free mouse phenotype:** Exhibits enlarged cecum, elongated small intestine, underdeveloped MLNs and Peyer's patches, fewer ILFs, smaller spleen, plus sharp drops in sIgA, serum Ig, T-cell numbers, CD8⁺ cytotoxicity, Th17 responses, lymphocyte homing, and neutrophil killing—mirroring clinical dependence of **cancer checkpoint inhibitors** on healthy gut flora.
- **Controlled backup inflammation:** When invasive pathogens breach mucus and epithelial tight junctions, enterocyte **TLRs** and cytoplasmic **NOD** receptors activate **NF-κB** to release defensins and limited IL-1/IL-6/chemokines—still restrained compared with systemic skin/organ inflammation.

---

## Lecture Slide Visuals

| ![[Immunology/Other/Media/IM16/ID&HD 20 - Mucosal Immunity - Diagram (p2).webp\|340]] | ![[Immunology/Other/Media/IM16/ID&HD 20 - Mucosal Immunity - Diagram (p5).webp\|340]] |
|---|---|
| *Lecture Slides, IM16 · ID&HD 20 - Mucosal Immunity, p. 2* | *Lecture Slides, IM16 · ID&HD 20 - Mucosal Immunity, p. 5* |

| ![[Immunology/Other/Media/IM16/ID&HD 20 - Mucosal Immunity - Diagram (p8).webp\|340]] | ![[Immunology/Other/Media/IM16/ID&HD 20 - Mucosal Immunity - Diagram (p9).webp\|340]] |
|---|---|
| *Lecture Slides, IM16 · ID&HD 20 - Mucosal Immunity, p. 8* | *Lecture Slides, IM16 · ID&HD 20 - Mucosal Immunity, p. 9* |

| ![[Immunology/Other/Media/IM16/ID&HD 20 - Mucosal Immunity - Diagram (p12).webp\|340]] | ![[Immunology/Other/Media/IM16/ID&HD 20 - Mucosal Immunity - Diagram (p12) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM16 · ID&HD 20 - Mucosal Immunity, p. 12* | *Lecture Slides, IM16 · ID&HD 20 - Mucosal Immunity, p. 12* |

| ![[Immunology/Other/Media/IM16/ID&HD 20 - Mucosal Immunity - Diagram (p15).webp\|340]] | ![[Immunology/Other/Media/IM16/ID&HD 20 - Mucosal Immunity - Diagram (p16).webp\|340]] |
|---|---|
| *Lecture Slides, IM16 · ID&HD 20 - Mucosal Immunity, p. 15* | *Lecture Slides, IM16 · ID&HD 20 - Mucosal Immunity, p. 16* |

| ![[Immunology/Other/Media/IM16/ID&HD 20 - Mucosal Immunity - Diagram (p17).webp\|340]] | ![[Immunology/Other/Media/IM16/ID&HD 20 - Mucosal Immunity - Diagram (p17) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM16 · ID&HD 20 - Mucosal Immunity, p. 17* | *Lecture Slides, IM16 · ID&HD 20 - Mucosal Immunity, p. 17* |

## Mnemonics

> Added from external reference libraries (First Aid 2023, GuruPrep); not part of the lecture. Trust the lecture where they differ. Full lists: [[Immunology/Study Material/Mnemonics|Mnemonics]].

- **As** (Selective IgA deficiency): Asymptomatic, Airway/GI infections, Autoimmunity, Atopy, Anaphylaxis to IgA-containing blood products. *(First Aid p.135, Immunology)*

## Navigation

- [[Immunology/Immunology Hub|Immunology Hub]]
- [[Immunology/Lecture/Lecture Index|Lecture Index]]
- [[Immunology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Immunology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Immunology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
