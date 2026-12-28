---
title: MB2 - Bacterial Gene Exchange and Horizontal Transfer - Detailed Notes
lecture_id: MB2
module: Microbiology
system: Microbiology
exam_unit: Exam 2 Unit 1 - Bacteriology Foundations, Antimicrobials, Resistance, and Gram-Positive Pathogens
exam_priority: high
lecturer: Chandra Shekhar Bakshi, PhD
type: detailed-lecture-note
status: complete
source_manifest: Microbiology/Other/Production/MB2 - Bacterial Gene Exchange and Horizontal Transfer/lecture-manifest.json
cssclasses: [study-guide]
---

# MB2 — Bacterial Gene Exchange and Horizontal Transfer

> [!summary] Lecture in one minute
> - Because **binary fission** copies identical chromosomes vertically, bacteria generate genetic diversity and spread **antibiotic resistance** laterally via **horizontal gene transfer** (**HGT**), transposable elements, and heritable **mutations**.
> - **Transformation** imports naked environmental DNA into naturally **competent** species (*S. pneumoniae*, *Bacillus*, *Haemophilus*, *Neisseria*) from closely related bacteria or into *E. coli* permeabilized with cold **CaCl2**.
> - **Conjugation** transfers plasmids across a **sex pilus** via rolling-circle replication: F+ × F− turns both **F+**, Hfr × F− keeps donor Hfr and recipient **F−** (millisecond bridge rupture), and F′ × F− turns both **F′**.
> - **Transduction** uses DNA bacteriophages: lytic phages mediate **generalized transduction** (size-based packaging of random DNA), whereas temperate prophages mediate **specialized transduction** (imprecise excision of adjacent loci, encoding **lysogenic conversion** toxins).
> - Insertion sequences (`IR` + transposase), composite transposons (**vanA** in VRSA), and **conjugative transposons** mobilize genes, while target mutations (**rpoB**, **DNA gyrase**, **23S rRNA**, **folP**) drive drug resistance.

> [!important] Exam & board cues
> - Griffith experiment succeeded because *Streptococcus pneumoniae* is **naturally competent**; *E. coli* lacks natural competence and requires cold **CaCl2** treatment in the laboratory.
> - Conjugation outcomes: **F+ × F−** yields two **F+** cells and **F′ × F−** yields two **F′** cells, whereas **Hfr × F−** breaks its mating bridge within **milliseconds** so the recipient gains chromosomal genes without acquiring the full F factor (remains **F−**).
> - Generalized vs. specialized transduction: Generalized packages **random** chromosomal fragments matching phage head size during lytic infection; specialized excises **only adjacent** genes (e.g., *gal* or *bio*) upon **UV light** induction of a prophage.
> - **Lysogenic conversion** encodes five classic phage toxins: **cholera toxin** (**CTX phage**), **Shiga-like toxin** (lambda phage), **botulinum toxin**, **diphtheria toxin**, and **erythrogenic toxin** (*S. pyogenes*).
> - Transposon mobility: Simple insertion sequences and composite transposons move strictly **intragenomically** until jumping onto a conjugative plasmid produces a **conjugative transposon** capable of intercellular spread.
> - Clinical resistance mutations: **rpoB** (**rifampin**), **DNA gyrase** / **topoisomerase IV** (**fluoroquinolones**), **23S rRNA** (**macrolides**, lincosamides, oxazolidinones), and **folP** (**sulfonamides**).

> [!note] Source coverage
> Synthesizes Dr. Chandra Shekhar Bakshi's `ID&HD 42` (*Bacterial Gene Exchange*) lecture transcript and annotated slide notes.

## Horizontal Gene Transfer Overview

Vertical inheritance during binary fission copies the bacterial chromosome identically into two daughter cells, preventing rapid genetic diversification. Bacteria therefore exchange genes laterally between cells of the same generation through horizontal gene transfer (**HGT**), integrating useful DNA while degrading unnecessary foreign sequences with **restriction endonucleases** (acting as a bacterial innate defense).

| Mechanism | Vector / Contact Requirement | DNA Transferred | Recipient Outcome |
|---|---|---|---|
| **Transformation** | Naked environmental DNA; no cell contact | Chromosomal fragments or plasmids | Non-reciprocal recombination in competent cells |
| **Conjugation** | **Sex pilus** mating bridge; cell contact | F/R plasmids, Hfr chromosome, F′ | Rolling-circle replication; rapid **R-plasmid** spread |
| **Transduction** | **Bacteriophage** (host-specific DNA virus) | Random fragments (generalized) or adjacent loci (specialized) | New metabolic traits or lysogenic toxins |

## Transformation and Natural Competence

