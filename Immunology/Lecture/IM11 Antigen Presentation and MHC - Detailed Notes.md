---
title: IM11 - Antigen Presentation and MHC - Detailed Notes
lecture_id: IM11
module: Immunology
system: Immunology
exam_unit: Exam 1 Unit 2 - Adaptive Immunity, MHC, Mucosal Immunity, and Immune Regulation
exam_priority: high
lecturer: Dr. Jan Geliebter
type: detailed-lecture-note
status: complete
source_manifest: Immunology/Other/Production/IM11 - Antigen Presentation and MHC/lecture-manifest.json
cssclasses:
  - study-guide
---

# IM11 — Antigen Presentation and MHC

> [!summary] Lecture in one minute
> - Major histocompatibility complex (MHC / HLA on chromosome 6) molecules display short **processed linear peptides** (from both self-proteins and intracellular/extracellular pathogens) so T cells can detect hidden infection and verify normal self.
> - Pathogen location dictates the MHC pathway: **Cytosolic proteins** are degraded by the **proteasome** (**immunoproteasome LMP2/LMP7** under IFN-γ), pumped into the ER via **TAP1/TAP2**, and loaded onto **MHC class I** (all nucleated cells except **RBCs**) to activate CD8⁺ cytotoxic T cells; **intravesicular/extracellular proteins** degraded in acidified endosomes load onto **MHC class II** (**professional APCs**: DCs, macrophages, B cells) to activate CD4⁺ helper T cells.
> - **Invariant chain (Ii)** solves two Class II problems at once—it blocks the MHC II groove inside the ER so cytosolic/TAP peptides cannot bind, and chaperones MHC II into acidified endocytic vesicles where proteases cleave Ii to **CLIP**, which **HLA-DM** exchanges for foreign peptides.
> - MHC restriction vs. degeneracy: Each TCR recognizes a composite footprint of both MHC and upward-facing peptide side chains (preventing adoptive T-cell transfer across HLA-mismatched hosts), while conserved downward anchor residues allow each of our 6 Class I / 6–8 Class II molecules to bind thousands of peptides one at a time.
> - Polymorphism, viral evasion, and NK surveillance: Germline **interallelic/gene conversion** concentrates HLA diversity inside the peptide-binding cleft (heterozygosity across 3 Class I loci delays HIV progression to AIDS), while **NK cells** kill cells with virus-downregulated MHC I—unless spared by inhibitory **HLA-E** or placental **HLA-G**.

> [!important] Exam & board cues
> - **Erythrocyte blind spot:** RBCs lack nuclei, protein-synthesis machinery, and MHC class I (and cannot support viral replication), making intra-erythrocytic ***Plasmodium*** invisible to CD8⁺ T cells.
> - CIITA & Bare Lymphocyte Syndrome: MHC class II transcription requires the MHC Class II Transactivator (CIITA); mutations abolish MHC II expression on professional APCs, causing **Bare Lymphocyte Syndrome** (severe immunodeficiency).
> - Peptide size & structure contrast: **MHC class I** has **1 transmembrane domain**, pairs an **α1/α2 superdomain** + α3 with **β₂-microglobulin**, and holds closed-ended **8–10 amino acid** peptides; **MHC class II** has **2 transmembrane domains** (**α + β chains**), no β₂-microglobulin, and an open-ended groove holding **15–20+ amino acid** peptides.
> - **Cross-presentation exception:** Non-dendritic-tropic viruses such as **hepatitis C virus (HCV)** enter DCs by phagocytosis, escape the phagolysosome into the cytosol, and enter the proteasome → TAP → MHC class I pathway so DCs can still prime **CD8⁺ CTLs** against exogenous antigens.
> - Viral MHC I sabotage vs. NK missing-self: **HSV (ICP47)** and **CMV (US6)** block **TAP**; **Adenovirus (E19)** competes with **tapasin**; **CMV (US11 + derlin)** retrotranslocates nascent MHC I to the cytosol for proteasomal degradation. Loss of surface MHC I removes inhibitory **CD94:NKG2A** signaling from **NK cells**, triggering target lysis—while **placental trophoblasts** suppress classical HLA-A/B/C (preventing maternal T-cell rejection of paternal antigens) and express **HLA-G** to inhibit maternal NK cells.
> - **MHC diversity mechanism:** Unlike antibody/TCR somatic V(D)J rearrangement, HLA allele diversity arises via germline interallelic and gene conversion (recombination between misaligned chromosome 6 sequences, e.g., `B*51:01 + B*35:01 → B*53:01`) and is maintained by **natural selection** (e.g., **HLA-B*53** protecting against cerebral malaria).

