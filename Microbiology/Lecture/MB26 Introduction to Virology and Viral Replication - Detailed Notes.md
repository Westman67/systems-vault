---
title: MB26 - Introduction to Virology and Viral Replication - Detailed Notes
lecture_id: MB26
module: Microbiology
system: Microbiology
exam_unit: Exam 3 Unit 4 - Virology, Antivirals, STIs, and Integrated Infectious Diseases
exam_priority: high
lecturer: Dr. Christopher B. Whitehurst
type: detailed-lecture-note
status: complete
source_manifest: Microbiology/Other/Production/MB26 - Introduction to Virology and Viral Replication/lecture-manifest.json
cssclasses: [study-guide]
---

# MB26 — Introduction to Virology and Viral Replication

> [!summary] Lecture in one minute
> - Viruses are **obligate intracellular parasites** lacking metabolism that pack either **DNA or RNA (never both)** inside a capsid/nucleocapsid (helical or icosahedral), either naked or surrounded by a **host-derived lipid envelope** studded with viral glycoproteins.
> - **Naked capsids** withstand drying, detergents, stomach acid, and bile (spreading via **fecal–oral**, surface, and respiratory routes and exiting by **lysis**), whereas **enveloped viruses** require wetness (transmitted via fluids, blood, droplets; destroyed by acid/detergents) and exit by **budding** or exocytosis.
> - **DNA viruses** replicate in the **nucleus** (**EXCEPT poxviruses** in cytoplasm) and are mostly dsDNA (**EXCEPT ssDNA parvoviruses**); **RNA viruses** replicate in the **cytoplasm** (**EXCEPT orthomyxoviruses** and retroviruses) and must encode their own **RNA-dependent RNA polymerase (RdRp)**.
> - **Baltimore Classes I–VII** link genome structure to mRNA synthesis: **+ssRNA** serves directly as mRNA (**infectious nucleic acid**), whereas **−ssRNA** and **dsRNA** must package RdRp in the virion, **retroviruses (Class VI)** package RT to integrate a dsDNA provirus, and **HBV (Class VII)** uses RT on pregenomic RNA.
> - Viral genetics span point mutations (**antigenic drift**, `10⁻³–10⁻⁴` in RNA vs. `10⁻⁷–10⁻⁸` in DNA), recombination, **reassortment** of **segmented −ssRNA genomes** (**antigenic shift**), complementation, and single-cycle **phenotypic mixing**; `~12%` of human cancers are viral.

> [!important] Exam & board cues
> - Capsid vs. nucleocapsid and envelope trap: A capsid is an empty protein shell, whereas a nucleocapsid encloses the genome; **destroying the viral envelope destroys infectivity**, explaining why enveloped viruses rarely survive GI acid/bile for fecal–oral spread.
> - Critical replication and segmentation exceptions: All DNA viruses replicate in the **nucleus EXCEPT poxviruses**; all RNA viruses replicate in the **cytoplasm EXCEPT orthomyxoviruses** (influenza) and retroviruses; orthomyxo, arena, and bunyaviruses have **segmented −ssRNA**, whereas **paramyxoviruses are NOT segmented**.
> - Infectious nucleic acids: Purified genomes of nucleus-replicating DNA viruses and `+ssRNA` viruses initiate replication alone without packaged viral enzymes—**EXCEPT poxviruses** (cytoplasmic) and **retroviruses** (sequestered `+ssRNA` needing packaged RT).
> - Reassortment vs. complementation vs. phenotypic mixing: **Reassortment** swaps segments between co-infecting segmented viruses (permanent antigenic shift); **complementation** rescues a defective mutant protein (e.g., `TK⁻ + TK⁺` HSV) via trans protein sharing; **phenotypic mixing** swaps surface glycoproteins for **one cycle only** without altering progeny genomes.
> - Early vs. late genes and eclipse phase: During the **eclipse phase**, no virions are detectable after uncoating; early genes (pre-replication) encode polymerases/replication factors, whereas late genes (post-replication) encode structural capsids and assembly proteins; assembly errors produce **particle-to-PFU ratios of `10:1` to `10,000:1`**.
> - Oncogenic viruses (`~12%` cancer burden): Mostly DNA viruses (EBV, HBV, HPV, HHV-8/KSHV, Merkel cell polyomavirus), plus **HTLV-1** (retrovirus) and **HCV** (Flaviviridae, `+ssRNA`) as RNA exceptions; **prions are infectious proteins, NOT viruses**.

