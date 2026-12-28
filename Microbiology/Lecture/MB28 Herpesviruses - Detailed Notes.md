---
title: MB28 - Herpesviruses - Detailed Notes
lecture_id: MB28
module: Microbiology
system: Microbiology
exam_unit: Exam 3 Unit 4 - Virology, Antivirals, STIs, and Integrated Infectious Diseases
exam_priority: high
lecturer: Christopher B. Whitehurst
type: detailed-lecture-note
status: complete
source_manifest: Microbiology/Other/Production/MB28 - Herpesviruses/lecture-manifest.json
cssclasses: [study-guide]
---

# MB28 — Herpesviruses

> [!summary] Lecture in one minute
> - Human herpesviruses (`HHV-1` through `HHV-8`, including `6A` and `6B` for 9 total viruses) are large, **enveloped, linear dsDNA** viruses with an icosahedral capsid and a **viral tegument** delivering preformed proteins immediately upon plasma-membrane fusion.
> - Replication occurs in the host nucleus using **host RNA polymerase II** (lacking a viral RNA polymerase) across three lytic waves (immediate early, early, late) before establishing lifelong latency with restricted gene expression.
> - Subfamilies stratify by tropism and latency site: **Alpha** (`HSV-1`, `HSV-2`, `VZV`) target mucoepithelial cells and stay latent in **sensory neurons**; **Beta** (`CMV`, `HHV-6`, `HHV-7`) replicate slowly and stay latent in **monocytes/T cells**; **Gamma** (`EBV`, `HHV-8`) persist in **B cells** and drive oncogenesis.
> - **Acyclovir** is a guanosine analog selectively activated by **viral thymidine kinase** to cause DNA chain termination during lytic replication; **CMV lacks thymidine kinase**, rendering acyclovir ineffective and requiring **ganciclovir**.
> - **VZV** is the only herpesvirus with vaccines (Varivax at 1 yr; Shingrix at >=50 yr); EBV staging uses `VCA IgM`, `EA(D) IgG`, and `EBNA-1 IgG`, whereas **HHV-8** is uniquely non-ubiquitous (`1–5%` US seroprevalence).

> [!important] Exam & board cues
> - **CMV vs. acyclovir trap:** CMV lacks viral thymidine kinase needed for the first phosphorylation of acyclovir; treat systemic CMV with **ganciclovir** (phosphorylated by an alternative viral kinase) or hyperimmune globulin.
> - **Latency & transcription trap:** Herpesviruses require **host RNA polymerase II**; during HSV latency, only **latency-associated transcripts (LATs)**—microRNAs silencing immediate-early genes—are made (zero viral proteins).
> - **Tzanck smear & ganglia:** HSV-1/2 and VZV produce multinucleated giant cells and **Cowdry type A** intranuclear inclusions with a clear halo; HSV-1 latently resides in **trigeminal ganglia** (above waist) and HSV-2 in **sacral ganglia** (below waist), with `10–20%` oral-genital crossover.
> - **Neonatal HSV vs. congenital CMV:** Neonatal HSV is usually acquired intrapartum via the birth canal (prevented by **cesarean delivery** when shedding), whereas **CMV** is the #1 congenital viral infection (`0.3–1%` of live births; #2 cause of intellectual disability after Down syndrome), diagnosed by urine/saliva isolation within 3 weeks of birth.
> - **EBV serology & Burkitt:** Acute primary EBV shows `VCA IgM (+)`, `EA(D) IgG (+)`, `EBNA-1 IgG (-)`; past infection shows `EBNA-1 IgG (+)` alone; reactivation shows all three positive. Burkitt lymphoma (`t(8;14)` deregulating **c-myc**, malaria cofactor) exhibits **Latency I** (`EBNA1` + `EBERs`).
> - **Mono contact-sport restriction & XLP:** Adolescent/adult primary EBV causes infectious mononucleosis in ~50% with splenomegaly—prohibit contact sports to prevent **splenic rupture**; X-linked lymphoproliferative syndrome causes ~50% of fatal IM cases in males.

> [!note] Source coverage
> Synthesized from Dr. Christopher B. Whitehurst's `ID&HD 82 - Herpesviruses` lecture transcript (`p.1–12`) and complete annotated slide deck (`HumanHerpesvirusesmedMicrobiology2026cwnew.pdf`, `56` slides).

## Architecture, Classification, and Lytic Replication

