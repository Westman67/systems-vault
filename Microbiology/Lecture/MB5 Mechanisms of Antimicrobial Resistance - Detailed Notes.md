---
title: MB5 - Mechanisms of Antimicrobial Resistance - Detailed Notes
lecture_id: MB5
module: Microbiology
system: Microbiology
exam_unit: Exam 2 Unit 1 - Bacteriology Foundations, Antimicrobials, Resistance, and Gram-Positive Pathogens
exam_priority: high
lecturer: Paul M. Arnaboldi, PhD
type: detailed-lecture-note
status: complete
source_manifest: Microbiology/Other/Production/MB5 - Mechanisms of Antimicrobial Resistance/lecture-manifest.json
cssclasses: [study-guide]
---

# MB5 — Mechanisms of Antimicrobial Resistance

> [!summary] Lecture in one minute
> - Antimicrobial resistance is driven by the **antimicrobial paradox**: heavy antibiotic use selects for preexisting chromosomal mutants or horizontally transferred **mobilome** genes through **Darwinian natural selection**, rather than creating mutations directly.
> - Resistance determinants within the **resistome** predate clinical antibiotics (**30,000-year** permafrost bacteria, WWI *Shigella*, ancient mummies) because antibiotic-producing fungi and microbes (*Streptomyces*) evolved protective enzymes long ago.
> - Resistance falls into three mechanistic classes: **intrinsic resistome** (missing target, outer membrane barrier, missing O2 uptake), **acquired resistance** (mutation or HGT), and **adaptive resistance** (**biofilms**, **persisters**, **swarming**).
> - **Serine beta-lactamases** (including **ESBLs**) are inhibited by **clavulanate** or **tazobactam**, whereas **metallo-beta-lactamases** use **2 Zn2+ ions** and evade **all** classic beta-lactamase inhibitors.
> - Major clinical mechanisms include **D-Ala-D-Lac** (**VRE**), **aminoglycoside-modifying enzymes**, **`erm` 23S rRNA methylation** (**MLS**), **DNA gyrase/topo IV** mutations (**fluoroquinolones**), **`folP`/`DHFR`** mutations (**TMP-SMX**), and **`katG`** mutations (**isoniazid**).

> [!important] Exam & board cues
> - Natural selection trap: Antibiotics are **not mutagens**; they apply selective pressure (shown in the **11-day Giant Petri Dish** trimethoprim gradient) that expands rare resistant cells, though stress can activate an **SOS response** switching to low-fidelity DNA polymerases.
> - Fitness cost: In the absence of antibiotic selective pressure, resistant mutants frequently grow **worse** than wild-type bacteria; antimicrobial stewardship removes that selective advantage.
> - Serine vs. metallo-beta-lactamases: Every currently available beta-lactamase inhibitor works against **serine** enzymes ONLY; **metallo-beta-lactamases** (**Zn2+**) remain completely resistant to inhibitors.
> - ESBL clinical ripple effect: **ESBLs** spare **cephamycins** and **carbapenems**, pushing clinicians toward heavier carbapenem use that selects for **carbapenem-resistant** strains.
> - Inducible resistance: *S. aureus* beta-lactamase and **MRSA** use a two-component surface **PBP sensor** that cleaves a repressor only after beta-lactam exposure—routine drug-free culture can miss inducible resistance.
> - Biofilms vs. persisters: **Biofilms** physically shield communities in an extracellular matrix (requiring **device replacement**), whereas **persisters** are metabolically dormant individual cells without resistance enzymes that survive growth-dependent antibiotics.

> [!note] Source coverage
> Synthesizes Dr. Paul M. Arnaboldi's `ID&HD 48` (*Mechanisms of Antimicrobial Resistance*) lecture transcript and annotated slide notes.

## Epidemiology, Priority Pathogens, and the Antimicrobial Paradox

