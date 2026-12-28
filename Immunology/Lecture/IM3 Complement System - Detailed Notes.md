---
title: IM3 - Complement System - Detailed Notes
lecture_id: IM3
module: Immunology
system: Immunology
exam_unit: Exam 1 Unit 1 - Innate Immunity, Lymphoid Histology, and Inflammation-Repair
exam_priority: high
lecturer: Dr. Lee
type: detailed-lecture-note
status: complete
source_manifest: Immunology/Other/Production/IM3 - Complement System/lecture-manifest.json
cssclasses: [study-guide]
---

# IM3 — Complement System

> [!summary] Lecture in one minute
> - **Complement** consists of heat-labile serum proteins (**C1–C9**, synthesized mainly by **hepatocytes** and macrophages; C2–C5 circulate as **zymogens**) that eliminate bacteria via three converging pathways (**Alternative**, **Lectin**, **Classical**).
> - Every pathway shares the central milestone of assembling a **C3 convertase** to cleave C3 -> C3a (anaphylatoxin) and **C3b**, which covalently fixes to microbial surfaces via its labile **thioester bond**.
> - Complement clears pathogens through three mechanisms: **opsonization** (C3b -> **CR1** on macrophages/neutrophils; **most efficient**), **inflammation** (C3a, C4a, C5a vascular permeability/chemotaxis), and membrane attack complex (MAC, C5b–9) lysis (most powerful, slowest).
> - Classical complement also maintains homeostasis by coating antigen–antibody immune complexes with C3b so **RBC CR1** can transport them to liver and spleen macrophages for clearance.
> - Multi-tiered **early (C1-INH)**, middle (Factor H/I, C4BP, DAF/CD55, MCP), and **late (CD59)** regulators protect host cells; deficiencies cause **hereditary angioedema** (C1-INH), **C3 depletion** (Factor H/I), or recurrent ***Neisseria* meningitis** (C8/MAC).

> [!important] Exam & board cues
> - C2 fragment naming trap: For C3, C4, C5, and Factor B, **`a` = small** and **`b` = big** — **EXCEPT C2**, where **C2b = small** and **C2a = big** in Parham/IM3 (**C4b2a** = C3 convertase; **C4b2a3b** = C5 convertase). Some newer references flip C2a/C2b to **C4b2b**.
> - Speed vs. discovery order: Activation speed is Alternative (fastest) -> Lectin -> Classical (slowest) (reverse of discovery order). Any exam stem mentioning **antibodies** or **CRP** maps to the **Classical pathway**.
> - IgM vs. IgG complement stoichiometry: C1 activation requires only 1 molecule of IgM, whereas **IgG** requires at least **2 adjacent molecules**.
> - iC3 vs. iC3b distinction: **iC3** (**C3(H₂O)**) is spontaneously *hydrolyzed* C3 that initiates the alternative pathway; **iC3b** is *inactivated* C3b cleaved by **Factor I** (cannot form convertase, though it can still engage CR2/CR3 on B cells and FDCs).
> - **Regulation staging rule:** Exam questions classify defects by regulatory tier — **Early** (**C1-INH** -> HAE), **Middle** (Factor H/I, C4BP, DAF/CD55, MCP -> C3 convertase control), and **Late** (**CD59**, C5b–9/MAC defects -> recurrent *Neisseria* infections).
> - **Heat-inactivation lab pearl:** Heating serum/FBS at 56°C for 30 minutes inactivates complement so it does not spuriously activate cultured cells.

> [!note] Source coverage
> Synthesizes Dr. Lee's IM3 lecture transcript (*ID&HD 4*), student-annotated lecture slides, and Dr. Geliebter's brief opening correction regarding anti-inflammatory **IL-1Ra** receptor antagonist usage.

## Discovery, Synthesis, and Nomenclature

- Jules Bordet (1890s, Nobel Prize): Identified a heat-labile serum activity that "complemented" anti-cholera antibodies to lyse *Vibrio cholerae*; activity was destroyed at **56°C (30 min)** (still standard when heat-inactivating fetal bovine serum [FBS] for cell culture) and also existed in unimmunized serum (antibody-independent innate pathways).
- **Origin & zymogens:** Circulating serum proteins **C1–C9** are synthesized predominantly by **hepatocytes** (and macrophages). **C2–C5** circulate as inactive **zymogens** requiring proteolytic cleavage.
- **Cleavage nomenclature:** Cleavage yields a small **`a`** fragment and large **`b`** fragment (**b = big**) for C3, C4, C5, and Factor B — **EXCEPT C2**, where **C2b** is the small released fragment and **C2a** is the large active subunit retained in convertases (**C4b2a**). *(Watch for flipped C2a/C2b naming in newer texts.)*
- **Covalent "complement fixation":** Both **C4b** and **C3b** expose an internal **labile thioester bond** that covalently attaches via ester or amide bonds to pathogen surface hydroxyl/amino groups, anchoring the cascade directly on the microbe.

