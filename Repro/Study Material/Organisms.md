---
title: Organism Review
type: organism-index
system: Repro
status: complete
organization: organism-centered
source_evidence: Repro/Other/Production/organism-evidence.json
cssclasses:
  - study-guide
aliases:
  - "Repro - Organisms Mentioned"
---

# Organism Review

## Exam-priority rapid review

| Organism | Syndrome or finding | Discriminator as taught |
|---|---|---|
| ***Candida*** | Vulvovaginal candidiasis | **Curdlike white discharge with intense pruritus**<br>KOH prep, PAS hyphae in keratin, shish kebab pseudohyphae on Pap smear<br>Diabetes, steroids, antibiotics, and oral contraceptives predispose<br>Shish kebab equals *Candida*, and *Candida* balanitis in an elderly man led to new-onset diabetes |
| ***Gardnerella vaginalis*** and other anaerobes | Bacterial vaginosis | **Lactobacilli fall, pH above 4.5, gray frothy fishy discharge**<br>Clue cells and a positive whiff test |
| ***Lactobacillus*** | Normal protective flora | Gram-positive anaerobic rod, makes lactic acid from glycogen, naked nuclei on Pap smear |
| ***Trichomonas vaginalis*** | Trichomoniasis | **Yellow-green discharge and strawberry cervix**<br>Four anterior and one posterior flagella, rapid motility on wet mount, ghost-like on Pap smear<br>Culture is the most sensitive test<br>Neutrophils on a Pap smear should prompt a search, and the organism can look like debris |
| **Herpes simplex virus (HSV-1 and HSV-2)** | Genital herpes | **Triple M of multinucleation, molding, and margination**<br>Latent in lumbosacral ganglia, Tzanck preparation, dangerous in pregnancy near term |
| **Human papillomavirus (HPV)** | Condyloma acuminatum, VIN, LSIL, HSIL, cervical adenocarcinoma in situ, cervical and vaginal cancer | **Types 6 and 11 are low risk with koilocytes, and types 16 and 18 are high risk**<br>Penile condyloma is types 6 and 11, and penile squamous carcinoma often involves types 16 and 18<br>Immature squamous cells of the transformation zone are most susceptible, and E6 and E7 act through p53 and RB<br>Most infections clear, 70% in 6 to 12 months and 90% in 24 months, and vaccines never replace screening |
| **Gonococcus** and ***Chlamydia trachomatis*** | Cervicitis, infertility | Sampled in GC/CT screening with the Pap smear, and suggested by profuse bleeding, an erythematous cervix, or purulent discharge |
| **Bacteria of tuberculosis** | Large agent blocked by the placental barrier, and bladder TB | Named as the example that the placental barrier fully blocks, unlike some viruses and medicines<br>Bladder TB is usually secondary to renal TB |
| ***E. coli***, ***Proteus***, ***Klebsiella***, and ***Enterobacter*** | Bacterial cystitis | **The most common bacterial causes of cystitis**<br>Frequency, lower abdominal pain, and dysuria, and women are affected more because the urethra is shorter |
| ***Schistosoma haematobium*** | Bladder squamous cell carcinoma and cystitis | **Eggs can be seen in the tissue, and it is a risk factor for both squamous and urothelial carcinoma**<br>Common in the Middle East and along the Nile Valley |

## High-yield comparison maps

