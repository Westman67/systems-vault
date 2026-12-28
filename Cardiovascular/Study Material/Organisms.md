---
title: Organism Review
type: organism-index
system: Cardiovascular
status: complete
organization: organism-centered
scope: C1-C39
source_evidence: Cardiovascular/Other/Production/organism-evidence.json
cssclasses:
  - study-guide
aliases:
  - "Cardiovascular - Organisms Mentioned"
---

# Organism Review

> [!summary] How to use this note
> This is an **organism-centered synthesis of C1–C39**, not a lecture log. Start with the infective-endocarditis discriminator table, then review myocarditis/cardiomyopathy and other infection-linked cardiovascular disease. Exact source paths and course wording are retained in the evidence ledger; disease names are not silently upgraded to species when the course did not name an organism.

## Exam-priority rapid review

| Organism/group | Cardiovascular association | Best discriminator |
|---|---|---|
| *Staphylococcus aureus* | Acute infective endocarditis on a native, even previously normal, valve | Highly virulent; IV-drug-use association; valve destruction, acute regurgitation, myocardial abscess, possible heart block |
| Coagulase-negative staphylococci, especially *S. epidermidis* | Prosthetic-valve, catheter, and shunt infection | Lower virulence, skin flora, resistance; distinguish true persistent bacteremia from blood-culture contamination |
| Viridans streptococci | Subacute native-valve endocarditis | Oral/GI/GU flora; transient oral bacteremia; usually needs prior valve injury |
| *Streptococcus gallolyticus* (formerly *S. bovis*) | Endocarditis or bacteremia | Prompts colon-cancer evaluation |
| Enterococci | Endocarditis following nosocomial urinary, abdominal, or wound infection | Bowel flora; *E. faecalis* and *E. faecium* named |
| HACEK group | Native-valve endocarditis | Gram-negative oral flora; younger patients; slow growth and culture-negative association |
| Group A streptococci | Acute rheumatic fever leading to chronic rheumatic valve disease | Delayed immune-mediated molecular mimicry after pharyngitis; organisms are absent from the sterile valve lesions |
| Coxsackie B virus, adenovirus, parvovirus B19 | Viral myocarditis with possible progression to dilated cardiomyopathy | Lymphocytic inflammation and myocyte injury followed by fibrosis/dilation |
| *Trypanosoma cruzi* | Chagas myocarditis and dilated cardiomyopathy | Triatomine exposure; myocyte amastigotes, blood trypomastigotes, apical aneurysm/thrombus and arrhythmia |
| Hepatitis B | Polyarteritis nodosa association | Immune-complex framework; medium-vessel disease |
| HHV-8 | Kaposi sarcoma | Spindle-cell vascular tumor with extravasated RBCs, often in AIDS/transplant settings |

## High-yield comparison maps

### Infective-endocarditis retrieval flow

> [!note] Purpose
> This organizes the organism associations taught in C33–C34. It is not a substitute for blood cultures, echocardiography, Duke criteria, or a clinical empiric-treatment protocol.

```mermaid
flowchart TD
    A[Suspected infective endocarditis] --> B{Dominant setting}
    B -->|Acute, native, previously normal valve or IV drug use| SA["Staphylococcus aureus"]
    B -->|Prosthetic valve or intracardiac device| CN[Coagulase-negative staphylococci]
    CN --> SE["Especially S. epidermidis"]
    B -->|Subacute, damaged valve, oral bacteremia| VS[Viridans streptococci]
    VS --> VG["S. mitis, S. mutans, S. sanguinis"]
    B -->|Bowel, urinary, abdominal, wound, or nosocomial source| EN[Enterococci]
    EN --> EF["E. faecalis or E. faecium"]
    B -->|Young patient plus slow or negative cultures| HA[HACEK group]
    B -->|Endocarditis or bacteremia plus colon-cancer signal| SG["Streptococcus gallolyticus"]

    classDef start fill:#dbeafe,stroke:#2563eb,color:#111827;
    classDef decision fill:#fef3c7,stroke:#d97706,color:#111827;
    classDef organism fill:#dcfce7,stroke:#16a34a,color:#111827;
    class A start;
    class B decision;
    class SA,CN,SE,VS,VG,EN,EF,HA,SG organism;
```

### Infective endocarditis: organism from setting