## The Three Activation Pathways

![[Immunology/Other/Media/Complement-Pathways.webp|720]]

*Overview of the three complement pathways converging on C3 and C5 convertases. Note: this Bootcamp diagram uses the newer **C4b2b** label for classical/lectin C3 convertase; IM3 lecture and Parham use the traditional **C4b2a** (**C4b2a3b** C5 convertase) convention where C2a is the large fragment.*

| Pathway | Trigger & Key Components | C3 Convertase | C5 Convertase | Kinetics & Clinical Cue |
|---|---|---|---|---|
| **Alternative** | Spontaneous C3 hydrolysis in plasma water (**iC3**) on microbial surface; Factor B, Factor D, Properdin (Factor P) | **iC3Bb** (fluid-phase initiator) -> **C3bBb** (stabilized by **Properdin**) | **C3bBbC3b** | **First/fastest to act** (last discovered); Properdin stabilizes C3bBb into a high-output C3b factory |
| **Lectin** | **Mannose-binding lectin (MBL)** binds microbial mannose -> activates **MASP-2** -> cleaves C4 & C2 | **C4b2a** | **C4b2a3b** | **Second to act**; MBL functions like an early innate "antibody" |
| **Classical** | **IgM (≥1)** or **IgG (≥2)** on microbial antigens — or **CRP** — recruits C1 (C1q + 2 C1r + 2 C1s); cross-proteolysis activates C1s to cleave C4 & C2 | **C4b2a** | **C4b2a3b** | **Last to act** (first discovered); **antibody or CRP** stem clue -> Classical |

- Stepwise C1 activation (Classical): **C1q** binds aggregated Fc regions of IgM/IgG -> conformational change drives cross-proteolysis of **C1r** and **C1s** -> active **C1s** cleaves **C4** (releasing anaphylatoxin C4a; C4b covalently binds microbe) and bound proenzyme **C2** (releasing small C2b; C4b + C2a form **C4b2a**).
- **Alternative amplification loop:** Spontaneous **iC3 (C3(H₂O))** binds **Factor B**, which is cleaved by **Factor D** into **Ba** (small) + **Bb** (large) to form **iC3Bb**. Cleaved C3b attaches to nearby microbial surfaces, binds more Factor B/D -> **C3bBb** (unstable unless held tightly by Properdin / Factor P).

## Effector Functions and Immune-Complex Clearance

All three pathways converge on cleaving C3 -> C3a + C3b, eliminating pathogens through three effector mechanisms plus systemic homeostasis:

1. Opsonization (most efficient mechanism): C3b covalently coats bacteria and engages **CR1** receptors on **macrophages** and **neutrophils**, markedly accelerating phagocytosis and intracellular killing.
2. Inflammation & chemotaxis (C3a, C4a, C5a): Small cleavage peptides act as **anaphylatoxins** that increase blood vessel permeability (allowing plasma IgG, IgA, IgM, complement, macrophages, and neutrophils into tissue); **C5a** is the most potent complement **chemoattractant**. *(Clinical note: chronic unexplained hives, joint/bladder pain, and hypotension with normal IgE can reflect excessive C3a/C5a-driven inflammation.)*
3. Membrane Attack Complex / MAC (most powerful, slowest): C5 convertase cleaves C5 -> C5a + C5b -> **C5b** binds **C6 + C7** (C7 inserts into the lipid bilayer) + **C8**, which recruits ~17–20 molecules of C9 to polymerize a cylindrical transmembrane pore (**C5b-9**), disrupting ionic/osmotic balance and lysing the cell.
4. Immune complex clearance (homeostasis): Infusion of foreign antibodies (e.g., horse serum) or endogenous antigen–antibody complexes activates **C1 -> C3b** deposition on the complex. Red blood cells (RBCs) express **CR1**, bind the C3b-coated complexes, and carry them to liver and spleen macrophages, which strip and phagocytose the complexes while returning intact RBCs to circulation. Without complement clearance, complexes deposit in vessel walls and kidneys, causing tissue injury.

## Complement Regulation and Clinical Deficiencies

Complement requires tight positive (Factor B, Factor D, Properdin on the alternative pathway) and negative control across **Early**, **Middle**, and **Late** stages. **Membrane-bound** regulators are expressed exclusively on **host human cells** (not pathogens).