> [!note] Study map
> These are course-grounded retrieval aids and not diagnostic or treatment algorithms.

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Painful vesicles and ulcers?"])
    N1["Herpes simplex"]
    N2["Triple M on cytology<br/>Tzanck test"]
    N3(["Curdlike white discharge?"])
    N4["Candida"]
    N5["Shish kebab pseudohyphae<br/>PAS hyphae"]
    N6(["Gray frothy discharge, fishy<br/>odor, pH above 4.5?"])
    N7["Bacterial vaginosis"]
    N8["Clue cells<br/>whiff test"]
    N9(["Yellow-green discharge,<br/>strawberry cervix?"])
    N10["Trichomonas"]
    N11["Motile flagellates<br/>ghost-like on Pap"]
    N12["Normal flora<br/>lactobacilli, pH below 4.5,<br/>naked nuclei"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N3
    N1 --> N2
    N3 -->|"yes"| N4
    N3 -->|"no"| N6
    N4 --> N5
    N6 -->|"yes"| N7
    N6 -->|"no"| N9
    N7 --> N8
    N9 -->|"yes"| N10
    N9 -->|"no"| N12
    N10 --> N11
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N2,N5,N8,N11,N12 out
    class N1,N4,N7,N10 warn
    class N0,N3,N6,N9 dec
```

*Study map of discharge clues to the organism and its smear finding as taught in R10*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Profuse bleeding, erythema,<br/>purulent discharge on cervix<br/>inspection?"])
    N1["Cervicitis<br/>gonorrhea or chlamydia"]
    N2(["Strawberry cervix?"])
    N3["Trichomonas infection"]
    N4(["Itching or discharge, common<br/>with antibiotics?"])
    N5["Yeast vulvovaginitis"]
    N6(["Itching or discharge without<br/>that history?"])
    N7["Bacterial vaginosis<br/>microscope to tell apart"]
    N8["Normal vaginal flora<br/>lactobacilli, pH below 4.5"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N4
    N4 -->|"yes"| N5
    N4 -->|"no"| N6
    N6 -->|"yes"| N7
    N6 -->|"no"| N8
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N8 out
    class N1,N3,N5,N7 warn
    class N0,N2,N4,N6 dec
```

*Study map of pelvic exam findings as taught in the task trainer guide*

## Bacteria

### *Lactobacillus* and the bacterial vaginosis organisms
- *Lactobacillus* is a non-pathogenic gram-positive anaerobic rod that colonizes most vaginas and stains blue with Papanicolaou stain
    - It uses glycogen from exfoliated squamous cells to make lactic acid, which keeps vaginal pH below 4.5 and may protect against Candida and other pathogens
    - It causes cytolysis that leaves naked nuclei on a Pap smear
- Bacterial vaginosis is a complex change in flora with fewer lactobacilli and more *Gardnerella vaginalis*
    - Other increased organisms are *Mobiluncus* species, *Mycoplasma hominis*, *Prevotella*, *Porphyromonas*, *Bacteroides*, and *Peptostreptococcus*
    - Older names for the same condition include *Haemophilus* vaginitis and *Corynebacterium* vaginitis
- Clue cells are intermediate squamous cells coated by bacterial rods past their cytoplasmic margins, and the whiff test releases a fishy amine odor
    - A molecular test for *G. vaginalis* RNA gives results within an hour, and culture is falsely positive in 40 to 60%
- Details are in [[Repro/Lecture/R10 Gyn Pathology I - Detailed Notes|R10]]
- R29 names *Gardnerella* as the bacterial cause of vulvovaginitis with a thin gray fishy discharge, and bacterial vaginosis is uncertain for sexual abuse in a child, per [[R29 GU and GI Diseases - Detailed Notes|R29]]

### *Neisseria*, *Chlamydia*, and *Ureaplasma*
- *Chlamydia trachomatis* and *Neisseria gonorrhoeae* are the named causes of orchitis and epididymitis under age 35 in [[R16 GU Pathology II - Detailed Notes|R16]]
- *Neisseria* and *Chlamydia* are named as major causes of infertility, and *Ureaplasma* and *Mycoplasma hominis* as causes of preterm delivery
    - Gonorrhea is assigned for independent reading in R10 and no species-level teaching is given
- Gonococcus is a broader group or common label in the task trainer guide, and GC/CT screening is sampled at the Pap smear
    - Both are named as causes of cervicitis when bleeding, an erythematous cervix, or purulent discharge is present
- *Neisseria gonorrhoeae* and *Chlamydia trachomatis* are also the causes of epididymo-orchitis in men under 35 in [[R22 Clinical GU I - Detailed Notes|R22]]
- Details are in [[Repro/Lecture/R10 Gyn Pathology I - Detailed Notes|R10]] and [[Repro/Lecture/RX Gyn Task Trainers Guide - Detailed Notes|RX]]
- R29 lists *Chlamydia trachomatis* as a probable indicator of sexual abuse in a child when not perinatally acquired, with culture the only reliable diagnostic method, per [[R29 GU and GI Diseases - Detailed Notes|R29]]
- R31 names gonococcal infection (GC) as the most common cause of male urethral stricture, and resistant supergonorrhea needing multi-level antibiotic therapy raises concern that GC strictures may return, per [[R31 Pathology of the GU System Radiology - Detailed Notes|R31]]
    - GC is a broader group or common label there and no species-level teaching is given

### Placental infection organisms
- Ascending placental infection is mostly bacterial, with *E. coli*, *S. aureus*, *Streptococcus* species including group B streptococci, *Pseudomonas aeruginosa*, and *Haemophilus vaginalis*, plus Mycoplasma, *Ureaplasma*, and *Chlamydia trachomatis*
    - Group B streptococci are screened for in pregnancy because they cause ascending infection and chorioamnionitis
    - HSV, especially with genital herpes, and *Candida* also ascend
- Hematogenous bacteria are *Listeria monocytogenes*, which is common with fetal morbidity and mortality, *Treponema pallidum*, and *Mycobacterium tuberculosis*
- TORCH is Toxoplasma, rubella, cytomegalovirus, and herpes, and other hematogenous agents include vaccinia, HBV, EBV, variola minor, HIV, malaria, trypanosomes, and filariae
- Infection before 32 weeks risks PPROM and preterm delivery, and near term it carries a 2 to 3 times higher risk of newborn complications
- Details are in [[R17 Placenta Pathology - Detailed Notes|R17]]

### Mastitis bacteria
- *Staphylococcus* is named as the most common cause of acute mastitis during breastfeeding, and *Streptococcus* sometimes causes it
    - Nipple fissures are the portal, and treatment is continued milk expression with or without antibiotics
    - Inflammatory carcinoma can mimic mastitis and delay diagnosis when it is treated as infection
- Genus-level wording only, and no species is given
- *Staphylococcus aureus* is the named cause of lactational mastitis and breast abscess, favored by retained sugar-rich milk, in [[R26 Clinical Breast Diseases A Surgeon Perspective I - Detailed Notes|R26]]
- Details are in [[R18 Pathology of Breast Diseases - Detailed Notes|R18]]

### Cystitis bacteria and other urinary agents
- *E. coli*, enterococci, and staphylococci are the usual causes of acute and chronic bacterial prostatitis, and *E. coli* and *Pseudomonas* cause orchitis and epididymitis over age 35, as taught in [[R16 GU Pathology II - Detailed Notes|R16]]
    - Granulomatous prostatitis follows BCG treatment for superficial bladder cancer or systemic TB, and TB can cause granulomatous orchiepididymitis
- *E. coli*, *Proteus*, *Klebsiella*, and *Enterobacter* are the bacteria most often seen in cystitis
    - *Chlamydia* and *Mycoplasma* are listed among other infectious causes, with genus-level wording only
    - Chemical agents such as cyclophosphamide and busulfan and physical agents such as radiation also cause cystitis, so not all cystitis is infectious
- Cystitis gives frequency, lower abdominal pain, and dysuria, and ascending infection can reach the kidney as pyelonephritis
- Bacillus Calmette-Guérin (BCG) is named only as an intravesical immunotherapy for non-muscle-invasive bladder tumors, and no species is given
- Epididymo-orchitis over age 35 is caused by *E. coli*, *Pseudomonas*, and *Proteus* ascending from a gram-negative UTI with BPH or stricture, and a catheter raises the risk, as taught in [[R22 Clinical GU I - Detailed Notes|R22]]
- Details are in [[R15 GU Pathology I - Detailed Notes|R15]]

### Urinary tract infection bacteria
- Uropathogenic *Escherichia coli* causes about 85% of UTIs and adheres strongly to the urinary tract and evades immunity, unlike ordinary gut *E. coli*, as taught in [[R23 Clinical GU II - Detailed Notes|R23]]
    - *Staphylococcus saprophyticus* causes 10 to 20% of UTIs mainly in reproductive-age women and is the classic exam answer for a young woman with UTI
    - Other listed pathogens are *Klebsiella*, *Enterococcus*, group B *Streptococcus*, *Proteus mirabilis*, *Pseudomonas aeruginosa*, and *Staphylococcus aureus*
    - Group B streptococcus is often a commensal and may represent colonization, and complicated UTI shows more gram-positives and *Candida*
- Rectal microbes entering the shorter female urethra are named as the route of UTI in [[R24 Pharmacology Therapy for GU Disorders - Detailed Notes|R24]], with syphilis, gonorrhea, chlamydia, and trichomonas antimicrobials listed in its objectives and not taught
- Sterile pyuria, white cells with no growth, is the exam code for tuberculosis in [[R23 Clinical GU II - Detailed Notes|R23]]

### Bacteria of tuberculosis
- Named only as a broader common label, and no genus or species is given
- Bladder TB is usually secondary to renal TB, as taught in [[R15 GU Pathology I - Detailed Notes|R15]]
- Taught as an example of a large agent that the placental barrier fully blocks, whereas some viruses and medicines may cross, especially in the first trimester
- Details are in [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5]]
- R30 names TB as the classic infection that causes night sweats in the flushing differential, with only the common label given, per [[R30 Mystery Illness - Detailed Notes|R30]]

