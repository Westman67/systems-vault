---
title: IM20 - Immune Response Manipulation, Vaccines, and Immunosuppressants - Detailed Notes
lecture_id: IM20
module: Immunology
system: Immunology
exam_unit: Exam 1 Unit 3 - Immunodeficiency, Hypersensitivity, Autoimmunity, Transplant, and EBM
exam_priority: high
lecturer: Jan Geliebter, PhD
type: detailed-lecture-note
status: complete
source_manifest: Immunology/Other/Production/IM20 - Immune Response Manipulation, Vaccines, and Immunosuppressants/lecture-manifest.json
cssclasses: [study-guide]
---

# IM20 — Immune Response Manipulation, Vaccines, and Immunosuppressants

> [!summary] Lecture in one minute
> - **Immunologic goals:** systemic IgG ("shot in the arm") prevents severe disease, hospitalization, and death, whereas mucosal sIgA blocks infection and transmission; intracellular pathogens additionally require cytosolic antigen presentation on MHC I to prime CD8⁺ CTLs (only live, viral-vector, or mRNA/DNA platforms).
> - **FcγRIIB1 feedback & original antigenic sin:** IgG-opsonized antigens engage FcγRIIB1 on naive B cells to trigger shutoff/apoptosis—conserving energy against unchanged pathogens, but suppressing primary responses to new epitopes on drifted influenza strains or historical formalin-inactivated RSV.
> - **Conjugate linked recognition:** pure capsular polysaccharides (TI-2 antigens) induce fast IgM only on B1 cells, which are poorly functional < 2 years (maturing by ~5 years); linking polysaccharide to a carrier protein recruits Tfh cells (CD40L) to generate high-affinity IgG and memory in infants.
> - **Modified mRNA + LNPs:** lipid nanoparticles shield nucleoside-modified mRNA (Karikó & Weissman), home to dendritic cells, and act as intrinsic adjuvants, driving cytoplasmic translation for both antibody and CTL immunity without external adjuvants, eggs, or preservatives.
> - **Adjuvant danger signals:** purified antigens lacking PAMPs fail to induce B7 co-stimulation and cause T-cell anergy; adjuvants engage TLR4 (AS04/MPL), TLR9 (CpG 1018), or NOD2/NLR pathways to drive durable adaptive immunity.

