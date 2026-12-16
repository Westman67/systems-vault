---
title: Pulmonary - Organism Review
type: organism-index
system: Pulmonary
status: active
organization: organism-centered
source_evidence: Pulmonary/Other/Production/organism-evidence.json
---

# Pulmonary — Organism Review

> [!summary] How to use this note
> Study organisms here by **syndrome, discriminator, and cross-lecture synthesis** rather than by lecture order. Each organism appears once at its most useful supported level. Genus-only teaching is labeled separately from species-specific teaching so the review never upgrades what a professor actually named. Exact lecture rows and source locations remain in the detailed notes and the machine-readable evidence ledger.

## Exam-priority rapid review

| Organism | Rapid recall | Best discriminator |
|---|---|---|
| *Streptococcus pneumoniae* / pneumococcus | Classic community-acquired and lobar pneumonia; pediatric round pneumonia; can follow influenza | Encapsulated, alpha-hemolytic, optochin-susceptible; rust-colored sputum; vaccination emphasized |
| *Staphylococcus aureus* / MRSA | Lobar or necrotizing pneumonia, pleural effusion, septic pulmonary emboli, CF infection, and post-viral superinfection | Coagulase-positive; especially destructive in hospital-associated and post-influenza settings |
| *Pseudomonas aeruginosa* | Chronic CF pathogen and ESKAPE cause of HAP/VAP | Difficult to treat; degradative enzymes/proteases; genus-level teaching also links it to altered sputum color and angioinvasion |
| *Klebsiella pneumoniae* | Encapsulated aspiration pathogen causing lobar, cavitary, or necrotizing disease | Red-currant-jelly sputum and lobar expansion |
| *Mycoplasma pneumoniae* | Wall-less atypical community-acquired pneumonia | Cold agglutinins, hemolysis, and rash |
| *Chlamydia pneumoniae* | Obligate intracellular atypical pneumonia across ages | Compare with bird exposure and neonatal serovars below |
| *Chlamydia psittaci* | Potentially severe intracellular pneumonia | Bird exposure |
| *Chlamydia trachomatis* serovars D–K | Neonatal pneumonia after birth-canal exposure | Conjunctivitis followed by afebrile staccato cough |
| *Legionella pneumophila* | Intracellular water-associated pneumonia | Requires BCYE; course specifies macrolide or fluoroquinolone therapy |
| *Mycobacterium tuberculosis* | Tuberculosis infection can remain viable and reactivate; prior disease can lead to bronchiectasis | Separate TBI from active disease and interpret TST/IGRA in context |
| Influenza A and B | Influenza A has broad host range and undergoes drift and shift; B is predominantly human and undergoes drift | Viral damage permits secondary bacterial invasion; A and B are the emphasized types |
| Respiratory syncytial virus (RSV) | Major cause of bronchiolitis and viral pneumonia; also an asthma/post-transplant airway trigger | RSV A is taught as typically more severe than RSV B |
| SARS-CoV-2 | Causes COVID-19 with ACE2-linked multiorgan disease; repeat infection/older variants are tied to long-COVID risk | Recognize the named viral cause rather than using “coronavirus” generically |
| *Aspergillus fumigatus* / *Aspergillus* | Allergy, cavity colonization/aspergilloma, angioinvasive infarction, and invasive necrotic disease | Acute-angle septate branching; pre-existing cavity versus invasion is the key context split |
| *Histoplasma capsulatum* | Endemic dimorphic fungus producing granulomatous pulmonary disease | Bird/bat-dropping exposure; small intracellular yeasts in macrophages |
| *Coccidioides immitis* | Southwestern endemic dimorphic pulmonary fungus | Arthroconidia in the environment; spherules in tissue |
| *Blastomyces dermatitidis* | Endemic dimorphic pulmonary infection with possible skin, bone, or prostate disease | Broad-based buds |
| *Paracoccidioides brasiliensis* | Dimorphic pulmonary and granulomatous mucocutaneous disease | Captain’s-wheel yeast |
| *Cryptococcus neoformans* | Encapsulated yeast causing pulmonary infection with possible CNS dissemination | HIV/immunosuppression context and meningitis |

## High-yield comparison maps

### Pulmonary organism retrieval flow