> [!note] Source coverage
> Synthesizes `ID&HD 13 - Antigen Presentation & MHC` transcript and annotated slide deck (Dr. Jan Geliebter). Embedded pathway diagram verified against vault media (`MHC-Antigen-Presentation-Pathways.webp`).

---

## 1. Functional Logic of MHC & Antigen Recognition

Adaptive immunity separates humoral and cellular effectors by pathogen compartment: **extracellular pathogens** and released virions/toxins are cleared by **antibodies**, whereas **intracellular pathogens**—either **cytosolic** (viruses) or **intravesicular** (phagosomal bacteria/parasites)—require **T-cell-mediated immunity**. Even in the absence of infection, normal protein turnover loads **self-peptides** onto MHC I and II continuously so T cells monitor cellular identity ("who you are").

- **Antibodies vs. TCRs:** Antibodies bind soluble or cell-surface **native macromolecular epitopes** (~6 amino acids, either **linear** or **discontinuous conformational**) regardless of carrier context. By contrast, **TCRs are strictly cell-associated** and require **antigen processing** into linear peptides followed by **presentation on self-MHC**.
- **Human leukocyte antigens (HLA):** Encoded on **chromosome 6**, MHC I (**HLA-A, HLA-B, HLA-C**) and MHC II (**HLA-DR, HLA-DP, HLA-DQ**) are **codominantly expressed** from both maternal and paternal chromosomes, giving most humans 6 distinct MHC class I molecules and 6–8 MHC class II molecules (some haplotypes carry extra *DRB* beta genes).

---

## 2. Class I vs. Class II Structure, Tissue Distribution, & Processing

| Feature | MHC Class I (`HLA-A, -B, -C`) | MHC Class II (`HLA-DR, -DP, -DQ`) |
|---|---|---|
| **Primary role** | **Effector** target recognition (kill infected cell) | **Regulatory** APC signaling (activate macrophages / B cells) |
| **Tissue distribution** | **All nucleated cells** (absent on **erythrocytes**) | **Professional APCs**: dendritic cells, macrophages, B cells (regulated by **CIITA**) |
| **Subunit structure** | **α1, α2, α3** heavy chain (**1 transmembrane domain**) + non-covalent **β₂-microglobulin** | **α1/α2** chain + **β1/β2** chain (**2 transmembrane domains**; no β₂m) |
| **Peptide-binding cleft** | **α1 + α2** superdomain; closed ends; **8–10 amino acids** | **α1 + β1**; open ends; **15–20+ amino acids** |
| **T-cell co-receptor** | **CD8** (binds Ig-like α3 domain) → **cytotoxic T cells** | **CD4** (binds Ig-like domain) → Th1, Th2, Th17, Tfh, Treg |
| **Antigen source** | **Cytosolic** proteins (viruses, normal turnover, cross-presentation) | **Intravesicular / extracellular** proteins & toxins |
| **Loading site & key chaperones** | **ER**: **calnexin**, calreticulin, ERp57, **tapasin**, **TAP1/TAP2** | **Endocytic vesicle / phagolysosome**: **invariant chain (Ii)** → **CLIP**, **HLA-DM** |

![[Immunology/Other/Media/MHC-Antigen-Presentation-Pathways.webp|720]]

*Separate cytosolic (MHC Class I via proteasome and TAP) and endosomal (MHC Class II via invariant chain) antigen-processing pathways directing CD8+ vs. CD4+ T-cell activation.*

### MHC Class I Processing & Viral Evasion