> [!important] Exam & board cues
> - **Lecturer exam focus:** Do **NOT** memorize every disease-to-vaccine pairing for this exam (Step 1 material); **DO** master vaccine categories, pros/cons, live-vaccine contraindications, FcγRIIB1/original antigenic sin, conjugate linked recognition, and adjuvant/TLR mechanisms.
> - **Live-attenuated contraindications:** strictly avoided in **pregnancy and immunocompromised patients** (prednisone ≥ 20 mg/day, biologics/antimetabolites, transplant, DiGeorge/WAS, advanced HIV); Sabin OPV type 3 can revert via a single back-mutation, explaining why the US uses Salk IPV.
> - **DTaP vs. Tdap:** uppercase D and P denote full pediatric diphtheria/pertussis doses; lowercase d and ap denote reduced adolescent/adult booster doses.
> - **Passive RSV protection:** nirsevimab (Beyfortus) is a long-acting **anti-RSV monoclonal antibody** (~80% reduction in infant hospitalizations), not a vaccine; maternal RSV vaccination uses recombinant prefusion F protein (Abrysvo).
> - **Immunosuppressant scope note:** `ID&HD 24` summarizes clinical classes of immune manipulation (calcineurin/IL-2/CD52 blockade in transplant, cytokine/C' biologics in autoimmunity, IgE→IgG shift and anti-IL-4Rα in allergy, checkpoints in cancer/chronic ID); mechanistic transplant pharmacology is detailed in **IM23**.

> [!note] Source coverage
> Covers *ID&HD 24: Immune Response Manipulation and Vaccines* (Jan Geliebter, PhD), spanning immune manipulation classes, mucosal vs systemic immunity, primary/secondary kinetics and FcγRIIB1, vaccine platforms, infant conjugate linked recognition, adjuvants/PAMPs, COVID-19 mRNA vaccines, and immunization schedules.

## Strategic Framework for Immune Manipulation

Therapeutic manipulation either suppresses unwanted immunity or amplifies protective defense depending on the clinical scenario:

- **Transplantation:** Suppress alloreactivity using calcineurin inhibitors, IL-2 receptor blockade, anti-CD52 depletion, or anti-TCR/CD3 therapy (detailed in IM23).
- **Autoimmunity:** Neutralize inflammatory effectors using cytokine inhibitors (anti-TNF, anti-IL-6R, IL-1Ra) or complement C5 blockade (detailed in IM21).
- **Allergy:** Shift pathologic IgE toward blocking IgG via allergen desensitization shots, or block Type 2 signaling with anti-IL-4Rα (dupilumab) and anti-IgE (omalizumab).
- **Cancer and chronic infection:** Release inhibitory brakes via immune checkpoint blockade (anti-CTLA-4, anti-PD-1/PD-L1).
- **Infectious disease prevention (Vaccines):** Prime neutralizing antibodies against extracellular toxins/pathogens (opsonization, complement fixation, mucosal sIgA blocking infection and transmission vs intramuscular IgG preventing severe disease, hospitalization, and death) and CD8⁺ CTLs against intracellular pathogens (requiring cytosolic protein synthesis for MHC I loading).

## Primary vs. Secondary Kinetics and FcγRIIB1 Negative Feedback

A **primary response** begins with a ~12-day lag because naive precursor frequency is tiny (1 in 10⁴–10⁵) and activation requires high antigen/co-stimulatory thresholds, initially yielding low-affinity IgM before class-switching to IgG. Following affinity maturation via somatic hypermutation, a **secondary memory response** mobilizes an expanded pool (1 in 10²–10³) with a low activation threshold, rapidly producing massive titers of high-affinity IgG (or sIgA/IgE).

![[Immunology/Other/Media/Primary-Immune-Response.webp|720]]

*Primary vs. secondary antibody kinetics: a ~12-day primary lag with initial IgM gives way to rapid, high-magnitude, affinity-matured IgG upon memory re-challenge.*

Late in a primary infection and throughout secondary responses, IgG–pathogen immune complexes co-engage the antigen BCR and the inhibitory **FcγRIIB1** receptor on naive B cells, delivering a negative signal that drives naive B-cell shutoff/apoptosis. While this saves metabolic energy when confronting an identical pathogen, it causes **original antigenic sin (erosion of immunity)** when pathogens mutate:

- **Influenza antigenic drift:** If prior infection primed B cells against epitopes A, B, C, and D, reinfection with a mutated strain carrying A, B, C, and new epitope E allows pre-existing anti-A/B/C IgG to coat the virus and shut down naive B cells specific for E via FcγRIIB1.
- **Historical formalin-inactivated RSV vaccine failure:** Antibodies raised against non-protective denatured epitopes suppressed naive B-cell activation against the critical native RSV fusion (F) protein, worsening subsequent disease.

## Vaccine Platforms: Mechanisms, Advantages, and Risks

From variolation (inoculating dried variola crusts; ~1% mortality vs ~30% in natural smallpox) to Edward Jenner's 1796 cowpox inoculation (Sarah Nelmes to James Phipps—cross-reactive epitopes from a virus growing poorly in humans conferred lifelong IgG and CTL protection until global smallpox eradication in 1979, after which stopping vaccination allowed monkeypox emergence), modern vaccines trade off endogenous MHC I CTL priming against safety.

| Vaccine Platform | Examples | Immune Arms Induced | Pros | Cons / Contraindications |
| :--- | :--- | :--- | :--- | :--- |
| **Live Attenuated** | MMR, Varicella, Sabin OPV, FluMist, BCG (1908–1921), oral *S. typhi* | IgG + sIgA + CD8⁺ CTL | Mimics natural infection; durable immunity; fewer doses | Contraindicated in pregnancy & immunocompromised; risk of reversion (Sabin OPV type 3 differs by ~10 mutations, 1 back-mutation restores neurovirulence → US uses IPV) |
| **Designer Attenuated / Viral Vector** | Deleted virulence gene; Adenovirus J&J / AstraZeneca / Ebola; Rotarix (human G1/G3/G4/G9+P8) vs RotaTeq (bovine reassortant G1–G4+P8) | IgG + CD8⁺ CTL | Live intracellular expression with engineered genetic block to reversion | Pre-existing anti-vector immunity can blunt boosting; live caution in severe immunocompromise |
| **Inactivated / Killed** | Salk IPV, HAV, rabies, cholera, plague, typhus, injected influenza | Antibodies only (MHC II → CD4⁺ help) | Cannot replicate or revert; safe in pregnancy/immunocompromised | Requires strict nucleic acid inactivation; multiple boosters needed; weakly immunogenic |
| **Subunit & Toxoid** | HBV, HPV, MenB (recombinant protein), aP (acellular pertussis), diphtheria/tetanus toxoids | Antibodies only | Pure, defined antigen; replaces toxic whole-cell *B. pertussis* in DTaP | Very weak alone — requires adjuvants and repeat boosting |
| **Nucleic Acid (mRNA / DNA)** | Pfizer-BioNTech (*Comirnaty*), Moderna (*Spikevax*) | Antibodies + CD8⁺ CTL (endogenous translation) | Safe, rapid GMP scale-up, no antigen size limit, no eggs/gelatin/latex/preservatives | Cold-chain stability; naked RNA causes lethal TLR storm unless nucleoside-modified in LNPs |

### Nucleoside-Modified mRNA and Lipid Nanoparticles (LNPs)

Unmodified synthetic RNA triggered fatal TLR7/TLR8/TLR3 cytokine storms in 1990s mouse trials. Katalin Karikó and Drew Weissman resolved this by substituting modified nucleosides (e.g., *N*1-methylpseudouridine) to dampen excessive innate sensing while preserving translation. Encapsulating this mRNA in **ionizable lipid nanoparticles (LNPs)** protects the fragile strand, homes directly to dendritic cells, and acts as an **intrinsic adjuvant**—meaning neither Pfizer nor Moderna COVID-19 vaccines require any external chemical adjuvant.

## Polysaccharide vs. Conjugate Vaccines (Linked Recognition)

Encapsulated bacteria (*H. influenzae* type b, *S. pneumoniae*, *N. meningitidis*) resist alternative complement C3b deposition and phagocytosis. Pure capsular polysaccharides are **T-independent type 2 (TI-2)** antigens with repetitive epitopes that cross-link BCRs and complement/CR2 coreceptors on **B1 cells** (innate-like B cells), triggering rapid IgM within ~48 hours without germinal centers, somatic hypermutation, or memory. Because B1 cells are poorly developed under age 2 (not fully mature until ~5 years), infants fail pure polysaccharide vaccines such as PPSV23.

![[Immunology/Other/Media/Immune-Response-to-Vaccines.webp|720]]

*Vaccine-induced adaptive priming: APC processing/co-stimulation activates helper T cells, enabling linked recognition so B cells class-switch to high-affinity IgG and establish memory.*

Conjugate vaccines (Hib, PCV15/PCV20, MenACWY—distinct from recombinant protein MenB) solve infant unresponsiveness through **linked recognition**:

1. **BCR binding:** A polysaccharide-specific B cell binds the sugar capsule and internalizes the polysaccharide–carrier protein conjugate (e.g., CRM197/tetanus toxoid).
2. **Carrier MHC II loading:** Inside the endolysosome, the protein carrier is degraded and loaded onto MHC II (even 1 MHC II-binding peptide suffices to help B cells target hundreds of viral or capsular epitopes).
3. **Tfh CD40L help:** A carrier-specific CD4⁺ Tfh cell delivers CD40L and cytokines, driving class switching to high-affinity IgG, affinity maturation, and durable memory B cells directed against the polysaccharide.

## Adjuvants, Danger Signals, and Clinical Immunization Rules

Presenting pure peptide on MHC II without PAMP-driven B7 co-stimulation induces **T-cell anergy**. Adjuvants rescue immunogenicity by creating an antigen depot for macrophage/DC uptake and activating PRRs—including TLRs, NLR (NOD2 → RIPK2 → TAK1 → NF-κB stimulated by bacterial muramyl dipeptide), and cytosolic RIG-I/MDA5.

| Adjuvant | Year | Composition / Pathway | Licensed Clinical Examples |
| :--- | :--- | :--- | :--- |
| **Alum** | 1924 | Aluminum salts (particulate uptake, slow depot release, inflammasome cues) | Routine DTaP, HAV, pneumococcal/tetanus vaccines |
| **MF59 / AS03** | 1997 / 2009 | Oil-in-water squalene emulsions recruiting APCs | Adjuvanted seasonal and pandemic influenza vaccines |
| **Virosomes** | 2000 | Reconstituted viral envelopes lacking nucleic acid | Hepatitis A and influenza preparations |
| **AS04** | 2005 | Alum + monophosphoryl lipid A (MPL, detoxified LPS TLR4 agonist) | HBV (Fendrix) and HPV (Cervarix) |
| **AS01B** | 2017 | Liposome + MPL + QS-21 saponin | Shingrix (recombinant zoster) and RTS,S malaria |
| **CpG 1018** | 2017 | Unmethylated cytosine–guanine oligodeoxynucleotide (TLR9 agonist) | Heplisav-B (adult 2-dose HBV) |

In older DTP formulations, killed whole *Bordetella pertussis* naturally functioned as a built-in TLR adjuvant for diphtheria and tetanus toxoids. Clinically, remember:

- **DTaP vs. Tdap:** Pediatric DTaP packs higher diphtheria (D) and pertussis (P) doses; adolescent/adult Tdap trims both (d, ap) to limit reactogenicity.
- **Passive RSV mAb vs. Maternal Vaccine:** Nirsevimab (Beyfortus) is a long-acting monoclonal antibody (~80% reduction in infant RSV hospitalizations) supplying immediate passive immunity, not active vaccination; Abrysvo immunizes pregnant mothers so transplacental IgG protects newborns.
- **Special populations:** Egg allergy is no longer a contraindication to egg-grown influenza vaccines. Immunocompromised patients (prednisone ≥ 20 mg/day, alkylators, antimetabolites, TNF blockers, transplant recipients, DiGeorge/WAS, advanced HIV) required a 3rd primary mRNA COVID-19 dose and must avoid live attenuated vaccines. Under the CDC January 5, 2026 childhood framework, vaccines stratify into 10 universal consensus vaccines (plus varicella), high-risk indications, and shared clinical decision-making (including a 1-dose HPV option).

## Lecture Slide Visuals

| ![[Immunology/Other/Media/IM20/Deleting this slide as he said to ignore it - Slide Figure (p3).webp\|340]] | ![[Immunology/Other/Media/IM20/ID&HD 24 - Immune Response Manipulation - Slide Figure (p5).webp\|340]] |
|---|---|
| *Lecture Slides, IM20 · Deleting this slide as he said to ignore it, p. 3* | *Lecture Slides, IM20 · ID&HD 24 - Immune Response Manipulation, p. 5* |

| ![[Immunology/Other/Media/IM20/ID&HD 24 - Immune Response Manipulation - Slide Figure (p7).webp\|340]] | ![[Immunology/Other/Media/IM20/ID&HD 24 - Immune Response Manipulation - Slide Figure (p9).webp\|340]] |
|---|---|
| *Lecture Slides, IM20 · ID&HD 24 - Immune Response Manipulation, p. 7* | *Lecture Slides, IM20 · ID&HD 24 - Immune Response Manipulation, p. 9* |

| ![[Immunology/Other/Media/IM20/ID&HD 24 - Immune Response Manipulation - Slide Figure (p10).webp\|340]] | ![[Immunology/Other/Media/IM20/ID&HD 24 - Immune Response Manipulation - Slide Figure (p11).webp\|340]] |
|---|---|
| *Lecture Slides, IM20 · ID&HD 24 - Immune Response Manipulation, p. 10* | *Lecture Slides, IM20 · ID&HD 24 - Immune Response Manipulation, p. 11* |

| ![[Immunology/Other/Media/IM20/Attenuated vaccines usually last longer - Slide Figure (p12).webp\|340]] | ![[Immunology/Other/Media/IM20/ID&HD 24 - Immune Response Manipulation - Slide Figure (p13).webp\|340]] |
|---|---|
| *Lecture Slides, IM20 · Attenuated vaccines usually last longer, p. 12* | *Lecture Slides, IM20 · ID&HD 24 - Immune Response Manipulation, p. 13* |

| ![[Immunology/Other/Media/IM20/ID&HD 24 - Immune Response Manipulation - Slide Figure (p14).webp\|340]] | ![[Immunology/Other/Media/IM20/Not actually a vaccine - Slide Figure (p15).webp\|340]] |
|---|---|
| *Lecture Slides, IM20 · ID&HD 24 - Immune Response Manipulation, p. 14* | *Lecture Slides, IM20 · Not actually a vaccine, p. 15* |

| ![[Immunology/Other/Media/IM20/ID&HD 24 - Immune Response Manipulation - Slide Figure (p16).webp\|340]] | ![[Immunology/Other/Media/IM20/For carbohydrates - Slide Figure (p18).webp\|340]] |
|---|---|
| *Lecture Slides, IM20 · ID&HD 24 - Immune Response Manipulation, p. 16* | *Lecture Slides, IM20 · For carbohydrates, p. 18* |

| ![[Immunology/Other/Media/IM20/then boosts the adaptive - Slide Figure (p19).webp\|340]] | ![[Immunology/Other/Media/IM20/Not a TLR but a - Slide Figure (p20).webp\|340]] |
|---|---|
| *Lecture Slides, IM20 · then boosts the adaptive, p. 19* | *Lecture Slides, IM20 · Not a TLR but a, p. 20* |

| ![[Immunology/Other/Media/IM20/ID&HD 24 - Immune Response Manipulation - Slide Figure (p21).webp\|340]] | ![[Immunology/Other/Media/IM20/ID&HD 24 - Immune Response Manipulation - Slide Figure (p22).webp\|340]] |
|---|---|
| *Lecture Slides, IM20 · ID&HD 24 - Immune Response Manipulation, p. 21* | *Lecture Slides, IM20 · ID&HD 24 - Immune Response Manipulation, p. 22* |

## Mnemonics

> Added from external reference libraries (First Aid CPR & Cases), not part of the lecture. Trust the lecture where they differ. Full lists: [[Immunology/Study Material/Mnemonics|Mnemonics]] and [[Microbiology/Study Material/Mnemonics|Microbiology — Mnemonics]].

- **RIP Always** (Killed/inactivated vaccines): Rabies, Influenza (injected), Polio (Salk), Hepatitis A. *(FA Cases Micro p.127)*

## Navigation

- [[Immunology/Immunology Hub|Immunology Hub]]
- [[Immunology/Lecture/Lecture Index|Lecture Index]]
- [[Immunology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Immunology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Immunology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