### *Mycobacterium bovis* and BCG
- R29 names BCG as a live attenuated strain of *Mycobacterium bovis*, the only FDA-approved primary therapy for noninvasive bladder carcinoma
    - Intravesical BCG follows transurethral resection for high-risk non-muscle-invasive disease and works by inciting a local inflammatory reaction that destroys residual tumor
- Details are in [[R29 GU and GI Diseases - Detailed Notes|R29]]

### Foodborne bacteria in pregnancy
- [[R33 Nutrition And Pregnancy - Detailed Notes|R33]] lists *Listeria*, *Salmonella*, *E. coli*, botulism, and campylobacteriosis among the infections to avoid by skipping rare or raw meat, raw fish, raw eggs, unpasteurized milk and soft cheeses, ready-to-eat deli meats, raw sprouts, and home-canned goods
    - *Listeria* is tied in the annotations to unpasteurized dairy and deli meats, and deli contamination comes from cross-contamination at an unclean slicer
    - Home-canned low-acid foods can let *Clostridium botulinum* survive and make toxin
    - The slide names *Listeria* and *Salmonella* at genus level and campylobacteriosis as a disease without naming the organism
- Safe internal temperatures are 165°F for poultry and leftovers, 160°F for ground meat, and 145°F for chops, roasts, fish, shellfish, and ham