Herpesviruses are large, enveloped, icosahedral, linear dsDNA viruses (~125–170+ kbp, encoding `60–100` lytic genes). Between the nucleocapsid and host-derived lipid envelope sits the **viral tegument**, carrying roughly a dozen preformed viral proteins released immediately upon fusion so early functions start before transcription or translation.

| Virus (Synonym) | Subfamily | Primary Target Cells | Latency Site | Major Clinical Syndromes | Transmission |
|---|---|---|---|---|---|
| HHV-1 (**HSV-1**) | Alpha | Mucoepithelial | Neurons (**trigeminal**) | Gingivostomatitis, cold sores, keratitis, temporal encephalitis, whitlow | Saliva, close contact (`10–20%` genital) |
| HHV-2 (**HSV-2**) | Alpha | Mucoepithelial | Neurons (**sacral**) | Genital herpes, aseptic meningitis, neonatal CNS herpes | Sexual contact, birth canal |
| HHV-3 (**VZV**) | Alpha | Mucoepithelial | Neurons (cerebral / DRG) | Varicella (chickenpox), herpes zoster (shingles) | Respiratory droplets, lesion contact |
| HHV-5 (**CMV**) | Beta | Monocytes, granulocytes, lymphocytes, epithelia | **Monocytes / macrophages** | Heterophile-negative mono, congenital CMV, AIDS retinitis/colitis, transplant hepatitis/pneumonia | Saliva, urine, blood, breast milk, sexual, transplacental |
| **HHV-6A / 6B** & **HHV-7** | Beta | CD4+ T cells, lymphoid tissue | Monocytes, macrophages, T cells | **Roseola infantum** (`6B` > `7`); `6A` linked to MS; reactivates EBV | Respiratory, close personal contact |
| HHV-4 (**EBV**) | Gamma | B cells & oral epithelia | **Memory B cells** | Infectious mono, Burkitt & Hodgkin lymphoma, NPC, PTLD, oral hairy leukoplakia | Saliva ("kissing disease") |
| HHV-8 (**KSHV**) | Gamma | B cells, endothelial cells, macrophages, epithelia | B cells | **Kaposi sarcoma**, primary effusion lymphoma, Castleman disease | Close contact (sexual), saliva |

- Viral attachment and receptors: All human herpesviruses share conserved glycoproteins `gB` and `gH/gL` for entry. Most bind **heparan sulfate proteoglycans (HSPG)** or **3-OS-HS** alongside entry receptors (`HVEM`, `Nectin-1` for HSV/VZV). Key exceptions: **EBV** uses `gp350/220` to bind **CD21** on B cells (`gp42` with MHC-II) and `BMRF2` to bind β-integrins on epithelial cells; **HHV-6** uses **CD46**.
- Nuclear lytic cascade: Envelope fusion delivers tegument proteins and nucleocapsid into cytoplasm → uncoating at nuclear pore → DNA enters the **nucleus**. Lacking a viral RNA polymerase, herpesviruses depend on host RNA polymerase II to express three sequential waves:
  1. Immediate early (IE): Transcription factors initiating lytic gene expression.
  2. Early (E): Replication enzymes (viral DNA polymerase, single-stranded DNA-binding protein, helicase-primase). Replication generates ~170 kb **unit-length concatemers**, cleaved and packaged into procapsids within assembly factories.
  3. Late (L): Structural proteins (capsid, envelope, tegument) translated after DNA synthesis; virions bud through ER/Golgi and exit via exocytosis.

## Alphaherpesviruses: HSV-1, HSV-2, and Varicella-Zoster Virus

### Herpes Simplex Virus Types 1 and 2 (`HHV-1`, `HHV-2`)

HSV-1 and HSV-2 carry ~150 kbp dsDNA genomes sharing **50–70% homology** and cross-react with each other and VZV; humans are the sole natural host (`~700,000` new US cases/year).