> [!note] Source coverage
> Synthesized from Dr. Christopher B. Whitehurst's `ID&HD 77 — Introduction to Virology` (slides + lecture transcript) and `ID&HD 80 — Viral Structure & Replication` independent-study guide (`MB26`), covering viral taxonomy, capsid/envelope biophysics, attachment/entry, Baltimore Classes I–VII, genetics, PTMs, oncogenesis, and antiviral host immunity.

## Viral Architecture, Capsid Geometry, and Family Overview

Every virion pairs a nucleic-acid genome (DNA or RNA, never both) with an outer protein shell—called a **capsid** alone or **nucleocapsid** when bound to the genome—that protects genetic material and mediates receptor attachment. Capsids exhibit **icosahedral** or **helical** symmetry regardless of whether they are naked or enveloped (e.g., picornavirus icosahedra assemble subunits → protomers [VP1–VP3 external, VP4 internal] → 12 pentamers / 60 protomers). Virion sizes span huge brick-shaped poxviruses (`~180×360 nm`), bullet-shaped rabies (`80×180 nm`), and filamentous Ebola (`80×970 nm`) down to tiny picornaviruses/parvoviruses (`30–42 nm`).

| Property | Naked (Non-Enveloped) Viruses | Enveloped Viruses |
|---|---|---|
| Outer surface | Sturdy protein capsid alone | **Host-derived lipid bilayer** + embedded viral glycoproteins |
| Stability | **Hardy**; resists drying, detergents, heat, **stomach acid & bile** | **Fragile**; inactivated by acid, **detergents, ethanol, drying** (envelope mandatory for infectivity) |
| Transmission | **Fecal–oral** (HAV, polio, noro, rota, adeno), surfaces/fomites, respiratory | **Wet fluids**: respiratory droplets, saliva, blood, sexual contact, transplants |
| Exit / Egress | Usually **cell lysis** | **Budding** (membrane depletion can still kill host cells) or **exocytosis** (ER/ERGIC/Golgi) |

### Human DNA vs. RNA Virus Classification Map

- DNA viruses (mostly dsDNA; nucleus-replicating **EXCEPT poxviruses**):
  - Enveloped dsDNA: *Hepadnaviridae* (HBV), *Herpesviridae* (α: HSV-1/2, VZV; β: CMV, HHV-6; γ: EBV), *Poxviridae* (variola, vaccinia).
  - Non-enveloped dsDNA: *Papovaviridae* (HPV; polyoma JC/BK), *Adenoviridae*.
  - Non-enveloped ssDNA: **Parvoviridae** (B19; `+/−` sense, predominantly `−`).
- RNA viruses (mostly ssRNA; cytoplasm-replicating **EXCEPT orthomyxo/retroviruses**):
  - Enveloped `+ssRNA`: *Flaviviridae* (YFV, TBE, HCV, Dengue, Zika, WNV), *Togaviridae* (Rubella), *Coronaviridae* (SARS/MERS/SARS-CoV-2), *Retroviridae* (HIV-1/2, HTLV-1/2).
  - Enveloped `−ssRNA`: Non-segmented include *Filoviridae* (Ebola, Marburg), **Paramyxoviridae** (measles, mumps, PIV, RSV — **NOT segmented**), and *Rhabdoviridae* (rabies). **Segmented (`−ssRNA`)** include **Orthomyxoviridae** (Influenza A/B — 8 segments), *Arenaviridae*, and *Bunyaviridae* (Hantaan).
  - Non-enveloped: **dsRNA (segmented)** *Reoviridae* (Rotavirus); **`+ssRNA`** *Caliciviridae* (Norovirus), *Astroviridae*, *Picornaviridae* (rhino, polio, entero, HAV).

## Seven-Step Viral Replication, Receptors, and Growth Curve

1. Attachment (dictates **cellular tropism** and host range): Viral surface proteins bind specific host proteins, carbohydrates, or glycolipids—without the receptor, infection fails.
2. Entry / Penetration: **Naked viruses** enter predominantly via **receptor-mediated endocytosis** (e.g., poliovirus undergoes acidic pH-triggered pore formation), whereas **enveloped viruses** enter either via endocytosis + acidic endosomal membrane fusion (influenza) or **direct plasma-membrane fusion** (HIV).
3. Uncoating: Capsid/envelope removal delivers the genome to the nucleus (DNA viruses except pox) or cytoplasm (RNA viruses except orthomyxo).
4. Macromolecular synthesis: **Early genes** (before genome replication) encode nonstructural polymerases and replication factors; **late genes** (after genome replication) encode capsid, packaging, and assembly proteins.
5. Assembly: DNA capsids (except poxviruses) assemble in the nucleus; RNA and poxviruses assemble in the cytoplasm (pre-forming empty capsids or assembling around `−ssRNA`, retroviral, or togaviral genomes, packaging required enzymes like RdRp). Frequent replication errors yield **particle-to-PFU ratios of `10:1` to `10,000:1`** non-infectious particles.
6. Release: **Lysis**, **budding** through glycoprotein-studded membranes, or **exocytosis**.