- Mechanism: Dying donor bacteria release naked DNA into the environment. Competent recipient cells import the DNA and incorporate beneficial sequences via **non-reciprocal recombination** (foreign DNA usually lacks full host homology) or destroy unneeded DNA with restriction endonucleases.
- Natural competence: Only select bacterial genera enter physiologic **competence** naturally (typically during **mid-logarithmic growth**) and restrict uptake to DNA from **closely related species**: *Streptococcus pneumoniae*, *Bacillus*, *Haemophilus*, and *Neisseria*.
- Griffith experiment (1928): Smooth encapsulated *S. pneumoniae* kills mice, whereas rough unencapsulated strains are avirulent. Mixing heat-killed smooth cells with live rough cells killed mice and yielded live smooth colonies, proving DNA transmits heritable virulence—a discovery made possible by selecting naturally competent *S. pneumoniae* rather than *E. coli*.
- Artificial competence: Laboratory transformation of non-competent bacteria (*E. coli*, *Francisella*) treats cells with cold **CaCl2** to raise membrane porosity for foreign plasmid uptake.

## Plasmids and Conjugation Variants

- Plasmid biology: Small, circular, double-stranded DNA molecules replicating autonomously from an origin of replication (**ori**) as single-copy or multi-copy elements. **Episomes** exist independently or integrate reversibly into the host chromosome.
- Conjugative plasmids: Encode transfer machinery and structural pili forming the mating bridge (discovered by Lederberg and Tatum in 1946). Conjugation copies DNA via **rolling-circle replication**, preserving the donor plasmid while converting the recipient.
  - Fertility (F) plasmids carry sex-pilus transfer genes.
  - Resistance (**R**) plasmids pair conjugation machinery with multidrug resistance determinants (e.g., ampicillin, kanamycin, neomycin, tetracycline) and undergo **interspecies transfer** (e.g., *E. coli* to *Salmonella*), alongside virulence plasmid exchange (such as *Bacillus anthracis* anthrax-toxin plasmids transferred to *Bacillus cereus*).

| Conjugation Cross | Mechanism of Transfer | Donor Outcome | Recipient Outcome |
|---|---|---|---|
| **F+ × F−** | Autonomous F plasmid copied via rolling-circle replication through pilus | Remains F+ | Becomes **F+** (spreads across population) |
| **Hfr × F−** | Integrated F **episome** begins chromosome transfer; bridge snaps in milliseconds | Remains Hfr | Remains **F−** (gains some donor chromosomal genes) |
| **F′ × F−** | **Imprecise excision** of Hfr captures adjacent chromosomal genes on F′ plasmid | Remains F′ | Becomes **F′** (gains F machinery and donor genes) |

## Bacteriophages and Transduction

- Phage lifecycles: Bacteriophages are strictly host-specific DNA viruses (a *Klebsiella* phage targets *Klebsiella* alone, sparing *E. coli*) whose capsid stays outside while injecting viral DNA.
  - Virulent phages execute the **lytic cycle**, hijacking host metabolism and lysing the bacterium to release progeny.
  - Temperate phages enter the **lysogenic cycle**, integrating into the bacterial chromosome as a silent **prophage** transmitted vertically until UV light or stress induces excision and lytic replication.

| Feature | Generalized Transduction | Specialized (Restricted) Transduction |
|---|---|---|
| Phage type | Virulent (lytic) phage | Temperate (lysogenic) prophage |
| Packaging error | Phage resource stress fragments host DNA; heads package **by DNA size** accidentally | **UV light** triggers **imprecise excision** |
| Genes transferred | **Any random** fragment matching phage genome size (e.g., *lac* operon) | **Only adjacent** genes flanking insertion site (e.g., *gal* or *bio*) |

- Lysogenic conversion: Prophage integration supplies critical virulence and exotoxin genes across major clinical pathogens:
  - *Vibrio cholerae*: **cholera toxin** (**CTX phage**).
  - *Escherichia coli*: **Shiga-like toxin** (**lambda phage**).
  - *Clostridium botulinum*: **botulinum toxin**.
  - *Corynebacterium diphtheriae*: **diphtheria toxin**.
  - *Streptococcus pyogenes*: **erythrogenic toxin**.

## Transposable Elements

Called **jumping genes**, transposable elements relocate within DNA using **transposase** enzymes that recognize flanking inverted repeats (**IR**).

| Element Type | Structural Components | Mobility & Clinical Significance |
|---|---|---|
| **Insertion sequence** (IS) | IR ends + **transposase** gene only (no accessory genes) | Intragenomic only; fixed copy number enables **epidemiological typing** (*Salmonella* outbreaks) |
| **Composite transposon** | Flanking IS elements + accessory genes (enzymes, resistance) | Intragenomic only; carries **`vanA`** gene cluster conferring **VRSA** resistance |
| **Conjugative transposon** | Composite transposon integrated into a conjugative plasmid | Intragenomic plus **intercellular** conjugation; assembles multidrug R plasmids |

- Transposition consequences: Inserting within an open reading frame causes loss-of-function mutations, whereas interrupting a transcriptional repressor activates downstream genes.

## Mutations, Mutagens, and Clinical Resistance Consequences