| Clinical setting | Most useful organism framework | Why |
|---|---|---|
| Acute, native, previously normal valve | *Staphylococcus aureus* | Virulent enough to colonize a normal valve and rapidly destroy tissue |
| IV drug use | *Staphylococcus aureus* | Course identifies it as the most common cause in this setting |
| Prosthetic valve or intracardiac device | Coagulase-negative staphylococci, especially *S. epidermidis* | Biofilm/device and skin-flora association |
| Subacute disease on a damaged valve after oral bacteremia | Viridans streptococci | Lower virulence; oral flora; classically follows dental manipulation or even tooth brushing |
| Bowel/urinary, prolonged hospitalization, antibiotics, or devices | Enterococci | Nosocomial pathway from bowel flora to UTI/wound infection, bacteremia, then endocarditis |
| Endocarditis plus colon-cancer signal | *Streptococcus gallolyticus* | Organism-specific association should trigger colon evaluation |
| Young patient with difficult-to-grow gram-negative oral flora | HACEK group | Disproportionate culture-negative association |

### Virulence and valve substrate

| Organism behavior | Valve requirement | Examples taught |
|---|---|---|
| High virulence | Can infect a previously normal valve | *S. aureus*, *S. pneumoniae*, *E. coli* |
| Lower virulence/opportunistic | More often requires a damaged valve or intracardiac abnormality | Viridans streptococci and other indolent flora |
| Device/biofilm adapted | Prosthetic material changes the organism framework | Coagulase-negative staphylococci |

### Infective versus rheumatic vegetations

```mermaid
flowchart LR
    A[Transient or sustained bacteremia] --> B[Valve or device surface]
    B --> C[Platelet-fibrin substrate plus microbial adhesion]
    C --> D[Biofilm vegetation]
    D --> E[Valve destruction, emboli, abscess, acute regurgitation]

    G[GAS pharyngitis] --> H[Delayed molecular mimicry]
    H --> I[Acute rheumatic fever]
    I --> J[Sterile verrucous vegetations and pancarditis]
    J --> K[Years to decades]
    K --> L[Chronic fibrotic rheumatic valve disease]

    classDef infective fill:#fee2e2,stroke:#dc2626,color:#111827;
    classDef immune fill:#e0e7ff,stroke:#4f46e5,color:#111827;
    class A,B,C,D,E infective;
    class G,H,I,J,K,L immune;
```

| Feature | Infective endocarditis | Acute rheumatic fever |
|---|---|---|
| Organisms in valve lesion | Present within a fibrin/platelet biofilm | Absent—the antecedent GAS pharyngitis has resolved |
| Vegetation | Bulky, friable, destructive | Small, sterile, verrucous lesions along the closure line |
| Main consequence | Embolization, abscess, valve destruction, acute regurgitation | Immune-mediated pancarditis; later fibrotic valve disease |
| Organism logic | Setting predicts likely organism | Evidence of recent GAS infection supports Jones-criteria diagnosis |

### Myocarditis and cardiomyopathy

```mermaid
flowchart TD
    A{Organism-associated myocardial injury} -->|Coxsackie B, adenovirus, parvovirus B19| V[Viral myocarditis]
    A -->|Trypanosoma cruzi| T[Chagas myocarditis]
    V --> I[Lymphocytic inflammation plus myocyte injury]
    T --> I
    I --> R{Resolution or persistent injury}
    R -->|Persistent injury and repair| F[Fibrosis plus dilated weak ventricle]
    F --> D[Dilated cardiomyopathy and heart failure]
    T --> X[Apical aneurysm or thrombus plus ventricular arrhythmia]

    classDef decision fill:#fef3c7,stroke:#d97706,color:#111827;
    classDef pathogen fill:#f3e8ff,stroke:#9333ea,color:#111827;
    classDef outcome fill:#dbeafe,stroke:#2563eb,color:#111827;
    class A,R decision;
    class V,T pathogen;
    class I,F,D,X outcome;
```

| Organism | Course-supported cardiac pattern | Distinctive clue |
|---|---|---|
| Coxsackie B virus | Viral myocarditis → fibrosis and possible DCM | Named classic viral association |
| Adenovirus | Viral myocarditis → dilated dysfunction | Named viral association |
| Parvovirus B19 | Acute myocarditis; biopsy-confirmed example shown | Specific case reinforcement in the heart-failure material |
| *Trypanosoma cruzi* | Chagas myocarditis/DCM, biventricular failure, apical aneurysm or thrombus, ventricular arrhythmia | Triatomine “kissing bug”; Central/South America; intracellular amastigotes |

