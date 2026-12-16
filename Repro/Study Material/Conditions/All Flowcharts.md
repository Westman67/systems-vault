---
title: All Flowcharts
type: flowchart-collection
system: Repro
status: active
cssclasses:
  - renal-guide
---

# All Flowcharts

[[Repro/Repro Hub|Repro Hub]] · [[Repro/Study Material/Conditions/Repro - Condition Comparators|Condition Comparators]] · [[Repro/Study Material/Conditions/Repro - Conditions Index|Conditions Index]]

> [!info] How to use this page
> Every flowchart in the Repro vault is collected here, starting with the condition comparator pages, then the lecture notes, then the drug, hormone, organism, and study guide notes, each with a link back to the note that holds it
> - The clue maps start from a symptom, finding, or characteristic and end at the condition, and a dashed gray box is a condition on another comparator page
> - The remaining diagrams show mechanisms, pathways, or algorithms the lectures taught
> - **Solid boxes and arrows were taught in the lectures**, and these are source-backed study maps, not clinical guidance
> - This page copies the diagrams, so the comparator pages stay the place to edit them


## Menstrual and Endocrine Disorders

[[Repro/Study Material/Conditions/Menstrual and Endocrine Disorders|Open the Menstrual and Endocrine Disorders page]]

### Period and pain complaints

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["No cycle by age 15 or 16?"])
    N1["Primary amenorrhea<br/>R19 workup from the feet up"]
    N2(["Cycle stopped for 3 months, or<br/>6 months after menarche?"])
    N3["Secondary amenorrhea<br/>R19 algorithm"]
    N4(["Cycles more than 35 days<br/>apart?"])
    N5["Oligomenorrhea<br/>same differential as secondary<br/>amenorrhea, also perimenopause"]
    N6["Perimenopause<br/>Neonatal and Menopausal<br/>Conditions page"]
    N7(["Bleeding above 80 ml per<br/>cycle?"])
    N8["Menorrhagia<br/>improper uterine muscle<br/>contraction, surgery or<br/>hormonal contraceptives"]
    N9["Uterine fibroids<br/>Uterine and Ovarian Conditions<br/>page"]
    N10(["Bleeding between periods?"])
    N11["Metrorrhagia"]
    N12(["Cramping during menses?"])
    N13(["Prostaglandins, relieved by an<br/>NSAID?"])
    N14["Primary dysmenorrhea"]
    N15["Secondary dysmenorrhea"]
    N16["Endometriosis<br/>Uterine and Ovarian Conditions<br/>page"]
    N17["Uterine fibroids<br/>Uterine and Ovarian Conditions<br/>page"]
    N18["Pelvic inflammatory disease,<br/>ovarian cysts, or an IUD"]
    N19(["Physical and mood changes in<br/>the last luteal week?"])
    N20["Premenstrual syndrome"]
    N21["Normal absence of cycles<br/>during pregnancy, with<br/>breastfeeding, and after<br/>menopause"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N4
    N4 -->|"yes"| N5
    N4 -->|"no"| N7
    N5 -.-> N6
    N7 -->|"yes"| N8
    N7 -->|"no"| N10
    N8 -.-> N9
    N10 -->|"yes"| N11
    N10 -->|"no"| N12
    N12 -->|"yes"| N13
    N12 -->|"no"| N19
    N13 -->|"yes"| N14
    N13 -->|"no, another cause"| N15
    N15 -.-> N16
    N15 -.-> N17
    N15 -.-> N18
    N19 -->|"yes"| N20
    N19 -->|"no"| N21
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N14,N21 out
    class N1,N3,N5,N8,N11,N15,N20 warn
    class N6,N9,N16,N17,N18 ext
    class N0,N2,N4,N7,N10,N12,N13,N19 dec
```

*Decision tree for menstrual pattern and pain complaints* · Decision tree

### Hormone pattern in missing periods

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["High FSH over 30 with low<br/>estradiol under age 40?"])
    N1["Primary ovarian insufficiency"]
    N2["Turner syndrome mosaic or FMR1<br/>premutation<br/>Disorders of Sex Development<br/>page"]
    N3(["Low LH and low FSH?"])
    N4(["Prolactin high?"])
    N5(["What accompanies the high<br/>prolactin?"])
    N6["Prolactinoma<br/>dopamine agonist"]
    N7["Galactorrhea as bilateral<br/>milky nipple discharge<br/>Skin and Breast Development<br/>page"]
    N8["Hypothyroidism or secondary<br/>hyperthyroidism<br/>TRH raises prolactin, GnRH<br/>falls"]
    N9["Hypothyroidism that mimics<br/>menopause<br/>Neonatal and Menopausal<br/>Conditions page"]
    N10(["Low estradiol with an energy<br/>deficit or stress?"])
    N11["Functional hypothalamic<br/>amenorrhea<br/>suppressed GnRH, watch bone<br/>density"]
    N12["Low FSH points above the ovary<br/>head MRI for a pituitary or<br/>hypothalamic cause such as<br/>Sheehan syndrome"]
    N13(["Bleeds after a progestin<br/>challenge?"])
    N14["PMOS or anovulation<br/>estrogen primed uterus"]
    N15["Endometrial hyperplasia from<br/>unopposed estrogen<br/>Uterine and Ovarian Conditions<br/>page"]
    N16(["No bleed after estrogen and<br/>progestin: what is the<br/>history?"])
    N17["Asherman syndrome<br/>HSG filling defects"]
    N18["Sheehan syndrome<br/>pituitary infarct"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N3
    N1 -.-> N2
    N3 -->|"yes"| N4
    N3 -->|"no"| N13
    N4 -->|"yes"| N5
    N4 -->|"no"| N10
    N5 -->|"galactorrhea, headache,<br/>visual change, prolactin<br/>over 30"| N6
    N5 -->|"no TRH feedback"| N8
    N6 -.-> N7
    N8 -.-> N9
    N10 -->|"yes, low leptin or high<br/>cortisol"| N11
    N10 -->|"no"| N12
    N13 -->|"yes, acne, hirsutism,<br/>high BMI"| N14
    N13 -->|"no"| N16
    N14 -.-> N15
    N16 -->|"after a curettage"| N17
    N16 -->|"after postpartum<br/>hemorrhage with no<br/>lactation"| N18
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N1,N6,N8,N11,N12,N14,N17,N18 warn
    class N2,N7,N9,N15 ext
    class N0,N3,N4,N5,N10,N13,N16 dec
```

*Decision tree from the hormone pattern to the cause of amenorrhea* · Decision tree

### Puberty timing

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Breasts before 8, testes<br/>before 9, or menarche before<br/>10?"])
    N1(["Responds to a continuous GnRH<br/>agonist?"])
    N2["Central precocious puberty<br/>premature HPG activation,<br/>kisspeptin"]
    N3["Peripheral precocious puberty<br/>adrenal or gonadal tumor, GnRH<br/>independent"]
    N4["Androgen or estrogen excess<br/>disorders<br/>Disorders of Sex Development<br/>page"]
    N5(["No breasts by 13, no menses by<br/>15, or no testicular<br/>enlargement by 14?"])
    N6(["High LH and FSH?"])
    N7["Gonadal insufficiency<br/>hypergonadotropic hypogonadism"]
    N8["Turner syndrome or gonadal<br/>dysgenesis<br/>Disorders of Sex Development<br/>page"]
    N9(["Anosmia?"])
    N10["Kallmann syndrome<br/>absent hypothalamic GnRH"]
    N11(["Weight loss, chronic disease,<br/>sport, low LH FSH estradiol?"])
    N12["Functional hypogonadotropic<br/>hypogonadism"]
    N13["Constitutional delay<br/>late bloomer, family history,<br/>delayed bone age"]
    N14(["Irregular periods in the first<br/>2 to 4 years after menarche?"])
    N15["Anovulatory cycles<br/>immature HPG axis, reassure"]
    N16["Normal puberty timing<br/>thelarche mean 11 years (8 to<br/>13.4), testes enlarge mean<br/>11.6 (9 to 14), menarche mean<br/>12.4 (10 to 15)"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N5
    N1 -->|"yes"| N2
    N1 -->|"no, GnRH independent"| N3
    N3 -.-> N4
    N5 -->|"yes"| N6
    N5 -->|"no"| N14
    N6 -->|"yes"| N7
    N6 -->|"no"| N9
    N7 -.-> N8
    N9 -->|"yes"| N10
    N9 -->|"no"| N11
    N11 -->|"yes"| N12
    N11 -->|"no"| N13
    N14 -->|"yes"| N15
    N14 -->|"no"| N16
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N13,N15,N16 out
    class N2,N3,N7,N10,N12 warn
    class N4,N8 ext
    class N0,N1,N5,N6,N9,N11,N14 dec
```

*Clue map of early and late puberty* · Clue map

### R19 amenorrhea workup

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    S1["Secondary amenorrhea<br/>exclude pregnancy"] --> S2["TSH and prolactin"]
    S2 --> S3["Progestin challenge"]
    S3 --> S4["Bleeds<br/>PMOS"]
    S3 --> S5["No bleed<br/>estrogen and progestin"]
    S5 --> S6["No bleed<br/>Asherman syndrome"]
    S5 --> S7["Bleeds<br/>check FSH"]
    S7 --> S8["High FSH<br/>primary ovarian insufficiency"]
    S7 --> S9["Low FSH<br/>head MRI, Sheehan or hypothalamic"]
    classDef step fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef dx fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class S1,S2,S3,S5,S7 step
    class S4,S6,S8,S9 dx
```

*Course study map of the secondary amenorrhea algorithm from R19, with abnormal TSH or prolactin branching to hypothyroidism or prolactinoma earlier in the pathway* · Mechanism or algorithm

### R19 amenorrhea workup

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    P1["Primary amenorrhea<br/>ask about the uterus"] --> P2["Absent uterus<br/>karyotype"]
    P2 --> P3["46,XY<br/>androgen insensitivity"]
    P2 --> P4["46,XX<br/>Müllerian agenesis"]
    P1 --> P5["Uterus present, vagina not patent<br/>hymen, septum, agenesis"]
    P1 --> P6["Uterus and vagina present, no breasts<br/>check FSH"]
    P6 --> P7["FSH over 30<br/>Turner or gonadal failure"]
    P6 --> P8["FSH under 30<br/>hypothalamic dysfunction"]
    P1 --> P9["Uterus, vagina, and breasts all present<br/>very young secondary amenorrhea"]
    classDef step fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef dx fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class P1,P2,P6 step
    class P3,P4,P5,P7,P8,P9 dx
```

*Course study map of the primary amenorrhea algorithm from R19, worked from the feet up* · Mechanism or algorithm

## Vulvovaginal Infections and Lesions

[[Repro/Study Material/Conditions/Vulvovaginal Infections and Lesions|Open the Vulvovaginal Infections and Lesions page]]

### Discharge, itching, or odor

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Lactobacilli, pH below 4.5,<br/>naked nuclei?"])
    N1["Normal flora, not an infection"]
    N2(["Painful vesicles and ulcers?"])
    N3["Genital herpes<br/>HSV-2, Tzanck preparation,<br/>multinucleation, molding,<br/>margination"]
    N4["Dangerous in pregnancy near<br/>term, a TORCH agent"]
    N5(["White curdlike discharge with<br/>intense pruritus?"])
    N6["Vulvovaginal candidiasis<br/>KOH, shish kebab pseudohyphae<br/>on Pap"]
    N7["Diabetes, steroids,<br/>antibiotics, oral<br/>contraceptives predispose"]
    N8(["Gray frothy discharge, fishy<br/>odor, pH above 4.5?"])
    N9["Bacterial vaginosis<br/>clue cells and no<br/>lactobacilli, whiff test with<br/>KOH"]
    N10(["Purulent yellow-green<br/>discharge or strawberry<br/>cervix?"])
    N11["Trichomoniasis<br/>pear-shaped flagellate on wet<br/>mount"]
    N12["Placental infection from<br/>ascending organisms<br/>Gestational Trophoblastic<br/>Disease and Early Pregnancy<br/>page"]
    N13["Cervicitis<br/>profuse bleeding, erythema,<br/>purulent discharge, gonorrhea<br/>or chlamydia"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N5
    N3 -.-> N4
    N5 -->|"yes"| N6
    N5 -->|"no"| N8
    N6 -.-> N7
    N8 -->|"yes"| N9
    N8 -->|"no"| N10
    N10 -->|"yes"| N11
    N10 -->|"no"| N13
    N11 -.-> N12
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N1 out
    class N3,N6,N9,N11,N13 warn
    class N4,N7,N12 ext
    class N0,N2,N5,N8,N10 dec
```

*Decision tree for vulvovaginal infections from discharge and smear findings* · Decision tree

### Vulvar lesions

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["White thinned patches with<br/>pink scar-like dermal<br/>sclerosis?"])
    N1["Lichen sclerosus<br/>not premalignant, slightly<br/>raises cancer risk"]
    N2["Differentiated VIN<br/>HPV-negative, older, p53<br/>mutated"]
    N3(["Leathery scaly plaque with<br/>thick epidermis, no atypia?"])
    N4["Lichen simplex chronicus<br/>squamous hyperplasia"]
    N5["Differentiated VIN<br/>HPV-negative, older, p53<br/>mutated"]
    N6(["Exophytic papillary warts with<br/>koilocytes?"])
    N7(["HPV 6 and 11?"])
    N8["Condyloma acuminatum"]
    N9["Classic VIN and cervical HPV<br/>disease<br/>Cancer page"]
    N10["Condyloma latum<br/>syphilis"]
    N11(["Cystic swelling 3 to 5 cm at<br/>the vestibule?"])
    N12["Bartholin cyst<br/>obstructed duct"]
    N13(["Small sharp nodule on the<br/>interlabial sulcus?"])
    N14["Papillary hidradenoma<br/>benign apocrine tumor"]
    N15(["Pruritic red or white plaque<br/>in a postmenopausal woman with<br/>pale Paget cells?"])
    N16["Extramammary Paget disease<br/>adenocarcinoma in situ"]
    N17["Paget disease of the nipple<br/>Cancer page, from DCIS not<br/>skin"]
    N18["Vulvar neoplasia<br/>VIN and squamous cell<br/>carcinoma, glandular lesions<br/>such as papillary hidradenoma<br/>and Paget disease"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N3
    N1 -.-> N2
    N3 -->|"yes"| N4
    N3 -->|"no"| N6
    N4 -.-> N5
    N6 -->|"yes"| N7
    N6 -->|"no"| N11
    N7 -->|"yes"| N8
    N7 -->|"no, wart-like but<br/>syphilitic"| N10
    N8 -.-> N9
    N11 -->|"yes"| N12
    N11 -->|"no"| N13
    N13 -->|"yes"| N14
    N13 -->|"no"| N15
    N15 -->|"yes"| N16
    N15 -->|"no"| N18
    N16 -.-> N17
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N12,N14 out
    class N1,N4,N8,N10,N16,N18 warn
    class N2,N5,N9,N17 ext
    class N0,N3,N6,N7,N11,N13,N15 dec
```

*Decision tree for benign and premalignant vulvar lesions* · Decision tree

### Vulvar and vaginal neoplasia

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
    N1(["Younger, multifocal, HPV<br/>positive?"])
    N2["Classic VIN<br/>high-risk HPV, usually 16"]
    N3["Vulvar squamous cell carcinoma<br/>about 30 percent HPV related"]
    N4["Pruritus, pain, discharge,<br/>bleeding, exophytic mass"]
    N5(["Older, unifocal, HPV negative,<br/>p53 mutated?"])
    N6["Differentiated VIN<br/>linked to lichen sclerosus or<br/>squamous hyperplasia"]
    N7["Vulvar glandular neoplastic<br/>lesions<br/>papillary hidradenoma, Paget<br/>disease"]
    N8(["In utero DES exposure?"])
    N9["Clear cell carcinoma of the<br/>vagina"]
    N10(["Postmenopausal painless<br/>vaginal bleeding?"])
    N11["Vaginal squamous cell<br/>carcinoma<br/>look for a primary elsewhere"]
    N12(["Vagina, over 60, block<br/>positive p16?"])
    N13["Vaginal intraepithelial<br/>neoplasia"]
    N14["Cervical CIN and carcinoma<br/>Cancer page"]
    N15["Benign vaginal tumors<br/>reproductive-age women,<br/>usually stromal: polyp,<br/>leiomyoma, hemangioma"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N8
    N1 -->|"yes"| N2
    N1 -->|"no"| N5
    N2 --> N3
    N3 --> N4
    N5 -->|"yes"| N6
    N5 -->|"no"| N7
    N6 --> N3
    N8 -->|"yes"| N9
    N8 -->|"no"| N10
    N10 -->|"yes"| N11
    N10 -->|"no"| N12
    N12 -->|"yes"| N13
    N12 -->|"no"| N15
    N13 -.-> N14
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N15 out
    class N2,N3,N6,N7,N9,N11,N13 warn
    class N4,N14 ext
    class N0,N1,N5,N8,N10,N12 dec
```

*Decision tree for vulvar and vaginal neoplasia by HPV status and exposure* · Decision tree

## Uterine and Ovarian Conditions

[[Repro/Study Material/Conditions/Uterine and Ovarian Conditions|Open the Uterine and Ovarian Conditions page]]

### Uterine bleeding, uterine mass, or pelvic pain

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Cyclic pain, dysmenorrhea,<br/>infertility, chocolate cyst?"])
    N1["Endometriosis<br/>glands and stroma outside the<br/>uterus"]
    N2["Secondary dysmenorrhea<br/>Menstrual and Endocrine<br/>Disorders page"]
    N3(["Sponge-like thick wall with<br/>glands deep in muscle?"])
    N4["Adenomyosis"]
    N5(["Multiple firm whorled masses<br/>that shrink after menopause?"])
    N6["Leiomyoma<br/>estrogen and progesterone<br/>sensitive, MED12"]
    N7(["Solitary hemorrhagic mass with<br/>many mitoses?"])
    N8["Leiomyosarcoma<br/>rare, recurs, blood spread"]
    N9(["Prolonged estrogen exposure<br/>with crowded glands?"])
    N10(["Stratification, nucleoli, PTEN<br/>KRAS beta-catenin?"])
    N11["Atypical hyperplasia, EIN<br/>25 to 50 percent cancer risk"]
    N12["Type 1 endometrioid carcinoma<br/>Cancer page"]
    N13["Hyperplasia without atypia<br/>Swiss cheese dilation,<br/>polarized nuclei, 1 to 3<br/>percent cancer risk"]
    N14["Chronic anovulation and PMOS<br/>Menstrual and Endocrine<br/>Disorders page"]
    N15["Endometrial polyp<br/>uterine corpus lesion, a cause<br/>of a single HSG filling defect"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N3
    N1 -.-> N2
    N3 -->|"yes"| N4
    N3 -->|"no"| N5
    N5 -->|"yes"| N6
    N5 -->|"no"| N7
    N7 -->|"yes"| N8
    N7 -->|"no"| N9
    N9 -->|"yes"| N10
    N9 -->|"no"| N15
    N10 -->|"yes"| N11
    N10 -->|"no, polarized nuclei"| N13
    N11 -.-> N12
    N13 -.-> N14
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N1,N4,N6,N8,N11,N13,N15 warn
    class N2,N12,N14 ext
    class N0,N3,N5,N7,N9,N10 dec
```

*Decision tree for uterine and endometrial conditions* · Decision tree

### Ovarian mass

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Surface nodules in both<br/>ovaries?"])
    N1["Metastasis such as Krukenberg<br/>Cancer page"]
    N2(["Virilization with an ovarian<br/>mass?"])
    N3["Sertoli-Leydig cell tumor"]
    N4(["Yellow estrogenic tumor,<br/>inhibin positive?"])
    N5["Thecoma<br/>endometrial hyperplasia in<br/>about 20 percent"]
    N6["Estrogen drive on the<br/>endometrium<br/>hyperplasia map"]
    N7(["Firm white whorled spindle<br/>cell tumor?"])
    N8["Ovarian fibroma<br/>Gorlin and Meigs syndromes"]
    N9(["Hair, teeth, cartilage, and<br/>skin?"])
    N10(["Thyroid tissue with<br/>hyperthyroidism?"])
    N11["Struma ovarii"]
    N12["Hyperthyroidism"]
    N13["Mature cystic teratoma<br/>about 1 percent malignant<br/>change"]
    N14(["Giant multiloculated cyst with<br/>sticky fluid?"])
    N15["Mucinous cystadenoma<br/>largest ovarian tumor"]
    N16(["Thin-walled cyst with<br/>yellowish fluid?"])
    N17["Serous cystadenoma"]
    N18(["Small clear-fluid cyst lined<br/>by granulosa cells?"])
    N19["Follicular or luteal cyst"]
    N20["Ovarian carcinoma or germ cell<br/>tumor<br/>surface epithelial 65 to 70<br/>percent, germ cell 15 to 20<br/>percent"]
    N0 -.->|"yes"| N1
    N0 -->|"no"| N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N4
    N4 -->|"yes"| N5
    N4 -->|"no"| N7
    N5 -.-> N6
    N7 -->|"yes"| N8
    N7 -->|"no"| N9
    N9 -->|"yes"| N10
    N9 -->|"no"| N14
    N10 -->|"yes"| N11
    N10 -->|"no"| N13
    N11 -.-> N12
    N14 -->|"yes"| N15
    N14 -->|"no"| N16
    N16 -->|"yes"| N17
    N16 -->|"no"| N18
    N18 -->|"yes"| N19
    N18 -->|"no"| N20
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N13,N15,N17,N19 out
    class N3,N5,N8,N11,N20 warn
    class N1,N6,N12 ext
    class N0,N2,N4,N7,N9,N10,N14,N16,N18 dec
```

*Decision tree for benign ovarian masses and their look-alikes* · Decision tree

## Gestational Trophoblastic Disease and Early Pregnancy

[[Repro/Study Material/Conditions/Gestational Trophoblastic Disease and Early Pregnancy|Open the Gestational Trophoblastic Disease and Early Pregnancy page]]

### Molar pregnancy and trophoblastic disease

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Snowstorm ultrasound with<br/>hyperemesis?"])
    N1(["Diploid, entirely paternal, no<br/>fetal tissue?"])
    N2["Complete hydatidiform mole<br/>diploid, entirely paternal, no<br/>fetal tissue, 15 to 20 percent<br/>risk of GTN"]
    N3["Testicular germ cell tumors<br/>Cancer page"]
    N4(["Beta hCG rising after<br/>evacuation: what does the<br/>tissue show?"])
    N5["Invasive mole<br/>responds to chemotherapy"]
    N6["Gestational choriocarcinoma<br/>follows a mole in half of<br/>cases"]
    N7["Nongestational choriocarcinoma<br/>of testis or ovary<br/>Cancer page"]
    N8["PSTT or ETT"]
    N9["Mole only, no GTN"]
    N10["Partial hydatidiform mole<br/>triploid 69, fetal parts<br/>possible"]
    N11["Tubal ectopic pregnancy<br/>pain and bleeding with<br/>amenorrhea and a positive test"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N11
    N1 -->|"yes"| N2
    N1 -->|"no, triploid 69"| N10
    N2 -.-> N3
    N2 --> N4
    N4 -->|"villi in the myometrium"| N5
    N4 -->|"hemorrhagic, no villi,<br/>hCG and keratin positive"| N6
    N4 -->|"intermediate trophoblast<br/>tumors"| N8
    N4 -->|"hCG falls"| N9
    N6 -.-> N7
    N10 --> N4
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N9 out
    class N2,N5,N6,N8,N10,N11 warn
    class N3,N7 ext
    class N0,N1,N4 dec
```

*Decision tree from a high beta hCG to the mole and neoplasia types* · Decision tree

### Pregnancy complications

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Pain and bleeding with<br/>amenorrhea, positive test,<br/>prior PID?"])
    N1["Tubal ectopic pregnancy<br/>over 95 percent in the tube,<br/>rupture at 7 to 8 weeks,<br/>methotrexate if not excised"]
    N2["Pelvic inflammatory disease<br/>Vulvovaginal and urogenital<br/>infections"]
    N3(["Retained placenta with<br/>postpartum hemorrhage and a<br/>cesarean scar?"])
    N4["Placenta accreta spectrum<br/>accreta, increta, percreta,<br/>possible hysterectomy"]
    N5["Placental abruption and<br/>hemorrhage<br/>Hypertensive Disorders of<br/>Pregnancy page"]
    N6(["Repeated loss at 8 to 10<br/>weeks?"])
    N7["Septate uterus<br/>resect the septum"]
    N8(["Late or low hCG, low<br/>progesterone?"])
    N9["Early miscarriage"]
    N10(["Insulin resistance in<br/>pregnancy?"])
    N11["hPL diabetogenic effect"]
    N12(["Over-exhaling, low PCO2?"])
    N13["Respiratory alkalosis<br/>progesterone raises CO2<br/>sensitivity"]
    N14(["Hypertension after 20 weeks<br/>with proteinuria?"])
    N15["Hypertensive Disorders of<br/>Pregnancy page"]
    N16["Normal maternal adaptation<br/>weight gain of about 25 to 30<br/>pounds"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N3
    N1 -.-> N2
    N3 -->|"yes"| N4
    N3 -->|"no"| N6
    N4 -.-> N5
    N6 -->|"yes"| N7
    N6 -->|"no"| N8
    N8 -->|"yes"| N9
    N8 -->|"no"| N10
    N10 -->|"yes"| N11
    N10 -->|"no"| N12
    N12 -->|"yes"| N13
    N12 -->|"no"| N14
    N14 -.->|"yes"| N15
    N14 -->|"no"| N16
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N11,N13,N16 out
    class N1,N4,N7,N9 warn
    class N2,N5,N15 ext
    class N0,N3,N6,N8,N10,N12,N14 dec
```

*Clue map of early and late pregnancy complications* · Clue map

## Hypertensive Disorders of Pregnancy

[[Repro/Study Material/Conditions/Hypertensive Disorders of Pregnancy|Open the Hypertensive Disorders of Pregnancy page]]

### Type of hypertension

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    Q(["Blood pressure 140/90 or more in<br/>pregnancy"])
    Q --> A(["Present before pregnancy or before<br/>20 weeks?"])
    A -->|"yes"| C["Chronic hypertension<br/>labetalol, extended-release<br/>nifedipine, or methyldopa"]
    A -->|"no, new after 20 weeks"| B(["Proteinuria or new organ findings?"])
    B -->|"no"| G["Gestational hypertension<br/>monitor, may progress to preeclampsia"]
    B -->|"yes"| E["Preeclampsia"]
    C -->|"new proteinuria or organ<br/>findings"| SP["Chronic hypertension with<br/>superimposed preeclampsia"]
    E --> S(["Severe features?"])
    SP --> S
    S -->|"no"| NS["Without severe features<br/>outpatient monitoring, delivery at<br/>37 weeks"]
    S -->|"BP 160/110, platelets<br/>under 100,000, AST ALT<br/>twice normal, creatinine<br/>over 1.1, pulmonary<br/>edema, headache or<br/>visual change"| SV["With severe features<br/>delivery, magnesium, IV<br/>antihypertensives"]
    SV --> X(["Seizure?"])
    X -->|"yes"| EC["Eclampsia<br/>magnesium first, then delivery"]
    SV --> H(["Hemolysis, LDH 600 or more, high<br/>liver enzymes, low platelets?"])
    H -->|"yes"| HE["HELLP syndrome"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class Q,A,B,S,X,H dec
    class G,NS out
    class C,E,SP,SV,EC,HE warn
```

*Decision tree for hypertension in pregnancy by timing, proteinuria, severe features, seizure, and HELLP* · Decision tree

### Organ findings

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Headache, visual change,<br/>hyperreflexia?"])
    N1["Cerebral edema and seizure<br/>risk<br/>PRES on imaging"]
    N2(["Seizure occurs?"])
    N3["Eclampsia"]
    N4["Stroke<br/>64 percent of preeclampsia<br/>deaths"]
    N5(["Epigastric or right upper<br/>quadrant pain with high AST<br/>and ALT?"])
    N6["Liver involvement<br/>HELLP or hepatic failure"]
    N7(["Platelets under 100,000 and<br/>hemolysis?"])
    N8["Thrombocytopenia and<br/>microangiopathic hemolytic<br/>anemia"]
    N9(["Dyspnea with crackles or low<br/>oxygen?"])
    N10["Pulmonary edema<br/>capillary leak and low oncotic<br/>pressure"]
    N11(["Rising creatinine and<br/>proteinuria?"])
    N12["Glomerular endotheliosis<br/>oliguria and acute tubular<br/>necrosis"]
    N13(["Abdominal pain with vaginal<br/>bleeding or poor fetal growth?"])
    N14["Placental abruption, growth<br/>restriction, oligohydramnios"]
    N15["Severe features: delivery,<br/>magnesium, IV<br/>antihypertensives"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N5
    N1 --> N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N5
    N3 -.-> N4
    N3 --> N5
    N5 -->|"yes"| N6
    N5 -->|"no"| N7
    N6 --> N7
    N7 -->|"yes"| N8
    N7 -->|"no"| N9
    N8 --> N9
    N9 -->|"yes"| N10
    N9 -->|"no"| N11
    N10 --> N11
    N11 -->|"yes"| N12
    N11 -->|"no"| N13
    N12 --> N13
    N13 -->|"yes"| N14
    N13 -->|"no"| N15
    N14 --> N15
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N1,N3,N6,N8,N10,N12,N14,N15 warn
    class N4 ext
    class N0,N2,N5,N7,N9,N11,N13 dec
```

*Clue map of preeclampsia organ findings to their complication* · Clue map

### Severe hypertension and seizure

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    Q(["Severe BP 160/110 or more<br/>persisting 15 minutes"])
    Q --> A(["IV access?"])
    A -->|"yes"| L["IV labetalol 20, 40, 80 mg or IV<br/>hydralazine 5 to 10 mg"]
    A -->|"no"| N["Oral nifedipine 10, 20, 40 mg"]
    Q --> M["Magnesium sulfate 4 to 6 g then 1<br/>to 2 g per hour"]
    M --> T(["Reflexes lost, respiratory rate low?"])
    T -->|"yes"| CG["Magnesium toxicity<br/>stop infusion, IV calcium gluconate"]
    Q --> S(["Seizure?"])
    S -->|"yes"| E["Eclampsia algorithm<br/>left lateral, airway, magnesium<br/>load, second 2 g if recurrent"]
    E --> R(["Seizure after the second load?"])
    R -->|"yes"| BZ["Benzodiazepine or phenytoin"]
    E -.-> UT["Pitocin induction after stabilization"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class Q,A,T,S,R dec
    class L,N,M,UT out
    class CG,E,BZ warn
```

*Action map for severe hypertension, magnesium toxicity, and eclampsia* · Decision tree

## Neonatal and Menopausal Conditions

[[Repro/Study Material/Conditions/Neonatal and Menopausal Conditions|Open the Neonatal and Menopausal Conditions page]]

### Newborn findings

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Premature infant with alveolar<br/>collapse?"])
    N1["Neonatal respiratory distress<br/>syndrome<br/>surfactant deficiency"]
    N2(["Aortic blood flowing into the<br/>pulmonary artery?"])
    N3["Patent ductus arteriosus<br/>pulmonary hypertension, right<br/>heart failure"]
    N4(["Chronic opening between the<br/>atria?"])
    N5["Patent foramen ovale<br/>right heart failure first"]
    N6(["Toxins bypassing the liver<br/>after birth?"])
    N7["Patent ductus venosus<br/>intrahepatic portosystemic<br/>shunt"]
    N8(["Yellow baby?"])
    N9(["Mild unconjugated, resolves in<br/>a week?"])
    N10["Physiologic jaundice<br/>short red cell life, low<br/>UGT1A1"]
    N11["Pathological jaundice<br/>hemolysis, ineffective<br/>erythropoiesis, enzyme<br/>mutation"]
    N12["Hemolysis and enzyme defects"]
    N13["Kernicterus<br/>unconjugated bilirubin in the<br/>brain"]
    N14["Normal newborn<br/>APGAR score 7 to 10 at 1 and 5<br/>minutes"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N4
    N4 -->|"yes"| N5
    N4 -->|"no"| N6
    N6 -->|"yes"| N7
    N6 -->|"no"| N8
    N8 -->|"yes"| N9
    N8 -->|"no"| N14
    N9 -->|"yes"| N10
    N9 -->|"no, persistent or severe"| N11
    N11 -.-> N12
    N11 --> N13
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N10,N14 out
    class N1,N3,N5,N7,N11,N13 warn
    class N12 ext
    class N0,N2,N4,N6,N8,N9 dec
```

*Decision tree for newborn respiratory, shunt, and jaundice findings* · Decision tree

### Midlife symptoms

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Hot flashes with a narrowed<br/>thermoneutral zone?"])
    N1["Menopausal vasomotor symptoms<br/>neurokinin B"]
    N2["Primary ovarian insufficiency<br/>under age 40<br/>Menstrual and Endocrine<br/>Disorders page"]
    N3(["Vaginal thinning, shortening,<br/>loss of elasticity?"])
    N4["Vaginal atrophy"]
    N5(["Bone resorption exceeds<br/>formation?"])
    N6["Osteoporosis"]
    N7["Aromatase inhibitors worsen<br/>bone loss, SERMs and<br/>raloxifene help"]
    N8(["Fatigue and cold intolerance,<br/>with high TSH and low T4?"])
    N9["Hypothyroidism<br/>Hashimoto thyroiditis if<br/>antibodies are present, breast<br/>tenderness and hot flashes are<br/>generally absent"]
    N10["Estrogen effects on the CNS<br/>fine motor skills, memory,<br/>verbal fluency, mood, more<br/>apparent with aging"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N3
    N1 -.-> N2
    N3 -->|"yes"| N4
    N3 -->|"no"| N5
    N5 -->|"yes"| N6
    N5 -->|"no"| N8
    N6 -.-> N7
    N8 -->|"yes"| N9
    N8 -->|"no"| N10
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N1,N4,N6,N9,N10 warn
    class N2,N7 ext
    class N0,N3,N5,N8 dec
```

*Decision tree separating menopause from thyroid disease* · Decision tree

## Scrotal and Testicular Conditions

[[Repro/Study Material/Conditions/Scrotal and Testicular Conditions|Open the Scrotal and Testicular Conditions page]]

### Acute scrotal pain

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Older diabetic or obese man<br/>with perineal pain, bullae,<br/>crepitus?"])
    N1["Fournier gangrene<br/>necrotizing fasciitis,<br/>immediate debridement"]
    N2(["Fever, bacteriuria, scrotal<br/>erythema, reactive hydrocele?"])
    N3(["Under 35?"])
    N4["Epididymo-orchitis<br/>gonorrhea or chlamydia"]
    N5["Antibiotics, NSAIDs, scrotal<br/>elevation"]
    N6["Epididymo-orchitis<br/>E. coli, Pseudomonas, Proteus<br/>from a UTI"]
    N7["Urinary tract infection<br/>Urinary Tract Infection and<br/>Incontinence page"]
    N8(["Sudden severe pain, nausea and<br/>vomiting, negative cremasteric<br/>reflex, absent Doppler flow?"])
    N9(["Neonate?"])
    N10["Extravaginal torsion<br/>tunica vaginalis not yet<br/>adhered, very poor outcome"]
    N11["Emergency detorsion and<br/>orchidopexy<br/>testis survives only about 4<br/>to 6 hours"]
    N12["Intravaginal torsion<br/>bell clapper deformity, the<br/>most common type, age 12 to 14"]
    N13["Painless scrotal conditions<br/>hydrocele, varicocele,<br/>testicular tumor"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N8
    N3 -->|"yes"| N4
    N3 -->|"no, over 35, BPH,<br/>stricture, or catheter"| N6
    N4 --> N5
    N6 -.-> N7
    N6 --> N5
    N8 -->|"yes"| N9
    N8 -->|"no"| N13
    N9 -->|"yes"| N10
    N9 -->|"no, age 12 to 14"| N12
    N10 --> N11
    N12 --> N11
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N5,N11 out
    class N1,N4,N6,N10,N12,N13 warn
    class N7 ext
    class N0,N2,N3,N8,N9 dec
```

*Decision tree for acute scrotal pain, from the finding to the condition and the next step* · Decision tree

### Painless scrotal mass

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Starts in the groin, grows on<br/>standing or straining, reduces<br/>lying down?"])
    N1["Inguinal hernia<br/>processus vaginalis stayed<br/>open, the most common scrotal<br/>mass"]
    N2(["Confined to the scrotum,<br/>transilluminates, black fluid<br/>rim on ultrasound?"])
    N3(["Fluid connects to the abdomen?"])
    N4["Communicating hydrocele<br/>patent processus"]
    N5["Noncommunicating hydrocele<br/>observe unless symptomatic"]
    N6(["Bag of worms, dull ache easing<br/>supine, mostly left side?"])
    N7["Varicocele<br/>left gonadal vein enters the<br/>renal vein"]
    N8["Most common correctable cause<br/>of male infertility"]
    N9(["Solid mass on sonogram at age<br/>20 to 35?"])
    N10["Testicular tumor<br/>radical orchiectomy first"]
    N11["Testicular germ cell tumor<br/>Cancer page"]
    N12(["Tubule with markedly few germ<br/>cells on biopsy?"])
    N13["Testicular atrophy"]
    N14["Acute painful scrotum<br/>epididymo-orchitis, torsion,<br/>Fournier gangrene"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N6
    N3 -->|"yes"| N4
    N3 -->|"no"| N5
    N6 -->|"yes"| N7
    N6 -->|"no"| N9
    N7 --> N8
    N9 -->|"yes"| N10
    N9 -->|"no"| N12
    N10 -.-> N11
    N12 -->|"yes"| N13
    N12 -->|"no"| N14
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N5 out
    class N1,N4,N7,N10,N13,N14 warn
    class N8,N11 ext
    class N0,N2,N3,N6,N9,N12 dec
```

*Decision tree for a painless scrotal mass, from the examination clue to the condition* · Decision tree

### Testis missing from the scrotum

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Female phenotype with<br/>undescended testes?"])
    N1["Complete androgen<br/>insensitivity<br/>Disorders of Sex Development<br/>page"]
    N2["Testicular germ cell tumor<br/>Cancer page"]
    N3(["Low androgen production or a<br/>DHT defect?"])
    N4["Cryptorchidism<br/>under 1 percent of infants, do<br/>not treat before age 1"]
    N5["No mature spermatozoa"]
    N6["3 to 5 percent have renal<br/>anomalies"]
    N7["3 to 5 times higher germ cell<br/>tumor risk<br/>Testicular germ cell tumor,<br/>Cancer page"]
    N8["Descent complications<br/>patent processus vaginalis<br/>gives inguinal hernia or<br/>hydrocele"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N3
    N1 -.-> N2
    N3 -->|"yes"| N4
    N3 -->|"no"| N8
    N4 -.-> N5
    N4 -.-> N6
    N4 -.-> N7
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N1,N4,N8 warn
    class N2,N5,N6,N7 ext
    class N0,N3 dec
```

*Decision tree for an undescended testis and its links to other pages* · Decision tree

## Urinary Tract Infection and Incontinence

[[Repro/Study Material/Conditions/Urinary Tract Infection and Incontinence|Open the Urinary Tract Infection and Incontinence page]]

### Urinary infection clues

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Catheter in place over 48<br/>hours?"])
    N1["Catheter-associated UTI<br/>biofilm, remove the catheter"]
    N2(["Dysuria, frequency, urgency,<br/>suprapubic pain with bacteria<br/>in the urine?"])
    N3(["UTI symptoms plus flank pain<br/>and fever?"])
    N4(["Stone or other blockage on<br/>imaging?"])
    N5["Obstructive pyelonephritis<br/>emergency stent or nephrostomy<br/>plus antibiotics"]
    N6["Kidney stones<br/>R24 prevention drugs"]
    N7["Pyelonephritis<br/>7 to 14 days"]
    N8(["Pregnancy, male, or<br/>immunocompromised?"])
    N9["Complicated UTI<br/>IV ceftriaxone or<br/>ciprofloxacin, 7 to 14 days"]
    N10["Benign prostatic hyperplasia<br/>stasis in men, R22"]
    N11["Epididymo-orchitis<br/>Scrotal and Testicular<br/>Conditions page"]
    N12(["2 in 6 months or 3 in a year?"])
    N13["Recurrent UTI"]
    N14(["Same organism despite<br/>treatment?"])
    N15["Unresolved UTI<br/>look for a stone, stasis, or<br/>anomaly"]
    N16["Uncomplicated UTI<br/>mostly uropathogenic E. coli,<br/>S. saprophyticus in a young<br/>woman"]
    N17(["Bacteria on culture but no<br/>symptoms?"])
    N18["Asymptomatic bacteriuria<br/>treat only in pregnancy or<br/>before GU instrumentation"]
    N19(["White cells in urine and a<br/>negative culture?"])
    N20["Sterile pyuria<br/>exam code for tuberculosis"]
    N21["Tuberculosis<br/>named in the sterile pyuria<br/>teaching"]
    N22["Hematuria<br/>gross or microscopic, risk<br/>stratified workup"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N17
    N3 -->|"yes"| N4
    N3 -->|"no"| N8
    N4 -->|"yes"| N5
    N4 -->|"no"| N7
    N5 -.-> N6
    N8 -->|"yes"| N9
    N8 -->|"no"| N12
    N9 -.-> N10
    N9 -.-> N11
    N12 -->|"yes"| N13
    N12 -->|"no"| N14
    N14 -->|"yes"| N15
    N14 -->|"no"| N16
    N17 -->|"yes"| N18
    N17 -->|"no"| N19
    N19 -->|"yes"| N20
    N19 -->|"no"| N22
    N20 -.-> N21
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N16,N18 out
    class N1,N5,N7,N9,N13,N15,N20,N22 warn
    class N6,N10,N11,N21 ext
    class N0,N2,N3,N4,N8,N12,N14,N17,N19 dec
```

*Decision tree for urinary infection by symptoms, culture, catheter, and flank findings* · Decision tree

### Urine leakage

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Leaks with cough, laugh,<br/>lifting, or exercise?"])
    N1["Stress incontinence<br/>weak outlet support, failure<br/>to store"]
    N2(["Man after radical<br/>prostatectomy or TURP?"])
    N3["Male stress incontinence<br/>sphincter damage, artificial<br/>sphincter or sling"]
    N4["Female stress incontinence<br/>parity, weight, vaginal<br/>deliveries, pelvic floor<br/>therapy, sling about 90<br/>percent cure"]
    N5(["Sudden compelling urge with<br/>frequency and nocturia?"])
    N6["Urge incontinence<br/>detrusor overactivity,<br/>overactive bladder"]
    N7["Antimuscarinic or beta-3<br/>agonist, then Botox or<br/>neuromodulation"]
    N8(["Dribbling, palpable bladder,<br/>weak stream?"])
    N9["Overflow incontinence<br/>failure to empty"]
    N10(["Cause of the retention?"])
    N11["Benign prostatic hyperplasia<br/>R22"]
    N12["Drug-induced retention<br/>stop the drug"]
    N13["Neurogenic or atonic bladder<br/>catheterization, no effective<br/>drug"]
    N14(["Knows the need to void but<br/>cannot reach the toilet?"])
    N15["Functional incontinence<br/>dementia, poor mobility"]
    N16["No incontinence<br/>normal continence"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N5
    N1 --> N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N4
    N5 -->|"yes"| N6
    N5 -->|"no"| N8
    N6 --> N7
    N8 -->|"yes"| N9
    N8 -->|"no"| N14
    N9 --> N10
    N10 -->|"enlarged prostate"| N11
    N10 -->|"anticholinergic or<br/>Sudafed"| N12
    N10 -->|"cord injury or atonic<br/>bladder"| N13
    N14 -->|"yes"| N15
    N14 -->|"no"| N16
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N7,N16 out
    class N1,N3,N4,N6,N9,N11,N12,N13,N15 warn
    class N0,N2,N5,N8,N10,N14 dec
```

*Decision tree for urinary incontinence from the leakage pattern to the type* · Decision tree

### Hematuria and priapism

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Erection lasting over 4 hours?"])
    N1(["Painful, soft glans, hypoxic<br/>gas?"])
    N2["Ischemic priapism<br/>emergency, aspirate then<br/>phenylephrine, shunt"]
    N3["Sickle cell disease, leukemia,<br/>PDE5 inhibitor, cocaine, cord<br/>injury"]
    N4["High-flow priapism<br/>traumatic arterial fistula,<br/>partly erect, painless, no<br/>hypoxia"]
    N5(["Visible blood?"])
    N6["Gross hematuria<br/>frank blood may need the<br/>operating room"]
    N7(["Cause"])
    N8["Hemorrhagic cystitis"]
    N9["Look for bladder or kidney<br/>cancer"]
    N10["Urothelial carcinoma<br/>Cancer page"]
    N11(["3 red cells per high-power<br/>field?"])
    N12["Microscopic hematuria<br/>risk stratify by age, smoking,<br/>degree, exposures"]
    N13(["Risk group"])
    N14["Repeat urinalysis in 6 months"]
    N15["Cystoscopy and renal<br/>ultrasound"]
    N16["Cystoscopy and CT urogram"]
    N17["No hematuria<br/>fewer than 3 red cells per<br/>high-power field"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N5
    N1 -->|"yes"| N2
    N1 -->|"no, partly erect and<br/>painless"| N4
    N2 -.-> N3
    N5 -->|"yes"| N6
    N5 -->|"no"| N11
    N6 --> N7
    N7 -->|"radiation or BK virus"| N8
    N7 -->|"stone, BPH, trauma,<br/>neoplasm"| N9
    N9 -.-> N10
    N11 -->|"yes"| N12
    N11 -->|"no"| N17
    N12 --> N13
    N13 -->|"low"| N14
    N13 -->|"intermediate"| N15
    N13 -->|"high"| N16
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N14,N17 out
    class N2,N4,N6,N8,N9,N12,N15,N16 warn
    class N3,N10 ext
    class N0,N1,N5,N7,N11,N13 dec
```

*Decision tree for hematuria and priapism* · Decision tree

## Urogenital Malformations

[[Repro/Study Material/Conditions/Urogenital Malformations|Open the Urogenital Malformations page]]

### Kidney, bladder, and urethra

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Anuria, oligohydramnios,<br/>hypoplastic lungs, flat face?"])
    N1["Bilateral renal agenesis<br/>Potter sequence"]
    N2(["Infant renal failure with<br/>cysts from collecting ducts?"])
    N3["ARPKD<br/>ADPKD cysts arise along the<br/>whole nephron and fail later"]
    N4(["Kidney cancer in a child under<br/>5 with aniridia or genital<br/>anomalies?"])
    N5["Wilms tumor, WAGR, Denys-Drash<br/>WT1 mutation on 11p13"]
    N6["Cancer page"]
    N7(["Kidney in an abnormal<br/>position?"])
    N8(["Where is it?"])
    N9["Pelvic kidney"]
    N10["Horseshoe kidney<br/>inferior mesenteric artery<br/>blocks ascent"]
    N11(["Urine leaking from the<br/>umbilicus?"])
    N12["Urachal fistula<br/>persistent allantois"]
    N13["Adenocarcinoma of the bladder<br/>dome<br/>Cancer page"]
    N14(["Exposed bladder mucosa with<br/>epispadias?"])
    N15["Exstrophy of the bladder<br/>plus imperforate anus is<br/>exstrophy of the cloaca"]
    N16["Adenocarcinoma of the bladder<br/>dome<br/>Cancer page"]
    N17(["Urethral opening in an<br/>abnormal position?"])
    N18(["Where is the opening?"])
    N19["Hypospadias<br/>urethral folds did not fuse"]
    N20["Androgen defects such as<br/>5-alpha reductase deficiency<br/>Disorders of Sex Development<br/>page"]
    N21["Epispadias"]
    N22(["Swollen retracted foreskin<br/>that constricts?"])
    N23["Paraphimosis<br/>can cause ischemia"]
    N24(["Bladder wall pouch in an older<br/>man with outlet obstruction?"])
    N25["Acquired bladder diverticulum"]
    N26["Benign prostatic hyperplasia<br/>and UTI<br/>Urinary Tract Infection and<br/>Incontinence page"]
    N27["Duplicated ureter<br/>early splitting of the<br/>ureteric bud"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N4
    N4 -->|"yes"| N5
    N4 -->|"no"| N7
    N5 -.-> N6
    N7 -->|"yes"| N8
    N7 -->|"no"| N11
    N8 -->|"near the common iliac<br/>artery"| N9
    N8 -->|"fused lower poles at the<br/>lower lumbar level"| N10
    N11 -->|"yes"| N12
    N11 -->|"no"| N14
    N12 -.-> N13
    N14 -->|"yes"| N15
    N14 -->|"no"| N17
    N15 -.-> N16
    N17 -->|"yes"| N18
    N17 -->|"no"| N22
    N18 -->|"ventral"| N19
    N18 -->|"dorsal"| N21
    N19 -.-> N20
    N22 -->|"yes"| N23
    N22 -->|"no"| N24
    N24 -->|"yes"| N25
    N24 -->|"no"| N27
    N25 -.-> N26
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N1,N3,N5,N9,N10,N12,N15,N19,N21,N23,N25,N27 warn
    class N6,N13,N16,N20,N26 ext
    class N0,N2,N4,N7,N8,N11,N14,N17,N18,N22,N24 dec
```

*Decision tree for urinary tract malformations* · Decision tree

### Uterus and vagina

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Primary amenorrhea with cyclic<br/>cramps?"])
    N1(["What does the hymen look like?"])
    N2["Imperforate hymen<br/>hematocolpos"]
    N3["Primary amenorrhea algorithm<br/>Menstrual and Endocrine<br/>Disorders page"]
    N4["Transverse vaginal septum"]
    N5["Primary amenorrhea algorithm<br/>Menstrual and Endocrine<br/>Disorders page"]
    N6(["46,XX with normal breasts,<br/>vaginal dimple, no uterus?"])
    N7["Müllerian agenesis<br/>ovaries work"]
    N8["Complete androgen<br/>insensitivity<br/>also has no uterus but is<br/>46,XY<br/>Disorders of Sex Development<br/>page"]
    N9(["Two horns and two cervices?"])
    N10["Uterine didelphys<br/>ducts never fused"]
    N11(["Heart-shaped uterus with<br/>preterm labor, one cervix?"])
    N12["Bicornuate uterus"]
    N13["Preterm labor"]
    N14(["Recurrent first trimester<br/>loss?"])
    N15["Septate uterus<br/>resect the septum"]
    N16["Early miscarriage<br/>Gestational Trophoblastic<br/>Disease and Early Pregnancy<br/>page"]
    N17["Unicornuate or aplastic uterus<br/>formation of one duct only,<br/>usually not a problem"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N6
    N1 -->|"bulging blue membrane"| N2
    N1 -->|"normal hymen, no bulge<br/>with Valsalva"| N4
    N2 -.-> N3
    N4 -.-> N5
    N6 -->|"yes"| N7
    N6 -->|"no"| N9
    N7 -.-> N8
    N9 -->|"yes"| N10
    N9 -->|"no"| N11
    N11 -->|"yes"| N12
    N11 -->|"no"| N14
    N12 -.-> N13
    N14 -->|"yes"| N15
    N14 -->|"no"| N17
    N15 -.-> N16
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N2,N4,N7,N10,N12,N15,N17 warn
    class N3,N5,N8,N13,N16 ext
    class N0,N1,N6,N9,N11,N14 dec
```

*Clue map of Müllerian duct malformations* · Clue map

### Kidney formation errors

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    W1["WT1 mutation on 11p13"] --> W2["Wilms tumor<br/>kidney cancer in children by age 5"]
    W1 --> W3["With PAX6 microdeletion<br/>WAGR syndrome"]
    W1 --> W4["Denys–Drash syndrome<br/>renal failure, ambiguous<br/>genitalia, Wilms tumor"]
    G1["Mutations that alter GDNF signaling<br/>SALL1, PAX2, EYA1"] --> G2["Renal hypoplasia or agenesis"]
    B1["Ureteric bud fails to branch"] --> B2["Multicystic dysplastic kidney<br/>nephrons do not develop,<br/>collecting ducts never form"]
    B2 --> G2
    G2 --> P1["Bilateral agenesis gives Potter sequence"]
    P1 --> P2["Anuria, oligohydramnios,<br/>hypoplastic lungs,<br/>flattened face, club feet"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class W1,G1,B1 proc
    class W2,W3,W4,G2,B2 warn
    class P1,P2 warn
```

*Course study map of the gene and signaling errors in kidney development* · Mechanism or algorithm

### Kidney and ureter position and number

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    K["Kidney ascends from the pelvis<br/>through the arterial fork of the<br/>umbilical arteries"] --> N["Normal position"]
    K -->|"fails to pass the fork"| PK["Pelvic kidney<br/>stays near the common iliac artery"]
    K -->|"pushed together, lower<br/>poles fuse"| HK["Horseshoe kidney<br/>1 in 600, ascent stopped by the<br/>inferior mesenteric artery"]
    HK --> HK2["Ureters leave the anterior surface<br/>and pass ventral to the isthmus"]
    U["Early splitting of the ureteric bud"] --> D1["Partial or complete double ureter"]
    D1 --> D2["Rarely one ureter is ectopic<br/>enters the vagina, urethra, or vestibule"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class K,U proc
    class N out
    class PK,HK,HK2,D1,D2 warn
```

*Course study map of kidney ascent errors and ureter duplication* · Mechanism or algorithm

### Bladder, urachus, and urethral opening

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    Q{"Where is the defect?"}
    Q -->|"umbilicus"| U{"What persists?"}
    U -->|"whole lumen, urine drains"| UF["Urachal fistula"]
    U -->|"a local area"| UC["Urachal cyst"]
    U -->|"upper lumen"| US["Urachal sinus"]
    Q -->|"ventral abdominal wall"| E{"Anus and genital swellings also<br/>abnormal?"}
    E -->|"no"| BE["Exstrophy of the bladder<br/>epispadias constant"]
    E -->|"yes"| CE["Exstrophy of the cloaca<br/>imperforate anus"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class Q,U,E dec
    class UF,UC,US,BE,CE out
```

*Course study map of the urachal and exstrophy defects* · Mechanism or algorithm

### Bladder, urachus, and urethral opening

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    P{"Penile urethral opening or size"}
    P -->|"ventral opening"| HY["Hypospadias<br/>incomplete fusion of urethral folds"]
    P -->|"dorsal opening"| EP["Epispadias<br/>rare, with bladder exstrophy"]
    P -->|"opening normal, length<br/>2.5 SD below the mean"| MP["Micropenis<br/>too little androgen stimulation"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class P dec
    class HY,EP,MP out
```

*Course study map of the penile urethral defects* · Mechanism or algorithm

### Müllerian duct anomalies

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    S1["Step 1<br/>paired Müllerian duct formation"] -->|"one duct fails"| A1["Aplastic or unicornuate uterus<br/>one horn, usually not a problem"]
    S2["Step 2<br/>fusion of the ducts"] -->|"no fusion at all"| A2["Uterine didelphys<br/>two horns, two cervices, very rare"]
    S2 -->|"incomplete fusion"| A3["Bicornuate uterus<br/>heart shaped, two horns, one<br/>cervix, very common"]
    S3["Step 3<br/>resorption of the septum"] -->|"none or incomplete"| A4["Septate uterus<br/>complete or partial"]
    A2 --> V["Vaginal septum in up to 70 percent<br/>can tear at first intercourse"]
    A3 --> B["Preterm labor risk, nothing to<br/>treat surgically"]
    A4 --> M["Multiple first trimester miscarriages<br/>septum can be resected"]
    X["Arcuate uterus<br/>small dimple at the top"] --> XN["Normal variant, not a concern"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class S1,S2,S3 proc
    class A1,A2,A3,A4 warn
    class V,B,M,XN out
    class X proc
```

*Course study map of the three steps of Müllerian development and their failures* · Mechanism or algorithm

## Disorders of Sex Development

[[Repro/Study Material/Conditions/Disorders of Sex Development|Open the Disorders of Sex Development page]]

### Phenotype, karyotype, and hormone clues

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["46,XY with testes?"])
    N1(["Phenotype and hormones?"])
    N2["Complete androgen<br/>insensitivity<br/>androgen receptor fails, AMH<br/>still removes the Müllerian<br/>duct"]
    N3["Cryptorchidism and testicular<br/>tumor risk<br/>Scrotal and Testicular<br/>Conditions and Cancer pages"]
    N4["Isolated AMH deficiency"]
    N5["5-alpha reductase deficiency"]
    N6["Swyer syndrome"]
    N7(["46,XX with virilized<br/>genitalia?"])
    N8(["What accumulates?"])
    N9["CAH from 21-hydroxylase<br/>deficiency<br/>alternative pathway makes DHT"]
    N10["Müllerian agenesis also has no<br/>uterus but is 46,XX<br/>Urogenital Malformations page"]
    N11["P450 oxidoreductase deficiency"]
    N12(["XX female with no puberty and<br/>normal anatomy?"])
    N13["17-alpha-hydroxylase<br/>deficiency<br/>no sex steroids from adrenals<br/>or ovaries"]
    N14(["Ovarian and testicular tissue,<br/>always ambiguous genitalia?"])
    N15["Ovotesticular DSD<br/>46,XX in 70 percent"]
    N16(["47,XXY, small testes?"])
    N17["Klinefelter syndrome"]
    N18["Male breast carcinoma and<br/>gynecomastia risk<br/>Skin and Breast Development<br/>and Cancer pages"]
    N19(["45,X, webbed neck, short<br/>stature, no breasts, high FSH?"])
    N20["Turner syndrome<br/>streak gonads, cardiac and<br/>renal anomalies"]
    N21["Primary ovarian insufficiency<br/>Menstrual and Endocrine<br/>Disorders page"]
    N22["Kallmann syndrome<br/>isolated GnRH deficiency with<br/>anosmia, X-linked recessive"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N7
    N1 -->|"no uterus, blind vaginal<br/>pouch, normal breasts,<br/>scant pubic hair, high<br/>testosterone"| N2
    N1 -->|"uterus and tubes present"| N4
    N1 -->|"underdeveloped external<br/>genitalia, testosterone<br/>cannot become DHT"| N5
    N1 -->|"phenotypic female, no<br/>menses, SRY mutated"| N6
    N2 -.-> N3
    N7 -->|"yes"| N8
    N7 -->|"no"| N12
    N8 -->|"17OHP"| N9
    N8 -->|"46,XY undermasculinized<br/>in the same condition"| N11
    N9 -.-> N10
    N12 -->|"yes"| N13
    N12 -->|"no"| N14
    N14 -->|"yes"| N15
    N14 -->|"no"| N16
    N16 -->|"yes"| N17
    N16 -->|"no"| N19
    N17 -.-> N18
    N19 -->|"yes"| N20
    N19 -->|"no"| N22
    N20 -.-> N21
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N2,N4,N5,N6,N9,N11,N13,N15,N17,N20,N22 warn
    class N3,N10,N18,N21 ext
    class N0,N1,N7,N8,N12,N14,N16,N19 dec
```

*Clue map of disorders of sex development* · Clue map

### Where the pathway breaks

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    XY["XY with SRY<br/>testis forms"] --> SE["Sertoli cells make AMH"]
    XY --> LE["Leydig cells make testosterone"]
    SE --> MR["Müllerian duct regresses<br/>no uterus or tubes"]
    LE --> WD["Wolffian duct develops<br/>male internal tract"]
    LE --> DH["5α-reductase makes DHT"]
    DH --> EX["Male external genitalia and prostate"]
    XX["XX with no SRY"] --> OVA["Ovary<br/>no AMH and no testosterone"]
    OVA --> FEM["Female tract and external genitalia"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class XY,SE,LE,DH,XX,OVA proc
    class MR,WD,EX,FEM out
```

*Course study map of the normal XY and XX pathways* · Mechanism or algorithm

### Where the pathway breaks

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    F1["Isolated AMH deficiency"] --> O1["Müllerian remnants persist<br/>uterus and tubes with normal male<br/>genitalia"]
    F2["Androgen insensitivity<br/>receptor or response defect"] --> O2["Testis androgens cannot induce<br/>male genitalia<br/>AMH still works, so no uterus or tubes"]
    O1 ~~~ F3
    O2 ~~~ F4
    F3["5α-reductase deficiency<br/>no DHT"] --> O3["External genitalia underdeveloped<br/>male with hypospadias or female<br/>with clitoromegaly"]
    F4["Excess androgen exposure in an XX fetus<br/>CAH or PORD"] --> O4["Virilized external genitalia<br/>46,XX DSD"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class F1,F2,F3,F4 warn
    class O1,O2,O3,O4 warn
```

*Course study map of where each disorder breaks the pathway* · Mechanism or algorithm

## Skin and Breast Development

[[Repro/Study Material/Conditions/Skin and Breast Development|Open the Skin and Breast Development page]]

### Skin, hair, and pigment

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Newborn with massive keratin<br/>thickening and fissures?"])
    N1["Harlequin ichthyosis"]
    N2(["White forelock, heterochromia<br/>irides, deafness?"])
    N3["Waardenburg syndrome<br/>neural crest defect"]
    N4(["Patchy absence of hair and<br/>skin pigment?"])
    N5["Piebaldism"]
    N6(["Globally reduced pigment in<br/>skin, hair, and eyes?"])
    N7["Albinism"]
    N8(["Patchy pigment loss with<br/>thyroid disease?"])
    N9["Vitiligo<br/>autoimmune loss of melanocytes"]
    N10["Hypothyroidism<br/>Neonatal and Menopausal<br/>Conditions page"]
    N11(["Excess hair over the lower<br/>lumbar spine?"])
    N12["Hypertrichosis<br/>may cover spina bifida occulta"]
    N13(["No hair with abnormal teeth<br/>and nails?"])
    N14["Atrichia"]
    N15["Normal skin, hair, and pigment"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N4
    N4 -->|"yes"| N5
    N4 -->|"no"| N6
    N6 -->|"yes"| N7
    N6 -->|"no"| N8
    N8 -->|"yes"| N9
    N8 -->|"no"| N11
    N9 -.-> N10
    N11 -->|"yes"| N12
    N11 -->|"no"| N13
    N13 -->|"yes"| N14
    N13 -->|"no"| N15
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N15 out
    class N1,N3,N5,N7,N9,N12,N14 warn
    class N10 ext
    class N0,N2,N4,N6,N8,N11,N13 dec
```

*Decision tree for pigment, keratin, and hair disorders* · Decision tree

### Breast findings

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Male breast enlargement?"])
    N1["Gynecomastia<br/>puberty, drugs, cirrhosis"]
    N2["Klinefelter syndrome<br/>Disorders of Sex Development<br/>page"]
    N3(["Red tender lactating breast?"])
    N4["Mastitis or abscess<br/>S. aureus, keep emptying the<br/>breast"]
    N5(["Diffusely red, swollen, hot<br/>breast?"])
    N6["Inflammatory carcinoma<br/>mimics cellulitis, Cancer page"]
    N7(["Eczema-like nipple that<br/>resists treatment?"])
    N8["Paget disease of the nipple<br/>Cancer page"]
    N9(["Nipple discharge?"])
    N10(["What kind of discharge?"])
    N11["Intraductal papilloma"]
    N12["Lactation or prolactinoma<br/>headache, amenorrhea,<br/>infertility"]
    N13["Prolactinoma<br/>Menstrual and Endocrine<br/>Disorders page"]
    N14["Duct ectasia"]
    N15(["Mass?"])
    N16(["What does the mass look like?"])
    N17["Fibroadenoma"]
    N18(["Rapid growth?"])
    N19["Giant fibroadenoma or<br/>phyllodes tumor"]
    N20["Typical fibroadenoma<br/>intralobular stroma tumor,<br/>benign"]
    N21["Radial scar<br/>excise to exclude carcinoma"]
    N22["Fat necrosis"]
    N23["Atypical ductal hyperplasia<br/>4 to 5 times risk"]
    N24["Carcinoma in situ and breast<br/>cancer<br/>Cancer page"]
    N25(["Nipple abnormality or extra<br/>breast tissue?"])
    N26(["What is abnormal?"])
    N27["Polythelia"]
    N28["Polymastia<br/>mammary line remnant"]
    N29["Inverted nipple"]
    N30["Fibrocystic change<br/>very common, 30 to 35 percent<br/>of women aged 20 to 45, no<br/>added cancer risk"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N3
    N1 -.-> N2
    N3 -->|"yes"| N4
    N3 -->|"no"| N5
    N5 -.->|"yes"| N6
    N5 -->|"no"| N7
    N7 -.->|"yes"| N8
    N7 -->|"no"| N9
    N9 -->|"yes"| N10
    N9 -->|"no"| N15
    N10 -->|"spontaneous, unilateral,<br/>bloody, one duct"| N11
    N10 -->|"bilateral milky"| N12
    N10 -->|"thick white, painless<br/>subareolar mass near age<br/>50"| N14
    N12 -.-> N13
    N15 -->|"yes"| N16
    N15 -->|"no"| N25
    N16 -->|"mobile round mass under<br/>30, biphasic"| N17
    N16 -->|"stellate with central<br/>sclerosis"| N21
    N16 -->|"hard mass after trauma<br/>or surgery"| N22
    N16 -->|"monomorphic punched-out<br/>lumens"| N23
    N17 --> N18
    N18 -->|"yes"| N19
    N18 -->|"no"| N20
    N23 -.-> N24
    N25 -->|"yes"| N26
    N25 -->|"no"| N30
    N26 -->|"accessory nipple, often<br/>axillary"| N27
    N26 -->|"complete extra breast"| N28
    N26 -->|"nipple pit fails to<br/>evert"| N29
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N30 out
    class N1,N4,N11,N12,N14,N17,N19,N20,N21,N22,N23,N27,N28,N29 warn
    class N2,N6,N8,N13,N24 ext
    class N0,N3,N5,N7,N9,N10,N15,N16,N18,N25,N26 dec
```

*Clue map of breast findings from nipple to mass to inflammation* · Clue map

### Mammary line anomalies

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    M["Mammary line<br/>most of it disappears, a small<br/>thoracic part persists"] --> N["Normal breast<br/>16 to 24 sprouts canalize into<br/>lactiferous ducts"]
    M -->|"fragments persist"| P1["Polythelia<br/>accessory nipples, usually axillary"]
    M -->|"a remnant develops fully"| P2["Polymastia<br/>a complete breast"]
    N -->|"epithelial pit fails to evert"| I["Inverted nipple<br/>ducts still open into the pit"]
    N --> NP["Pit becomes the nipple shortly<br/>after birth<br/>alveoli form at puberty under<br/>estrogen and progesterone"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class M proc
    class N,NP out
    class P1,P2,I warn
```

*Course study map of the mammary line and its anomalies* · Mechanism or algorithm

## Cancer

[[Repro/Study Material/Conditions/Cancer|Open the Cancer page]]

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

*Decision tree for gynecologic cancers* · Decision tree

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

*Decision tree for urinary and male genital cancers* · Decision tree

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

*Clue map of breast cancers by pathology and receptor result* · Clue map

## Which comparator page answers the question

[[Repro/Study Material/Conditions/Repro - Condition Comparators|Open the Condition Comparators hub]]

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart LR
    Q{"What is the question about?"}
    Q -->|"function, infection,<br/>pregnancy, or aging"| A{"Which part?"}
    Q -->|"structure, development,<br/>or anatomy"| B{"Which part?"}
    A -->|"periods, puberty, feedback"| P1["Menstrual and Endocrine Disorders"]
    A -->|"discharge, vulvar or<br/>vaginal lesion"| P2["Vulvovaginal Infections and Lesions"]
    A -->|"mole, hCG, pregnancy loss"| P6["Gestational Trophoblastic Disease<br/>and Early Pregnancy"]
    A -->|"newborn or menopause"| P7["Neonatal and Menopausal Conditions"]
    A -->|"high blood pressure in<br/>pregnancy, seizure"| P11["Hypertensive Disorders of Pregnancy"]
    A -->|"urine infection,<br/>leakage, retention"| P12["Urinary Tract Infection and Incontinence"]
    A -->|"tumor or cancer"| P9["Cancer"]
    A -->|"hyperplasia, fibroid,<br/>cyst, benign ovarian<br/>tumor"| P10["Uterine and Ovarian Conditions"]
    B -->|"ambiguous genitalia,<br/>karyotype, hormone<br/>defect"| P3["Disorders of Sex Development"]
    B -->|"kidney, bladder,<br/>urethra, uterus anomaly"| P4["Urogenital Malformations"]
    B -->|"scrotal pain, swelling,<br/>undescended testis"| P5["Scrotal and Testicular Conditions"]
    B -->|"pigment, hair, nipple"| P8["Skin and Breast Development"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class Q,A,B dec
    class P1,P2,P3,P4,P5,P6,P7,P8,P9,P10,P11,P12 out
```

*Course study map that routes a question to its comparison page*

## Lecture notes

Diagrams from the canonical detailed lecture notes, in lecture order.

### R1 Female Physiology

[[Repro/Lecture/R1 Female Physiology - Detailed Notes|Open the note]]

#### Onset of puberty

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    K["Kisspeptin neurons<br/>influenced by estrogen and leptin"] --> H["Hypothalamic GnRH neurons<br/>pulsatile GnRH"]
    H --> P["Anterior-pituitary gonadotrophs"]
    P --> F["FSH"]
    P --> L["LH"]
    F --> G["Granulosa cells<br/>estradiol, inhibin, activin"]
    L --> T["Theca cells<br/>androgen supply"]
    T --> G
    G -. "estrogen and progestins usually suppress LH and FSH output" .-> H
    G -. "inhibin suppresses FSH" .-> P
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class K,H,P,F,L proc
    class G,T out
```

*Course study map of the axis and its usual feedback, with the preovulatory exception covered below*

#### Follicular phase through ovulation and the corpus luteum

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["FSH recruits follicles<br/>granulosa estradiol, inhibin, activin"] --> B["Falling FSH<br/>most follicles undergo atresia"]
    B --> C["One dominant follicle<br/>sustains estradiol"]
    C --> D["Rising estradiol<br/>positive pituitary feedback"]
    D --> E["LH surge"]
    E --> F["Ovulation<br/>about 36 hours later"]
    F --> G["Corpus luteum<br/>progesterone and estrogen"]
    G --> Q{"Pregnancy?"}
    Q -- "no" --> R["Luteal regression<br/>hormones fall, next cycle"]
    Q -- "early pregnancy" --> S["Luteal activity continues"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C,D,E,F,G proc
    class Q dec
    class R,S out
```

*Course study map of the ovarian cycle as taught*

#### Cell roles

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    C["Cholesterol<br/>taken up by theca cells"] --> T["Theca cells<br/>17α-hydroxylase and 17,20-desmolase<br/>LH-responsive androgens"]
    T --> G["Granulosa cells<br/>aromatase<br/>FSH and LH responsive"]
    G --> E["Estradiol and estrone"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class C,T,G proc
    class E out
```

*Course study map of the two-cell model for follicular estrogen*

### R2 Male Physiology

[[Repro/Lecture/R2 Male Physiology - Detailed Notes|Open the note]]

#### Spermatogenesis

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Spermatogonium<br/>diploid, 46 chromosomes"] -->|"mitosis expands diploid cells"| B["Primary spermatocyte<br/>diploid"]
    B -->|"meiosis I"| C["Secondary spermatocyte<br/>haploid, 23 chromosomes"]
    C -->|"meiosis II"| D["Spermatid<br/>haploid"]
    D -->|"spermiogenesis<br/>no additional cell division"| E["Spermatozoon"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C,D proc
    class E out
```

*Course study map of the taught spermatogenesis sequence*

#### Erectile tissue and the nitric oxide pathway

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Parasympathetic cavernous nerve<br/>releases nitric oxide"] --> B["Guanylyl cyclase activation"]
    B --> C["cGMP increases"]
    C --> D["Smooth-muscle calcium falls"]
    D --> E["Vasodilation and cavernous filling"]
    E --> F["Reduced venous outflow"]
    X["Phosphodiesterase inhibition"] -. "prolongs cGMP action" .-> C
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C,D,X proc
    class E,F out
```

*Course study map of the nitric oxide pathway as taught*

#### Pathway and potency

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    CH["Cholesterol"] --> PR["Progesterone"]
    PR -->|"17α-hydroxylase and 17,20-lyase<br/>CYP17-associated"| AN["Androstenedione<br/>weak androgen"]
    AN -->|"17β-hydroxysteroid<br/>dehydrogenase"| TE["Testosterone"]
    TE -->|"aromatase"| ES["Estradiol"]
    TE -->|"5α-reductase"| DH["DHT<br/>about three times as potent"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class CH,PR,AN,TE proc
    class ES,DH out
```

*Course study map of androgen synthesis and metabolism as taught*

#### GnRH pulses and feedback

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    H["Hypothalamus<br/>kisspeptin and GnRH"] --> P["Anterior pituitary"]
    P --> L["LH"]
    P --> F["FSH"]
    L --> LC["Leydig cells<br/>testosterone"]
    F --> SC["Sertoli cells<br/>androgen-binding protein, inhibin<br/>B, aromatase"]
    LC --> E["Aromatized estradiol"]
    LC -. "negative feedback on kisspeptin and GnRH" .-> H
    LC -. "negative feedback on LH and FSH" .-> P
    E -. "also contributes" .-> P
    SC -. "inhibin B suppresses FSH, not LH" .-> P
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class H,P,L,F proc
    class LC,SC,E out
```

*Course study map of male HPG-axis feedback as taught*

#### GnRH pulses and feedback

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Pulsatile GnRH<br/>5–25 minute pulse about every<br/>60–90 minutes"] --> B["Interpulse intervals<br/>receptors replenish, signaling recovers"]
    B --> C["LH and FSH sustained"]
    X["Continuous GnRH exposure"] --> Y["Receptor desensitization and<br/>downregulation"]
    Y --> Z["Reduced LH and FSH<br/>lower testicular testosterone"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class A,B,X proc
    class C out
    class Y,Z warn
```

*Course study map of pulsatile versus continuous GnRH*

### R3 Physiology of the Menstrual Cycle

[[Repro/Lecture/R3 Physiology of the Menstrual Cycle - Detailed Notes|Open the note]]

#### Dysmenorrhea

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    D["Dysmenorrhea<br/>severe painful cramping during<br/>menstruation"] --> P["Primary<br/>prostaglandins during menstruation"]
    D --> S["Secondary<br/>other conditions"]
    P --> PT["Acetaminophen, ibuprofen, or naproxen"]
    S --> E["Endometriosis"]
    S --> F["Uterine fibroids"]
    S --> O["Pelvic inflammatory diseases<br/>ovarian cysts, IUD"]
    E --> ET["Endometrial ablation or other surgery<br/>to remove endometrial tissue"]
    F --> FT["Surgical removal of growths<br/>or hysterectomy"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class D proc
    class P,S dec
    class PT,ET,FT,E,F,O out
```

*Course study map of dysmenorrhea causes and treatments as taught*

#### Normal feedback across the cycle

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    ST["Stress<br/>cerebral cortex releases<br/>norepinephrine and beta endorphin"] --> G["Reduced GnRH secretion"]
    HY["Hypothyroidism<br/>no T3 or T4 negative feedback on TRH"] --> TR["High TRH"]
    HR["Secondary hyperthyroidism<br/>hypothalamic tumor secretes excess TRH"] --> TR
    TR --> PRL["Increased prolactin<br/>anterior pituitary lactotropes"]
    PRL --> G
    G --> LF["Decreased LH and FSH"]
    LF --> FD["No ovarian follicular development"]
    OV["Oophorectomy<br/>no estradiol, progesterone,<br/>androgens, or inhibin"] --> UP["Increased GnRH, FSH, and LH<br/>no inhibin to restrain FSH"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class ST,HY,HR,OV warn
    class TR,PRL,G,LF proc
    class FD,UP out
```

*Course study map of how the taught conditions disturb the feedback loop*

### R4 Menopause

[[Repro/Lecture/R4 Menopause - Detailed Notes|Open the note]]

#### The menopausal transition

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Follicle depletion"] --> B["Inhibin B falls<br/>less negative feedback on<br/>pituitary and hypothalamus"]
    B --> C["FSH rises"]
    C --> D["Earlier follicle recruitment<br/>shorter follicular phase and<br/>shorter cycles"]
    D --> E["Accelerated follicle depletion<br/>fewer recruited follicles and<br/>granulosa cells"]
    E --> F["Estradiol falls<br/>anti-Müllerian hormone and SHBG<br/>fall, LH rises"]
    E --> G["Ovulation falls<br/>corpus luteum forms less,<br/>progesterone falls"]
    G --> H["Lighter bleeds and lengthening cycles"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C,D,E proc
    class F,G,H out
```

*Course study map of the menopausal transition as taught*

#### Mechanism

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Decreased estrogen"] --> B["Increased norepinephrine"]
    B --> C["Increased alpha-2 adrenoceptor<br/>activation in the hypothalamus"]
    C --> D["Reduced thermoregulatory neutral zone"]
    D --> E["Core temperature above upper threshold"]
    E --> F["Peripheral vasodilation, higher<br/>skin temperature<br/>higher blood pressure and heart<br/>rate, sweating"]
    F --> G["Cooling resolves the hot flash"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C,D,E proc
    class F,G out
```

*Course study map of the hot flash pathway as taught*

#### Osteoporosis

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    E["Estrogen falls at menopause"] --> F["Less stimulus for bone formation"]
    P["Macrophage progenitor cells<br/>M-CSF, IL-6, RANK ligand"] --> O["Osteoclasts keep breaking down bone"]
    F --> R["Resorption exceeds formation<br/>osteoporosis"]
    O --> R
    R --> M["Kyphosis, hip fractures, morbidity"]
    BP["Bisphosphonates<br/>toxic to osteoclasts, fewer<br/>migrate and attach"] -. "act on" .-> O
    DN["Denosumab<br/>blocks RANKL binding to RANK"] -. "act on" .-> O
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class E,F,P,O proc
    class R,M warn
    class BP,DN out
```

*Course study map of osteoporosis and its drug targets as taught*

### R5 Physiology of Pregnancy (Part 1 and 2)

[[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|Open the note]]

#### The ducts behind the phenotype

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Sexually indifferent duct system<br/>Müllerian and Wolffian ducts"] --> B{"Testes present?"}
    B -->|"Yes, XY with Y gene"| C["Sertoli cells make anti-Müllerian<br/>hormone<br/>Leydig cells make testosterone"]
    B -->|"No, ovaries or no gonad"| D["No anti-Müllerian hormone<br/>No testosterone"]
    C --> E["Müllerian duct regresses<br/>Wolffian duct becomes male tract"]
    D --> F["Wolffian duct regresses<br/>Müllerian duct becomes female tract"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B proc
    class C,D,E,F out
```

*Course study map of duct fate as taught*

#### hCG and rescue of the corpus luteum

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Syncytiotrophoblast<br/>secretes hCG at about day 8"] --> B["hCG acts like LH<br/>on the corpus luteum"]
    B --> C["Corpus luteum is rescued<br/>progesterone and estrogen stay high"]
    C --> D["Feedback inhibition of pituitary FSH<br/>no new follicles, no menstruation"]
    A --> E["Urine hCG at about day 9<br/>morning sickness"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C proc
    class D,E out
```

*Course study map of hCG rescue as taught*

#### Mechanical changes from cervical stretch

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Placenta and fetus<br/>CRH, ACTH, cortisol, estrogen"] --> B["E/P ratio rises<br/>functional progesterone withdrawal"]
    B --> C["Estrogen increases gap junctions<br/>PG synthesis, oxytocin and PG receptors"]
    C --> D["PGF2α and oxytocin<br/>contract the uterus"]
    D --> E["Baby's head stretches the cervix<br/>fundic contraction"]
    E --> F["Neurogenic signal<br/>more pituitary oxytocin"]
    F --> D
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C proc
    class D,E,F out
```

*Course study map of the parturition positive feedback cascade as taught*

#### Summary of lactation

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Baby suckles<br/>nipple sensor"] --> B["Neurogenic signal<br/>pituitary releases prolactin and<br/>oxytocin"]
    B --> C["Prolactin acts on epithelial cells<br/>milk synthesis and secretion into lumen"]
    B --> D["Oxytocin acts on myoepithelial cells<br/>milk let-down into ducts"]
    C --> E["More suckling"]
    D --> E
    E --> A
    B --> F["GnRH inhibited<br/>lower FSH and LH, cycle suppressed"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B proc
    class C,D,E,F out
```

*Course study map of the lactation feedback loop as taught*

### R6 Physiology of Pregnancy (Part 3 and 4)

[[Repro/Lecture/R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes|Open the note]]

#### Mechanical changes from cervical stretch

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Fetus and placenta<br/>CRH, ACTH, cortisol, estrogen"] --> B["E/P ratio rises<br/>functional progesterone withdrawal"]
    B --> C["Estrogen increases gap junctions<br/>PG synthesis, oxytocin and PG receptors"]
    C --> D["PGF2α and oxytocin<br/>contract the uterus"]
    D --> E["Baby's head stretches the cervix<br/>fundic contraction"]
    E --> F["Neurogenic signal<br/>more pituitary oxytocin"]
    F --> D
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C proc
    class D,E,F out
```

*Course study map of the parturition positive feedback cascade as taught*

#### Phase 4 involution

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Phase 1<br/>Quiescence"] --> B["Phase 2<br/>Activation"] --> C["Phase 3<br/>Stimulation"] --> D["Phase 4<br/>Involution"]
    B -. "clinical stage 1" .-> C
    C --> E["Stage 2<br/>baby delivered"] --> F["Stage 3<br/>placenta delivered"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C,D proc
    class E,F out
```

*Course study map of phases against clinical stages as taught, stage 1 covers phase 2 and most of phase 3*

#### Summary of lactation

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Baby suckles<br/>nipple sensor"] --> B["Neurogenic signal<br/>pituitary releases prolactin and<br/>oxytocin"]
    B --> C["Prolactin acts on epithelial cells<br/>milk synthesis and secretion into lumen"]
    B --> D["Oxytocin acts on myoepithelial cells<br/>milk let-down into ducts"]
    C --> E["More suckling"]
    D --> E
    E --> A
    B --> F["GnRH inhibited<br/>lower FSH and LH, cycle suppressed"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B proc
    class C,D,E,F out
```

*Course study map of the lactation feedback loop as taught*

### R8 GU Gyn Breast Anatomy and Embryology Review

[[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes|Open the note]]

#### Molecular regulation of kidney development

```mermaid
flowchart TD
    A["Mesenchyme<br/>WT1"] --> B["GDNF and HGF"]
    B --> C["RET and MET on<br/>ureteric bud"]
    C --> D["Bud branching<br/>and growth"]
    D --> E["FGF2 and BMP7<br/>from bud"]
    E --> F["Mesenchyme survives<br/>and keeps WT1"]
    D --> G["WNT9B and WNT6"]
    G --> H["PAX2 then WNT4<br/>in mesenchyme"]
    H --> I["Epithelialization<br/>then tubules"]
```

*Course study map of the kidney induction signals in Urogenital Fig. 16.7*

#### Molecular regulation of genital duct development

```mermaid
flowchart LR
    A["SRY"] --> B["SOX9"]
    B --> C["FGF9<br/>tubule penetration"]
    A --> D["SF1"]
    D --> E["Sertoli and<br/>Leydig cells"]
    E --> F["AMH regresses<br/>Müllerian duct"]
    E --> G["Testosterone<br/>Wolffian duct"]
    G --> H["DHT<br/>external genitalia"]
    W["WNT4"] --> X["DAX1"]
    X -->|"inhibits"| B
    W --> Y["Ovary"]
```

*Course study map of the sex-determination genes in Urogenital Fig. 16.28*

#### Hormonal control of duct and genital fate

```mermaid
flowchart LR
    T["Testis"] --> S["Sertoli cells<br/>AMH"]
    T --> L["Leydig cells<br/>testosterone"]
    S --> P["Paramesonephric<br/>duct suppressed"]
    L --> M["Mesonephric duct<br/>stimulated"]
    L --> D["DHT"]
    D --> X["External genitalia<br/>and prostate"]
```

*Course study map of the male hormone effects in Urogenital Fig. 16.25*

#### Congenital adrenal hyperplasia and PORD

```mermaid
flowchart TD
    A["21-hydroxylase<br/>deficiency or PORD"] --> B["17OHP<br/>accumulates"]
    B --> C["Alternative pathway<br/>makes DHT"]
    C --> D["Virilized 46,XX<br/>external genitalia"]
    A --> E["Classical testosterone<br/>synthesis falls in PORD"]
    E --> F["46,XY DSD"]
```

*Course study map of the PORD paradox in Urogenital pp. 283–284*

### R9 Reproductive Histology

[[Repro/Lecture/R9 Reproductive Histology - Detailed Notes|Open the note]]

#### The Graafian follicle

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["LH<br/>acts on theca interna"] --> B["Theca interna<br/>makes androgens"]
    B --> C["Androgens cross the<br/>basement membrane"]
    D["FSH<br/>acts on mural granulosa"] --> E["Granulosa aromatase<br/>androgen to estrogen"]
    C --> E
    E --> F["Estrogens enter<br/>the circulation"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C,D proc
    class E,F out
```

*Course study map of the two-cell, two-gonadotropin model as taught*

### R10 Gyn Pathology I

[[Repro/Lecture/R10 Gyn Pathology I - Detailed Notes|Open the note]]

#### Herpes simplex virus

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["Candida<br/>curdlike discharge<br/>shish kebab"] --> E["Clinician diagnoses<br/>pathologist confirms"]
    B["Bacterial vaginosis<br/>pH above 4.5<br/>clue cells, whiff test"] --> E
    C["Trichomonas<br/>yellow-green discharge<br/>strawberry cervix"] --> E
    D["Herpes simplex<br/>triple M<br/>Tzanck test"] --> E
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C,D proc
    class E out
```

*Course study map of the four infections and their recognition clues as taught*

### R11 GU Gyn Anatomy Physiology Through Imaging

[[Repro/Lecture/R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes|Open the note]]

#### Indifferent gonads and the XY tract

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Week 6<br/>SRY makes testis"] --> B["Weeks 6 to 7<br/>Sertoli AMH<br/>Müllerian ducts regress"]
    B --> C["Week 9<br/>Leydig testosterone<br/>Wolffian ducts develop"]
    C --> D["Male tract<br/>needs androgen receptor"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C proc
    class D out
```

*Course study map of the XY tract sequence as taught*

### R12 Gyn Pathology II

[[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes|Open the note]]

#### The Bethesda system and squamous intraepithelial lesions

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    I["HPV infection"] --> C["Cleared<br/>70% in 6-12 mo<br/>90% in 24 mo"]
    I --> L["LSIL<br/>CIN 1"]
    L --> LR["Regress 60%"]
    L --> LP["Persist 30%"]
    L --> LH["Progress to HSIL 10%"]
    LH --> H["HSIL<br/>CIN 2 and 3"]
    H --> HR["Regress 30%"]
    H --> HP["Persist 60%"]
    H --> HC["Carcinoma 10%<br/>within 10 years"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fff1f2,stroke:#e11d48,color:#111827,stroke-width:2px
    class I,L,H proc
    class C,LR,HR out
    class LP,LH,HP,HC warn
```

*Course study map of HPV infection and the fates of LSIL and HSIL*

#### Endometrial carcinoma

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    E["Endometrial carcinoma"] --> T1["Type 1<br/>endometrioid and mucinous"]
    E --> T2["Type 2<br/>serous, clear cell,<br/>undifferentiated, carcinosarcoma"]
    T1 --> A1["Long-term estrogen<br/>obesity, tamoxifen, PCOS"]
    A1 --> B1["Atypical hyperplasia or EIN"]
    B1 --> C1["Endometrioid carcinoma<br/>PTEN, ARID1A, PIK3CA, KRAS"]
    T2 --> A2["Atrophic endometrium<br/>thin older woman"]
    A2 --> B2["Endometrial intraepithelial carcinoma<br/>p53"]
    B2 --> C2["Serous carcinoma<br/>TP53, 5-year survival 35%"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fff1f2,stroke:#e11d48,color:#111827,stroke-width:2px
    class E,T1,T2 proc
    class A1,B1,A2,B2 proc
    class C1 out
    class C2 warn
```

*Course study map comparing type 1 and type 2 endometrial carcinoma*

#### Classification of ovarian tumors and ovarian carcinoma

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart LR
    O["Ovarian tumors"] --> S["Surface epithelial<br/>65-70%"]
    O --> G["Germ cell<br/>15-20%"]
    O --> C["Sex cord-stromal<br/>5-10%"]
    O --> M["Metastatic<br/>5%"]
    S --> S1["Serous, mucinous,<br/>endometrioid, clear cell,<br/>Brenner"]
    G --> G1["Dysgerminoma, teratoma,<br/>yolk sac, embryonal,<br/>choriocarcinoma"]
    C --> C1["Fibroma, thecoma,<br/>granulosa, Sertoli-Leydig"]
    M --> M1["Stomach, colon,<br/>breast"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class O proc
    class S,G,C,M proc
    class S1,G1,C1,M1 out
```

*Course study map of ovarian tumors by cell of origin*

#### Pathogenesis of ovarian epithelial tumors

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Type 1<br/>slow growth"] --> A1["Benign tumor"]
    A1 --> A2["Borderline tumor"]
    A2 --> A3["Low-grade carcinoma<br/>serous, endometrioid, mucinous<br/>KRAS, BRAF"]
    B["Type 2<br/>rapid and aggressive"] --> B1["Inclusion cyst or<br/>fallopian tube epithelium"]
    B1 --> B2["STIC<br/>p53 mutation"]
    B2 --> B3["High-grade serous carcinoma"]
    A ~~~ B
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fff1f2,stroke:#e11d48,color:#111827,stroke-width:2px
    class A,B,A1,A2,B1,B2 proc
    class A3 out
    class B3 warn
```

*Course study map of the two ovarian epithelial tumor pathways*

#### Ovarian germ cell tumors

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    G["Germ cell"] --> N["No differentiation"]
    G --> E["Embryonal"]
    G --> X["Extraembryonal"]
    N --> N1["Dysgerminoma<br/>testis seminoma"]
    E --> E1["Teratoma<br/>ectoderm, mesoderm, endoderm"]
    E --> E2["Embryonal carcinoma"]
    X --> X1["Yolk sac tumor"]
    X --> X2["Choriocarcinoma<br/>non-gestational"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class G,N,E,X proc
    class N1,E1,E2,X1,X2 out
```

*Course study map of germ cell tumor lineages in the ovary with the testicular counterpart of dysgerminoma*

### R13 Puberty and Transgender Health

[[Repro/Lecture/R13 Puberty and Transgender Health - Detailed Notes|Open the note]]

#### Gonadarche and the HPG axis

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Hypothalamus<br/>sleep-related pulsatile GnRH"] --> B["Anterior pituitary<br/>pulsatile LH and FSH"]
    B --> C["Gonads<br/>ovary or testis"]
    C --> D["Estradiol or testosterone<br/>secondary sex characteristics"]
    A -.->|"constant GnRH does not work"| X["No initiation of puberty"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fff1f2,stroke:#e11d48,color:#111827,stroke-width:2px
    class A,B,C proc
    class D out
    class X warn
```

*Course study map of the initiation of puberty*

#### Delayed puberty

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    D["Delayed puberty"] --> F["Functional hypogonadotropic<br/>hypogonadism<br/>hypothalamic suppression"]
    D --> C["Constitutional delay<br/>late bloomer, delayed bone age"]
    D --> I["Idiopathic hypogonadotropic<br/>hypogonadism<br/>absent GnRH, Kallmann with anosmia"]
    D --> G["Gonadal insufficiency<br/>hypergonadotropic hypogonadism"]
    D --> L["Hypothalamic or pituitary lesion<br/>tumor, CNS radiation, trauma"]
    F --> F1["Low estradiol, LH, and FSH"]
    C --> C1["Low sex hormones and gonadotropins"]
    G --> G1["Gonads fail so gonadotropins are high"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fff1f2,stroke:#e11d48,color:#111827,stroke-width:2px
    class D proc
    class F,C,I,G,L warn
    class F1,C1,G1 out
```

*Course study map of the causes of delayed puberty*

#### Precocious puberty

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    P["Precocious puberty"] --> C["Central<br/>HPG axis activated early"]
    P --> Q["Peripheral<br/>hormone made outside the axis"]
    C --> C1["Idiopathic most common<br/>CNS lesion, radiation, injury"]
    Q --> Q1["Ovarian or adrenal tumor<br/>McCune-Albright, CAH<br/>severe primary hypothyroidism"]
    C --> M1["Treat with GnRH agonist"]
    Q --> M2["Treat the cause"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fff1f2,stroke:#e11d48,color:#111827,stroke-width:2px
    class P proc
    class C,Q warn
    class C1,Q1 proc
    class M1,M2 out
```

*Course study map of central versus peripheral precocious puberty*

### R14.1 Physiologist and Physician Clinical Case Studies

[[Repro/Lecture/R14.1 Physiologist and Physician Clinical Case Studies - Detailed Notes|Open the note]]

#### Hormonal changes from phase 1 to phase 2

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    H["Fetal hypothalamus<br/>and placenta CRH"] --> A["Anterior pituitary<br/>ACTH"]
    A --> C["Adrenal cortex<br/>cortisol"]
    A --> E["Placenta<br/>estrogen"]
    C --> E
    C --> P["Lower progesterone effect<br/>degradation or fewer receptors"]
    E --> R["Higher E to P ratio"]
    P --> R
    R --> U["Gap junctions, PG synthesis and<br/>receptors,<br/>oxytocin receptors upregulated"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class H,A,C,E,P proc
    class R,U out
```

*Course study map of functional progesterone withdrawal*

### R14.2 Puberty Case Study

[[Repro/Lecture/R14.2 Puberty Case Study - Detailed Notes|Open the note]]

#### GnRH agonists

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Hypothalamus<br/>pulsatile GnRH at night"] --> B["Anterior pituitary<br/>LH and FSH"]
    B --> C["Gonads<br/>testosterone or estradiol"]
    D["GnRH agonist<br/>continuous exposure"] --> E["Brief flare"]
    E --> F["Pituitary GnRH receptors<br/>downregulated"]
    F --> G["LH and FSH fall"]
    G --> H["Sex steroids fall<br/>puberty suppressed"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fff1f2,stroke:#e11d48,color:#111827,stroke-width:2px
    class A,B,C proc
    class D,E,F warn
    class G,H out
```

*Course study map of pulsatile GnRH versus a GnRH agonist*

### R15 GU Pathology I

[[Repro/Lecture/R15 GU Pathology I - Detailed Notes|Open the note]]

#### Staging, treatment, and follow-up

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Low-grade tumor"] --> A1["Follow-up and<br/>tumor resection"]
    B["High-grade, non- or<br/>superficially invasive"] --> B1["Resection, BCG or interferon,<br/>or chemotherapy"]
    C["High-grade with deep<br/>muscle invasion"] --> C1["Cystectomy"]
    classDef tumor fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef rx fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C tumor
    class A1,B1,C1 rx
```

*Course study map, treatment by grade and depth as taught in RLS p. 32*

### R20 Sex Hormones Pharm

[[Repro/Lecture/R20 Sex Hormones Pharm - Detailed Notes|Open the note]]

#### Nuclear receptor mechanism

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    L["Estrogen binds ligand-binding domain E"] --> C["Recruits full set of co-activators"]
    C --> T["Chromatin opens and genes are<br/>transcribed"]
    S["SERM such as tamoxifen or raloxifene"] --> P["Receptor shape recruits a limited subset"]
    P --> B["Antagonist in breast<br/>agonist in liver and bone"]
    F["Fulvestrant"] --> N["No co-activator recruitment<br/>pure antagonist"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef drug fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class L,C,P proc
    class S,F drug
    class T,B,N out
```

*Course study map of estrogen, SERM, and fulvestrant action at the receptor*

### RX Gyn Task Trainers Guide

[[Repro/Lecture/RX Gyn Task Trainers Guide - Detailed Notes|Open the note]]

#### Supine palpation

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Counseling<br/>explain pressure, ask about self-exam"] --> B["Seated inspection<br/>arms down, raised, hands on hips<br/>and leaning forward"]
    B --> C["Axillary nodes<br/>pectoral, lateral, subscapular, central"]
    C --> D["Supine palpation<br/>arm overhead, vertical strips"]
    D --> E["Nipple and areola<br/>elasticity, masses, discharge origin"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C,D proc
    class E out
```

*Course study map of the breast exam sequence as taught*

#### Preparation and positioning

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Preparation<br/>empty bladder, introductions,<br/>positioning"] --> B["External exam<br/>inspect, Bartholin glands"]
    B --> C["Speculum exam<br/>insert fully, then open, inspect<br/>cervix, Pap and GC/CT"]
    C --> D["Bimanual exam<br/>cervix, uterus, adnexa"]
    D --> E["Rectovaginal exam, reading only<br/>change gloves, septum, cul-de-sac"]
    E --> F["Closing<br/>assist up, privacy to clean,<br/>discuss results"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class A,B,C,D,E proc
    class F out
```

*Course study map of the pelvic exam sequence as taught*

## Drug, hormone, organism, and study guide notes

Diagrams from the drug and hormone comparators, the organism review, and the study guides.

### Drug Comparator

[[Repro/Study Material/Drugs/Repro - Drug Comparator|Open the note]]

#### 2. Drugs that suppress the reproductive axis

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A1["Leuprolide and goserelin<br/>continuous GnRH agonists"] --> A2["Pituitary gonadotrophs<br/>flare, then desensitize and downregulate"]
    A2 --> A3["LH, FSH, testosterone fall<br/>prostate cancer, central<br/>precocious puberty"]
    B1["Combined estrogen–progestin pills<br/>with progestins such as norgestrel"] --> B2["Pituitary FSH, LH, and the<br/>midcycle surge<br/>suppressed"]
    B2 --> B3["Ovulation prevented<br/>thicker cervical mucus, altered<br/>endometrium"]
    C1["Exogenous testosterone"] --> C2["Hypothalamic GnRH, pituitary LH and FSH<br/>suppressed"]
    C2 --> C3["Intratesticular testosterone and<br/>Sertoli support fall<br/>subfertility, peripheral<br/>androgenic effects persist"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef drug fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class A2,B2,C2 proc
    class A3,B3,C3 out
    class A1,B1,C1 drug
```

*Course study map of the three axis-suppressing drug types*

#### The GnRH agonist time course

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    C["Continuous GnRH agonist given"] --> F["Weeks 0 to 3<br/>transient flare in LH and testosterone"]
    F --> D["Receptor desensitization, downregulation<br/>and no replenishment"]
    D --> L["LH and FSH fall<br/>testicular testosterone to<br/>castration levels"]
    F -. "antiandrogens often given early" .-> A["Covers the flare"]
    L --> U1["Prostate cancer"]
    L --> U2["Central precocious puberty"]
    L -. "no effect on GnRH-independent sex steroid" .-> X["Peripheral precocious puberty<br/>adrenal or gonadal tumor, not treated"]
    P["Pulsatile GnRH<br/>5 to 25 minute pulse every 60 to<br/>90 minutes"] --> S["LH and FSH sustained<br/>receptors replenish between pulses"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef drug fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class P,C,D proc
    class S,L,U1,U2,A out
    class F,X warn
```

*Course study map of continuous versus pulsatile GnRH*

#### 3. Sex steroids and their analogs

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart LR
    E["Estrogens"] --> E1["Estradiol and esters<br/>patch, ring, IM depot"]
    E --> E2["Conjugated estrogens<br/>oral replacement"]
    E --> E3["Ethinyl estradiol<br/>oral, combination pills"]
    E --> E4["DES<br/>rarely used"]
    P["Progestins"] --> P1["21-carbon<br/>MPA, hydroxyprogesterone caproate"]
    P --> P2["19-nortestosterone<br/>norethindrone, levonorgestrel"]
    P --> P3["Drospirenone"]
    P --> P4["Ulipristal SPRM"]
    A["Androgens"] --> A1["Testosterone<br/>gel, patch, ester depot"]
    A --> A2["17-alkylated oral<br/>danazol, methyltestosterone"]
    classDef drug fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    class E,P,A proc
    class E1,E2,E3,E4,P1,P2,P3,P4,A1,A2 drug
```

*Course study map of the sex steroid drug classes*

#### 4. Mifepristone and misoprostol

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart LR
    MIFE["Mifepristone<br/>formerly RU-486"] -->|"competitively binds"| PR["Intracellular progesterone receptor"]
    MIFE -->|"high dose"| GCR["Glucocorticoid receptor"]
    PR --> O1["Progesterone action blocked<br/>used with misoprostol, first 10 weeks"]
    GCR --> O2["Used for hyperglycemia in Cushing<br/>syndrome"]
    MISO["Misoprostol<br/>PGE1 analog"] --> PGR["Prostaglandin receptors"]
    PGR --> O3["Cervical softening and dilation<br/>uterine contractions"]
    MISO -->|"reduces gastric acid"| O4["Ulcer prevention in patients<br/>taking certain arthritis drugs"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef drug fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    class PR,GCR,PGR proc
    class O1,O2,O3,O4 out
    class MIFE,MISO drug
```

*Course study map of the two paired early-pregnancy drugs and their second uses*

#### 5. Menopausal symptom drugs

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    MHT["Menopausal hormone therapy<br/>estrogen with or without progestin"] -->|"replaces estrogen"| E["Estrogen falls"]
    E --> NKB["Hypothalamic neurons release more<br/>neurokinin B"]
    NKB --> NKR["NK1R, NK2R, and NK3R<br/>highest affinity for NK3R"]
    NKR --> TZ["Narrowed thermoneutral zone<br/>hot flash"]
    VEO["Veozah"] -->|"blocks NK3R"| NKR
    ELI["Elinzanetant"] -->|"blocks NK1R and NK3R"| NKR
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef drug fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class E,NKB,NKR proc
    class TZ out
    class MHT,VEO,ELI drug
```

*Course study map of the hot flash pathway and the drugs that act on it*

#### 6. Bone-loss drugs

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    EL["Estrogen falls at menopause"] --> BF["Less stimulus for bone formation"]
    BF --> RES["Resorption exceeds formation<br/>osteoporosis"]
    MP["Macrophage progenitor"] --> OC["Osteoclast<br/>stimulated by M-CSF, IL-6, RANK ligand"]
    RKL["RANKL binds RANK"] --> OC
    OC --> RES
    DEN["Denosumab<br/>antibody against RANKL"] -->|"blocks binding"| RKL
    BIS["Bisphosphonates<br/>toxic to osteoclasts, block<br/>farnesyl diphosphate synthase,<br/>less migration and attachment"] -->|"more apoptosis"| OC
    MHT["Menopausal hormone therapy"] -. "decreases osteoporosis risk" .-> BF
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef drug fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class EL,BF,MP,OC,RKL proc
    class RES warn
    class DEN,BIS,MHT drug
```

*Course study map of the osteoclast pathway and its drug targets*

### Hormone Comparator

[[Repro/Study Material/Drugs/Repro - Hormone Comparator|Open the note]]

#### Core pathway and its enzymes

```mermaid
---
config:
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
    padding: 6
---
flowchart TD
    CH["Cholesterol"] -. "CYP11A1 side-chain cleavage<br/>not taught" .-> PG["Pregnenolone"]
    PG -->|"3β-HSD"| PR["Progesterone"]
    PG -->|"17α-hydroxylase"| HP5["17α-OH-pregnenolone"]
    PR -->|"17α-hydroxylase"| HP4["17α-OH-progesterone"]
    HP5 -->|"3β-HSD"| HP4
    HP5 -->|"17,20-lyase<br/>desmolase"| DHEA["DHEA"]
    HP4 -->|"17,20-lyase<br/>desmolase"| AD["Androstenedione"]
    DHEA -->|"3β-HSD"| AD
    classDef chol fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef prog fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef andr fill:#e0f7fa,stroke:#0891b2,color:#111827,stroke-width:2px
    class CH chol
    class PG,PR,HP5,HP4 prog
    class DHEA,AD andr
    linkStyle 0 stroke-dasharray:5 5
```

*Part 1. The Δ5 and Δ4 routes meet at androstenedione. DHEA and androstenedione continue in part 2.*

#### Core pathway and its enzymes

```mermaid
---
config:
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
    padding: 6
---
flowchart TD
    DHEA["DHEA"]
    AD["Androstenedione"]
    DHEA -. "17β-HSD<br/>not labeled on slide" .-> ADIOL["Androstenediol"]
    ADIOL -->|"3β-HSD"| T["Testosterone"]
    AD -->|"17β-HSD"| T
    T -->|"5α-reductase"| DHT["DHT"]
    classDef andr fill:#e0f7fa,stroke:#0891b2,color:#111827,stroke-width:2px
    class DHEA,AD,ADIOL,T,DHT andr
    linkStyle 0 stroke-dasharray:5 5
```

*Part 2. Androgen conversions, ending in testosterone and DHT. Androstenedione and testosterone continue in part 3.*

#### Core pathway and its enzymes

```mermaid
---
config:
  flowchart:
    nodeSpacing: 45
    rankSpacing: 55
    padding: 6
---
flowchart TD
    AD["Androstenedione"] -->|"aromatase"| E1["Estrone E1"]
    T["Testosterone"] -->|"aromatase"| E2["Estradiol E2"]
    E1 <-->|"17β-HSD"| E2
    E1 -->|"16α-hydroxylase"| E3["Estriol E3"]
    E2 -->|"16α-hydroxylase"| E3
    classDef andr fill:#e0f7fa,stroke:#0891b2,color:#111827,stroke-width:2px
    classDef estr fill:#f3e8ff,stroke:#9333ea,color:#111827,stroke-width:2px
    class AD,T andr
    class E1,E2,E3 estr
```

*Part 3. Estrogen conversions. Together these three course study maps join the R1, R2, and R5 pathway slides, with green for progestins, blue for androgens, and purple for estrogens.*

#### Two cells and two gonadotropins

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    LH["LH"] -->|"LH receptors"| TH
    FSH["FSH"] -->|"FSH and LH receptors"| GR
    subgraph TH["Theca cell, near blood vessels"]
        C1["Cholesterol taken up from blood"] --> ANDR["17α-hydroxylase and 17,20-desmolase<br/>androstenedione, DHEA, testosterone<br/>no aromatase"]
    end
    subgraph GR["Granulosa cell, far from blood vessels"]
        ARO["Aromatase<br/>no 17α-hydroxylase or 17,20-desmolase"] --> EST["Estradiol and estrone"]
    end
    ANDR -->|"androgens diffuse across<br/>the basement membrane"| ARO
    EST --> CIRC["Circulation"]
    GR -->|"FSH also drives"| INH["Inhibin and activin"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class LH,FSH,C1,ANDR,ARO proc
    class EST,CIRC,INH out
```

*Course study map of the two-cell, two-gonadotropin model*

#### Testis and male conversions

```mermaid
---
config:
  flowchart:
    nodeSpacing: 28
    rankSpacing: 38
    padding: 6
---
flowchart TD
    GNRH["Hypothalamic GnRH<br/>kisspeptin drives pulses"] --> PIT["Anterior pituitary gonadotrophs"]
    PIT --> LH["LH"]
    PIT --> FSH["FSH"]
    LH --> T["Leydig cell testosterone"]
    FSH --> SER["Sertoli cell"]
    SER --> ABP["Androgen-binding protein<br/>holds testosterone in the tubule"]
    SER --> INB["Inhibin B"]
    SER --> AMH["Anti-Müllerian hormone"]
    T -->|"5α-reductase"| DHT["DHT<br/>external genitalia, prostate, hair"]
    T -->|"testicular aromatase"| E2L["Local estradiol<br/>spermatogenesis"]
    T -->|"extratesticular aromatase<br/>skin, fat, vessels, muscle"| E2C["Circulating estradiol"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class GNRH,PIT,LH,FSH,SER proc
    class T,ABP,INB,AMH,DHT,E2L,E2C out
```

*Core male axis and hormone products*

#### Testis and male conversions

```mermaid
---
config:
  flowchart:
    nodeSpacing: 35
    rankSpacing: 38
    padding: 6
---
flowchart LR
    T["Testosterone"] -->|"negative feedback"| H["Kisspeptin and GnRH"]
    T -->|"negative feedback"| P["Pituitary gonadotrophs"]
    E2["Circulating estradiol"] -->|"also contributes"| P
    I["Inhibin B"] -->|"suppresses FSH, not LH"| F["Pituitary FSH output"]
    classDef source fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef target fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    class T,E2,I source
    class H,P,F target
```

*Course study map of the male axis and its conversions*

#### Fetoplacental estriol

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    MC["Maternal cholesterol<br/>mainly LDL"] --> PREG
    subgraph PLC["Placenta"]
        PREG["Pregnenolone"] --> PROG["Progesterone<br/>made by the placenta alone"]
        SULF["Sulfatase and aromatase"] --> E3["Estriol E3"]
    end
    subgraph FAD["Fetal adrenal gland"]
        FA["17α-hydroxylase and 17,20-lyase<br/>make DHEA-sulfate"]
    end
    subgraph FLV["Fetal liver"]
        FL["16α-hydroxylase<br/>makes 16-OH DHEA-sulfate"]
    end
    PREG -->|"enters the fetus"| FA
    FA --> FL
    FL -->|"returns to the placenta"| SULF
    PROG --> MF["Maternal and fetal circulation"]
    E3 --> MOM["Passes to the mother"]
    HCG["hCG"] -. "stimulates maturation" .-> FA
    HCG -. "stimulates maturation" .-> FL
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class MC,PREG,SULF,FA,FL,HCG proc
    class PROG,E3,MF,MOM out
```

*Course study map of the maternal–placental–fetal unit*

#### Adrenal block and the alternative androgen pathway

```mermaid
---
config:
  flowchart:
    nodeSpacing: 28
    rankSpacing: 38
    padding: 6
---
flowchart TD
    ACTH["Pituitary ACTH"] --> ADR["Adrenal gland"]
    ADR --> P17["17-hydroxyprogesterone, 17OHP"]
    P17 -. "21-hydroxylase<br/>step not taught in detail" .-> CORT["Cortisol<br/>NGFIB and type 2 3β-HSD raise synthesis"]
    CORT -->|"feedback inhibits"| ACTHO["Pituitary ACTH output"]
    DEF["21-hydroxylase deficiency<br/>90% of CAH"] -. "blocks cortisol step" .-> CORT
    DEF --> ACC["17OHP accumulates"]
    ACC --> ALT["Alternative androgen pathway<br/>active in both sexes, weeks 7 to 12"]
    ALT --> DHT["DHT"]
    DHT --> VIR["Masculinized external genitalia in XX<br/>46,XX DSD"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class ACTH,ADR,P17,CORT,ACTHO,ALT,DHT proc
    class VIR out
    class DEF,ACC warn
    linkStyle 2 stroke-dasharray:5 5
```

*The 21-hydroxylase route and its alternative androgen consequence*

#### Female axis

```mermaid
---
config:
  flowchart:
    nodeSpacing: 28
    rankSpacing: 38
    padding: 6
---
flowchart TD
    KISS["Kisspeptin neurons<br/>estrogen and leptin influence them"] --> GNRH["Hypothalamic GnRH"]
    GNRH --> GT["Anterior pituitary gonadotrophs"]
    GT --> FSH["FSH"]
    GT --> LH["LH"]
    FSH --> GRN["Granulosa cells<br/>estradiol, inhibin, activin"]
    LH --> THE["Theca cells<br/>androgens"]
    THE --> GRN
    LH --> CL["Corpus luteum<br/>progesterone and estrogen"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class KISS,GNRH,GT,FSH,LH proc
    class GRN,THE,CL out
```

*Core female axis and ovarian cell products*

#### Female axis

```mermaid
---
config:
  flowchart:
    nodeSpacing: 35
    rankSpacing: 38
    padding: 6
---
flowchart LR
    ELOW["Moderate estradiol"] -->|"negative feedback"| GT["Pituitary gonadotrophs"]
    EHIGH["Sustained high estradiol"] -->|"positive feedback"| SURGE["LH surge"]
    INH["Inhibin"] -->|"suppresses"| FSH["FSH output"]
    ACT["Activin"] -->|"promotes"| FSH
    PROG["High corpus luteum progesterone"] -->|"negative feedback"| GT
    classDef source fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef target fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    class ELOW,EHIGH,INH,ACT,PROG source
    class GT,SURGE,FSH target
```

*Course study map of the female axis and its feedback*

#### Pregnancy, labor, and lactation

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    SYN["Syncytiotrophoblast"] --> HCG["hCG, LH-like"]
    SYN --> HPL["hPL<br/>maternal insulin resistance"]
    HCG --> CL["Corpus luteum rescued<br/>progesterone and estrogen stay high"]
    CL --> SHIFT["Luteal-placental shift<br/>about 8 to 10 weeks"]
    SHIFT --> PLAC["Placenta makes progesterone and estriol"]
    CRH["CRH from fetal hypothalamus and placenta"] --> ACTH["Fetal pituitary ACTH"]
    ACTH --> COR["Fetal adrenal cortisol"]
    ACTH -->|"also stimulates the placenta"| EP
    COR --> EP["Estrogen to progesterone ratio rises<br/>functional progesterone withdrawal"]
    EP --> GAP["Gap junctions and receptors<br/>for PGs and oxytocin"]
    EP --> PGS["Prostaglandin synthesis"]
    PGS -->|"PGE2 and PGI2"| RIPEN["Cervical ripening and dilation"]
    PGS -->|"PGF2α"| CONT["Uterine contraction"]
    GAP --> CONT
    OXY["Oxytocin, posterior pituitary"] --> CONT
    CONT --> STRETCH["Cervical stretch"]
    STRETCH -->|"neurogenic signal"| OXY
    DEL["Placenta delivered"] --> FALL["Estrogen and progesterone fall<br/>PIH falls"]
    FALL --> PRL["Prolactin acts<br/>milk synthesis"]
    SUCK["Suckling"] --> PRL
    SUCK --> LET["Oxytocin<br/>milk let-down"]
    PRL -. "with oxytocin inhibits GnRH" .-> GN["Hypothalamic GnRH"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class SYN,CRH,ACTH,COR,EP,PGS,OXY,SUCK,DEL,FALL,GN proc
    class HCG,HPL,CL,SHIFT,PLAC,GAP,RIPEN,CONT,STRETCH,PRL,LET out
```

*Course study map of pregnancy, parturition, and lactation hormones*

#### Puberty axes

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    ADR["Adrenal zona reticularis<br/>DHEA, androstenedione,<br/>11-ketotestosterone<br/>from about 6 to 8 years"] --> PUB["Pubarche, axillary hair,<br/>oily skin, odor, acne"]
    HYP["Hypothalamus<br/>sleep-related pulsatile GnRH"] --> PIT["Anterior pituitary<br/>pulsatile LH and FSH"]
    PIT -->|"LH"| LEY["Leydig cells<br/>testosterone"]
    PIT -->|"FSH"| SER["Sertoli cells<br/>tubule growth and sperm"]
    PIT -->|"FSH and LH"| OVA["Ovary<br/>follicles and estradiol"]
    OVA --> GON["Thelarche, growth spurt,<br/>menarche, plate fusion"]
    LEY --> GON2["Penile growth, voice, hair,<br/>muscle, plate fusion"]
    AG["GnRH agonist<br/>continuous exposure"] -->|"downregulates receptors"| PIT
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef drug fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    class ADR,HYP,PIT,LEY,SER,OVA proc
    class PUB,GON,GON2 out
    class AG drug
```

*Course study map of the adrenal and gonadal axes of puberty*

#### Prostaglandins

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    AA["Arachidonic acid<br/>not taught"] -. "COX enzymes<br/>not taught" .-> PREC["Prostaglandin precursors<br/>not taught"]
    PREC -->|"PG synthases"| PGE2["PGE2"]
    PREC -->|"PG synthases"| PGI2["PGI2"]
    PREC -->|"PG synthases"| PGF["PGF2α"]
    EST["Estrogen"] -->|"raises PG synthases, PG<br/>receptors, oxytocin<br/>receptors"| PREC
    PGE2 --> RIP["Cervical ripening and dilation<br/>keeps the ductus arteriosus<br/>dilated before birth"]
    PGI2 --> RIP
    PGF --> CON["Uterine contraction<br/>cramping in primary dysmenorrhea"]
    NSAID["Indomethacin, ibuprofen, naproxen<br/>inhibit prostaglandin production"] -. "block" .-> PREC
    MISO["Misoprostol<br/>PGE1 analog"] --> RIP
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef drug fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    class AA,PREC,EST,PGE2,PGI2,PGF proc
    class RIP,CON out
    class NSAID,MISO drug
    linkStyle 0 stroke-dasharray:5 5
```

*Course study map of the prostaglandin pathway and the drugs that act on it*

#### Thyroid and prolactin links

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    TRH["Hypothalamic TRH"] --> TSH["Pituitary TSH"]
    TSH --> THY["Thyroid releases T4"]
    THY -->|"5'-deiodinase DIO2<br/>peripheral tissue and brown fat"| T3["T3, most active"]
    T3 -. "negative feedback" .-> TRH
    T3 -. "negative feedback" .-> TSH
    T3 --> UCP["UCP1 in brown fat<br/>heat production"]
    NE["Norepinephrine"] --> TSH
    NE -->|"activates"| THY
    HYPO["Hypothyroidism<br/>no T3 or T4, no feedback"] --> TRHUP["TRH rises"]
    TRHUP --> PRL["Lactotropes release more prolactin"]
    PRL --> GNRHDN["GnRH falls, then LH and FSH fall"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class TRH,TSH,THY,T3,NE proc
    class UCP out
    class HYPO,TRHUP,PRL,GNRHDN warn
```

*Course study map of the thyroid axis as taught in the menstrual cycle and neonatal lectures*

#### 5. Which drug acts where

```mermaid
---
config:
  flowchart:
    nodeSpacing: 35
    rankSpacing: 38
    padding: 6
---
flowchart LR
    LEU["Leuprolide, goserelin<br/>continuous GnRH agonists"] -->|"flare, then desensitize"| GR["GnRH receptors on gonadotrophs"]
    GR --> GT["Pituitary gonadotroph output"]
    PILL["Progestin-only and combined pills"] -->|"suppress FSH, LH,<br/>midcycle surge"| GT
    TEST["Exogenous testosterone"] -->|"suppresses GnRH, LH, FSH"| GT
    VEO["Veozah, NK3R antagonist<br/>elinzanetant, NK1R and NK3R antagonist"] -->|"block neurokinin B"| NK["Neurokinin receptors"]
    FSHX["Exogenous FSH"] -->|"restores follicle development"| OV["Ovary"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef drug fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    class GR,GT,NK,OV proc
    class LEU,PILL,TEST,VEO,FSHX drug
```

*Axis and ovarian targets*

#### 5. Which drug acts where

```mermaid
---
config:
  flowchart:
    nodeSpacing: 35
    rankSpacing: 38
    padding: 6
---
flowchart LR
    MIFE["Mifepristone"] -->|"blocks"| PR["Progesterone receptor"]
    MIFE -->|"high dose blocks"| GCR["Glucocorticoid receptor"]
    MISO["Misoprostol, PGE1 analog"] -->|"mimics"| PGR["Prostaglandin receptors"]
    MHT["Menopausal hormone therapy<br/>estrogen, with or without progestin"] -->|"replaces"| ER["Estrogen receptors"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef drug fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    class PR,GCR,PGR,ER proc
    class MIFE,MISO,MHT drug
```

*Hormone and prostaglandin receptor targets*

#### 5. Which drug acts where

```mermaid
---
config:
  flowchart:
    nodeSpacing: 35
    rankSpacing: 38
    padding: 6
---
flowchart TD
    FRI["5α-reductase inhibitors"] -->|"block testosterone to DHT"| ENZ["5α-reductase"]
    NSAID["Indomethacin, ibuprofen, naproxen"] -->|"inhibit production"| PGP["Prostaglandin synthesis"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef drug fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    class ENZ,PGP proc
    class FRI,NSAID drug
```

*Enzyme and synthesis targets. The three maps above separate axis, receptor, and enzyme actions.*

### Organism Review

[[Repro/Study Material/Organisms/Repro - Organisms Mentioned|Open the note]]

#### High-yield comparison maps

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

#### High-yield comparison maps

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

### Comprehensive Study Guide

[[Repro/Study Material/Study Guide/Repro - Comprehensive Study Guide|Open the note]]

#### 2. The hypothalamic–pituitary–gonadal axis

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    H1["<b>Hypothalamus</b><br/>pulsatile GnRH"] --> P1["<b>Anterior pituitary</b><br/>LH and FSH"] --> G1["<b>Gonad</b><br/>sex steroids and inhibin"]
    G1 -. "negative feedback" .-> H1
    G1 -. "negative feedback" .-> P1
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class H1,P1,G1 proc
```

*Schematic · the shared control loop of the axis*

#### 3. Gonadal steroid synthesis and cell roles

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    C1["<b>Theca cell</b><br/>LH drives androgens<br/>no aromatase"] --> C2["<b>Granulosa cell</b><br/>FSH supports aromatase<br/>androgen to estrogen"] --> C3["<b>Estradiol</b>"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class C1,C2 proc
    class C3 out
```

*Schematic · two cells and two gonadotropins make ovarian estradiol*

#### 6. Menstrual disorders and disrupted feedback

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    S1["<b>Stress</b>"] --> S2["Norepinephrine and<br/>beta endorphin"] --> S3["GnRH suppressed"]
    T1["<b>Hypothyroidism or<br/>TRH-secreting tumor</b>"] --> T2["TRH up,<br/>prolactin up"] --> S3
    S3 --> S4["Low LH and FSH,<br/>amenorrhea"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    class S1,S2,T1,T2 proc
    class S3,S4 warn
```

*Schematic · two routes by which GnRH is suppressed*

#### 9. Sex determination and urogenital development

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    X1["<b>SRY</b>"] --> X2["Testis"]
    X2 --> X3["Sertoli cells<br/>AMH"] --> X4["Müllerian duct<br/>regresses"]
    X2 --> X5["Leydig cells<br/>testosterone"] --> X6["Wolffian duct<br/>kept"]
    X5 --> X7["DHT"] --> X8["Male external<br/>genitalia"]
    Y1["<b>WNT4</b>"] --> Y2["Ovary"] --> Y3["Female tract and<br/>genitalia"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class X1,X2,X3,X5,X7,Y1,Y2 proc
    class X4,X6,X8,Y3 out
```

*Schematic · from the sex-determining gene to duct and genital fate*

#### 10. Implantation, hCG, and the placenta

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    I1["<b>Implantation</b><br/>5 to 7 days after ovulation"] --> I2["Syncytiotrophoblast<br/>makes hCG from day 8"] --> I3["Corpus luteum rescued,<br/>FSH and new follicles blocked"] --> I4["Placenta takes over<br/>progesterone and estrogen<br/>at about 8 weeks"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class I1,I2,I3 proc
    class I4 out
```

*Schematic · the hCG rescue of the corpus luteum*

#### 12. Parturition

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    L1["<b>Fetal and placental CRH</b>"] --> L2["ACTH, then fetal cortisol<br/>and placental estrogen"] --> L3["<b>Rising E/P ratio</b>"]
    L3 --> L4["Gap junctions, PG synthesis,<br/>PG and oxytocin receptors"]
    L4 --> L5["PGE2 and PGI2 ripen the cervix<br/>PGF2α contracts the uterus"]
    L5 --> L6["Contractions stretch the cervix"] --> L7["<b>More oxytocin</b>"] --> L5
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef warn fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    class L1,L2,L4,L5,L6 proc
    class L3,L7 warn
```

*Schematic · labor as a positive feedback cascade*

#### 14. Fetal circulation and the transition at birth

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    F1["<b>Placenta</b>"] -->|"umbilical vein,<br/>oxygenated"| F2["Ductus venosus<br/>bypasses the liver"] --> F3["Right atrium"] --> F4["Foramen ovale"] --> F5["Left heart,<br/>to heart and brain"]
    F3 --> F6["Right ventricle"] --> F7["Ductus arteriosus<br/>bypasses the lungs"] --> F8["Aorta,<br/>two-thirds returns to placenta"]
    F8 -->|"umbilical arteries,<br/>deoxygenated"| F1
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class F2,F3,F4,F6,F7 proc
    class F1,F5,F8 out
```

*Schematic · fetal blood flow and the three shunts*

#### 14. Fetal circulation and the transition at birth

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    B1["<b>Cord clamping</b><br/>systemic resistance up"] --> B3["Left pressure above<br/>right pressure"]
    B2["<b>Lung expansion</b><br/>pulmonary resistance<br/>down 5 to 10 times"] --> B3
    B3 --> B4["Foramen ovale shuts<br/>as a one-way valve"]
    B3 --> B5["Ductus arteriosus<br/>constricts"]
    B5 --- B6["Placental PGE2 stops,<br/>oxygen rises"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class B1,B2,B3,B6 proc
    class B4,B5 out
```

*Schematic · why the fetal shunts close*

### Physiology Completed topic

[[Repro/Study Material/Topics/Completed/Physiology - Completed|Open the note]]

#### Pulsatile signals and the two feedback directions

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Pulsatile GnRH"] --> B["LH and FSH"]
    B --> C["Gonad steroids<br/>and inhibin"]
    C -->|"moderate estradiol<br/>suppresses kisspeptin"| D["Negative feedback"]
    C -->|"sustained high estradiol<br/>stimulates kisspeptin"| E["Rapid GnRH pulses<br/>and LH surge"]
    F["Continuous GnRH"] -->|"eventually"| G["Gonadotropins<br/>suppressed"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827
    class A,B,C proc
    class E out
    class D,F,G warn
```

*Course study map of axis feedback and GnRH pulsatility*

#### Ovarian and endometrial cycles

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["FSH"] --> B["Follicle growth<br/>and estradiol"]
    B --> C["Positive-feedback<br/>LH surge"]
    C --> D["Luteinization"]
    D --> E["Progesterone<br/>secretion"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827
    class A,B,C,D proc
    class E out
```

*Course study map of one ovarian cycle*

#### 4. Disrupted feedback loops

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Stress<br/>hypothyroidism<br/>TRH-secreting tumor"] --> B["GnRH suppressed"]
    B --> C["LH and FSH fall"]
    D["Oophorectomy"] --> E["Ovarian feedback lost"]
    E --> F["GnRH, FSH, LH rise"]
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827
    class A,D warn
    class B,C,E,F proc
```

*Course study map of the abnormal feedback loops*

#### Hot flashes and bone loss

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Follicle depletion"] --> B["Estrogen, inhibin,<br/>progestins fall"]
    B --> C["FSH and LH rise"]
    B --> D["Thermoneutral zone<br/>narrows"]
    D --> E["Hot flashes"]
    B --> F["Bone formation<br/>stimulus lost"]
    F --> G["Osteoclast activity<br/>continues"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827
    class A,B,C,D,F proc
    class E,G warn
```

*Course study map of the menopausal consequences of estrogen loss*

#### What determines phenotypic sex

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Y chromosome<br/>testis-determining gene"] --> B["Testis"]
    B --> C["Sertoli cells<br/>AMH"]
    B --> D["Leydig cells<br/>testosterone"]
    C --> E["Müllerian duct<br/>regresses"]
    D --> F["Wolffian duct<br/>maintained"]
    G["No testis"] --> H["Müllerian duct<br/>persists"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827
    class A,B,C,D,G proc
    class E,F,H out
```

*Course study map of duct fate*

#### Labor as positive feedback

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Prostaglandins<br/>ripen cervix"] --> B["Rising estrogen to<br/>progesterone ratio"]
    B --> C["Oxytocin<br/>contraction"]
    C --> D["Cervical stretch"]
    D --> C
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827
    classDef warn fill:#fff3c4,stroke:#d4a017,color:#111827
    class A,B,C proc
    class D warn
```

*Course study map of the labor positive-feedback loop*

#### The transition at birth

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["Cord clamping"] --> B["Systemic resistance<br/>rises"]
    C["Lung expansion"] --> D["Pulmonary resistance<br/>falls 5 to 10 times"]
    B --> E["Pressures reverse"]
    D --> E
    E --> F["Foramen ovale closes<br/>as one-way valve"]
    A --> G["Placental PGE2 stops<br/>and arterial O2 rises"]
    G --> H["Ductus arteriosus<br/>constricts"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827
    class A,B,C,D,E,G proc
    class F,H out
```

*Course study map of the fetal to neonatal transition*