## Viruses

### Herpes simplex virus (HSV-1 and HSV-2)
- HSV is a linear double stranded DNA virus, and HSV-1 and HSV-2 share antigens with over 80% similar nucleotide sequences
    - HSV-2 is the genital type and the most frequent sexually transmitted disease worldwide, but about one third of genital infections are HSV-1
    - Primary HSV-1 in children causes gingivostomatitis, fever, and lymphadenopathy
- Lesions progress from papules to vesicles to painful coalescent ulcers, heal in 1 to 3 weeks, and the virus stays latent in lumbosacral ganglia
- The blister margin holds the diagnostic cells with the triple M, ground-glass nuclei, and eosinophilic intranuclear inclusions
- Confirmation uses serology, culture with a viral cytopathic effect after 48 to 72 hours, the Tzanck preparation, and PCR for systemic spread
- Genital herpes in a pregnant woman near term matters because neonatal infection can be life-threatening
- HSV also reaches the placenta by ascending spread with genital herpes and is a TORCH agent in [[R17 Placenta Pathology - Detailed Notes|R17]]
- In the R15 end-of-lecture images, multinucleated cells with chromatin margination and nuclear molding in inflammatory debris are the triple M clue
- Details are in [[Repro/Lecture/R10 Gyn Pathology I - Detailed Notes|R10]] and [[R15 GU Pathology I - Detailed Notes|R15]], and the task trainer guide only lists herpes among infections in [[Repro/Lecture/RX Gyn Task Trainers Guide - Detailed Notes|RX]]
- R29 lists genital herpes 1 as a possible and herpes 2 as a probable indicator of sexual abuse in a prepubertal child, with herpes 1 excepted when autoinoculation is clear, per [[R29 GU and GI Diseases - Detailed Notes|R29]]

### Human papillomavirus (HPV)
- HPV takes part in the pathogenesis of vulvar, vaginal, and cervical cancer
    - Types 6 and 11 are low oncogenic risk and cause condyloma acuminatum, with koilocytes as the viral cytopathic effect
    - Type 16 is the high-risk type tied to classic VIN, which is about 30% of vulvar carcinoma, and differentiated VIN is HPV negative with p53 mutation
- HPV is a double stranded DNA virus of about 8 kb with about 200 types, and only four types are to be remembered
    - Low risk types 6 and 11 cause benign changes and genital warts, and high risk types 16 and 18 cause precancer and cancer
    - HPV 16 is in 45.3% of HSIL and HPV 18 in 6.9%, and together they are in about 70% of invasive cancers
    - HPV 18 is the type most often tied to cervical adenocarcinoma in situ