| Regulatory Tier | Factor & Type | Mechanism of Inhibition | Deficiency / Clinical Correlate |
|---|---|---|---|
| **Early (C1 activation)** | C1 esterase inhibitor (C1-INH) — soluble | Strips **C1r and C1s** off C1q, halting C4/C2 cleavage | **Hereditary angioedema (HAE):** recurrent severe non-allergic edema (often familial; unopposed bradykinin as well) |
| **Middle (C3 convertase — soluble)** | Factor H + Factor I | Factor H binds C3b and recruits protease **Factor I** to cleave C3b -> **iC3b** | Unchecked alternative **C3bBb** consumes circulating C3 reservoir -> recurrent childhood ear infections & abscesses |
| **Middle (C3 convertase — soluble)** | C4-binding protein (C4BP) + Factor I | Dissociates **C2a** from **C4b** and recruits **Factor I** to cleave C4b | Loss of classical/lectin C3 convertase brake |
| **Middle (C3 convertase — host membrane)** | **DAF (CD55)** | Displaces **Bb** (or C2a) from C3b/C4b mistakenly fixed on host cells | Loss of GPI-anchored DAF + CD59 -> **PNH** intravascular hemolysis |
| **Middle (C3 convertase — host membrane)** | **MCP (CD46)** | Displaces **Bb** AND acts as cofactor for **Factor I** cleavage of C3b | Host membrane complement damage (e.g., aHUS spectrum) |
| **Late (MAC — host membrane)** | **CD59 (Protectin)** | Blocks **C9** polymerization onto **C5b-8**, preventing MAC pore formation on human cells | Host cell MAC lysis (**PNH** when GPI anchor lost) |

- Clinical Case — Terminal MAC Defect (C8 Deficiency): A **19-year-old male** presents to the ER with severe headache, confusion, stiff neck, fever, hypotension, tachycardia, and a **rash**, with a prior episode of **meningitis** in high school. Workup reveals **C8 deficiency** — a **Late-stage** complement defect preventing **MAC (C5b-9)** assembly and predisposing to recurrent ***Neisseria meningitidis*** bacteremia/meningitis.

## Lecture Slide Visuals

| ![[Immunology/Other/Media/IM3/ID&HD 4 - Complement - Diagram (p3).webp\|340]] | ![[Immunology/Other/Media/IM3/ID&HD 4 - Complement - Diagram (p4).webp\|340]] |
|---|---|
| *Lecture Slides, IM3 · ID&HD 4 - Complement, p. 3* | *Lecture Slides, IM3 · ID&HD 4 - Complement, p. 4* |

| ![[Immunology/Other/Media/IM3/ID&HD 4 - Complement - Diagram (p6).webp\|340]] | ![[Immunology/Other/Media/IM3/ID&HD 4 - Complement - Diagram (p6) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM3 · ID&HD 4 - Complement, p. 6* | *Lecture Slides, IM3 · ID&HD 4 - Complement, p. 6* |

| ![[Immunology/Other/Media/IM3/ID&HD 4 - Complement - Diagram (p7).webp\|340]] | ![[Immunology/Other/Media/IM3/ID&HD 4 - Complement - Diagram (p7) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM3 · ID&HD 4 - Complement, p. 7* | *Lecture Slides, IM3 · ID&HD 4 - Complement, p. 7* |

| ![[Immunology/Other/Media/IM3/ID&HD 4 - Complement - Diagram (p8).webp\|340]] | ![[Immunology/Other/Media/IM3/ID&HD 4 - Complement - Diagram (p9).webp\|340]] |
|---|---|
| *Lecture Slides, IM3 · ID&HD 4 - Complement, p. 8* | *Lecture Slides, IM3 · ID&HD 4 - Complement, p. 9* |

| ![[Immunology/Other/Media/IM3/ID&HD 4 - Complement - Diagram (p11).webp\|340]] | ![[Immunology/Other/Media/IM3/ID&HD 4 - Complement - Diagram (p13).webp\|340]] |
|---|---|
| *Lecture Slides, IM3 · ID&HD 4 - Complement, p. 11* | *Lecture Slides, IM3 · ID&HD 4 - Complement, p. 13* |

## Mnemonics

> Added from external reference libraries (First Aid 2023, GuruPrep); not part of the lecture. Trust the lecture where they differ. Full lists: [[Immunology/Study Material/Mnemonics|Mnemonics]].

- **General Motors makes classic cars** (Complement): IgG and IgM trigger classical pathway. *(First Aid p.125, Immunology)*
- **A = anaphylaxis;** **B binds bacteria** (Complement): C3a/C4a/C5a anaphylatoxins; C3b opsonization. *(First Aid p.125, Immunology)*

## Navigation

- [[Immunology/Immunology Hub|Immunology Hub]]
- [[Immunology/Lecture/Lecture Index|Lecture Index]]
- [[Immunology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Immunology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Immunology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