- Mutation categories: Stable, heritable nucleotide changes altering phenotype include morphological variants (smooth-to-rough colonies, pigment loss), **lethal mutations** (housekeeping genes—unrecoverable), **conditional mutations** (temperature-sensitive growth at 26 °C vs. 42 °C), biochemical **auxotrophs** (e.g., *trp* mutant needing exogenous tryptophan vs. self-sufficient **prototrophs**), and resistance mutations.
- Spontaneous mutations and reading frames: Despite DNA polymerase proofreading, rapid replication (~5-min *E. coli* DNA copying pace), imprecise repair, and transposon insertions produce substitution, insertion, deletion, inversion, duplication, or transposition changes that shift triplet **codons** and abolish protein function.
- Induced mutagens:
  - **Alkylating agents** modify nucleotide chemistry, causing **A–G** and **T–C** mispairing (carcinogenic).
  - UV light crosslinks adjacent thymines into **thymine dimers**, bending the DNA helix.
  - **Intercalating agents** (e.g., **ethidium bromide**) insert between stacked nucleotides, disrupting accurate DNA polymerase copying.
- Clinical target-modification mutations:

| Mutated Gene / Target | Antibiotic Class Rendered Ineffective |
|---|---|
| **`rpoB`** (RNA polymerase) | **Rifampin** |
| **DNA gyrase** / **topoisomerase IV** | **Fluoroquinolones** |
| **23S rRNA** (rrl) | **Macrolides**, lincosamides, oxazolidinones |
| DHPS (**folP**, folate pathway) | **Sulfonamides** |
| Cell-wall precursor / transporter genes | **Fosfomycin** |

## Lecture Slide Visuals

| ![[Microbiology/Other/Media/MB2/ID&HD 42 - Bacterial Gene Exchange - Diagram (p2).webp\|340]] | ![[Microbiology/Other/Media/MB2/ID&HD 42 - Bacterial Gene Exchange - EM (p3).webp\|340]] |
|---|---|
| *Lecture Slides, MB2 · ID&HD 42 - Bacterial Gene Exchange, p. 2* | *Lecture Slides, MB2 · ID&HD 42 - Bacterial Gene Exchange, p. 3* |

| ![[Microbiology/Other/Media/MB2/ID&HD 42 - Bacterial Gene Exchange - Diagram (p3).webp\|340]] | ![[Microbiology/Other/Media/MB2/ID&HD 42 - Bacterial Gene Exchange - EM (p5).webp\|340]] |
|---|---|
| *Lecture Slides, MB2 · ID&HD 42 - Bacterial Gene Exchange, p. 3* | *Lecture Slides, MB2 · ID&HD 42 - Bacterial Gene Exchange, p. 5* |

| ![[Microbiology/Other/Media/MB2/ID&HD 42 - Bacterial Gene Exchange - Diagram (p5).webp\|340]] | ![[Microbiology/Other/Media/MB2/ID&HD 42 - Bacterial Gene Exchange - Diagram (p6).webp\|340]] |
|---|---|
| *Lecture Slides, MB2 · ID&HD 42 - Bacterial Gene Exchange, p. 5* | *Lecture Slides, MB2 · ID&HD 42 - Bacterial Gene Exchange, p. 6* |

![[Microbiology/Other/Media/MB2/ID&HD 42 - Bacterial Gene Exchange - Diagram (p10).webp|480]]
*Lecture Slides, MB2 · ID&HD 42 - Bacterial Gene Exchange, p. 10*

## Navigation

- [[Microbiology/Microbiology Hub|Microbiology Hub]]
- [[Microbiology/Lecture/Lecture Index|Lecture Index]]
- [[Microbiology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Microbiology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Microbiology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]

## Lecture visuals

> [!example]- Source lecture pages
> ![[Microbiology/Other/Media/MB2/ID&HD 42 - Bacterial Gene Exchange - p4.webp|720]]
> *ID&HD 42 - Bacterial Gene Exchange.pdf, PDF p. 4*
>
> ![[Microbiology/Other/Media/MB2/ID&HD 42 - Bacterial Gene Exchange - p3.webp|720]]
> *ID&HD 42 - Bacterial Gene Exchange.pdf, PDF p. 3*
>
> ![[Microbiology/Other/Media/MB2/ID&HD 42 - Bacterial Gene Exchange - p2.webp|720]]
> *ID&HD 42 - Bacterial Gene Exchange.pdf, PDF p. 2*
>
> ![[Microbiology/Other/Media/MB2/ID&HD 42 - Bacterial Gene Exchange - p6.webp|720]]
> *ID&HD 42 - Bacterial Gene Exchange.pdf, PDF p. 6*
>
> ![[Microbiology/Other/Media/MB2/ID&HD 42 - Bacterial Gene Exchange - p5.webp|720]]
> *ID&HD 42 - Bacterial Gene Exchange.pdf, PDF p. 5*