1. **Cytosolic proteolysis:** Ubiquitinated cytosolic proteins are degraded by the 28-subunit multicatalytic **proteasome**. During infection, **IFN-γ** induces replacement of constitutive catalytic subunits with immunoproteasome subunits (LMP2 and LMP7)—genes encoded inside the MHC locus—shifting cleavage toward hydrophobic and basic C-terminal residues optimal for MHC I binding.
2. **ER import:** **TAP1 and TAP2** (also MHC-encoded and IFN-γ-upregulated) actively transport 8–10 aa peptides with hydrophobic/basic ends from cytosol into the ER lumen.
3. ER folding & peptide editing: **Calnexin** stabilizes the nascent α chain until **β₂-microglobulin** binds; calnexin releases and **calreticulin, ERp57, and tapasin** bridge the MHC I molecule to **TAP** as the **peptide-loading complex**. Unstable/low-affinity peptides dissociate (**peptide editing**); high-affinity peptide binding completes folding, releases the complex, and exports MHC I via the **Golgi** to the plasma membrane.
4. Viral evasion & NK backup:
   - **HSV (ICP47)** and **CMV (US6)** block peptide transport through **TAP** (cytosolic vs. ER side).
   - **Adenovirus (E19)** competes with **tapasin** to inhibit ER peptide loading.
   - **CMV (US11 + derlin)** retrotranslocates nascent MHC I back to the cytosol for proteasomal degradation.
   - **NK-cell missing-self safeguard:** Healthy cells display classical/non-classical class I (**HLA-C, HLA-E**) that engage NK inhibitory receptors (e.g., **HLA-E binding CD94:NKG2A**). Virus-infected or stressed cells that downregulate MHC I and upregulate stress ligands (MIC/CD48 → NKG2D/2B4) lose inhibitory braking and are lysed by **NK cells**.
   - **Fetal–maternal tolerance:** Placental trophoblasts carry 50% paternal antigens and downregulate classical **HLA-A/B** (avoiding maternal T-cell attack) while expressing non-polymorphic **HLA-G** to engage maternal NK inhibitory receptors and protect the placenta.

### MHC Class II Processing & Cross-Presentation

1. **Compartment separation:** MHC II α and β chains assemble in the ER with the **invariant chain (Ii)**, whose segment occupies the peptide-binding groove to prevent premature loading of ER/TAP cytosolic peptides and directs the complex through the Golgi into **acidified endocytic vesicles**.
2. **CLIP & HLA-DM exchange:** Progressive endosomal acidification activates proteases that cleave Ii in two steps, leaving **CLIP** (class II-associated invariant-chain peptide) in the cleft. A specialized non-classical molecule, **HLA-DM**, catalyzes CLIP release so degraded exogenous/intravesicular peptides bind stably before export to the surface.
3. No-overlap rule & cross-presentation exception: Normally Class I and Class II pathways stay strictly separate, letting a single macrophage or DC direct cellular vs. humoral responses simultaneously. As a crucial exception, **cross-presentation** allows DCs to phagocytose extracellular/viral antigens from non-infected parenchymal cells (e.g., **HCV** infecting hepatocytes only) and shuttle proteins out of the phagolysosome into the cytosol → proteasome → TAP → MHC class I pathway to prime **CD8⁺ CTLs**.

---

## 3. MHC Restriction, Degeneracy, & Anchor Residues

- **Composite TCR recognition:** The hypervariable loops of the TCR footprint simultaneously contact atoms of both the MHC α-helices and the upward-pointing peptide side chains; opposite electrostatic charges must complement rather than repel. Altering either the MHC allele or the upward peptide residues abolishes recognition.
- **MHC restriction:** T cells recognize a given peptide only when bound to the exact host MHC molecule on which they were educated. Clinically, adoptive T-cell transfer cannot work across HLA-mismatched individuals (unlike convalescent serum antibodies or equine antivenom), except in identical twins or engineered therapies.
- **Degeneracy & anchor residues:** Because we express only ~6 MHC class I molecules, each must bind **thousands of distinct peptides** (one at a time). Conserved cleft residues stabilize the peptide N- and C-termini via H-bonding, while deep pockets bind **downward-pointing anchor residues** (e.g., position 2 and C-terminal hydrophobic/basic anchors on Class I, such as Tyr/Phe or Leu/Ile; conserved charged anchors on Class II). Positions facing upward toward the TCR remain unconstrained, generating >10⁵ distinct peptide displays per allele.

---

## 4. Polymorphism, Disease Resistance, & Transplant Implications

- **Where polymorphism resides:** Amino acid variation across tens of thousands of population HLA alleles (HLA-B > HLA-A > HLA-C; **HLA-DRB1** most polymorphic in Class II) concentrates directly in the floor and α-helical walls of the peptide-binding cleft. Even genetically identical individuals differing by a single HLA allele present distinct self-peptide repertoires (e.g., male **SMCY** Y-chromosome peptides bound differently by HLA-A\*02 vs. HLA-B\*07) and will reject grafts without immunosuppression.
- Germline gene conversion (not VDJ): New HLA alleles arise in the germline via **interallelic conversion** (copying a short exon motif from one allele to another, e.g., `B*51:01 + B*35:01 → B*53:01`) or **gene conversion** between misaligned homologous loci during meiosis (e.g., `B*15:01 + Cw*01:02 → B*46:01`).
- Natural selection & clinical impact:
  - **Heterozygosity advantage in HIV-1:** Individuals heterozygous at all 3 MHC class I loci remain AIDS-free far longer (~11–12 yr median) than those homozygous at 2 or 3 loci (~6 yr) because wider peptide presentation delays viral escape.
  - **Pathogen-driven selection:** **HLA-B*53** (prevalent in the malaria belt) presents *Plasmodium* liver-stage peptides that protect against severe cerebral malaria; historical bottlenecks (e.g., Black Plague) similarly reshaped population HLA frequencies.
  - **Clinical tradeoffs:** High population HLA diversity protects the species against novel epidemics but creates the central barrier in solid-organ transplant rejection, graft-versus-host disease (GVHD), and **HLA-linked autoimmunity**.