> [!note] Purpose
> This is a course-retrieval map, not a complete clinical diagnostic algorithm. Start with the dominant setting or pattern, then use the tables and organism profiles to discriminate further.

```mermaid
---
title: "Pulmonary Organism Retrieval — P15, P27–28, P30"
---
flowchart TD
    A[Pulmonary infection or organism clue] --> B{Dominant course pattern}
    B -->|Classic lobar or CAP| C[Typical bacterial cluster]
    B -->|Atypical or interstitial| D[Atypical cluster]
    B -->|Hospital, ventilator, or CF| E[Resistant and airway-colonizing cluster]
    B -->|Cavity, infarct, or granuloma| F[Destructive or fungal pattern]

    C --> C1["S. pneumoniae: encapsulated, optochin susceptible, rust sputum"]
    C --> C2["Klebsiella: red-currant-jelly sputum, lobar expansion"]
    C --> C3["H. influenzae, S. aureus, Moraxella"]

    D --> D1["Mycoplasma: wall-less, cold agglutinins, rash"]
    D --> D2["C. psittaci: bird exposure"]
    D --> D3["C. trachomatis D-K: neonatal staccato cough"]
    D --> D4["Legionella: water exposure, BCYE"]

    E --> E1["P. aeruginosa: CF plus HAP/VAP"]
    E --> E2["S. aureus or MRSA: CF, hospital, necrosis"]
    E --> E3["A. baumannii and other ESKAPE organisms"]

    F --> F1["Pre-existing cavity: Aspergillus or aspergilloma"]
    F --> F2["Wedge-shaped infarct: Aspergillus, Mucor, genus-level Pseudomonas"]
    F --> F3["Granuloma: mycobacteria or endemic fungi"]

    classDef start fill:#dbeafe,stroke:#2563eb,color:#111827;
    classDef decision fill:#fef3c7,stroke:#d97706,color:#111827;
    classDef cluster fill:#ecfccb,stroke:#65a30d,color:#111827;
    class A start;
    class B decision;
    class C,D,E,F cluster;
```


### Upper-airway infection retrieval — P33

> [!note] Purpose
> Course-retrieval map for upper-airway syndromes; airway stability and host status determine urgency before organism identity is complete.

```mermaid
---
title: "Upper-Airway Organism Retrieval — P33"
---
flowchart TD
 A[Upper-airway infection pattern] --> B{Syndrome}
 B -->|Drooling, tripod, toxic stridor| C[Epiglottitis]
 C --> C1[Hib anchor; pneumococcus, S. aureus, beta-hemolytic strep comparators]
 B -->|Barking cough after viral prodrome| D[Croup]
 D --> D1[Parainfluenza; RSV comparator]
 B -->|Unilateral PTA with uvular deviation| E[Peritonsillar abscess]
 E --> E1[Group A strep most common]
 E --> E2[F. necrophorum → Lemierre syndrome]
 B -->|Toxic tracheal membrane| F[Bacterial tracheitis]
 F --> F1[S. aureus most common]
 B -->|Facial anesthesia or black mucosa in high-risk host| G[Invasive fungal sinusitis]
 G --> G1[Aspergillus, Mucor, Rhizopus]
```

| Syndrome | Organism anchor | Best discriminator |
|---|---|---|
| Bacterial sinusitis | *S. pneumoniae*; *Moraxella*, *H. influenzae*, *S. aureus*, *P. aeruginosa* | Persistent/complicated sinonasal symptoms; orbital/intracranial extension changes imaging urgency |
| Peritonsillar abscess | Group A Streptococcus; *F. necrophorum*; *S. aureus* | Uvular deviation/trismus; Lemierre syndrome points to *F. necrophorum* |
| Epiglottitis | Hib anchor | Drooling, tripod posture, thumbprint sign, rapid airway decline |
| Croup | Parainfluenza; RSV | Barking cough and steeple sign |
| Bacterial tracheitis | *S. aureus* | Viral prodrome followed by high fever, toxicity, and sloughing membrane |
| Invasive fungal sinusitis | *Aspergillus*, *Mucor*, *Rhizopus* | Immunocompromise/hyperglycemia + facial anesthesia/black tissue from angioinvasion |

### Common bacterial pneumonia patterns