- Immune control, evasion, and latency: IFN and NK cells curb early infection, while Th1 and CD8 CTLs clear acute lesions. HSV evades immunity via **ICP34.5** (blocks IFN-induced inhibition of viral protein synthesis), **syncytia** cell-to-cell spread (escapes antibodies), and viral Fc/complement-binding glycoproteins. During latency, zero viral proteins are made—only **LATs (latency-associated transcripts)**, microRNAs inhibiting immediate-early genes.
- Epidemiology and pathogenesis: Incidence peaks at `0–5 yr` (saliva) and late teens (sexual). HSV-1 infects ~65% globally (above waist); HSV-2 infects ~10–12% globally (below waist), with `10–20%` oral-genital crossover. Incubation is `2–12 days` (avg 4–6 d); primary illness lasts `10–21 days` (more severe) vs. recurrences (`3–7 days`). Local replication and brief viremia seed trigeminal ganglia (HSV-1) or sacral ganglia (HSV-2). Reactivation triggers: physical/psychological stress, fever, pneumococcal/meningococcal infection, UV/sunlight, and menstruation.
- Clinical syndromes:
  - Acute gingivostomatitis (children: fever, irritability, oral vesicles healing in 2–3 wk) and herpes labialis (vermilion-border cold sores recurring at the same site).
  - Keratoconjunctivitis (corneal ulcers, scarring/blindness) and HSV-1 **necrotizing temporal lobe encephalitis** (fever, headache, vomiting, seizures, altered mental status).
  - Genital herpes (vesicular crops), **herpetic whitlow** (knuckles/fingers), and HSV-2 aseptic meningitis.
  - Neonatal herpes: Rarely transplacental; predominantly acquired during **birth-canal passage** via maternal HSV-2 shedding. Immature neonatal CMI permits fatal CNS spread or intellectual disability despite therapy—cesarean section prevents transmission during active shedding.