- Global threat and priority lists: Major WHO reports (2000 and 2020) warn that unchecked resistance could return medicine to a pre-antibiotic era where simple deep cuts become lethal; **ciprofloxacin** resistance in *E. coli* urinary tract infections already ranges from **8% to 92%** globally. Limited-resource regions face heightened spread because expensive newer antibiotics remain inaccessible, driving overuse of older agents. Both the WHO (worldwide focus) and CDC (US focus) designate critical multidrug-resistant threats led by **Enterobacterales** (*E. coli*, *Klebsiella*, *Enterobacter*, *Shigella*, *Salmonella*, *Proteus*) and the **ESKAPE** pathogens.
- Historical timeline and discovery void: Sir Alexander Fleming recognized penicillin resistance experimentally in the late 1920s, saw widespread *S. aureus* resistance by 1942 (one year after 1941 public release), and warned in his Nobel lecture against thoughtless dosing. Continuous antibiotic launches during the 1940s–1960s masked resistance until a novel-class discovery void stretched from the late 1980s to the 2010s; even **vancomycin**, once marketed as resistance-proof, selected resistant strains.
- The antimicrobial paradox: Antibiotic use itself drives resistance prevalence—documented by Swiss hospital data linking **carbapenem** consumption directly to resistant *Pseudomonas aeruginosa* rates and CDC data linking larger hospital size (higher antibiotic volume) to higher **MRSA** rates. Inappropriate outpatient prescribing for viral illnesses—highest in **urgent care** clinics and **emergency departments** where follow-up is uncertain—alongside widespread antibiotic use in livestock, agriculture, and aquaculture fuels spread, motivating **antimicrobial stewardship** programs.
- Natural selection vs. mutagenesis: Antibiotics do **not** directly mutate DNA (aside from stress-triggered **SOS responses** engaging low-fidelity DNA polymerases). Instead, rapid division (**20–30 min** -> >**10^9** cells in 10–15 h) generates ~100 spontaneous mutants at a 10^-7 error rate. In the **Giant Petri Dish** (4×2 ft trimethoprim slab over **11 days**), *E. coli* expanded stepwise across higher drug borders via **natural selection**. Without drug pressure, resistant mutants frequently show **lower fitness** than wild-type bacteria.
- Mobilome and ancient resistome: The **mobilome** encompasses transferable genetic vectors (plasmids, transposons, integrons, bacteriophages), often originating in non-pathogenic environmental bacteria and **commensal microbiota** repeatedly exposed to antibiotics. The **resistome** (total resistance genes in a niche) predates human medicine—isolated from **30,000-year-old** Canadian permafrost, a WWI **Shigella** strain resistant to penicillin and erythromycin, and a Cusco mummy gut—because natural producers like *Streptomyces griseus* (**streptomycin**) co-evolved self-protecting enzymes on mobile plasmids.

## Three Categories of Antimicrobial Resistance

- Intrinsic resistome (insensitivity): Pre-existing, species-wide lack of susceptibility unrelated to prior clinical exposure.

| Organism / Group | Intrinsic Barrier or Mechanism | Drugs Rendered Ineffective |
|---|---|---|
| *Mycoplasma* | Lacks a peptidoglycan cell wall | **Beta-lactams** and cell-wall inhibitors |
| Gram-negative bacteria | Outer lipid membrane blocks bulky molecules | **Vancomycin**, **penicillin G** (most GNRs) |
| Obligate anaerobes | Lack O2-dependent energy transport for uptake | **Aminoglycosides** |
| Aerobic bacteria | Oxidize **metronidazole** prodrug back to inactive form | **Metronidazole** (active in anaerobes only) |
| Antibiotic producers (*S. griseus*) | Chromosomal self-protection modifying enzymes | **Streptomycin** |

- Acquired resistance: Arises from **chromosomal mutations** (altered target affinity, impaired entry, efflux pump overexpression) or **horizontal gene transfer** (naked DNA uptake, phage transduction, plasmid conjugation) drawing from commensal and environmental reservoirs.

## Drug-Specific Molecular Mechanisms of Resistance