| Pattern or setting | Organisms emphasized by the course | Retrieval clue |
|---|---|---|
| Classic lobar/CAP | *S. pneumoniae*, *H. influenzae*, *S. aureus*, *Moraxella catarrhalis*, *Klebsiella pneumoniae* | Consolidation pattern must be combined with organism clues rather than treated as organism-specific |
| Atypical/interstitial | *Mycoplasma pneumoniae*, *Chlamydia pneumoniae*, *C. psittaci*, *C. trachomatis*; genus-only *Mycoplasma* in radiology | Exposure, age, neonatal history, extrapulmonary findings, and cell-wall status distinguish them |
| Hospital/ventilator-associated | *Pseudomonas aeruginosa*, *Acinetobacter baumannii*, *Staphylococcus aureus* including MRSA, *Enterobacter*, *Enterococcus faecium* | ESKAPE/resistance context and ICU exposure |
| Necrotizing/cavitary | *S. aureus*, *K. pneumoniae*, *Pseudomonas*, *Nocardia*, *Actinomyces*, *Enterobacter* | Necrosis, abscess, cavity, infarction, or septic emboli narrows the differential |
| Pediatric round pneumonia | *S. pneumoniae* most common; *H. influenzae* also named | Round opacity in a child does not automatically imply a mass |

### What follows influenza?

Influenza damages respiratory defenses and makes bacterial superinfection more likely. Across the pulmonary lectures, the recurring organisms are:

- ***Streptococcus pneumoniae*** — pneumococcal consolidation and classic CAP.
- ***Staphylococcus aureus*** — important destructive/necrotizing superinfection.
- ***Haemophilus influenzae*** — taught as a fastidious secondary invader.

### Cystic-fibrosis infection cluster

| Organism | Course synthesis |
|---|---|
| *Pseudomonas aeruginosa* | Chronic, difficult-to-treat CF pathogen; airway-colony proteases and other degradative enzymes contribute to tissue injury |
| *Staphylococcus aureus* | Recurrent and common CF pulmonary pathogen |
| *Acinetobacter baumannii* and other ESKAPE organisms | Resistance framework rather than a classic CF-specific pairing |

### Endemic dimorphic fungi

```mermaid
---
title: "Endemic Dimorphic Fungi Retrieval — P30"
---
flowchart LR
    A[Pulmonary dimorphic-fungus clue] --> B{Exposure or morphology}
    B -->|Bird or bat droppings| H["Histoplasma capsulatum"]
    H --> H1[Small intracellular yeasts in macrophages]
    B -->|Southwestern exposure| C["Coccidioides immitis"]
    C --> C1[Spherules in tissue]
    B -->|Broad-based buds| BL["Blastomyces dermatitidis"]
    BL --> BL1[Lung plus skin, bone, or prostate]
    B -->|Captain's-wheel yeast| P["Paracoccidioides brasiliensis"]
    P --> P1[Lung plus mucosa or skin]

    classDef clue fill:#f3e8ff,stroke:#9333ea,color:#111827;
    classDef organism fill:#dcfce7,stroke:#16a34a,color:#111827;
    class A,B clue;
    class H,C,BL,P organism;
```

| Organism | Geography/exposure | Tissue or morphology clue | Important spread |
|---|---|---|---|
| *Histoplasma capsulatum* | Bird/bat droppings | Small intracellular yeasts in macrophages | Localized granulomatous pulmonary disease is emphasized |
| *Coccidioides immitis* | Southwestern exposure | Tissue spherules; environmental arthroconidia | Pulmonary disease |
| *Blastomyces dermatitidis* | Endemic exposure | Broad-based buds | Lung, skin, bone, prostate |
| *Paracoccidioides brasiliensis* | Endemic exposure | Captain’s-wheel yeast | Lung, mucosa, skin |

### Angioinvasion, cavities, and central/multifocal patterns

| Clue | Organisms in the course |
|---|---|
| Aspergilloma in a pre-existing cavity | *Aspergillus* |
| Angioinvasive wedge-shaped infarction | *Aspergillus*, *Mucor*, and a genus-level *Pseudomonas* mention |
| Central-distribution or multifocal-infiltrate differential | *Pneumocystis* |
| Cavitary/abscess differential | *Klebsiella*, *Nocardia*, *Echinococcus*, and other necrotizing bacteria |
| Non-necrotizing granuloma differential | *Histoplasma* and mycobacterial infection must be considered before calling the process noninfectious |