- Most infections are transient, with 70% cleared in 6 to 12 months and 90% in 24 months, and cancer takes up to decades
    - LSIL is the productive infection with koilocytes, and HSIL risks 0.5 to 1% progression per year
    - HPV cannot be cultured and has no reliable serology, so diagnosis uses the Pap smear and molecular testing for viral DNA or mRNA
- Vaccines cover 16 and 18 and cannot treat established infection, and vaccinated women still follow screening guidelines
- Immature squamous cells in the cervical transformation zone are most susceptible
    - E6 and E7 proteins, p53, RB, and p21 are the molecular regulators the lecturer links to HPV cancers
- VAIN is tied to HPV and shows p16 block positivity
- In the penis, condyloma acuminatum is HPV 6 and 11 spread by direct contact, and penile intraepithelial neoplasia and invasive squamous carcinoma often involve high-risk types 16 and 18
- Koilocytes on a Pap smear or biopsy point to HPV and LSIL, and the R15 image review calls these low grade
- Patient education covers HPV, genital warts, and the HPV vaccine, and HPV DNA testing is mentioned as guidelines evolve
- R28 teaches persistent high-risk HPV as the cause of nearly all cervical cancers, with about 40 types in the lower genital tract and about 15 oncogenic
    - Type 16 is about 55–60% of cervical cancers and tied to squamous histology, and type 18 is about 10–15% and tied to adenocarcinoma
    - E6 binds p53 for degradation and E7 binds Rb to release E2F, and the virus integrates into host DNA on the way to cancer
    - Gardasil-9 covers 6, 11, 16, 18, 31, 33, 45, 52, and 58, protects over 95% from high-grade dysplasia when given before exposure, and is routine at 11–12 with 2 doses before age 15
    - Vulvar cancer has an HPV-associated pathway through usual-type VIN and an HPV-independent pathway through lichen sclerosis and differentiated VIN
- Details are in [[Repro/Lecture/R9 Reproductive Histology - Detailed Notes|R9]], [[Repro/Lecture/R10 Gyn Pathology I - Detailed Notes|R10]], [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes|R12]], [[R15 GU Pathology I - Detailed Notes|R15]], [[Repro/Lecture/RX Gyn Task Trainers Guide - Detailed Notes|RX]], and [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes|R28]]
- R29 contrasts HPV koilocytic halos with the smaller trichomonas halos, recommends HPV vaccination after an STI, and lists HPV as a bladder cancer risk factor, per [[R29 GU and GI Diseases - Detailed Notes|R29]]
- R31 says HPV plays a role in causing most cervical cancers, which Pap smear screening and the HPV vaccine help prevent, and Gardasil does not protect against every strain, per [[R31 Pathology of the GU System Radiology - Detailed Notes|R31]]

### HIV
- R30 lists HIV among the infections that can cause flushing through the release of inflammatory mediators, with only the common label given
- Details are in [[R30 Mystery Illness - Detailed Notes|R30]]

### BK virus
- BK virus is named as a cause of hemorrhagic cystitis in immunocompromised patients, along with pelvic radiation, in [[R23 Clinical GU II - Detailed Notes|R23]]
- Species-level wording only

### Adenovirus
- Adenovirus infection is named as a cause of hemorrhagic cystitis, alongside cytotoxic drugs
- No species or type is given
- Details are in [[R15 GU Pathology I - Detailed Notes|R15]]

### Foodborne viruses in pregnancy
- [[R33 Nutrition And Pregnancy - Detailed Notes|R33]] names Hep A and norovirus among the foodborne infections to avoid, with no virology taught
    - Both appear on the same raw and undercooked food avoidance list as the bacteria

## Fungi

### *Candida* and yeast
- *Candida* is the cause of vulvovaginal candidiasis, and *Candida albicans*, *Candida glabrata*, and a third species written as duolepsis are named, so species identification helps in recurrent infection
    - Pseudohyphae and yeast forms measure 3 to 7 μm and form shish kebab tangles with squamous cells on Pap smear
    - PAS shows hyphae and yeast in the keratin layer, and superficial microabscesses should prompt a search for organisms
    - Up to 20% of women are asymptomatic carriers
