---
title: Sex Differentiation, DSD, and Puberty Pathways
type: integration
system: Repro
status: complete
exam_unit: Final
exam_priority: high
domains:
  - physiology
  - pathology
  - diagnostics
  - pharmacology
lectures:
  - R1
  - R2
  - R5
  - R8
  - R13
  - R14.1
  - R14.2
  - R19
cssclasses:
  - study-guide
---

# Sex Differentiation, DSD, and Puberty Pathways

> [!summary]
> Sexual differentiation proceeds in three sequential steps—**chromosomal (XX/XY) → gonadal (*SRY*/*SOX9* testes vs. default/WNT4 ovaries) → phenotypic**—governed by **two fetal testicular hormones**: **Sertoli AMH** (regresses Müllerian ducts) and **Leydig testosterone/DHT** (stabilizes Wolffian ducts and virilizes external genitalia). Mapping which hormone, enzyme, or receptor fails immediately separates **CAH**, **complete AIS**, **5α-reductase deficiency**, **MRKH**, **Swyer**, **Turner**, and **Klinefelter**, while **nocturnal pulsatile GnRH** and independent **adrenarche vs. gonadarche** axes anchor puberty disorders.

## Mental model

Every DSD and puberty question collapses into two timelines:
1. **Embryonic sex determination (3 rules from R5 & R8):**
   - Only the **Y chromosome** carries *SRY* (testis-determining factor); the X chromosome carries no active ovary-determining gene.
   - **Sertoli cells** secrete **AMH only during embryogenesis** → **regresses paramesonephric (Müllerian) ducts** (uterus, fallopian tubes, upper vagina).
   - **Leydig cells** secrete **testosterone throughout life** → stabilizes **mesonephric (Wolffian) ducts** (epididymis, vas deferens, seminal vesicles), while **5α-reductase** converts T → **DHT** to virilize external genitalia (penis, scrotum, prostate) and aid testicular descent.
2. **Pubertal axis separation (R13 & R14.2):** **Adrenarche** (adrenal DHEAS → pubic/axillary hair, body odor, acne) is completely **independent of gonadarche** (nocturnal pulsatile GnRH → LH/FSH → breast/testicular growth). Therefore **pubic hair does NOT define central puberty onset**.

```mermaid
flowchart TD
    A{"Karyotype & External Phenotype"} -->|"46,XY<br/>(Testes present unless Swyer)"| B{"External Genitalia & Uterus"}
    B -->|"Female external, blind vagina,<br/>NO uterus, normal breasts, ↑↑ T"| C["<b>Complete AIS</b><br/>AR mutation; AMH still regressed Müllerian;<br/>remove intra-abdominal/inguinal testes post-puberty"]
    B -->|"Ambiguous at birth, virilizes<br/>at puberty, Wolffian present, NO uterus"| D["<b>5α-Reductase Deficiency</b><br/>↑ T, ↓ DHT; internal T works,<br/>external DHT fails until pubertal T surge"]
    B -->|"Normal male external +<br/>uterus & fallopian tubes present"| E["<b>Isolated AMH / AMHR2 Deficiency</b><br/>Persistent Müllerian duct syndrome"]
    B -->|"Female external, uterus PRESENT,<br/>streak gonads, no puberty"| F["<b>Swyer Syndrome</b><br/>SRY mutation/deletion; ↑ FSH"]
    A -->|"46,XX"| G{"External Genitalia & Uterus"}
    G -->|"Virilized genitalia + ↑ 17-OHP"| H["<b>46,XX DSD — CAH (21-OH / 11β-OH)</b><br/>Alternative pathway → DHT"]
    G -->|"Normal female, normal breasts/hair,<br/>NO uterus / upper vagina"| I["<b>MRKH (Müllerian Agenesis)</b><br/>Normal ovaries & E2/FSH; check renal anomalies"]
    G -->|"Female, primary amenorrhea, HTN,<br/>↓ K+, no breasts/hair"| J["<b>17α-Hydroxylase Deficiency</b><br/>↓ sex steroids + ↑ DOC"]
    A -->|"Sex Chromosome Aneuploidy"| K["<b>Turner (45,X)</b>: short, webbed neck, streak gonads, ↑ FSH<br/><b>Klinefelter (47,XXY)</b>: tall, small testes, gynecomastia, ↑ FSH"]
```

## Master synthesis

### 1. Disorders of Sex Development & Karyotype Discriminators

| Condition | Karyotype & Gonads | Uterus / Tubes | Breasts & Pubic Hair | Hormone Profile | Defining Clinical / Exam Clue |
|---|---|---|---|---|---|
| **Complete AIS** | **46,XY** (undescended testes) | **Absent** (AMH intact) | **Normal breasts** (T→E<sub>2</sub>); **scant/absent pubic hair** | **↑↑ Testosterone**, ↑ LH | Primary amenorrhea, blind-ending vaginal pouch, inguinal/labial testes; risk of testicular tumor after puberty |
| **5α-Reductase deficiency** | **46,XY** (testes) | **Absent** (AMH intact) | Male internal ducts; **virilizes at puberty** | **↑ T:DHT ratio** | Ambiguous external genitalia at birth (high T surge at puberty overcomes block via AR) |
| **MRKH (Müllerian agenesis)** | **46,XX** (normal ovaries) | **Absent** uterus & upper 2/3 vagina | **Normal breasts & pubic hair** | **Normal** female FSH, LH, E<sub>2</sub> | Primary amenorrhea with normal secondary sex characteristics; screen **renal/urinary anomalies** |
| **21-Hydroxylase CAH** | **46,XX** (normal ovaries) | **Present** | Virilized external genitalia | **↑↑ 17-OHP**, ↑ androgens, ↓ cortisol ± ↓ aldo | Most common 46,XX DSD; **salt-wasting crisis** vs. nonclassic; **alternative pathway** yields DHT |
| **17α-Hydroxylase CAH** | **46,XX or 46,XY** | XX: present; XY: absent | **No puberty** (no breasts/scant hair) | ↓ sex steroids, ↓ cortisol, **↑ DOC** | **Hypertension + hypokalemia** + primary amenorrhea or XY undervirilization |
| **P450 oxidoreductase (POR)** | **46,XX or 46,XY** | Variable | Ambiguous in **both** sexes | Impairs 21-OH and 17α-OH | Antley-Bixler skeletal clues; can affect both XX and XY fetuses |
| **Swyer syndrome** | **46,XY** (streak gonads) | **Present** (no AMH) | No spontaneous breasts; + pubic hair (adrenals) | **↑↑ FSH/LH**, ↓ E<sub>2</sub>, ↓ T | *SRY* mutation/deletion; high **gonadoblastoma** risk → remove streak gonads |
| **Turner syndrome** | **45,X** (streak gonads) | **Present** | No spontaneous breasts; + pubic hair | **↑↑ FSH/LH**, ↓ E<sub>2</sub> | Short stature, webbed neck, wide-spaced nipples, ↑ carrying angle, **coarctation/bicuspid aortic valve**, **horseshoe kidney** |
| **Klinefelter syndrome** | **47,XXY** (small firm testes) | Absent | Gynecomastia; tall eunuchoid | **↑↑ FSH/LH**, ↓ T, ↑ E<sub>2</sub>:T | Most common genetic male hypogonadism; **Barr body present**; male breast cancer risk |

### 2. Puberty Staging, Delay, and Precocious Puberty

| Pattern | Threshold / Definition | Gonadotropins & Bone Age | Management & Key Rule |
|---|---|---|---|
| **Normal Tanner staging (SMR 1–5)** | **No stage 0** (SMR 1 = prepubertal); **Stage 4 breast = "mound on mound"**; **Stage 5 pubic hair = "to the thighs"** | Score **pubic hair** separately from **breasts/genitals** | Girls: **thelarche** first (8–13y); Boys: **testicular volume ≥4 mL** first (9–14y) |
| **Delayed puberty** | Girls: **no breasts by 13** or **no menses by 15**; Boys: **no testicular growth by 14** | Split by **FSH/LH**: high = gonadal failure (Turner/Klinefelter); low = constitutional, FHA, or IHH/Kallmann | Workup: growth chart, Tanner stage, FSH/LH, E<sub>2</sub>/T, TSH, prolactin, **celiac panel**; bone age X-ray |
| **Constitutional delay** | "Late bloomer" with family history; normal growth velocity | Low FSH/LH & sex steroids; **delayed bone age** (matches height age) | Reassurance & watchful waiting after excluding pathology |
| **Kallmann syndrome / IHH** | Absent puberty + **anosmia** (Kallmann; failed GnRH neuron migration from olfactory placode) | **↓ GnRH, ↓ LH, ↓ FSH, ↓ sex steroids** | Pulsatile GnRH or gonadotropins for fertility / sex steroids for puberty & bone |
| **Central precocious puberty** | Early HPG activation (<8y girls, <9y boys); mostly idiopathic in girls, **rule out CNS lesion in boys** | **↑ Pulsatile GnRH → ↑ LH/FSH** | **Continuous GnRH agonist** ([[Repro/Other/Study Material/Drugs/Leuprolide\|leuprolide]]); start only at **Tanner 2–3**; **do not block indefinitely** (sex steroids needed for bone mineralization) |
| **Peripheral precocious puberty** | GnRH-independent sex steroids (adrenal/gonadal tumor, McCune-Albright, CAH, **severe hypothyroidism**) | **Suppressed LH/FSH** | **GnRH agonists do NOT work**; treat underlying hormone source |

## Why the pattern occurs

- **Why CAIS has normal female breasts and NO uterus:** Testes secrete normal **AMH** (removing the uterus, tubes, and upper vagina) and high **testosterone**. Because androgen receptors fail, Wolffian ducts regress and external genitalia develop along the female phenotype—while peripheral **aromatase** converts abundant testosterone into **estradiol**, driving full Tanner 5 breast development at puberty.
- **Why 5α-reductase deficiency virilizes at puberty despite ambiguous infancy:** Fetal external genital virilization requires high-affinity **DHT**. At puberty, the surging **testosterone** concentration directly activates androgen receptors enough to enlarge the phallus, deepen the voice, and induce muscle growth (while prostate remains small and facial hair sparse).
- **Why continuous GnRH agonists treat central precocious puberty:** Pituitary gonadotrophs require **pulsatile** GnRH (~every 60–90 min) to upregulate receptors and secrete LH/FSH. Continuous receptor occupancy causes an initial transient flare followed by receptor internalization and gonadotropin suppression.

## What changes when...

- **Pubertal bone mineralization vs. puberty blockers (R14.2):** Both estrogen and testosterone close epiphyseal plates *and* build peak bone mass. Prolonged GnRH-agonist suppression without eventual sex-steroid exposure risks **osteopenia/osteoporosis**.
- **Transgender hormone care principles (R13):** GnRH analogs pause pubertal progression reversibly at Tanner 2–3; gender-affirming estradiol or testosterone follows adult hormone monitoring and fertility counseling.
- **46,XX virilization with normal 21-OH/11β-OH:** Check for **P450 oxidoreductase deficiency (PORD)** or **alternative ("backdoor") androgen pathway** converting 17-OHP directly to DHT.

## Common confusions and exceptions

- **CAIS vs. MRKH (both = primary amenorrhea, normal breasts, absent uterus, blind vagina):** Separate immediately by **pubic/axillary hair** and **karyotype/testosterone**: **MRKH** is **46,XX** with **normal pubic hair** and normal female testosterone; **CAIS** is **46,XY** with **scant/absent pubic hair** and **high male-range testosterone**.
- **Adrenarche vs. Gonadarche:** Premature isolated pubic hair (adrenarche) does **not** prove central puberty—check **breast development** in girls or **testicular volume** in boys.
- **Cross-system link:** See [[Endo/Endo Hub|Endo Hub]] (`EX.1`, `EX.8`, `E24`, `E30`) for CAH steroidogenesis enzymes and [[Repro/Study Material/Integration/HPO Axis, Amenorrhea, and Menstrual-Menopause Workup|HPO Axis & Amenorrhea Workup]] for the full secondary amenorrhea workup.

## Retrieval prompts

- Two 16-year-old phenotypic females present with primary amenorrhea, Tanner 5 breasts, and no uterus on ultrasound. Patient A has normal pubic hair and normal female testosterone; Patient B has scant pubic hair and testosterone 650 ng/dL. Name both diagnoses, karyotypes, and mechanisms.
- Why does leuprolide stimulate LH/FSH for the first week before suppressing central precocious puberty?
- A 14-year-old boy has height below the 3rd percentile, Tanner 1 testes, bone age 11 years, and a father who grew late in high school. What is the diagnosis versus Kallmann syndrome?

## Sources

- [[Repro/Lecture/R1 Female Physiology - Detailed Notes|R1]] · [[Repro/Lecture/R2 Male Physiology - Detailed Notes|R2]] · [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5]] · [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes|R8]] · [[Repro/Lecture/R13 Puberty and Transgender Health - Detailed Notes|R13]] · [[Repro/Lecture/R14.1 Physiologist and Physician Clinical Case Studies - Detailed Notes|R14.1]] · [[Repro/Lecture/R14.2 Puberty Case Study - Detailed Notes|R14.2]] · [[Repro/Lecture/R19 Clinical Gyn Primary and Secondary Amenorrhea - Detailed Notes|R19]]
- Comparators & Concepts: [[Repro/Study Material/Conditions/Comparator/Disorders of Sex Development|Disorders of Sex Development]], [[Repro/Study Material/Conditions/Comparator/Urogenital Malformations|Urogenital Malformations]], [[Repro/Other/Study Material/Concepts/Phenotypic Sex Determination|Phenotypic Sex Determination]], [[Repro/Other/Study Material/Concepts/Delayed Versus Precocious Puberty|Delayed Versus Precocious Puberty]], [[Repro/Other/Study Material/Concepts/Tanner Staging and Pubertal Sequence|Tanner Staging and Pubertal Sequence]]