## Bacteria

### *Streptococcus pneumoniae* — pneumococcus/pneumococci

> [!summary] Rapid recall
> The course’s anchor for classic community-acquired and lobar pneumonia, with pediatric round pneumonia, post-influenza superinfection, rust-colored sputum, and vaccination all converging on the same organism.

- **Microbiology discriminator:** encapsulated, alpha-hemolytic, optochin-susceptible.
- **Pulmonary patterns:** lobar consolidation; most common pediatric round-pneumonia cause.
- **Clinical clue:** rust-colored sputum.
- **Prevention:** pneumococcal vaccination is explicitly highlighted, including in P34 COPD exacerbation prevention.
- **Common trap:** distinguish it from viridans streptococci in the optochin comparison.
- **Course sources:** [[Pulmonary/Lecture/P15 - Approach to the Patient with Respiratory Disease and Pulmonary Preventative Care/P15 - Detailed Notes.md|P15]], [[Pulmonary/Lecture/P26 - Diseases of the Respiratory Tract - Part 3 - Vascular, Cancer, Other Disease (Pathology)/P26 - Detailed Notes.md|P26]], [[Pulmonary/Lecture/P27 - Radiology of Pulmonary Infections and Lung Cancer/P27 - Detailed Notes.md|P27]], and [[Pulmonary/Lecture/P28 - Microbiology of Pneumonia - Bacterial Infections/P28 - Detailed Notes.md|P28]].

### *Staphylococcus aureus* — including MRSA

> [!summary] Rapid recall
> A recurring destructive pneumonia organism: lobar disease, post-viral superinfection, necrotizing pneumonia, pleural effusion, septic pulmonary emboli, hospital exposure, cystic fibrosis, P33 peritonsillar/epiglottitis comparison, and bacterial tracheitis.

- **Microbiology discriminator:** coagulase positive; MRSA is retained as a clinically meaningful strain/resistance label.
- **Pattern cluster:** necrosis, abscess/cavity, pleural complication, or hematogenous septic emboli.
- **Settings:** hospitalization and cystic fibrosis.
- **Course sources:** P14, P19, P20, P26, P27, P28, and a genus-only post-influenza mention in P29.

### *Pseudomonas aeruginosa* — with genus-level *Pseudomonas* teaching

> [!summary] Rapid recall
> The species-specific teaching centers on CF and hospital/ventilator-associated pneumonia; broader genus-level teaching adds sputum-color, protease-mediated injury, necrotizing disease, and angioinvasive infarction associations.

- **Species-supported:** chronic difficult-to-treat CF infection; nonfermenting ESKAPE HAP/VAP pathogen; multiple degradative enzymes.
- **Genus-only contexts:** altered sputum color, airway-colony proteases, necrotizing-pneumonia differential, and wedge-shaped infarction.
- **Scope guardrail:** those genus-only appearances are not silently rewritten as *P. aeruginosa*.
- **Course sources:** P12, P19, P20, P26, P27, and P28.

### *Klebsiella pneumoniae* — with genus-only *Klebsiella* teaching

- Encapsulated enteric aspiration pathogen.
- Classic **red-currant-jelly sputum** clue.
- Lobar expansion, necrotizing pneumonia, and cavitary/abscess contexts recur.
- Multidrug resistance is part of the microbiology teaching.
- The P15 and P26 sources name only the genus; P27 and P28 support the species.

### *Haemophilus influenzae*

- Fastidious organism and common bacterial-pneumonia comparator.
- Mostly nontypeable pulmonary isolates in the microbiology lecture.
- Secondary invasion after influenza is emphasized.
- Named cause of pediatric round pneumonia.
- P29 names only *Haemophilus* in its post-influenza complication list.

### *Moraxella catarrhalis*

- Nasopharyngeal commensal that can cause CAP.
- Course highlights children, older adults, and patients with chronic lung disease.
- Also appears in the lobar-pneumonia differential and P33 bacterial-sinusitis list.

### Atypical intracellular and wall-less bacteria