## Bacteria

### *Staphylococcus aureus*

> [!summary] Rapid recall
> The course’s leading acute infective-endocarditis organism: aggressive enough to infect a normal native valve and destructive enough to cause acute regurgitation, myocardial abscess, arrhythmia, or heart block.

- **Setting:** native valve, especially IV drug use; current course framing calls it the most common overall cause.
- **Mechanism:** fibronectin-binding adhesins plus clumping factor bind the platelet-fibrin surface; growth produces a treatment-resistant biofilm.
- **Pathology:** bulky friable vegetations, septic embolization, myocardial abscess, and direct leaflet destruction.
- **Historical trap:** older literature may frame viridans streptococci as most common overall; the current lecture explicitly uses *S. aureus*.
- **Related:** [[Cardiovascular Pathology - Lesion to Hemodynamics and Complication|Cardiovascular pathology integration]].

### Coagulase-negative staphylococci

#### *Staphylococcus epidermidis*
- Most prevalent CoNS associated with human disease in the bacteriology review.
- Normal skin flora; catheter infection, bacteremia, and native/prosthetic-valve endocarditis.
- Responsible, with other CoNS, for a major share of catheter/shunt and prosthetic-valve infections.
- Often resistant; can also be a skin-flora contaminant in a blood specimen.

#### *Staphylococcus lugdunensis*
- Named CoNS cause of native-valve endocarditis.
- Retained as a specific comparator; the source gives substantially less detail than for *S. epidermidis*.

### Viridans streptococci

> [!summary] Rapid recall
> A non-taxonomic “grab bag” of mainly alpha-hemolytic streptococci that are low-pathogenicity oral/GI/GU flora but important causes of subacute endocarditis on damaged valves.

- Bacteremia can follow dental work or routine tooth brushing.
- Prior valve injury provides the platelet-fibrin/fibronectin surface for adhesion and biofilm formation.
- Course examples: ***S. mitis, S. mutans,* and *S. sanguinis***.
- ***S. mitis*** is especially close to pneumococcus and is also highlighted in bacteremia among neutropenic patients.
- “Viridans” should not be treated as a formal taxonomic category.

### *Streptococcus gallolyticus* — formerly *S. bovis*

> [!important] Association
> Endocarditis or bacteremia due to *S. gallolyticus* should prompt evaluation for colon cancer.

- The course retains the former name and group-D classification because both commonly appear in questions and older terminology.

### Enterococci

- Normal bowel flora and leading nosocomial pathogens.
- Risk rises with underlying illness, prolonged hospitalization, long-term antibiotics, indwelling devices, and older age.
- Urinary, intra-abdominal, or surgical-wound infection can progress to bacteremia and endocarditis.
- Specifically named species: ***Enterococcus faecalis* and *Enterococcus faecium***.

### HACEK group

> [!summary] Rapid recall
> Uncommon gram-negative oral/oropharyngeal flora causing native-valve endocarditis, especially in children and young adults, with a disproportionate association with culture-negative disease.

| Letter | Organism | Course clue |
|---|---|---|
| H | *Haemophilus parainfluenzae* | Requires V factor (NAD) for growth |
| A | *Aggregatibacter actinomycetemcomitans* | Oral colonizer; formerly *Actinobacillus* |
| C | *Cardiobacterium hominis* | Named HACEK member |
| E | *Eikenella corrodens* | Oral colonizer; human-bite infections; pits/corrodes agar |
| K | *Kingella* species | Genus-level label only; no species named |

### Pneumococci and *Escherichia coli*

- ***Streptococcus pneumoniae*:** named streptococcal cause and high-virulence organism capable of infecting a normal valve.
- ***E. coli*:** high-virulence coliform example; the course also identifies urinary gram-negative bacteremia as an important source pathway.
- These are supporting infective-endocarditis comparators rather than the principal organisms developed in depth.

### Group A streptococci and rheumatic heart disease

> [!summary] Rapid recall
> GAS pharyngitis triggers a delayed immune response; it does not directly infect the eventual cardiac lesions.