| Drug Class / Agent | Primary Resistance Mechanism | Additional Mechanisms & Board Pearls |
|---|---|---|
| **Beta-lactams** | **Beta-lactamases** & **carbapenemases** hydrolyze the 4-membered ring | **Serine** (blocked by clavulanate/tazobactam) vs. **metallo-beta-lactamases** (**2 Zn2+**; resist **all** classic inhibitors); **ESBLs** spare cephamycins/carbapenems; inducible two-component **PBP sensor** in *S. aureus*/**MRSA** |
| **Vancomycin** | Target alteration replacing terminal **D-Ala-D-Ala** | Substitutes **D-Ala-D-Lac** or **D-Ala-D-Ser** (or D-Ala-alcohol), collapsing binding affinity (**VRE**) |
| **Aminoglycosides** | **Enzymatic modification** (**acetylation**, **nucleotidylation**, **phosphorylation**) | Disrupts ribosomal binding or uptake; plus ↓ permeability and **efflux pumps** |
| **MLS** (Macrolides, Lincosamides, Streptogramin B) | **`erm` gene** methylates **23S rRNA** post-transcriptionally (most common) | Cross-resistance across all MLS drugs; less often rRNA mutation, inactivating enzymes, or efflux |
| **Fluoroquinolones** | Mutations in **DNA gyrase** or **topoisomerase IV** (most common) | ↓ porin permeability, efflux pumps, and **`qnr`** competitive-binding protein |
| **Sulfonamides & Trimethoprim** | Folate-enzyme target mutations (**`folP`** for sulfa; **`DHFR`** for trimethoprim) | Accompanied by multidrug efflux pumps |
| **Fosfomycin** | Loss or mutation of membrane uptake transporters | Blocks intracellular drug accumulation |
| **Colistin / Polymyxin B** | **LPS Lipid A** modifications reducing negative outer-membrane charge | Decreases electrostatic attraction for cationic polymyxins |
| **Isoniazid** (*M. tuberculosis*) | **`katG` mutation** failing to activate **INH** prodrug (most common) | Mycolic acid pathway mutations and efflux pumps |
| **Porins & Efflux** | **Porin** loss, channel narrowing, or downregulation; **multidrug efflux** | Drops intracellular levels below MIC; efflux superfamilies expel multiple unrelated drug classes |

- Inducible beta-lactamase regulation: In *S. aureus*, resistance genes are not always constitutively active. A surface two-component **PBP sensor** detects beta-lactams, undergoes self-cleavage, and inactivates a genetic repressor to transcribe **beta-lactamase** (with **MRSA** regulated similarly)—meaning drug exposure may be required to reveal resistance phenotypically.

## Adaptive Resistance and Combination Therapy

- Adaptive (phenotypic) resistance: Reversible changes in bacterial **growth lifestyle** rather than dedicated drug-inactivating genes.
  - **Biofilms:** Surface-attached communities encased in a **quorum-sensing** extracellular matrix (glycoproteins, peptides, extracellular DNA) that blocks antibiotic diffusion, accelerates genetic exchange, and resists planktonic-targeted drugs. Infected implanted devices usually require **device replacement** rather than antibiotics alone, as mechanical disruption releases a massive bacterial bolus.
  - **Persisters:** Metabolically dormant, slow-growing individual bacteria lacking genetic resistance enzymes that survive growth-targeted antibiotics and resume replication after therapy ends.
  - **Swarming:** High-density collective migration across semi-solid media outnumbers the effective local antibiotic dose (whereas isolated swimming bacteria with flagella remain susceptible).
- Multi-mechanism pathogens and combination therapy: *Mycobacterium tuberculosis* illustrates stacked resistance—combining a waxy **mycolic acid** wall, anaerobic dormancy, **`katG`** mutations, low pH, **efflux pumps**, and DNA repair mutations. Using **3–4 drugs simultaneously** prevents outgrowth because one bacterium rarely acquires resistance to multiple independent targets concurrently.

## Lecture Slide Visuals

| ![[Microbiology/Other/Media/MB5/ID&HD 48 - Mechanisms of Antimicrobial Resistance - Diagram (p2).webp\|340]] | ![[Microbiology/Other/Media/MB5/ID&HD 48 - Mechanisms of Antimicrobial Resistance - Diagram (p3).webp\|340]] |
|---|---|
| *Lecture Slides, MB5 · ID&HD 48 - Mechanisms of Antimicrobial Resistance, p. 2* | *Lecture Slides, MB5 · ID&HD 48 - Mechanisms of Antimicrobial Resistance, p. 3* |

| ![[Microbiology/Other/Media/MB5/ID&HD 48 - Mechanisms of Antimicrobial Resistance - Diagram (p4).webp\|340]] | ![[Microbiology/Other/Media/MB5/Without antibiotic selective pressure, resistant strain might be - Diagram (p5).webp\|340]] |
|---|---|
| *Lecture Slides, MB5 · ID&HD 48 - Mechanisms of Antimicrobial Resistance, p. 4* | *Lecture Slides, MB5 · Without antibiotic selective pressure, resistant strain might be worse, p. 5* |

| ![[Microbiology/Other/Media/MB5/ID&HD 48 - Mechanisms of Antimicrobial Resistance - Diagram (p6).webp\|340]] | ![[Microbiology/Other/Media/MB5/Because antibiotics came from natural sources like fungi - Diagram (p7).webp\|340]] |
|---|---|
| *Lecture Slides, MB5 · ID&HD 48 - Mechanisms of Antimicrobial Resistance, p. 6* | *Lecture Slides, MB5 · Because antibiotics came from natural sources like fungi, p. 7* |

| ![[Microbiology/Other/Media/MB5/ID&HD 48 - Mechanisms of Antimicrobial Resistance - Diagram (p9).webp\|340]] | ![[Microbiology/Other/Media/MB5/ID&HD 48 - Mechanisms of Antimicrobial Resistance - Diagram (p10).webp\|340]] |
|---|---|
| *Lecture Slides, MB5 · ID&HD 48 - Mechanisms of Antimicrobial Resistance, p. 9* | *Lecture Slides, MB5 · ID&HD 48 - Mechanisms of Antimicrobial Resistance, p. 10* |

| ![[Microbiology/Other/Media/MB5/Don’t have to memorize family names - Diagram (p11).webp\|340]] | ![[Microbiology/Other/Media/MB5/Antimicrobial resistance due to changes in way organism grows - Diagram (p12).webp\|340]] |
|---|---|
| *Lecture Slides, MB5 · Don’t have to memorize family names, p. 11* | *Lecture Slides, MB5 · Antimicrobial resistance due to changes in way organism grows, rather, p. 12* |

## Navigation

- [[Microbiology/Microbiology Hub|Microbiology Hub]]
- [[Microbiology/Lecture/Lecture Index|Lecture Index]]
- [[Microbiology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Microbiology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Microbiology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]

## Lecture visuals

> [!example]- Source lecture pages
> ![[Microbiology/Other/Media/MB5/ID&HD 48 - Mechanisms of Antimicrobial Resistance - p5.webp|720]]
> *ID&HD 48 - Mechanisms of Antimicrobial Resistance.pdf, PDF p. 5*
>
> ![[Microbiology/Other/Media/MB5/ID&HD 48 - Mechanisms of Antimicrobial Resistance - p7.webp|720]]
> *ID&HD 48 - Mechanisms of Antimicrobial Resistance.pdf, PDF p. 7*
>
> ![[Microbiology/Other/Media/MB5/ID&HD 48 - Mechanisms of Antimicrobial Resistance - p12.webp|720]]
> *ID&HD 48 - Mechanisms of Antimicrobial Resistance.pdf, PDF p. 12*
>
> ![[Microbiology/Other/Media/MB5/ID&HD 48 - Mechanisms of Antimicrobial Resistance - p11.webp|720]]
> *ID&HD 48 - Mechanisms of Antimicrobial Resistance.pdf, PDF p. 11*
>
> ![[Microbiology/Other/Media/MB5/ID&HD 48 - Mechanisms of Antimicrobial Resistance - p13.webp|720]]
> *ID&HD 48 - Mechanisms of Antimicrobial Resistance.pdf, PDF p. 13*