#### *Mycoplasma pneumoniae*
- Wall-less atypical CAP organism.
- Cold agglutinins, hemolysis, and rash are the distinguishing cluster.
- A radiology lecture gives only the broader genus-level label.

#### *Chlamydia pneumoniae*
- Obligate intracellular atypical pneumonia across ages.
- Appears in the general interstitial/atypical differential and later receives organism-specific microbiology teaching.

#### *Chlamydia psittaci*
- Bird-associated intracellular pneumonia.
- The course warns that dissemination and severe disease may occur.

#### *Chlamydia trachomatis* serovars D–K
- Birth-canal transmission.
- Neonatal conjunctivitis followed by **afebrile staccato-cough pneumonia**.
- Earlier material names the species broadly; P28 supports the D–K serovar resolution.

#### *Legionella pneumophila*
- Intracellular, water-associated pneumonia.
- Requires BCYE for growth.
- Course-specified therapy: macrolide or fluoroquinolone.

### *Bordetella pertussis*

- Fastidious, toxin-producing cause of pertussis.
- Catarrhal and paroxysmal stages are the course’s organizing distinction.

### *Mycobacterium tuberculosis* and testing comparators

> [!summary] Rapid recall
> Tuberculosis infection can remain contained but viable and later reactivate. Prior tuberculosis is also taught as a common global antecedent of bronchiectasis.

- **TBI versus disease:** latent/contained organisms remain biologically viable.
- **TST:** prior BCG vaccination and nontuberculous mycobacterial exposure can create false-positive results.
- **IGRA antigen overlap:** *M. kansasii*, *M. marinum*, and *M. szulgai* are the specifically named exceptions.
- **Immunologic context:** untreated HIV markedly raises progression risk and changes screening priority.
- **Scope guardrail:** some granulomatous-disease teaching names only *Mycobacterium* or “mycobacterial infection.” P34 retains that broader label when prior infection is used as a factor against ICS.

### Hospital/resistance organisms

| Organism | Course role |
|---|---|
| *Acinetobacter baumannii* / genus-only *Acinetobacter* | Nonfermenting ESKAPE pathogen in ICU, HAP, and VAP settings; P31 names only the genus and misspells it “Actineobacter” |
| *Enterococcus faecium* | First E in the ESKAPE mnemonic |
| *Enterobacter* | Final E in ESKAPE; also named among necrotizing-pneumonia and lung-abscess causes |
| *Escherichia coli* | Enteric gram-negative cause of aspiration/hematogenous, hospital-, community-acquired, and lung-abscess contexts |

### Additional bacterial comparators

| Organism or label | Why it matters here |
|---|---|
| *Nocardia* | Multifocal-infiltrate, cavitary, and necrotizing-pneumonia differential |
| *Actinomyces* | Genus-level necrotizing-pneumonia differential |
| thermophilic actinomycetes | Moldy-hay exposure underlying farmer’s-lung hypersensitivity pneumonitis; this is an antigen/exposure association rather than invasive pneumonia teaching |
| streptococci (“strep”) | Broad office-test target in an early respiratory-infection overview |
| *Neisseria meningitidis* | Capsular-polysaccharide vaccine comparator during pneumococcal teaching |
| *Staphylococcus epidermidis* | Coagulase-negative staphylococcal comparator in P28 |
| *Streptococcus agalactiae*, *S. gallolyticus*, *S. pyogenes*, enterococci, viridans streptococci | Retained from question explanations as lab-test or classification distractors; not promoted to pulmonary core organisms |
| *Burkholderia cepacia* | Structural-lung-disease and lung-abscess comparator |
| *Burkholderia pseudomallei* | Uncommon lung-abscess comparator |
| *Francisella tularensis* | Uncommon atypical-pneumonia comparator |
| *Coxiella burnetii* | Q-fever atypical-pneumonia comparator |
| oral anaerobes | Broad aspiration and primary lung-abscess category; source does not resolve species |
| atypical mycobacteria | Broad chronic cavitary/abscess category; source does not resolve species |


### Group A Streptococcus and *Fusobacterium necrophorum*

- **Group A Streptococcus:** most common peritonsillar-abscess cause in P33; the lecture does not upgrade the broad group label to a species.
- ***Fusobacterium necrophorum*:** can extend from PTA into the internal jugular vein, producing septic thrombophlebitis and Lemierre syndrome.
- ***Staphylococcus aureus*:** additional PTA cause and the lecture's most common bacterial-tracheitis organism.

