---
title: Cancer
type: condition-comparator
system: Repro
topic: cancer
status: active
cssclasses:
  - study-guide
aliases:
  - "Repro - Reproductive Cancers"
---

# Cancer

[[Repro/Repro Hub|Repro Hub]] · [[Repro/Study Material/Conditions/Comparator/Condition Comparators|Condition Comparators]] · [[Repro/Study Material/Conditions/Conditions Study Review|Conditions Study Review]]

> [!info] Course comparison
> Cervical, uterine, and ovarian pathology is taught in R12, bladder and penile cancers in R15, prostate and testicular cancers in R16, breast cancer in R18, ovarian and endometrial cancer in R27, and cervical, vulvar, and trophoblastic cancer in R28. Later oncology lectures may add more
> - **Solid boxes were taught in the lectures** and a dashed gray box is a condition on another comparator page
> - This is a source-backed study comparison, not clinical guidance

**Bold** marks high-yield points carried over from the detailed notes

## Clue to condition maps

Each map starts from what the patient, smear, or pathology shows and ends at the cancer it points to, and dashed gray boxes are conditions on another comparator page. The tables below keep the details.

### Female genital tract and pregnancy

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Lesion on the vulva?"])
    N1(["Pruritic red or white plaque<br/>in a postmenopausal woman,<br/>pale Paget cells?"])
    N2["Extramammary Paget disease<br/>adenocarcinoma in situ"]
    N3["Paget disease of the nipple<br/>breast map"]
    N4(["Younger, multifocal, HPV<br/>positive?"])
    N5["Classic VIN to vulvar squamous<br/>cell carcinoma"]
    N6["Vulvovaginal Infections and<br/>Lesions page"]
    N7["Differentiated VIN to vulvar<br/>squamous cell carcinoma<br/>older, HPV negative, p53<br/>mutated"]
    N8(["Lesion in the vagina?"])
    N9(["In utero DES exposure?"])
    N10["Clear cell carcinoma of the<br/>vagina"]
    N11["VAIN or vaginal squamous<br/>carcinoma<br/>over 60 or postmenopausal<br/>bleeding, look for a primary<br/>elsewhere"]
    N12(["Cervical screening finding<br/>with persistent high-risk HPV?"])
    N13["Cervical squamous carcinoma<br/>LSIL then HSIL, Pap screening<br/>interrupts progression"]
    N14(["Abnormal uterine bleeding?"])
    N15(["Estrogen drive, atypical<br/>hyperplasia, PTEN?"])
    N16["Type 1 endometrioid carcinoma"]
    N17["Atypical hyperplasia<br/>Uterine and Ovarian Conditions<br/>page"]
    N18["Type 2 serous carcinoma<br/>atrophic endometrium, TP53"]
    N19(["Ovarian mass?"])
    N20(["Bilateral surface nodules?"])
    N21["Metastasis such as Krukenberg"]
    N22["Ovarian carcinoma<br/>surface epithelial, stage III<br/>or IV in 80 percent"]
    N23["Benign ovarian masses<br/>Uterine and Ovarian Conditions<br/>page"]
    N24(["Rising beta hCG after a mole,<br/>hemorrhagic, no villi?"])
    N25["Gestational choriocarcinoma<br/>follows a mole in half of<br/>cases"]
    N26["Gestational Trophoblastic<br/>Disease and Early Pregnancy<br/>page"]
    N27["Cervical adenocarcinoma<br/>adenocarcinoma in situ, high-<br/>risk HPV, most often type 18"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N8
    N1 -->|"yes"| N2
    N1 -->|"no"| N4
    N2 -.-> N3
    N4 -->|"yes"| N5
    N4 -->|"no, older, HPV negative"| N7
    N5 -.-> N6
    N8 -->|"yes"| N9
    N8 -->|"no"| N12
    N9 -->|"yes"| N10
    N9 -->|"no"| N11
    N12 -->|"yes"| N13
    N12 -->|"no"| N14
    N14 -->|"yes"| N15
    N14 -->|"no"| N19
    N15 -->|"yes"| N16
    N15 -->|"no, atrophic<br/>endometrium, TP53"| N18
    N16 -.-> N17
    N19 -->|"yes"| N20
    N19 -->|"no"| N24
    N20 -->|"yes"| N21
    N20 -->|"no"| N22
    N22 -.-> N23
    N24 -->|"yes"| N25
    N24 -->|"no"| N27
    N25 -.-> N26
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N2,N5,N7,N10,N11,N13,N16,N18,N21,N22,N25,N27 warn
    class N3,N6,N17,N23,N26 ext
    class N0,N1,N4,N8,N9,N12,N14,N15,N19,N20,N24 dec
```

*Clue map of gynecologic cancers*

### Urinary tract and male genital cancers

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Painless hematuria, multifocal<br/>and recurrent?"])
    N1["Urothelial carcinoma<br/>over 95 percent of urinary<br/>tract tumors"]
    N2["Hematuria workup<br/>Urinary Tract Infection and<br/>Incontinence page"]
    N3(["Hyperplasia pathway, FGFR3?"])
    N4["Low-grade papillary carcinoma"]
    N5["High-grade carcinoma or flat<br/>CIS<br/>dysplasia pathway, RAS, PI3K,<br/>p53"]
    N6(["Bladder tumor with<br/>schistosomiasis or chronic<br/>inflammation?"])
    N7["Squamous cell carcinoma of the<br/>bladder<br/>pure form 2 to 7 percent"]
    N8(["Bladder adenocarcinoma?"])
    N9(["Where in the bladder?"])
    N10["Intestinal metaplasia origin"]
    N11["Urachal origin"]
    N12["Exstrophy and urachal remnants<br/>Urogenital Malformations page"]
    N13(["Penile lesion with full-<br/>thickness dysplasia?"])
    N14["PeIN, invasive in about 10<br/>percent<br/>HPV 16 and 18, penile squamous<br/>carcinoma"]
    N15(["Prostate finding: peripheral<br/>zone, PSA over 10,<br/>osteoblastic bone metastases?"])
    N16["Prostatic adenocarcinoma"]
    N17["BPH and urinary symptoms<br/>Urinary Tract Infection and<br/>Incontinence page"]
    N18["Low, intermediate, or high<br/>risk by PSA, stage, and<br/>Gleason score"]
    N19(["Painless solid testicular mass<br/>at age 20 to 35?"])
    N20(["Hormones, Reinke crystalloids?"])
    N21["Leydig or Sertoli cell tumor<br/>usually benign"]
    N22["Testicular germ cell tumor<br/>95 percent, seminoma,<br/>embryonal, teratoma, yolk sac,<br/>choriocarcinoma"]
    N23["Painless mass differential:<br/>hydrocele, varicocele<br/>Scrotal and Testicular<br/>Conditions page"]
    N24["Cryptorchid testes in complete<br/>AIS<br/>Disorders of Sex Development<br/>page"]
    N25(["Kidney cancer in a child under<br/>5?"])
    N26["Wilms tumor, WAGR, Denys-Drash<br/>WT1 mutation 11p13"]
    N27["Urogenital Malformations page"]
    N28["Urothelial carcinoma of the<br/>renal pelvis or ureter"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N6
    N1 -.-> N2
    N1 --> N3
    N3 -->|"yes"| N4
    N3 -->|"no, dysplasia pathway"| N5
    N6 -->|"yes"| N7
    N6 -->|"no"| N8
    N8 -->|"yes"| N9
    N8 -->|"no"| N13
    N9 -->|"at the base, cystitis<br/>glandularis"| N10
    N9 -->|"at the dome"| N11
    N11 -.-> N12
    N13 -->|"yes"| N14
    N13 -->|"no"| N15
    N15 -->|"yes"| N16
    N15 -->|"no"| N19
    N16 -.-> N17
    N16 --> N18
    N19 -->|"yes"| N20
    N19 -->|"no"| N25
    N20 -->|"yes"| N21
    N20 -->|"no, 95 percent germ cell"| N22
    N22 -.-> N23
    N22 -.-> N24
    N25 -->|"yes"| N26
    N25 -->|"no"| N28
    N26 -.-> N27
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N18 out
    class N1,N4,N5,N7,N10,N11,N14,N16,N21,N22,N26,N28 warn
    class N2,N12,N17,N23,N24,N27 ext
    class N0,N3,N6,N8,N9,N13,N15,N19,N20,N25 dec
```

*Clue map of urinary and male genital cancers*

### Breast

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Eczema-like nipple crust<br/>resistant to treatment?"])
    N1["Paget disease of the nipple<br/>DCIS up the ducts, HER2<br/>positive"]
    N2["Extramammary Paget disease<br/>vulvar, from skin not ducts"]
    N3(["Red, swollen, hot breast with<br/>peau d'orange?"])
    N4["Inflammatory carcinoma<br/>very poor prognosis, mimics<br/>cellulitis"]
    N5["Mastitis and cellulitis<br/>Skin and Breast Development<br/>page"]
    N6(["Hard spiculated immobile mass<br/>with desmoplasia?"])
    N7["Invasive ductal carcinoma<br/>about 70 percent, hereditary<br/>risk BRCA1 and BRCA2"]
    N8(["Receptor result"])
    N9["Tamoxifen or aromatase<br/>inhibitor"]
    N10["Trastuzumab"]
    N11["Basal-like, pembrolizumab in<br/>R26"]
    N12(["Single-file cells, no mass, no<br/>calcifications?"])
    N13["Invasive lobular carcinoma<br/>5 to 10 percent, may first<br/>appear as an ovarian<br/>metastasis"]
    N14(["Soft lymphoid, comma-shaped<br/>tubules, or mucin islands?"])
    N15(["Special type: what does it<br/>look like?"])
    N16["Medullary carcinoma"]
    N17["Tubular carcinoma"]
    N18["Mucinous carcinoma"]
    N19(["Branching linear<br/>calcifications, cells confined<br/>within the duct?"])
    N20["Ductal carcinoma in situ<br/>direct precursor, comedo<br/>necrosis"]
    N21["Benign mimics: radial scar,<br/>fat necrosis, fibroadenoma<br/>Skin and Breast Development<br/>page"]
    N22(["Incidental small bland cells<br/>filling lobules, bilateral<br/>risk?"])
    N23["Lobular carcinoma in situ<br/>risk marker, 10 times risk"]
    N24["Male breast carcinoma<br/>rare, about 1 percent of the<br/>incidence in women"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N3
    N1 -.-> N2
    N3 -->|"yes"| N4
    N3 -->|"no"| N6
    N4 -.-> N5
    N6 -->|"yes"| N7
    N6 -->|"no"| N12
    N7 --> N8
    N8 -->|"ER positive"| N9
    N8 -->|"HER2 amplified"| N10
    N8 -->|"triple negative"| N11
    N12 -->|"yes"| N13
    N12 -->|"no"| N14
    N13 --> N8
    N14 -->|"yes"| N15
    N14 -->|"no"| N19
    N15 -->|"soft, lymphoid, BRCA1"| N16
    N15 -->|"comma-shaped tubules, no<br/>myoepithelial cells"| N17
    N15 -->|"islands floating in<br/>mucin"| N18
    N16 --> N8
    N17 --> N8
    N18 --> N8
    N19 -->|"yes"| N20
    N19 -->|"no"| N22
    N20 -.-> N21
    N22 -->|"yes"| N23
    N22 -->|"no"| N24
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N9,N10,N11 out
    class N1,N4,N7,N13,N16,N17,N18,N20,N23,N24 warn
    class N2,N5,N21 ext
    class N0,N3,N6,N8,N12,N14,N15,N19,N22 dec
```

*Clue map of breast cancers by pathology and receptor result*

## 2. Cancers already taught

| Cancer | What the lecture teaches | Full comparison | Lecture |
|---|---|---|---|
| **Vulvar squamous cell carcinoma** | About 30 percent HPV related and 70 percent not, arising from classic or differentiated VIN | [[Vulvovaginal Infections and Lesions\|Vulvovaginal Infections and Lesions]] | [[Repro/Lecture/R10 Gyn Pathology I - Detailed Notes\|R10]], [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes\|R28]] |
| **Extramammary Paget disease** | Intraepithelial adenocarcinoma in situ, usually in postmenopausal white women | [[Vulvovaginal Infections and Lesions\|Vulvovaginal Infections and Lesions]] | [[Repro/Lecture/R10 Gyn Pathology I - Detailed Notes\|R10]], [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes\|R28]] |
| **Vaginal squamous cell carcinoma and VAIN** | Rare, mostly older than 60, so look for a primary elsewhere | [[Vulvovaginal Infections and Lesions\|Vulvovaginal Infections and Lesions]] | [[Repro/Lecture/R10 Gyn Pathology I - Detailed Notes\|R10]] |
| **Clear cell carcinoma of the vagina** | Rare tumor tied to in utero DES exposure | [[Vulvovaginal Infections and Lesions\|Vulvovaginal Infections and Lesions]] | [[Repro/Lecture/R10 Gyn Pathology I - Detailed Notes\|R10]] |
| **Gestational trophoblastic neoplasia and choriocarcinoma** | Almost always malignant, following a mole in 50 percent | [[Gestational Trophoblastic Disease and Early Pregnancy\|Gestational Trophoblastic Disease and Early Pregnancy]] | [[Repro/Lecture/R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes\|R11]], [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes\|R28]] |
| **Wilms tumor, WAGR, and Denys–Drash syndrome** | WT1 mutation on 11p13, with kidney cancer in children by age 5 | [[Urogenital Malformations\|Urogenital Malformations]] | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **Cervical squamous carcinoma and CIN** | Persistent high-risk HPV precedes LSIL, HSIL, and invasive cancer, allowing Pap screening to interrupt progression | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12 cervical pathology]] | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]], [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes\|R28]] |
| **Endometrial carcinoma** | Type 1 follows estrogen-driven atypical hyperplasia, whereas type 2 serous carcinoma is TP53 mutated and arises on an atrophic endometrium | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12 endometrial pathology]] | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]], [[Repro/Lecture/R27 Clinical GYN Oncology Part I - Detailed Notes\|R27]] |
| **Ovarian carcinoma** | Surface epithelial tumors dominate malignancy, and 80% of ovarian carcinomas are found at stage III or IV | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12 ovarian pathology]] | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]], [[Repro/Lecture/R27 Clinical GYN Oncology Part I - Detailed Notes\|R27]], [[Repro/Lecture/R29 GU and GI Diseases - Detailed Notes\|R29]] |
| **Testicular tumor risk in complete AIS** | Cryptorchid testes carry seminoma risk, and 33 percent develop malignancies before age 50 | [[Disorders of Sex Development\|Disorders of Sex Development]] | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]], [[Repro/Lecture/R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes\|R11]] |
| **Urothelial carcinoma of the bladder** | Over 95% of urinary tract tumors, with painless hematuria, multifocality, and recurrence, from the hyperplasia or dysplasia pathway | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15 urinary tract tumors]] | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15]], [[Repro/Lecture/R29 GU and GI Diseases - Detailed Notes\|R29]] |
| **Squamous cell carcinoma of the bladder** | Pure form is rare at 2 to 7% and tied to schistosomiasis and chronic inflammation | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15 bladder tumors]] | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15]] |
| **Adenocarcinoma of the bladder** | Linked to intestinal metaplasia, exstrophy, cystitis glandularis at the base, and urachal origin at the dome | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15 bladder tumors]] | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15]] |
| **Penile intraepithelial neoplasia and penile squamous carcinoma** | PeIN is full-thickness dysplasia that becomes invasive in about 10%, with HPV 16 and 18 | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15 penile pathology]] | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15]] |
| **Prostatic adenocarcinoma** | Peripheral zone cancer with a single luminal cell layer, PSA over 10, Gleason grading, and osteoblastic bone metastases | [[Repro/Lecture/R16 GU Pathology II - Detailed Notes\|R16 prostate]] | [[Repro/Lecture/R16 GU Pathology II - Detailed Notes\|R16]], [[Repro/Lecture/R29 GU and GI Diseases - Detailed Notes\|R29]] |
| **Testicular germ cell tumors** | 95% of testicular tumors, malignant after puberty and highly curable, from seminoma to choriocarcinoma | [[Repro/Lecture/R16 GU Pathology II - Detailed Notes\|R16 testis]] | [[Repro/Lecture/R16 GU Pathology II - Detailed Notes\|R16]] |
| **Leydig and Sertoli cell tumors** | Sex cord–stromal tumors that are usually benign, with Leydig tumors making hormones | [[Repro/Lecture/R16 GU Pathology II - Detailed Notes\|R16 testis]] | [[Repro/Lecture/R16 GU Pathology II - Detailed Notes\|R16]] |
| **Breast carcinoma** | Over 95% adenocarcinoma, from DCIS or invasive ductal and lobular types, classified by ER, PR, and HER2 | [[Repro/Study Material/Conditions/Comparator/Reproductive Cancers#7. R18 breast cancers\|R18 breast cancers below]] | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Ductal and lobular carcinoma in situ** | DCIS is the direct precursor with branching linear calcifications, and LCIS is a bilateral risk marker | [[Repro/Study Material/Conditions/Comparator/Reproductive Cancers#7. R18 breast cancers\|R18 breast cancers below]] | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Paget disease of the nipple** | DCIS extending up the ducts into nipple skin, with HER2 staining | [[Repro/Study Material/Conditions/Comparator/Reproductive Cancers#7. R18 breast cancers\|R18 breast cancers below]] | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Prostate cancer risk groups** | Low, intermediate, and high risk by PSA, stage, and Gleason score | [[Repro/Study Material/Conditions/Comparator/Reproductive Cancers#R22 prostate cancer risk groups\|R22 prostate risk groups below]] | [[Repro/Lecture/R22 Clinical GU I - Detailed Notes\|R22]] |
| **Breast cancer screening and treatment** | Mammography, BI-RADS, core biopsy, sentinel node surgery, and adjuvant therapy | [[Repro/Study Material/Conditions/Comparator/Reproductive Cancers#R26 breast cancer screening, staging, and treatment\|R26 breast cancer below]] | [[Repro/Lecture/R26 Clinical Breast Diseases A Surgeon Perspective I - Detailed Notes\|R26]] |
| **Ovarian germ cell and sex cord–stromal tumors** | Marker-defined germ cell tumors (LDH, AFP, hCG) and hormone-producing granulosa and Sertoli-Leydig tumors | [[Repro/Study Material/Conditions/Comparator/Reproductive Cancers#8. R27 ovarian and endometrial cancers\|R27 ovarian tumors below]] | [[Repro/Lecture/R27 Clinical GYN Oncology Part I - Detailed Notes\|R27]] |
| **Hereditary ovarian and endometrial cancer** | BRCA1 and BRCA2 raise ovarian and breast risk and Lynch syndrome raises endometrial and colon risk | [[Repro/Study Material/Conditions/Comparator/Reproductive Cancers#8. R27 ovarian and endometrial cancers\|R27 BRCA and Lynch below]] | [[Repro/Lecture/R27 Clinical GYN Oncology Part I - Detailed Notes\|R27]] |
| **Endometrial intraepithelial neoplasia and uterine carcinosarcoma** | EIN precedes endometrioid cancer and carcinosarcoma is a high-risk biphasic tumor | [[Repro/Study Material/Conditions/Comparator/Reproductive Cancers#8. R27 ovarian and endometrial cancers\|R27 endometrial cancers below]] | [[Repro/Lecture/R27 Clinical GYN Oncology Part I - Detailed Notes\|R27]] |
| **Cervical cancer staging and chemoradiation** | HPV, dysplasia, histology, and stage IIIC1r treated without surgery | [[Repro/Study Material/Conditions/Comparator/Reproductive Cancers#9. R28 cervical, vulvar, and gestational trophoblastic cancers\|R28 cervical cancer below]] | [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes\|R28]] |
| **Vulvar squamous cell carcinoma and Paget disease** | HPV-associated and HPV-independent pathways, groin evaluation, wide local excision | [[Repro/Study Material/Conditions/Comparator/Reproductive Cancers#9. R28 cervical, vulvar, and gestational trophoblastic cancers\|R28 vulvar cancer below]] | [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes\|R28]] |
| **Gestational trophoblastic neoplasia** | GTN clues, mole pathology, and postmolar surveillance | [[Repro/Study Material/Conditions/Comparator/Reproductive Cancers#9. R28 cervical, vulvar, and gestational trophoblastic cancers\|R28 GTN below]] | [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes\|R28]] |
| **Ovarian, prostate, and bladder cancer case review** | Müllerian immunoprofile, BPH versus adenocarcinoma stains, and bladder cancer work-up and treatment | [[Repro/Study Material/Conditions/Comparator/Reproductive Cancers#10. R29 case review of ovarian, prostate, and bladder cancers\|R29 case review below]] | [[Repro/Lecture/R29 GU and GI Diseases - Detailed Notes\|R29]] |

For every mutation, immunostain, serum marker, and virus in one place, see [[Repro/Study Material/Conditions/Comparator/Cancer Molecular Markers Chart|Cancer Molecular Markers Chart]]

*Sources R8 Urogenital reading pp. 264 and 284, R10 RLS pp. 49–56 and 61–63, R11 RLS pp. 22–23 and 40–42, R12 RLS pp. 9–31, 42–53, and 66–68, R15 RLS pp. 21–42 and 48–49, R16 RLS pp. 10–24 and 33–58, R18 RLS pp. 42–72, R27 RLS pp. 8–44, R28 RLS pp. 3–28, and R29 Case packet pp. 2–12*

## 3. R12 cervical, uterine, and ovarian discriminators

| Group | Condition | Distinguishing taught feature | Lecture |
|---|---|---|---|
| Cervix | LSIL or CIN 1 | Productive HPV lesion with koilocytes, usually regresses | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]] |
| Cervix | HSIL or CIN 2–3 | Mitoses extend above the lower third and progression risk is 0.5–1% per year | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]] |
| Cervix | Invasive squamous carcinoma | Hemorrhagic fungating mass on the ectocervix | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]] |
| Uterus | Atypical endometrial hyperplasia | Crowded atypical glands but still with intervening stroma, precursor of type 1 carcinoma | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]] |
| Uterus | Type 1 endometrioid carcinoma | Estrogen-associated, often PTEN altered, and follows atypical hyperplasia | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]] |
| Uterus | Type 2 serous carcinoma | TP53 mutated, aggressive, and associated with an atrophic endometrium | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]] |
| Uterus | Leiomyoma versus leiomyosarcoma | Benign estrogen-sensitive multiple nodules versus a rare solitary hemorrhagic tumor with numerous mitoses | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]] |
| Ovary | Type 1 versus type 2 epithelial carcinoma | Slow benign-to-borderline-to-low-grade progression with KRAS or BRAF versus rapid high-grade disease, often through tubal STIC with p53 mutation | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]] |
| Ovary | Primary mucinous versus metastatic carcinoma | Primary mucinous carcinoma is uncommon, while bilateral surface masses point toward metastasis | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]] |
| Ovary | Krukenberg tumor | Metastatic signet-ring-cell adenocarcinoma, often gastrointestinal | [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]] |

*Sources R12 RLS pp. 21–27, 42–53, 60–68, 78–79, and 108–111, with R12 transcript pp. 4–5, 9–12, 15–18, and 23–24. The R12 note records source conflicts for ovarian classification frequencies*

## 4. R15 bladder and penile cancers, from precursor to cancer

| Cancer | Precursor or origin | Defining feature as taught | Association | Spread or outcome | Lecture |
|---|---|---|---|---|---|
| **Low-grade papillary urothelial carcinoma** | Hyperplasia pathway | Papillary, thick epithelium, mild atypia | FGFR3 amplification in about 80% | Recurrence about 45%, coexistent invasion under 10%, progression 8 to 10% | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15]] |
| **High-grade papillary urothelial carcinoma** | Dysplasia pathway | Marked atypia, mitoses, and necrosis | RAS, PI3-kinase, p53 | Recurrence about 45%, coexistent invasion up to 80%, progression 30%, death 20% | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15]] |
| **Flat urothelial carcinoma in situ** | Dysplasia pathway | No mass, velvety, poorly cohesive cells shed in urine | Smoking, aniline dye, cyclophosphamide are urothelial risk factors | 20 to 80% progress to invasion | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15]] |
| **Invasive urothelial carcinoma** | Through the basement membrane | Tentacular cords and detrusor muscle invasion | Local extension | Staging is the most important prognostic factor | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15]] |
| **Pure squamous cell carcinoma of the bladder** | Chronic inflammation with squamous metaplasia | Keratin pearls and intercellular bridges | *Schistosoma haematobium*, renal calculi | Middle East and Nile Valley, 2 to 7% | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15]] |
| **Bladder adenocarcinoma** | Intestinal metaplasia, cystitis glandularis, or urachus | Glands, mucin pools, and signet ring cells | Exstrophy | Exclude metastasis and direct extension first, pure signet ring is poor | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15]] |
| **Penile squamous carcinoma** | Penile intraepithelial neoplasia | Indurated ulcerated lesion | HPV 16 and 18, poor hygiene | Rare in circumcised men | [[Repro/Lecture/R15 GU Pathology I - Detailed Notes\|R15]] |

![[Repro/Other/Media/Lecture Slides Photos/R15/Classification of Urothelial Lesions - Diagram.webp|620]]

*Lecture Slides Photos, R15 · Classification of urothelial lesions, RLS p. 22*

*Sources R15 RLS pp. 21–32, 38–42, and 48–49, Lecture Slides pp. 22, 27–31, and 49, and transcript pp. 4–9*

## 5. R15 discriminators

| If the question says | Think | Why |
|---|---|---|
| Painless hematuria in an older patient with a bladder tumor | Urothelial carcinoma | It is over 95% of urinary tract tumors and presents without pain |
| Velvety flat mucosa with high-grade cells in urine and no mass | Flat urothelial carcinoma in situ | Cells are poorly cohesive and the basement membrane is intact |
| Papillary tumor with mild atypia that has recurred | Low-grade papillary carcinoma | Recurrence is about 45% with low progression, but an invasive focus can coexist elsewhere |
| Keratin pearls in a bladder tumor | Squamous differentiation, not automatically pure squamous carcinoma | High-grade urothelial carcinoma often shows squamous features |
| Adenocarcinoma at the bladder base | Cystitis glandularis origin | The dome is usually urachal |
| Solitary erythematous plaque on the penile shaft in an uncircumcised man over 40 | Penile intraepithelial neoplasia | Full-thickness dysplasia without invasion that can become squamous carcinoma |

*Sources R15 RLS pp. 21–31, 38–42, and 49, and transcript pp. 3–4 and 6–9*

## 6. R16 prostate and testicular cancers

| Cancer | Origin or precursor | Defining feature as taught | Marker or association | Spread or outcome | Lecture |
|---|---|---|---|---|---|
| **Prostatic adenocarcinoma** | Peripheral zone, PIN in 80% | Single luminal cell layer with no basal cells, Gleason 1 to 5 | p63 and CK903 brown for basal cells, AMACR red for cancer, PSA | Osteoblastic bone metastases, 90% survival for 15 years | [[Repro/Lecture/R16 GU Pathology II - Detailed Notes\|R16]] |
| **Seminoma** | Intratubular germ cell neoplasia | Large round cells, fibrous bands, lymphocytes | OCT3/4 and CD117, CD30 and AFP negative | Radiosensitive, over 95% cured when localized or below the diaphragm | [[Repro/Lecture/R16 GU Pathology II - Detailed Notes\|R16]] |
| **Embryonal carcinoma** | Primitive embryonal cell | Necrotic hemorrhagic tumor with anaplastic cells | CD30, cytokeratin, β-hCG in 60% | Aggressive and often metastatic at diagnosis | [[Repro/Lecture/R16 GU Pathology II - Detailed Notes\|R16]] |
| **Teratoma** | Somatic differentiation | Cartilage, fat, glands, and skin | None taught | Benign in children and malignant after puberty even if mature | [[Repro/Lecture/R16 GU Pathology II - Detailed Notes\|R16]] |
| **Yolk sac tumor** | Extraembryonic differentiation | Schiller-Duval bodies and hyaline globules | AFP | Most common tumor before age 3 with a very good prognosis | [[Repro/Lecture/R16 GU Pathology II - Detailed Notes\|R16]] |
| **Choriocarcinoma** | Extraembryonic differentiation | Strikingly hemorrhagic with syncytiotrophoblasts | β-hCG | Early hematogenous spread, chemosensitive | [[Repro/Lecture/R16 GU Pathology II - Detailed Notes\|R16]] |
| **Leydig cell tumor** | Interstitial cells | Reinke crystalloids and hormonal symptoms | Testosterone | Usually benign | [[Repro/Lecture/R16 GU Pathology II - Detailed Notes\|R16]] |

*Sources R16 RLS pp. 10–24 and 33–58, Lecture Slides pp. 10–24 and 33–58, and transcript pp. 2–12*

### R22 prostate cancer risk groups

| Risk | PSA | Clinical stage | Gleason (grade group) | Treatment |
|---|---|---|---|---|
| **Low** | Under 10 | T1 or T2a | 6 (1) | Active surveillance |
| **Intermediate** | 10 to 20 | T2b or T2c | 7 (2 or 3) | Prostatectomy or radiation |
| **High** | Over 20 | T3 | 8 to 10 (4 or 5) | Multimodal with hormonal therapy |

- All three low-risk criteria must be met, and any one criterion places a cancer in the intermediate or high group
- PSA is prostate specific and not cancer specific, and biopsy confirms the diagnosis

*Sources R22 RLS pp. 29–49, Lecture Slides pp. 29–49, and transcript pp. 7–11*

## 7. R18 breast cancers

| Cancer | Origin or precursor | Defining feature as taught | Marker or association | Spread or outcome | Lecture |
|---|---|---|---|---|---|
| **Ductal carcinoma in situ** | Malignant duct cells inside an intact basement membrane | Solid, cribriform, or comedo pattern, with comedo necrosis calcifying | Branching linear calcifications, tamoxifen lowers ER-positive recurrence | Direct precursor of invasive carcinoma with no metastatic potential | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Lobular carcinoma in situ** | Lobule filled by small bland loosely cohesive cells | Incidental, monomorphic, rarely calcified | Risk marker, tamoxifen chemoprevention | 10 times risk of invasive cancer, bilateral and not at the LCIS site | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Invasive ductal carcinoma** | Ductal epithelium through DCIS | Irregular glands in desmoplastic stroma with no myoepithelial layer | Hard spiculated immobile mass, skin dimpling, nipple retraction | About 70% of breast cancers | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Invasive lobular carcinoma** | Lobular epithelium | Noncohesive single-file cells with no desmoplasia | No calcifications, mammographically occult, loss of E-cadherin | 5 to 10%, 30% multicentric, may first appear as an ovarian metastasis | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Medullary carcinoma** | Not specified | Circumscribed soft tumor, lymphoid infiltrate, anaplastic cells | More common in BRCA1 carriers, under 1% | Favorable prognosis | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Tubular carcinoma** | Not specified | Angulated comma-shaped tubules with no myoepithelial cells, often under 1 cm | Confused with radial scar | Extremely good prognosis | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Mucinous carcinoma** | Not specified | Tumor islands floating in mucin | Older patients, low grade, ER positive | Favorable prognosis | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Inflammatory carcinoma** | Tumor plugging dermal lymphatics | Red swollen hot breast that mimics cellulitis, peau d'orange | Delayed diagnosis from antibiotic treatment | Very poor prognosis | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Paget disease of the nipple** | DCIS tracking up the lactiferous ducts | Eczema-like nipple crust resistant to treatment | HER2 membrane staining | About 50% have an invasive component | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |

| Receptor group | ER, PR, HER2 | Share | Treatment target as taught |
|---|---|---|---|
| **ER-positive** | ER positive, HER2 negative | 50 to 65% | Tamoxifen and raloxifene, and 1 to 5% ER still counts |
| **HER2-positive** | HER2 amplified, ER positive or negative | 10 to 20% | Trastuzumab |
| **Triple negative** | None of the three | 10 to 20% | No receptor target, basal-like with BRCA1 and TP53 changes |

- **Axillary node status is the single most important prognostic factor**, followed by tumor size, grade, and margins
- Risk rises with the lesion from fibrocystic change at 1, to proliferative change at 1.5 to 2, atypia at 4 to 5, and carcinoma in situ at 8 to 10
- Benign mimics of cancer include fat necrosis, duct ectasia, sclerosing adenosis, radial scar, and fibroadenoma

*Sources R18 RLS pp. 42–72, Lecture Slides pp. 42–72, and transcript pp. 8–14*

### R26 breast cancer screening, staging, and treatment

| Item | Point as taught |
|---|---|
| **Stage at diagnosis** | 61% localized, 32% regional, 6% distant, 2% unstaged |
| **Five-year survival** | 98.6% localized, 84.9% regional, 25.9% distant |
| **Screening** | Annual mammography from age 40 in the lecturer's practice, BI-RADS reporting |
| **Biopsy** | Image-guided core needle biopsy, stereotactic for non-palpable lesions |
| **Surgery** | Lumpectomy with sentinel node biopsy and radiation, or mastectomy with reconstruction |
| **Adjuvant** | Chemotherapy by tumor biology, hormonal therapy 5 to 10 years, targeted therapy |

*Sources R26 RLS pp. 30–53 and transcript pp. 10–17*

## 8. R27 ovarian and endometrial cancers

R27 teaches ovarian and endometrial cancer through two cases, Penny and Sally. **Solid boxes were taught in R27**, and dashed gray boxes are conditions on another comparator page

### Ovarian tumors by marker and hormone clue

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Solid ovarian mass,<br/>which marker or hormone clue?"])
    N1(["LDH, young patient"])
    N2["Dysgerminoma<br/>fertility-sparing surgery,<br/>BEP beyond stage IB"]
    N3(["AFP"])
    N4["Yolk sac tumor<br/>Schiller-Duval bodies"]
    N5(["AFP and hCG"])
    N6["Embryonal carcinoma<br/>or polyembryoma<br/>very rare"]
    N7(["hCG"])
    N8["Non-gestational<br/>choriocarcinoma"]
    N9(["Postmenopausal bleeding,<br/>inhibin B, estradiol"])
    N10["Granulosa cell tumor<br/>Call-Exner bodies,<br/>sample the endometrium"]
    N11(["Virilization, testosterone"])
    N12["Sertoli-Leydig cell tumor<br/>DICER1 in about 60 percent"]
    N0 --> N1
    N0 --> N3
    N0 --> N5
    N0 --> N7
    N0 --> N9
    N0 --> N11
    N1 --> N2
    N3 --> N4
    N5 --> N6
    N7 --> N8
    N9 --> N10
    N11 --> N12
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class N0,N1,N3,N5,N7,N9,N11 dec
    class N2,N4,N6,N8,N10,N12 warn
```

*Clue map of non-epithelial ovarian tumors by marker and hormone effect*

### Epithelial ovarian cancer clues

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    E0(["Epithelial ovarian cancer,<br/>about 90 percent of cases"])
    E1(["Bloating, early satiety,<br/>omental caking, CA-125 high?"])
    E2["High-grade serous carcinoma<br/>about 70 percent,<br/>likely from the tube,<br/>STIC precursor"]
    E3(["Endometriotic cyst?"])
    E4["Clear cell or<br/>endometrioid carcinoma<br/>ARID1A loss"]
    E5(["Mucinous mass with<br/>mucin in the peritoneum?"])
    E6["Pseudomyxoma peritonei<br/>look for an appendix primary"]
    E7["Endometriosis<br/>Uterine and Ovarian Conditions<br/>page"]
    E0 --> E1
    E0 --> E3
    E0 --> E5
    E1 --> E2
    E3 --> E4
    E5 --> E6
    E4 -.-> E7
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class E0,E1,E3,E5 dec
    class E2,E4,E6 warn
    class E7 ext
```

*Clue map of epithelial ovarian cancers*

| Tumor | What R27 teaches | Marker or hormone | Treatment as taught |
|---|---|---|---|
| **High-grade serous carcinoma** | About 70 percent of ovarian cancers, likely arises in the fallopian tube, often with a STIC precursor | CA-125, with CA-125 to CEA ratio over 25 favoring ovarian origin | Surgery plus chemotherapy in advanced stage, about 70 percent recur |
| **Clear cell and endometrioid carcinoma** | Raised by endometriosis, arise from endometriomas, ARID1A loss | None taught | None taught |
| **Mucinous carcinoma** | Rare as a primary, pseudomyxoma peritonei usually comes from the appendix | None taught | Evaluate and usually remove the appendix |
| **Dysgerminoma** | Most common malignant germ cell tumor, bilateral in 10–15 percent | **LDH** | Fertility-sparing USO and staging, BEP beyond stage IB |
| **Yolk sac tumor** | Median age about 18, rapid growth, Schiller-Duval bodies | **AFP** | USO, staging, adjuvant BEP |
| **Embryonal carcinoma and choriocarcinoma** | Very rare, choriocarcinoma has syncytio- and cytotrophoblasts | **AFP and hCG**, **hCG** | Surgery plus BEP |
| **Immature teratoma** | Malignant, graded by immature neuroepithelium | Usually none or AFP | Surveillance only for stage I grade 1, otherwise BEP |
| **Granulosa cell tumor** | Estrogenic, postmenopausal bleeding, adult type has FOXL2 | **Inhibin B and estradiol** | Fertility-sparing USO and staging, long-term follow-up |
| **Sertoli-Leydig cell tumor** | Androgenic, virilization, DICER1 in about 60 percent | **Testosterone** | Fertility-sparing USO and staging |

*Sources R27 RLS pp. 8–10, 14–31, Lecture Slides pp. 5–22, and transcript pp. 2–3, 5–9. The lecturer says chemotherapy details and stage-specific dysgerminoma management are not needed*

### BRCA and Lynch compared

| Feature | BRCA1 and BRCA2 | Lynch syndrome |
|---|---|---|
| **Gene function** | Double-strand break repair by homologous recombination | Mismatch repair, MLH1, MSH2, MSH6, PMS2, EPCAM |
| **Main cancers** | Ovarian and breast, plus male breast, pancreatic, prostate, and melanoma with BRCA2 | Endometrial and colon, plus upper GI and urothelial |
| **Ovarian lifetime risk** | BRCA1 about 39–58 percent, BRCA2 about 13–29 percent | About 10–20 percent for MLH1 and MSH2 |
| **Breast cancer** | About 60–70 percent lifetime risk | No clearly increased risk |
| **Prevention as taught** | Risk-reducing BSO at 35 to 40 for BRCA1 and 40 to 45 for BRCA2 | Colonoscopy from 20–25, endometrial biopsy from 30, hysterectomy with or without BSO in the 40s |

*Sources R27 RLS pp. 10–11 and 36–38, Lecture Slides pp. 7–8 and 24–26, and transcript pp. 3–4 and 10–11*

### Endometrial cancer pathways

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    A0(["Unopposed estrogen<br/>obesity, diabetes,<br/>insulin resistance"])
    A1["Hyperplasia without atypia"]
    A2["EIN<br/>atypical hyperplasia,<br/>about 30 percent progress"]
    A3["Endometrioid carcinoma<br/>about 80 percent,<br/>usually low grade"]
    B0(["Atrophic endometrium<br/>or polyp, not estrogen<br/>dependent"])
    B1["High-risk histologies<br/>serous, clear cell,<br/>carcinosarcoma,<br/>undifferentiated"]
    C0["Hysterectomy standard<br/>for EIN after childbearing"]
    A0 --> A1
    A1 --> A2
    A2 --> A3
    A2 --> C0
    B0 --> B1
    A3 ~~~ B0
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class A0,B0 dec
    class A1,A2,A3,B1 warn
    class C0 out
```

*Clue map of estrogen-driven versus high-risk endometrial cancer*

| Feature | Endometrioid carcinoma | High-risk histologies |
|---|---|---|
| **Share** | About 80 percent of uterine cancers | Serous about 10 percent of cases and about 40 percent of deaths |
| **Estrogen** | Associated with unopposed estrogen, arises from hyperplasia or EIN | Not estrogen-dependent, arise in atrophic endometrium or polyps |
| **Grade and prognosis** | Usually low grade, favorable, often surgery alone, 5-year survival about 90 percent | High grade, poor prognosis, chemotherapy almost always needed |
| **Types** | Endometrioid | Serous, clear cell, carcinosarcoma (MMMT), undifferentiated |
| **Molecular class** | POLEmut excellent, MMRd intermediate with immunotherapy, NSMP intermediate, p53abn poor | p53abn poor |

*Sources R27 RLS pp. 36–44, Lecture Slides pp. 24–30, and transcript pp. 10–13*

### Exam discriminators for ovarian and endometrial cancer

| If the question says | Think | Why |
|---|---|---|
| Young patient, solid pelvic mass, high LDH, normal AFP and hCG | **Dysgerminoma** | LDH is the marker and normal AFP and hCG argue against yolk sac tumor and choriocarcinoma |
| Postmenopausal ovarian mass with new bleeding or Call-Exner bodies | **Granulosa cell tumor** | Estrogenic, so sample the endometrium for hyperplasia or carcinoma |
| Ovarian mass with virilization | **Sertoli-Leydig cell tumor** | Androgenic with testosterone and DICER1 |
| Schiller-Duval bodies | **Yolk sac tumor** | AFP-secreting germ cell tumor |
| Mucinous ovarian tumor with mucin throughout the peritoneum | **Pseudomyxoma peritonei, appendix primary** | Primary mucinous ovarian cancers rarely cause it |
| Endometriosis with ovarian cancer | **Clear cell or endometrioid** | Both arise from endometriomas with ARID1A loss |
| Ovarian cancer risk, family history, chromosome 17 or 13 | **BRCA1 or BRCA2** | BRCA1 on 17q and BRCA2 on 13q |
| Endometrial cancer in a younger woman with colon cancer family history | **Lynch syndrome** | Mismatch repair defect with up to 60 percent endometrial risk |
| Postmenopausal bleeding | **Evaluate, about 9 percent endometrial cancer** | Ultrasound or endometrial sampling, amount of bleeding does not predict cancer |
| Complex glands with atypia and prominent nucleoli | **EIN** | About 30 percent progress and about 40 percent have occult carcinoma at hysterectomy |
| Uterine tumor with malignant epithelium and malignant mesenchyme | **Carcinosarcoma** | Biphasic, treated like high-grade endometrial cancer |

*Sources R27 RLS pp. 10–44, Lecture Slides pp. 5–30, and transcript pp. 3–13*

## 9. R28 cervical, vulvar, and gestational trophoblastic cancers

R28 teaches cervical cancer, vulvar cancer, and gestational trophoblastic disease through Rose, Miranda, and Mary. **Solid boxes were taught in R28**, and dashed gray boxes are conditions on another comparator page

### Cervical cancer from HPV to treatment

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    C0(["Persistent high-risk HPV<br/>E6 degrades p53, E7 inactivates Rb"])
    C1["LSIL or CIN 1<br/>basal third, usually regresses"]
    C2["HSIL or CIN 2/3<br/>two-thirds to full thickness,<br/>LEEP or cold-knife cone"]
    C3(["Invasive cancer?"])
    C4["Squamous cell carcinoma<br/>70 to 80 percent, HPV 16"]
    C5["Adenocarcinoma<br/>20 to 25 percent, HPV 18"]
    C6(["Pelvic nodes on PET?"])
    C7["Stage IIIC1r<br/>definitive chemoradiation,<br/>no surgery"]
    C0 --> C1
    C1 --> C2
    C2 --> C3
    C3 --> C4
    C3 --> C5
    C4 --> C6
    C6 --> C7
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class C0,C3,C6 dec
    class C1,C2 out
    class C4,C5,C7 warn
```

*Clue map from HPV infection to cervical cancer treatment*

| Feature | Cervical cancer as taught in R28 |
|---|---|
| **Cause** | Persistent high-risk HPV, with lack of screening the biggest modifiable risk |
| **Histology** | Squamous about 70–80 percent, adenocarcinoma about 20–25 percent, adenosquamous and neuroendocrine rare |
| **Work-up** | Any visible lesion is biopsied, PET for nodes, PD-L1 testing |
| **Treatment** | Stage IIIC1r gets pelvic EBRT with weekly cisplatin plus brachytherapy, with optional immunotherapy |

### Vulvar cancer and gestational trophoblastic disease

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    V0(["Persistent vulvar lesion<br/>not responding to treatment?"])
    V1["Biopsy<br/>squamous cell carcinoma<br/>80 to 90 percent"]
    V2(["HPV related?"])
    V3["Usual-type VIN, p16 positive<br/>basaloid or warty carcinoma"]
    V4["Lichen sclerosus, dVIN, p53<br/>keratinizing carcinoma,<br/>worse prognosis"]
    V5["Radical local excision<br/>groin evaluation by depth<br/>and distance from midline"]
    G0(["hCG high after any<br/>pregnancy, lung metastases?"])
    G1["Gestational trophoblastic<br/>neoplasia<br/>do not biopsy vaginal lesions"]
    V0 --> V1
    V1 --> V2
    V2 -->|"yes"| V3
    V2 -->|"no"| V4
    V3 --> V5
    V4 --> V5
    G0 --> G1
    G1 ~~~ V0
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class V0,V2,G0 dec
    class V1,V3,V4,G1 warn
    class V5 out
```

*Clue map of vulvar cancer pathways and the GTN clue*

| Cancer | What R28 teaches | Spread and treatment as taught |
|---|---|---|
| **Vulvar squamous cell carcinoma** | HPV-associated through usual-type VIN or HPV-independent through dVIN | Drains to inguinal nodes first, radical local excision with groin evaluation by depth |
| **Vulvar Paget disease** | Usually in situ, older postmenopausal White women | Wide local excision, recurrence up to about 60 percent |
| **Complete and partial mole** | 46,XX p57 negative versus triploid p57 positive | Suction D&C and hCG follow-up |
| **Invasive mole, choriocarcinoma, PSTT, ETT** | Malignant GTN, with PSTT and ETT from intermediate trophoblast | Staged by metastasis, detailed scoring beyond the lecture |

*Sources R28 RLS pp. 2–28, Lecture Slides pp. 1–20, and transcript pp. 1–7*

### Exam discriminators for cervical, vulvar, and trophoblastic cancer

| If the question says | Think | Why |
|---|---|---|
| Postcoital bleeding with a visible cervical lesion | **Biopsy for cervical cancer** | A visible lesion needs a biopsy and not just a Pap test |
| E6 binds p53 and E7 binds Rb | **High-risk HPV** | Loss of tumor suppression and unchecked proliferation |
| Acetowhite area or non-staining with iodine | **Dysplasia at colposcopy** | Dense nuclear protein and low glycogen |
| Cervical cancer with pelvic nodes on PET | **Stage IIIC1r, chemoradiation** | Surgery adds toxicity without better outcomes |
| Vulvar lesion after months of steroid with no response | **Biopsy, vulvar squamous cell carcinoma** | Persistent lesions are biopsied |
| Vulvar cancer spreading to pelvic nodes | **Stage IV** | First nodes are inguinal and femoral |
| Pruritic eczematous vulvar plaque in an older postmenopausal White woman | **Vulvar Paget disease** | Wide local excision, high recurrence |
| Diffuse hydropic villi, 46,XX, p57 negative | **Complete mole** | No fetal tissue |
| High hCG months after a term birth with lung metastases | **GTN** | No biopsy of vascular vaginal lesions, no histology needed |

*Sources R28 RLS pp. 3–28, Lecture Slides pp. 2–20, and transcript pp. 1–7*

## 10. R29 case review of ovarian, prostate, and bladder cancers

R29 revisits ovarian, prostate, and bladder cancer through case images and an answer guide. **Solid items were taught in R29**

### Ovarian cancer found in a pleural effusion

| Feature | What R29 teaches |
|---|---|
| **Effusion cytology** | Malignant cells with high N:C ratio, prominent nucleoli, and a papillary cluster, and metastasis is far more common than mesothelioma |
| **Müllerian profile** | **CK7, PAX8, and CA125 positive, with CDX2, TTF1, and calretinin negative** |
| **Mesothelioma clue** | Calretinin positive and long microvilli on electron microscopy |
| **High-grade serous** | Bilateral solid and cystic ovaries, p16 and p53 positive, frequent p53 mutation, most BRCA-associated cases |
| **Low-grade serous** | KRAS, BRAF, or ERBB2 mutated with wild-type p53 |
| **Inheritance** | BRCA (BRCA1 more than BRCA2) is about 90 percent of inherited ovarian cancer, and Lynch gives often non-serous histology |

### BPH compared with prostate adenocarcinoma

| Feature | BPH | Prostatic adenocarcinoma |
|---|---|---|
| **Gland pattern** | Hyperplastic nodules of large, dilated, in-folded glands | Small, crowded, back-to-back glands |
| **Cell layers** | Dual luminal and basal layers | **Single layer with basal cells absent** |
| **Stains** | Basal cytokeratin and p63 outline the glands | **p63 and basal cytokeratin lost, racemase positive** |
| **Zone** | Periurethral and transition zone, sampled by TURP | Most arise in the peripheral zones |

- R29 gives PSA screening in men 55 to 69 as about 1.3 deaths prevented per 1,000 over about 13 years against 20.7–50.4 percent overdiagnosis, and Gleason grade as the favored prognostic factor

### Bladder cancer work-up and treatment

| Step | What R29 teaches |
|---|---|
| **Urine cytology** | Malignant cells shed into urine, good for high grade, misses low grade, and cannot assess invasion |
| **Gold standard** | Cystoscopy with biopsy, which is costly and uncomfortable |
| **Low-risk non-muscle-invasive** | Transurethral resection |
| **High-risk non-muscle-invasive** | Resection then intravesical BCG |
| **Muscle-invasive** | Radical surgery or radiotherapy with chemotherapy, and poor prognosis |
| **Metastatic** | Platinum chemotherapy with checkpoint immunotherapy |

*Sources R29 Case packet pp. 2–12, Follow-up guide pp. 1–13, and Cases deck pp. 3–66*

### Imaging clues for breast, ovarian, testicular, prostate, and cervical cancer

| Cancer | R31 discriminator | Imaging or marker clue |
|---|---|---|
| **DCIS** | About 1 in 5 breast cancers with an intact basement membrane | Clustered calcifications on mammography |
| **Invasive ductal carcinoma** | Up to 80% of breast cancers with basement membrane breached | Spiculated mass with distortion |
| **Epithelial ovarian cancer** | Serous is 75% of epithelial ovarian cancers, mucinous more often under 40 | Omental caking and ascites mean carcinoma |
| **Krukenberg tumor** | Metastatic signet-ring cells, stomach most common primary | Large solid ovarian masses |
| **Seminoma** | Most common testicular cancer at 15 to 35, survival 99% when confined | Homogeneous hypoechoic ovoid mass |
| **Nonseminomatous germ cell tumor** | Usually mixed, survival over 95% | AFP and hCG markers |
| **Prostate cancer** | 70 to 80% arise in the peripheral zone, central zone under 5% but aggressive | Peripheral zone mass on MRI |
| **Cervical cancer** | Stage IIB to IVA gets chemoradiation | Side wall disease causes hydronephrosis |

*Sources R31 RLS pp. 6–8, 18–31, 39, and 42–43, and transcript pp. 2–3, 6–10, and 12–13*

## 11. Waiting for lectures

The R0 orientation names further Step 1 and clerkship targets. R12 has taught cervical, uterine, and ovarian pathology, R15 bladder and penile cancers, R16 prostate and testicular cancers, R17 trophoblastic disease, R18 breast cancer, R27 ovarian and endometrial cancer, and R28 cervical, vulvar, and gestational trophoblastic cancer from the clinical side, and R29 case review of ovarian, prostate, and bladder cancer, but later oncology lectures may add more

## 12. How each cancer will be added

- Each cancer gets one row in a matrix that records its cell of origin, key histologic or imaging clue, risk factors, spread, and any marker or treatment the lecture teaches
- A flowchart will show the pathway from precursor to cancer where the lecture teaches one, as the VIN page does for the vulva
- A comparison table will separate look-alike cancers, and an exam-discriminator row will give the clue for each
- Every value cites its lecture page, and anything the lecture does not teach stays out or is marked as backfill

## Related

- [[Repro/Study Material/Conditions/Comparator/Condition Comparators|Condition Comparators hub]]
- [[Repro/Other/Study Material/Concepts/Urothelial Carcinoma Grade Pathway and Invasion|Urothelial Carcinoma Grade Pathway and Invasion]]
- [[Repro/Other/Study Material/Concepts/Hereditary Gynecologic Cancer BRCA and Lynch|Hereditary Gynecologic Cancer BRCA and Lynch]]
- [[Repro/Other/Study Material/Concepts/Ovarian Tumor Markers and Eponymous Histology|Ovarian Tumor Markers and Eponymous Histology]]
- [[Repro/Other/Study Material/Concepts/Cervical Cancer Staging and Treatment by Extent|Cervical Cancer Staging and Treatment by Extent]]
- [[Repro/Other/Study Material/Concepts/Gestational Trophoblastic Neoplasia Clues and Molar Management|Gestational Trophoblastic Neoplasia Clues and Molar Management]]
- [[Vulvovaginal Infections and Lesions|Vulvovaginal Infections and Lesions]]
- [[Gestational Trophoblastic Disease and Early Pregnancy|Gestational Trophoblastic Disease and Early Pregnancy]]
- [[Repro/Other/Study Material/Topics/Repro - Pathology|Pathology Topic]]
- [[Skin and Breast Development|Skin and Breast Development]]