| Virus | Viral Attachment Protein | Host Target Cell & Receptor |
|---|---|---|
| Epstein–Barr virus (EBV) | **gp350 / gp220** | B cell → **CR2 (CD21)** complement receptor |
| HIV-1 | **gp120** | Helper T cell → **CD4 + CCR5 / CXCR4** coreceptor |
| Influenza A | **Hemagglutinin (HA)** | Epithelial cells → **Sialic acid** |
| Rhinovirus / Poliovirus | **VP1–VP2–VP3** complex | Epithelial cells → **ICAM-1** (rhino) / Ig-superfamily protein (polio) |
| Herpes simplex virus (HSV) | Viral glycoproteins | Many cells → **HVEM**, **nectin-1** |
| Rabies virus | **G protein** | Neurons → **Acetylcholine receptor**, **NCAM** |
| Parvovirus B19 | Capsid proteins | Erythroid precursors → **Erythrocyte P antigen (globoside)** |
| Adenovirus | **Fiber protein** | Epithelial cells (penton/fiber internalization) |

- Growth-curve phases (`ID&HD 77`): Infection → **Eclipse stage** (genome uncoated; no detectable viral particles) → **Latent stage** (macromolecular synthesis ongoing; no infectious virus yet) → Production & Burst (rapid 5–10 h picornavirus/rhabdovirus/togavirus cycles yield `10,000–100,000` particles/cell vs. slower, smaller bursts for orthomyxo/paramyxo).

## Baltimore Classification (Classes I–VII)

Host cells possess nuclear DNA-dependent DNA/RNA polymerases but **lack RNA-dependent RNA polymerases (RdRp)**; thus cytoplasmic viruses and `−ssRNA` / `dsRNA` viruses must supply or package their own polymerases (`X-dependent Y polymerase` = reads `X` template to synthesize `Y` product).

| Baltimore Class | Genome & Polarity | mRNA & Replication Strategy | Packaged Virion Enzyme? & Examples |
|---|---|---|---|
| **I — dsDNA** | `dsDNA` | Host (or viral) DNA-dep RNA Pol → mRNA; DNA-dep DNA Pol replicates genome (often head-to-tail **concatemers**) | No for nuclear viruses (Herpes, Papova, Adeno); **Yes for Poxviruses** (cytoplasmic) |
| **II — ssDNA** | `+ssDNA` or `−ssDNA` | Converts to **dsDNA replicative form (RF)** → host Pol transcribes mRNA & copies genome (`−ssDNA` can also serve directly) | No; *Parvoviridae* (`+/−`), *Anelloviridae* (`−`) |
| **III — dsRNA** | Segmented `dsRNA` | Host senses & destroys naked dsRNA → replicates **inside nucleocapsid** using viral **RdRp** → `+mRNA` & dsRNA copies | **Yes — virion RdRp**; *Reoviridae* (*Rotavirus*) |
| **IV — +ssRNA** | Same polarity as mRNA | **Directly translated by host ribosomes** (**infectious nucleic acid**); translates RdRp → `−ssRNA` template → `+mRNA/+genome`; uses **polyproteins, subgenomic mRNA, ribosomal frameshifting, stop-codon readthrough** | No; *Picornaviridae*, Norovirus, *Flaviviridae*, *Togaviridae*, *Coronaviridae* |
| **V — −ssRNA** | Complement to mRNA | Cannot translate directly; viral RdRp synthesizes `+mRNA` first, then full `+RNA` template → `−ssRNA` progeny | **Yes — virion RdRp**; Orthomyxo, Paramyxo, Rhabdo, Bunya, Filo |
| **VI — Retrovirus** (`+ssRNA` → DNA) | Diploid `+ssRNA` (sequestered) | Virion **reverse transcriptase (RT)** synthesizes `−ssDNA`, degrades RNA via **RNase H**, builds dsDNA → integrates as **provirus** → host RNA Pol II transcribes mRNA | **Yes — virion RT** (+ integrase/protease); *Retroviridae* (HIV, HTLV) |
| **VII — Gapped dsDNA** | Partially dsDNA | Nuclear repair → **cccDNA** → host Pol II makes **pregenomic +RNA** (mRNA & template) → viral RT reverse-transcribes progeny dsDNA | **Yes — virion RT**; *Hepadnaviridae* (HBV) |