## Viruses

### Influenza viruses

> [!summary] Rapid recall
> Influenza A and B are the principal human types emphasized. A has a broad host range and undergoes both drift and shift; B is predominantly human and is taught to undergo drift but not shift.

| Type/variant | Course distinction |
|---|---|
| Influenza A | Pandemic potential; drift and shift; human, swine, and equine subtype examples |
| Influenza B | Predominantly human; drift but not shift |
| Influenza C and D | Taught as having seven genome segments; C is named as a human type |
| H1N1, H1N2, H2N2, H3N2, H3N8, H7N7 | Host-range examples rather than separate disease profiles |
| A/Kansas/14/2017 H3N2 and B/Colorado/06/2017 Victoria | Named strain/lineage examples |

**Pulmonary consequence:** epithelial/defense injury permits secondary bacterial invasion, especially by pneumococcus, *S. aureus*, and *H. influenzae*. P31 also preserves H1N1 and avian influenza as strain/exposure-level viral-pneumonia examples. P34 adds influenza as an asthma trigger and reinforces annual vaccination in COPD prevention.

### Respiratory syncytial virus (RSV)

- Major cause of acute bronchiolitis and viral pneumonia; severe adult disease is also acknowledged.
- Trigger in asthma/bronchiolitis teaching and a risk factor for post-transplant bronchiolitis obliterans syndrome.
- Subtypes A and B circulate simultaneously; A is taught as typically causing more severe disease.
- RSV prevention/vaccine teaching is concentrated in P15; P34 also lists RSV as an asthma-triggering infection and COPD vaccination target.

### SARS-CoV-2

- Explicit cause of COVID-19.
- ACE2-linked multiorgan disease and characteristic clinical cases are emphasized.
- Older variants and repeat infections are linked to long-COVID risk in the preventive-care lecture.

### Adenovirus

- Nonenveloped double-stranded DNA respiratory virus.
- Conjunctivitis, high fever, and barracks/military-recruit outbreaks are key clues.
- Viral pneumonia may show characteristic nuclear inclusions.
- Serotypes 4 and 7 are used in the live oral vaccine for military recruits.

### Rhinovirus

- Small, nonenveloped, positive-sense RNA common-cold virus.
- Many serotypes and cool-temperature replication.
- Nasal-predominant symptoms distinguish it in the early respiratory-infection framework.

### Additional respiratory and contextual viruses

- **Parainfluenza viruses:** P33 makes this the leading croup association and also lists it in viral sinusitis.
- **Human metapneumovirus, coronaviruses, and Hantavirus:** retained as broader viral-pneumonia comparators where the lecture does not resolve a species.
- **Hepatitis C virus:** incidental P32 etiologic-list context through direct-acting antiviral exposure; not a taught pulmonary pathogen.

### Cytomegalovirus and HIV

- **CMV:** viral-pneumonia nuclear-inclusion example and post-lung-transplant bronchiolitis-obliterans risk factor.
- **HIV:** clinically important as a TB-progression/screening modifier and immunosuppression risk factor for invasive mycoses/cryptococcosis; it is also a Group 1 PAH association. The P29 drug-repurposing reference is incidental.


### Human papillomavirus and upper-airway papillomas

- **HPV 6 and 11:** predominant recurrent-respiratory-papillomatosis types and quadrivalent-vaccine targets.
- **HPV 16 and 18:** less common RRP types in the P33 transcript/Lecture Slides and important head-and-neck squamous-carcinoma vaccine targets.
- Juvenile RRP is vertically transmitted, recurrent, and potentially multisite; distal tracheopulmonary spread is a severe complication.
- **EBV:** incidental inverted-papilloma differential mention in P33, not promoted to a core respiratory pathogen.

## Fungi

### *Aspergillus fumigatus* — with genus-level *Aspergillus* teaching

> [!summary] Rapid recall
> The course deliberately spans four contexts: allergic disease, aspergilloma in an existing cavity, angioinvasive infarction, and invasive necrotic infection.

- Acute-angle, septate branching morphology is species-supported in P30.
- Hemoptysis can accompany cavity colonization/aspergilloma.
- Angioinvasion produces wedge-shaped infarction.
- Earlier lectures name only the genus; P30 supports *A. fumigatus*.