- Diagnosis and Acyclovir pharmacology: Culture shows CPE in 24 h; confirm with immunofluorescence, PCR, or **Tzanck smear** (base scrapings revealing **multinucleated giant cells** and Cowdry type A eosinophilic intranuclear inclusions with a clear halo).
  - **Acyclovir** (IV, PO, cream/ointment; FDA-approved for genital herpes and HSV encephalitis; valacyclovir and famciclovir are oral-only, narrower, costlier) mimics **guanine** and requires initial phosphorylation by **viral thymidine kinase** (restricting activation to infected cells) plus host di/tri-phosphorylation. DNA polymerase incorporates it, causing **chain termination** (missing 3'-OH sugar group). It inhibits lytic replication only (never latency); high doses (`20 mg/kg/dose`) risk **polyuric renal failure**.

![[Microbiology/Other/Media/Sketchy-HSV-1-and-HSV-2.webp]]

### Varicella-Zoster Virus (`VZV / HHV-3`)

VZV (~125 kbp dsDNA; long/short segments yielding **2 isomeric forms**) spreads via respiratory droplets, replicates in lymphoid tissue, and reaches skin after ~14 days incubation. Primary **chickenpox** carries a **90% attack rate** (peak ages 4–10 yr; ~10% adults susceptible), progressing asynchronously from red bumps → vesicles → pustules → scabs falling off ~5 days later.

- Reactivation and complications: VZV lies latent in cerebral or **dorsal (posterior) root ganglia**. Reactivation (**shingles / herpes zoster**) affects `10–20%` of infected persons (increasing with age and immunosuppression), causing painful **unilateral dermatomal vesicles** and postherpetic neuralgia lasting months. The most common varicella complication is secondary bacterial skin infection; severe disease in adults/immunocompromised includes viral pneumonia, encephalitis, and hemorrhagic chickenpox.
- Diagnosis, treatment, and vaccines: Clinical appearance, PCR, ELISA. Antivirals (acyclovir, famciclovir, valacyclovir) are approved (rarely needed in children); **VZIG** prevents viremic spread. VZV is the only herpesvirus with vaccines: **Varivax** (live attenuated at age 1 yr) and **Shingrix** (recombinant inactivated subunit, 2 doses at age >=50 yr).

![[Microbiology/Other/Media/Sketchy-Varicella-Zoster-Virus.webp]]

## Betaherpesviruses: CMV, HHV-6, and HHV-7

### Cytomegalovirus (`CMV / HHV-5`)

Unlike rapid alphas (12–24 h), CMV replicates slowly (**5 days in culture**; 30–60 day incubation). Virus spreads via saliva, urine, semen, cervical secretions, breast milk, blood, and transplanted organs. Seroprevalence reaches 40% by adolescence and 70% in adults in developed nations (`>90%` in developing areas); reactivation and reinfection with a different strain both occur.

- Adult and immunocompromised syndromes: Usually asymptomatic or causes **heterophile-negative mononucleosis**. Transplant patients develop systemic pneumonia and hepatitis; advanced HIV/AIDS patients develop opportunistic **retinitis**, colitis, esophagitis, pneumonitis, and neurologic disease.
- Congenital CMV (`0.3–1%` of all live births): Most common congenital viral infection and **#2 cause of intellectual disability after Down syndrome**, defined by isolating CMV from newborn urine or saliva within the first 3 weeks of life.

| Maternal Pre-Pregnancy Status | Maternal Risk During Pregnancy | Fetal Transmission Rate | Fetal Presentation & Long-Term Disability |
|---|---|---|---|
| Seronegative (~30% pregnant) | 1% primary infection | **40%** fetal infection | **80% asymptomatic** (`90%` normal, `10%` hearing/intellectual deficits = 3% of primary) vs. **20% symptomatic** (FGR, hepatomegaly, ventriculomegaly, microcephaly, purpura, retinitis → `90%` sequelae = 7% of primary) |
| Seropositive (~70% pregnant) | Reactivation / reinfection | `0.2–2%` fetal infection | `0.5–1%` symptomatic; most develop normally |

- Diagnosis and management: Virus isolation, EM, serology, DNA PCR. Treat with hyperimmune globulin or **ganciclovir** (acyclovir fails because CMV lacks thymidine kinase and uses an alternative viral kinase to activate ganciclovir).

![[Microbiology/Other/Media/Sketchy-Cytomegalovirus.webp]]

### Human Herpesviruses 6 and 7 (`HHV-6`, `HHV-7`)

Discovered in 1986 (`HHV-6A/6B`, ~90% prevalence) and 1990 (`HHV-7` from CD4+ T cells, ~97% adult seropositivity), both spread via respiratory/close contact in early childhood and replicate in lymphoid tissue and T cells. **HHV-6B** (and less often HHV-7) causes **roseola infantum** (fever followed by rash); **HHV-6A** is linked to multiple sclerosis; and **HHV-6 can transactivate/reactivate EBV**.

![[Microbiology/Other/Media/Sketchy-HHV-6-Roseola.webp]]

## Gammaherpesviruses: Epstein-Barr Virus and HHV-8

### Epstein-Barr Virus (`EBV / HHV-4`)

EBV infects ~95% of adults worldwide and was the **first human tumor virus identified** (1964, Epstein, Barr, and Achong in Burkitt lymphoblasts) before being established as the cause of infectious mononucleosis in 1968.

- Biphasic life cycle and latency programs: Saliva transmission ("kissing disease") initiates lytic replication in oral epithelial cells (~90 genes → cell lysis) before spreading to lymphoid tissue and infecting B cells via CD21. Inside memory B cells, EBV DNA circularizes into an **episome**, evades CD8 clearance, and persists lifelong across four latency patterns:

| EBV Latency Program | Viral Gene Products Expressed | Associated Host State / Malignancy |
|---|---|---|
| **Latency 0** | `± EBERs`, `± miRNAs` (no proteins) | Healthy carrier (resting memory B cells) |
| **Latency I** | **EBNA1**, `EBERs`, `miRNAs` | **Burkitt lymphoma**, nasopharyngeal carcinoma (NPC) |
| **Latency II** | EBNA1, `EBERs`, `miRNAs`, **LMP1, LMP2A, LMP2B** | **Hodgkin lymphoma**, NPC |
| **Latency III** | **EBNA-LP, EBNA1/2/3A/3B/3C**, `EBERs`, `miRNAs`, LMP1/2A/2B | **Post-transplant lymphoproliferative disorder (PTLD)** |

- Clinical syndromes and malignancies:
  - Infectious mononucleosis: Subclinical in childhood; develops in ~50% of infected adolescents/adults (fever, lymphadenopathy, exudative pharyngitis, splenomegaly—avoid contact sports due to splenic rupture risk; chronic IM can be fatal).
  - Burkitt lymphoma: Endemic in equatorial Africa and Papua New Guinea (children 3–14 yr; **holoendemic malaria cofactor**—malaria control lowers BL incidence); sporadic in AIDS. Driven by `t(8;14)` (or chromosomes 2 or 22) deregulating the **c-myc** oncogene; responsive to chemo/immunotherapy.
  - Hodgkin lymphoma and NPC: ~50% of Hodgkin cases are EBV-linked (bimodal 15–30 & >50 yr). **Nasopharyngeal carcinoma** (head/neck squamous epithelium; high in **South China** men, plus environmental/genetic cofactors) presents late and requires radiation + chemotherapy.
  - Immunocompromised disease: PTLD in transplant recipients; **oral hairy leukoplakia** in HIV/AIDS (non-scrapable white tongue patches); X-linked lymphoproliferative syndrome in males (~50% of fatal IM). Reactivation triggers include periodontal pathogens (*P. gingivalis*), *H. pylori*, viruses (HHV-6, HPV, HIV, HCV, SARS-CoV-2), *P. falciparum*, *L. infantum*, and *A. flavus*.
- Diagnostics and serology: Lymphocytes rise to `50–60%` of WBCs with `~10%` **atypical lymphocytes**. The **heterophile antibody (Paul-Bunnell)** test detects nonspecific sheep-RBC agglutination. Specific serology distinguishes stages (`VCA IgG` stays lifelong; no effective EBV antiviral or vaccine exists):

| Clinical Status | VCA IgM | EA(D) IgG | EBNA-1 IgG | Interpretation Note |
|---|---|---|---|---|
| **Acute Primary Infection** | + | + | − | `VCA IgM` clears ~8 wk; `EA(D) IgG` clears ~24–30 wk; `EBNA-1` rises ~12 wk |
| **Past Infection** | − | − | + | Lifelong `VCA IgG (+)` and `EBNA-1 IgG (+)` |
| **Reactivation** | + | + | + | Re-emergence of `VCA IgM` and `EA(D) IgG` atop baseline `EBNA-1 IgG` |

![[Microbiology/Other/Media/Sketchy-Epstein-Barr-Virus.webp]]

### Human Herpesvirus 8 (`KSHV / Kaposi Sarcoma-Associated Herpesvirus`)

Unlike all other herpesviruses, **HHV-8 is NOT ubiquitous** (`1–5%` US seroprevalence). HHV-8 DNA is found in nearly 100% of **Kaposi sarcoma** cases and is also associated with **primary effusion lymphoma** and **multicentric Castleman disease**.

![[Microbiology/Other/Media/Sketchy-HHV-8-Kaposi-Sarcoma.webp]]

## Lecture Slide Visuals

| ![[Microbiology/Other/Media/MB28/ID&HD 82 - Herpesviruses - EM (p5).webp\|340]] | ![[Microbiology/Other/Media/MB28/ID&HD 82 - Herpesviruses - Diagram (p16).webp\|340]] |
|---|---|
| *Lecture Slides, MB28 · ID&HD 82 - Herpesviruses, p. 5* | *Lecture Slides, MB28 · ID&HD 82 - Herpesviruses, p. 16* |

| ![[Microbiology/Other/Media/MB28/ID&HD 82 - Herpesviruses - Diagram (p17).webp\|340]] | ![[Microbiology/Other/Media/MB28/ID&HD 82 - Herpesviruses - Diagram (p18).webp\|340]] |
|---|---|
| *Lecture Slides, MB28 · ID&HD 82 - Herpesviruses, p. 17* | *Lecture Slides, MB28 · ID&HD 82 - Herpesviruses, p. 18* |

| ![[Microbiology/Other/Media/MB28/ID&HD 82 - Herpesviruses - Diagram (p20).webp\|340]] | ![[Microbiology/Other/Media/MB28/ID&HD 82 - Herpesviruses - Diagram (p24).webp\|340]] |
|---|---|
| *Lecture Slides, MB28 · ID&HD 82 - Herpesviruses, p. 20* | *Lecture Slides, MB28 · ID&HD 82 - Herpesviruses, p. 24* |

| ![[Microbiology/Other/Media/MB28/ID&HD 82 - Herpesviruses - Diagram (p27).webp\|340]] | ![[Microbiology/Other/Media/MB28/ID&HD 82 - Herpesviruses - Diagram (p29).webp\|340]] |
|---|---|
| *Lecture Slides, MB28 · ID&HD 82 - Herpesviruses, p. 27* | *Lecture Slides, MB28 · ID&HD 82 - Herpesviruses, p. 29* |

| ![[Microbiology/Other/Media/MB28/ID&HD 82 - Herpesviruses - Diagram (p40).webp\|340]] | ![[Microbiology/Other/Media/MB28/ID&HD 82 - Herpesviruses - Diagram (p42).webp\|340]] |
|---|---|
| *Lecture Slides, MB28 · ID&HD 82 - Herpesviruses, p. 40* | *Lecture Slides, MB28 · ID&HD 82 - Herpesviruses, p. 42* |

![[Microbiology/Other/Media/MB28/ID&HD 82 - Herpesviruses - Diagram (p55).webp|480]]
*Lecture Slides, MB28 · ID&HD 82 - Herpesviruses, p. 55*

## Navigation

- [[Microbiology/Microbiology Hub|Microbiology Hub]]
- [[Microbiology/Lecture/Lecture Index|Lecture Index]]
- [[Microbiology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Microbiology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Microbiology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