## Viral Genetics, Post-Translational Modifiers, Oncogenesis & Host Immunity

- Five mechanisms of viral genetic change (`ID&HD 77`, `ID&HD 80`):
  1. **Point mutations (antigenic drift)**: RNA viruses mutate every `10³–10⁴` nucleotides (error-prone RdRp lacking proofreading) vs. `10⁷–10⁸` in dsDNA viruses, shifting epitopes or receptor tropism.
  2. **Recombination**: Homologous crossover between two related viruses co-infecting one cell.
  3. **Reassortment (antigenic shift)**: Swapping whole genome segments during co-infection by **segmented** viruses (e.g., avian + human influenza A → pandemic shift).
  4. **Complementation**: Co-infection where one virus supplies a functional protein rescuing a mutant lacking that protein (e.g., `TK⁺` HSV rescues `TK⁻` HSV) without altering either genome.
  5. **Phenotypic mixing**: Surface glycoproteins of virus A coat virion B during co-infection, altering tropism or neutralization for **one replication round only** (progeny revert to original genome-encoded coat).
- Post-translational modifications and outcomes: Herpesviruses and poxviruses encode viral **kinases**; adenoviruses, herpesviruses, coronaviruses, bunyaviruses, and picornaviruses encode **deubiquitinating enzymes (DUBs)** to rescue proteins from degradation and subvert signaling. Outcomes span abortive, lytic, persistent (latent, chronic, recurrent reactivation), and transforming (`~12%` of global cancers: **EBV** [Burkitt/Hodgkin/NPC/gastric], **HBV & HCV** [*Flaviviridae* — HCC], **HTLV-1** [ATLL], **HPV** [cervical], **HHV-8/KSHV** [Kaposi/PEL], and **Merkel cell polyomavirus**).
- Transmission, incubation, and immunity: Incubation spans `1–2 d` (influenza), `5–7 d` (adenovirus), `13–17 d` (chickenpox), `30–50 d` (mononucleosis), `50–150 d` (HBV/HPV), and `1–15 yr` (HIV/AIDS); germline retroviruses transmit genetically (prions are infectious proteins, NOT viruses). Host clearance relies on innate **Type I IFN** (triggered by viral dsRNA), **neutralizing antibodies**, and **MHC Class I–restricted CD8+ CTLs**; viruses evade clearance by shielding genomes, blocking IFN inducers, spreading cell-to-cell via **syncytia** (evading antibody), and rewiring host ubiquitin/kinase pathways.

## Lecture Slide Visuals

| ![[Microbiology/Other/Media/MB26/ID&HD 77 - Introduction to Virology - Diagram (p8).webp\|340]] | ![[Microbiology/Other/Media/MB26/ID&HD 77 - Introduction to Virology - Diagram (p10).webp\|340]] |
|---|---|
| *Lecture Slides, MB26 · ID&HD 77 - Introduction to Virology, p. 8* | *Lecture Slides, MB26 · ID&HD 77 - Introduction to Virology, p. 10* |

| ![[Microbiology/Other/Media/MB26/ID&HD 77 - Introduction to Virology - Diagram (p12).webp\|340]] | ![[Microbiology/Other/Media/MB26/ID&HD 77 - Introduction to Virology - Diagram (p13).webp\|340]] |
|---|---|
| *Lecture Slides, MB26 · ID&HD 77 - Introduction to Virology, p. 12* | *Lecture Slides, MB26 · ID&HD 77 - Introduction to Virology, p. 13* |

| ![[Microbiology/Other/Media/MB26/ID&HD 77 - Introduction to Virology - Diagram (p14).webp\|340]] | ![[Microbiology/Other/Media/MB26/ID&HD 77 - Introduction to Virology - Diagram (p31).webp\|340]] |
|---|---|
| *Lecture Slides, MB26 · ID&HD 77 - Introduction to Virology, p. 14* | *Lecture Slides, MB26 · ID&HD 77 - Introduction to Virology, p. 31* |

![[Microbiology/Other/Media/MB26/ID&HD 77 - Introduction to Virology - EM (p40).webp|480]]
*Lecture Slides, MB26 · ID&HD 77 - Introduction to Virology, p. 40*

## Navigation

- [[Microbiology/Microbiology Hub|Microbiology Hub]]
- [[Microbiology/Lecture/Lecture Index|Lecture Index]]
- [[Microbiology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Microbiology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Microbiology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]

## Lecture visuals

> [!example]- Source lecture pages
> ![[Microbiology/Other/Media/MB26/ID&HD 77 - Introduction to Virology  - p3.webp|720]]
> *ID&HD 77 - Introduction to Virology .pdf, PDF p. 3*