### Endemic dimorphic fungi

Use the comparison map above for *Histoplasma capsulatum*, *Coccidioides immitis*, *Blastomyces dermatitidis*, and *Paracoccidioides brasiliensis*. Earlier pathology teaching often names only the genus; P30 supplies the species and morphology-level distinctions.

### *Cryptococcus neoformans*

- Encapsulated yeast.
- Pulmonary infection can disseminate to the CNS and cause meningitis.
- HIV/immunosuppression is the major course context.

### *Candida*

- The source set names only the genus.
- Commensal organism associated with oral, mucocutaneous, ocular, vaginal, and bloodstream disease.
- Appears in pulmonary pathology as an opportunistic invasive fungal-infection comparator.

### *Mucor* and *Rhizopus*

- Genus-level teaching only.
- P30 links *Mucor* to angioinvasive pulmonary infarction; P33 teaches both *Mucor* and *Rhizopus* in invasive fungal sinusitis.
- P33 discriminator: broad, nonseptate/pauciseptate, approximately right-angle branching for the Mucor pattern.

### Environmental mold

- P34 uses the unresolved common label **mold** as an environmental asthma trigger.
- Do not infer *Aspergillus* or another genus from that exposure wording.

### *Pneumocystis jirovecii* — with genus-level *Pneumocystis* teaching

- P31 explicitly names *P. jirovecii* as an opportunistic atypical/interstitial pneumonia.
- Earlier lectures use only the genus in central-distribution and multifocal-infiltrate differentials and HIV-associated fungal counseling; those appearances are not silently upgraded.

### Dermatophytes

- Broad superficial-fungal group.
- Used as a treatment-spectrum comparator: excluded from the amphotericin coverage discussed in P30 and contrasted with systemic dimorphic fungi.

## Parasites

### Amoeba — “amoebic liver abscess”

- The organism is not resolved beyond the broad source label.
- Rupture of an amoebic liver abscess is associated with **anchovy-sauce sputum**.

### *Echinococcus*

- Genus-level label in the cavitary-lesion/abscess differential.
- The original slide misspells the name “Ecchinococcus”; the teaching is retained without inferring a species.

### Schistosomiasis

- P32 names the parasitic **disease label** as a Group 1 PAH association.
- No *Schistosoma* genus or species is inferred beyond that wording.
- This is a pulmonary-vascular association, not pulmonary infection teaching.



### CF airway pathogens and P39 workshop organisms
- **CF phenotype:** mucoid *Pseudomonas aeruginosa* is the core P38 isolate; *Burkholderia cepacia* complex is a prognostically important comparator.
- **Bronchopneumonia/cavitation:** pneumococcus, staphylococci, *H. influenzae*, *L. pneumophila*, *K. pneumoniae*, *Pseudomonas*, and *S. pyogenes* were taught as pattern-ranked possibilities; confirm by microbiology.
- **Imaging comparators:** *Mycoplasma* (interstitial), *M. tuberculosis* (miliary/cavitary), RSV/COVID (viral interstitial/diffuse), and *Aspergillus* (fungus ball or invasion by host state).

**New source anchors:** [[Pulmonary/Lecture/P38 - Mystery Illness Review Session - Interactive Workshop/P38 - Detailed Notes|P38]] · [[Pulmonary/Lecture/P39 - Clinical Pathology & Imaging - Interactive Workshop/P39 - Detailed Notes|P39]]

## Provenance and maintenance

- Exact evidence ledger: `Pulmonary/Other/Production/organism-evidence.json`
- Rendered diagram exports: [[Pulmonary/Study Material/Organisms/Diagrams/Pulmonary Organism Retrieval Flow.webp|Pulmonary organism retrieval flow]] and [[Pulmonary/Study Material/Organisms/Diagrams/Endemic Dimorphic Fungi Retrieval Flow.webp|endemic dimorphic-fungi flow]].
- The detailed lecture notes remain the canonical location for exact wording and page-level source locations.
- A future lecture should update the evidence ledger and merge only new organism-specific teaching into the appropriate profile or comparison—not append another visible lecture-by-lecture inventory.
- No individual organism notes are maintained.