- The task trainer guide teaches yeast vulvovaginitis as a common cause of itching or discharge, contrasted with bacterial vaginosis, and names no genus
- Candidal UTI is missed by antibacterial antibiotics and routine cultures, as taught in [[R23 Clinical GU II - Detailed Notes|R23]]
- *Candida* is also listed among fungal causes of cystitis, and *Candida* balanitis in an elderly man with no other complaints led to a diagnosis of new-onset diabetes
    - The lecturer says shish kebab on a Pap smear must be remembered as *Candida*
- Details are in [[Repro/Lecture/R10 Gyn Pathology I - Detailed Notes|R10]], [[R15 GU Pathology I - Detailed Notes|R15]], and [[Repro/Lecture/RX Gyn Task Trainers Guide - Detailed Notes|RX]]
- R29 lists *Candida* as the yeast cause of vulvovaginitis with a thick white discharge, and *Candida albicans* is unlikely to indicate sexual abuse in a child, per [[R29 GU and GI Diseases - Detailed Notes|R29]]

### *Cryptococcus*
- Named with *Candida* as a fungal cause of cystitis, with genus-level wording only
- Details are in [[R15 GU Pathology I - Detailed Notes|R15]]

## Parasites

### *Trichomonas vaginalis*
- *Trichomonas vaginalis* is a large flagellated ovoid protozoan, often pear shaped and 10 to 25 μm
    - It has a large nucleus in a broad anterior end, four anterior and one posterior flagella, and a short pointed axostyle
    - The signs are a purulent yellow-green discharge and a strawberry cervix, with links to other sexually transmitted diseases and preterm labor
- Wet mount shows rapid motility, Pap smear shows a ghost-like organism with a pale oval nucleus and faint red granules, microscopy has only 60 to 70% sensitivity, and culture is the most sensitive method
- The task trainer guide names the genus only and shows the strawberry cervix
- In the R15 image review neutrophils on a Pap smear should prompt a search for infection, and the organism is hard to spot because it can resemble debris or a stain artifact
    - The scattered red punctate cervical lesions are the gross strawberry correlate
- Details are in [[Repro/Lecture/R10 Gyn Pathology I - Detailed Notes|R10]], [[R15 GU Pathology I - Detailed Notes|R15]], and [[Repro/Lecture/RX Gyn Task Trainers Guide - Detailed Notes|RX]]
- R29 Case 2 is a 9-year-old with frothy greenish malodorous discharge and a strawberry cervix, where the Pap smear shows bluish ghost-like mononuclear organisms over squamous cells without visible flagella
    - Perinuclear halos are much smaller than HPV koilocytic halos, a wet mount shows wobbling and rotating motility, and smear sensitivity is low so culture, rapid antigen test, or PCR is better
    - Treatment is one oral dose of metronidazole with examination and treatment of partners, men can be asymptomatic carriers, and other STIs are sought
    - In a prepubertal child the infection is probable sexual abuse and needs a mandated report to the State Central Registry, per [[R29 GU and GI Diseases - Detailed Notes|R29]]

### *Schistosoma haematobium*
- *Schistosoma haematobium* infection causes cystitis and is a risk factor for urothelial carcinoma and especially for squamous cell carcinoma of the bladder
    - Pure squamous cell carcinoma is more common in the Middle East and along the Nile Valley, where schistosomiasis is common
    - It can also be associated with renal calculi
- Parasite eggs can sometimes be seen embedded in the tissue
- Details are in [[R15 GU Pathology I - Detailed Notes|R15]]
- R29 teaches that schistosomiasis probably explains the higher squamous carcinoma frequency outside the US, with eggs lodging in the bladder wall and chronic inflammation driving squamous change, per [[R29 GU and GI Diseases - Detailed Notes|R29]]

### Toxoplasmosis in the food avoidance list
- [[R33 Nutrition And Pregnancy - Detailed Notes|R33]] names toxoplasmosis among the foodborne infections to avoid and does not name the parasite
    - Rare or undercooked meat and raw foods are the listed sources

## Provenance and maintenance

- The exact rows live in [[Repro/Other/Production/organism-evidence.json|the organism evidence ledger]]
- Each row keeps the genus, species, or common-label scope the source supported, and no species is inferred from a genus or common name
- Bacterial vaginosis is a condition and appears in the Conditions Index as well as here through its flora