---

## Lecture Slide Visuals

| ![[Immunology/Other/Media/IM11/ID&HD 13 - Antigen Presentation & MHC - Slide Figure (p2).webp\|340]] | ![[Immunology/Other/Media/IM11/ID&HD 13 - Antigen Presentation & MHC - Slide Figure (p3).webp\|340]] |
|---|---|
| *Lecture Slides, IM11 · ID&HD 13 - Antigen Presentation & MHC, p. 2* | *Lecture Slides, IM11 · ID&HD 13 - Antigen Presentation & MHC, p. 3* |

| ![[Immunology/Other/Media/IM11/Processing to presentation - Slide Figure (p5).webp\|340]] | ![[Immunology/Other/Media/IM11/Only cell in body that can't be affected by - Slide Figure (p6).webp\|340]] |
|---|---|
| *Lecture Slides, IM11 · Processing to presentation, p. 5* | *Lecture Slides, IM11 · Only cell in body that can't be affected by, p. 6* |

| ![[Immunology/Other/Media/IM11/HLA codominant from chromosome 6 - Slide Figure (p7).webp\|340]] | ![[Immunology/Other/Media/IM11/ID&HD 13 - Antigen Presentation & MHC - Slide Figure (p8).webp\|340]] |
|---|---|
| *Lecture Slides, IM11 · HLA codominant from chromosome 6, p. 7* | *Lecture Slides, IM11 · ID&HD 13 - Antigen Presentation & MHC, p. 8* |

| ![[Immunology/Other/Media/IM11/T cell only sees top of - Slide Figure (p9).webp\|340]] | ![[Immunology/Other/Media/IM11/2 = two - Slide Figure (p10).webp\|340]] |
|---|---|
| *Lecture Slides, IM11 · T cell only sees top of, p. 9* | *Lecture Slides, IM11 · 2 = two, p. 10* |

| ![[Immunology/Other/Media/IM11/T cell has to be opposite of - Slide Figure (p11).webp\|340]] | ![[Immunology/Other/Media/IM11/6 molecules - Slide Figure (p13).webp\|340]] |
|---|---|
| *Lecture Slides, IM11 · T cell has to be opposite of, p. 11* | *Lecture Slides, IM11 · 6 molecules, p. 13* |

| ![[Immunology/Other/Media/IM11/Side chains that point down - Slide Figure (p14).webp\|340]] | ![[Immunology/Other/Media/IM11/ID&HD 13 - Antigen Presentation & MHC - Slide Figure (p17).webp\|340]] |
|---|---|
| *Lecture Slides, IM11 · Side chains that point down, p. 14* | *Lecture Slides, IM11 · ID&HD 13 - Antigen Presentation & MHC, p. 17* |

| ![[Immunology/Other/Media/IM11/Only need to know MHC, B2M, Calnexin, and TAP (chaperone) - Slide Figure (p19).webp\|340]] | ![[Immunology/Other/Media/IM11/Viruses keep MHC levels low but if none low enough amounts are - Slide Figure (p20).webp\|340]] |
|---|---|
| *Lecture Slides, IM11 · Only need to know MHC, B2M, Calnexin, and TAP (chaperone), p. 19* | *Lecture Slides, IM11 · Viruses keep MHC levels low but if none/low enough amounts are present, p. 20* |

| ![[Immunology/Other/Media/IM11/Two separate pathways - Slide Figure (p23).webp\|340]] | ![[Immunology/Other/Media/IM11/ID&HD 13 - Antigen Presentation & MHC - Slide Figure (p26).webp\|340]] |
|---|---|
| *Lecture Slides, IM11 · Two separate pathways, p. 23* | *Lecture Slides, IM11 · ID&HD 13 - Antigen Presentation & MHC, p. 26* |

## Navigation

- [[Immunology/Immunology Hub|Immunology Hub]]
- [[Immunology/Lecture/Lecture Index|Lecture Index]]
- [[Immunology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Immunology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Immunology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