- Molecular mimicry involving streptococcal antigens such as M protein drives antibody- and T-cell–mediated injury.
- Acute rheumatic fever may cause pancarditis and sterile verrucous valve vegetations.
- Chronic rheumatic heart disease develops over years to decades through fibrosis, commissural fusion, shortened chordae, calcification, and neovascularization.
- Mitral disease dominates; classic chronic mitral stenosis has a fish-mouth appearance.
- Evidence of recent GAS infection may come from rapid antigen/culture testing or a rising ASO titer.
- Related: [[Rheumatic Fever|Rheumatic Fever]] and [[Mitral Stenosis|Mitral Stenosis]].

### Syphilis — source resolution guardrail

- The C33 material shows **tertiary syphilitic aortitis/aneurysm** as an aortitis differential.
- The organism itself is not named in that course note, so this review does not silently add a species.
- Related: [[Syphilitic Aortitis|Syphilitic Aortitis]].

## Viruses

### Viral myocarditis cluster

#### Coxsackie B virus
- Named association with lymphocytic myocarditis.
- Persistent injury and repair can leave fibrosis and a dilated, weak ventricle.

#### Adenovirus
- Named viral myocarditis association in the cardiomyopathy lecture.
- Its role here is cardiac; pulmonary adenovirus teaching belongs in the pulmonary review.

#### Parvovirus B19
- Named myocarditis association.
- The clinical heart-failure material includes a biopsy-confirmed acute parvovirus B19 myocarditis case.

### Hepatitis B and C

- **Hepatitis B:** associated with polyarteritis nodosa through an HBsAg/immune-complex framework.
- **Hepatitis C:** also named in the PAN association material, with less course detail.
- The key cardiovascular consequence is medium-vessel inflammation, ischemia, thrombosis, and microaneurysm—not primary myocardial infection.

### Human herpesvirus 8

- Causal virus of Kaposi sarcoma in the vascular-tumor supplement.
- Course morphology: spindle-shaped tumor cells and extravasated RBCs.
- Clinical forms include classic, endemic/African, transplant-associated, and epidemic/AIDS-associated disease.

### HIV and context-only viral references

- **HIV:** appears in heart-failure/cardiomyopathy evaluation and systemic-disease context, not as a developed cardiac infection.
- **Novel influenza and West Nile virus:** cause-of-death/public-health examples requiring Medical Examiner referral; they are not taught as cardiovascular pathogens.
- **COVID-19:** appears as a myocarditis/post-viral context, but the C1–C39 notes use the disease label rather than naming a viral species; it is therefore not upgraded here.

## Parasites

### *Trypanosoma cruzi* — Chagas disease

> [!summary] Rapid recall
> A protozoal cause of myocarditis and dilated cardiomyopathy with a distinctive epidemiologic, histologic, and arrhythmic profile.

- **Transmission/geography:** triatomine “kissing bug”; endemic to Central and South America.
- **Cardiac disease:** DCM, biventricular failure, apical aneurysm/thrombus, and ventricular arrhythmia.
- **Tissue form:** intracellular amastigotes within myocardial fibers with inflammatory injury.
- **Blood form:** extracellular trypomastigotes on Giemsa-stained peripheral smear.
- **Additional disease:** megaesophagus and megacolon.
- Related: [[Cardiomyopathies|Cardiomyopathies]].

## Fungi

No named fungal genus or species receives organism-specific teaching in the reviewed C1–C39 cardiovascular material. Fungal myocarditis/pericarditis appears only as a broad category, so this note does not invent a species-level entry.

## Provenance and maintenance

- Scope: C1–C39 curated cardiovascular course materials.
- Exact evidence ledger: `Cardiovascular/Other/Production/organism-evidence.json`
- Rendered diagram exports: [[Infective Endocarditis Organism Retrieval Flow.webp|infective-endocarditis retrieval]], [[Infective versus Rheumatic Vegetations Flow.webp|infective versus rheumatic vegetations]], and [[Infectious Myocarditis to Cardiomyopathy Flow.webp|infectious myocarditis to cardiomyopathy]].
- Supporting internal synthesis: [[Cardiovascular Pathology - Lesion to Hemodynamics and Complication|Cardiovascular Pathology — Lesion to Hemodynamics and Complication]], [[Rheumatic Fever|Rheumatic Fever]], and [[Cardiomyopathies|Cardiomyopathies]].
- Future lecture processing should merge new organism-specific teaching into these profiles and comparison tables rather than append visible lecture-by-lecture blocks.
- No individual organism notes are maintained.
