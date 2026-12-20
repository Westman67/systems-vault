---
title: Repro - Comprehensive Study Guide
type: comprehensive-study-guide
system: Repro
status: complete
source: Repro/Other/Study Material/Study Guide/Repro - Running Study Guide.md
scope: full-repro-system
cssclasses:
  - study-guide
---

# Repro comprehensive study guide

> [!abstract] How to use this guide
> - Start here for the integrated, topic-organized Repro review
> - Use the linked **Concept** notes for depth, the completed topics ([[Repro - Physiology - Completed|Physiology]], [[Repro - Pathology - Completed|Pathology]], [[Repro - Clinical - Completed|Clinical]], and [[Repro - Pharmacology - Completed|Pharmacology]]) for subject rundowns, the [[Repro/Study Material/Concepts/Completed/Repro Concepts - Completed|completed Concepts]] and [[Repro/Study Material/Drugs/Completed/Repro Drugs - Completed|completed Drugs]] reviews, the [[Repro/Study Material/Conditions/Repro - Conditions Study Review|Conditions Study Review]], and the canonical **lecture detailed notes** for source-grounded orientation
> - Sections 17 to 32 extend the review through pathology, clinical reasoning, imaging, nutrition, and pharmacology
> - Original lecture images keep their source captions
> - **Bold** marks high-yield points such as course-emphasized mechanisms, thresholds, discriminators, and board-style clues

## 1. Module frame and assessments

*Start with what the module assesses so the mechanisms that follow can be weighted correctly*

> [!summary] Study orientation
> - The module runs Oct 28 to Nov 19, 2026 inside the Renal, Repro, and Endocrine course
> - The orientation sets the objectives, the schedule, and the assessments

| Assessment | Weight | Timing |
|---|---:|---|
| **Reproduction Physiology Quiz** | 25% | Nov 5, in person |
| **Mystery Illness Submission** | 5% | Due Nov 10 at 10 AM |
| **Cumulative Reproduction Final Exam** | 70% | Nov 19 |

- The course grade is 70% Medical Knowledge and 30% Patient Care
    - The Reproductive Module is 23.3% of the course grade
- **A minimum of 65% on the final exam is required to pass**
- **The physiology quiz covers physiology only, and the recorded physiology lectures are fair game**
    - Histology, radiology, and anatomy are not on it
- The Evidence-Based Medicine session can give maybe one or two final-exam questions
- The orientation states three goals
    - A strong foundation in medical knowledge
    - Preparation for Step 1
    - Preparation for the OB/GYN clerkship
- The lecturer says teratogens and the Apgar score are Step 1 topics and that ovarian tumors must be learned
- The GYN topics seen daily in the clerkship outpatient department are secondary amenorrhea, abnormal uterine bleeding, Pap smears, contraception, and menopause
    - These are the lecturer's clerkship statements and not exam emphasis

![[Repro/Other/Media/Lecture Slides Photos/R0/Course Grade Determination - Table.webp|620]]

*Lecture Slides Photos, R0 · Determination of the final numerical course grade, RLS p. 12*

> [!note] Scope of the orientation
> - The orientation lists targets but does not teach the mechanisms, distinctions, or clinical answers
> - Those are added only from their own lecture sources
> - Session objectives and required material are posted in LEO and may extend beyond what is said in lecture

*Further reading:* [[R0 Repro Syllabus - Detailed Notes|R0 detailed notes]]

## 2. The hypothalamic–pituitary–gonadal axis

*Both sexes run on the same control loop, so learn its signals and feedback directions before turning to either gonad*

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

- **GnRH stimulates LH and FSH, and the gonads answer with sex steroids and inhibin**
- **Pulsatile GnRH supports gonadotropin release, and continuous stimulation eventually suppresses LH and FSH**
    - A GnRH pulse lasts about 5 to 25 minutes every 60 to 90 minutes in the lecture model
    - The intervals between pulses allow receptor replenishment
- **Kisspeptin acting on KISS1R helps initiate pubertal GnRH pulsatility**

| Feedback | Female | Male |
|---|---|---|
| **Steroid brake** | Estradiol and progesterone restrain GnRH and gonadotropins | **Testosterone suppresses GnRH, LH, and FSH** |
| **FSH-selective signal** | **Inhibin suppresses FSH and activin promotes it** | **Inhibin B selectively suppresses FSH** |
| **Switch** | **Sustained high estradiol turns negative feedback into positive feedback and gives the LH surge** | No equivalent surge |

- Cycles are normally absent in pregnancy, breastfeeding, and menopause

![[Repro/Other/Media/Lecture Slides Photos/R1/Hypothalamic and Pituitary Hormones - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Hypothalamic and pituitary hormone flow, RLS p. 9*

![[Repro/Other/Media/Lecture Slides Photos/R1/LH and FSH Secretion Throughout Life - Diagram.webp|640]]

*Lecture Slides Photos, R1 · LH and FSH secretion throughout life, RLS p. 8*

![[Repro/Other/Media/Lecture Slides Photos/R2/Kisspeptin and GnRH Neuron Pathway - Diagram.webp|440]]

*Lecture Slides Photos, R2 · Kisspeptin and GnRH neuron pathway, RLS p. 27*

![[Repro/Other/Media/3rd Party/R1/Early menstrual cycles and HPG axis immaturity - Pearl.webp|560]]

*3rd Party, R1 · Pearl · Early menstrual cycles and HPG axis immaturity*

![[Repro/Other/Media/3rd Party/R1/Basophil hormones (B-FLAT) - Pearl.webp|560]]

*3rd Party, R1 and R2 · Pearl · Basophil hormones (B-FLAT)*

![[Repro/Other/Media/3rd Party/R1/Hydrophilic vs lipophilic hormone storage - Pearl.webp|560]]

*3rd Party, R1 · Pearl · Hydrophilic vs lipophilic hormone storage*

*Further reading:* [[Repro/Other/Study Material/Concepts/HPG Axis Feedback and Pulsatility|HPG axis feedback and pulsatility]] · [[R1 Female Physiology - Detailed Notes|R1 detailed notes]] · [[R2 Male Physiology - Detailed Notes|R2 detailed notes]] · [[R3 Physiology of the Menstrual Cycle - Detailed Notes|R3 detailed notes]]

## 3. Gonadal steroid synthesis and cell roles

*With the axis defined, follow how each gonad turns LH and FSH into steroids*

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

- **FSH recruits follicles and supports granulosa cell estradiol, LH stimulates theca cell androgen production and triggers ovulation, and the corpus luteum makes progesterone**
- **Theca cells supply androgens but lack aromatase**
    - **Granulosa cells aromatize androgens to estrogen**
    - Granulosa cells lack the lecture's 17α-hydroxylase and 17,20-desmolase activity
- **LH drives Leydig cell testosterone, and FSH drives Sertoli support, androgen-binding protein, inhibin B, and local estradiol**
    - **Testosterone plus Sertoli support sustains spermatogenesis**

| Conversion | Enzyme | Result |
|---|---|---|
| **Testosterone to DHT** | **5α-reductase** | External genital and pubertal effects |
| **Testosterone to estradiol** | **Aromatase** | Local testicular role and peripheral circulating contribution |

- **The lecturer explicitly prioritizes the production sites of hormones and the cholesterol-derived steroid classes**
    - The half-lives and serum ranges in the hormone table are not prioritized

![[Repro/Other/Media/Lecture Slides Photos/R1/Two Cell Two Gonadotropin Hypothesis - Diagram.webp|600]]

*Lecture Slides Photos, R1 · Two-cell, two-gonadotropin hypothesis, RLS p. 22*

![[Repro/Other/Media/Lecture Slides Photos/R1/Ovarian Steroid Synthesis Pathway - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Ovarian steroid synthesis pathway, RLS p. 20*

![[Repro/Other/Media/Lecture Slides Photos/R1/Synthesis of Ovarian Progesterone - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Synthesis of ovarian progesterone in the luteal phase, RLS p. 25*

![[Repro/Other/Media/Lecture Slides Photos/R2/Sex Hormone Synthesis Pathways in Testes - Diagram.webp|640]]

*Lecture Slides Photos, R2 · Sex hormone synthesis pathways in the testes, RLS p. 20*

![[Repro/Other/Media/3rd Party/R1/Testosterone and estrogen precursor synthesis - Pearl.webp|560]]

*3rd Party, R1 and R2 · Pearl · Testosterone and estrogen precursor synthesis*

![[Repro/Other/Media/3rd Party/R2/Androstenedione and testosterone sources - Pearl.webp|560]]

*3rd Party, R2 · Pearl · Androstenedione and testosterone sources*

![[Repro/Other/Media/3rd Party/R2/Leydig and Sertoli cell roles - Pearl.webp|560]]

*3rd Party, R2 and R5 · Pearl · Leydig and Sertoli cell roles*

![[Repro/Other/Media/3rd Party/R2/Leydig cells mnemonic (Leydigs Love Testosterone) - Pearl.webp|560]]

*3rd Party, R2 · Pearl · Leydig cells mnemonic (Leydigs Love Testosterone)*

![[Repro/Other/Media/3rd Party/R2/Sertoli cell S-rule mnemonic - Pearl.webp|560]]

*3rd Party, R2 · Pearl · Sertoli cell S-rule mnemonic*

![[Repro/Other/Media/3rd Party/R2/Sertoli cells and blood-testis barrier mnemonic - Pearl.webp|560]]

*3rd Party, R2 · Pearl · Sertoli cells and blood-testis barrier mnemonic*

*Further reading:* [[Repro/Other/Study Material/Concepts/Gonadal Steroid Cell Roles|gonadal steroid cell roles]] · [[R1 Female Physiology - Detailed Notes|R1 detailed notes]] · [[R2 Male Physiology - Detailed Notes|R2 detailed notes]]

## 4. The female cycle

*The ovarian steroids set the rhythm of one cycle, so follow the follicle and the endometrium together*

| Ovarian cycle | Uterine cycle | Dominant signal |
|---|---|---|
| **Follicular** | Menses then proliferative | **FSH recruitment and rising estradiol** |
| **Ovulation** | Transition | **Sustained estradiol positive feedback gives the LH surge** |
| **Luteal** | Secretory | **Corpus luteum progesterone** |

- The 28-day diagram is an example, and follicular length can vary
- **The LH surge precedes ovulation by about 36 hours in the lecture**
- **Progesterone drives secretory differentiation and a basal body temperature rise of 0.5 to 1°F**
    - The rise is usually noticed about 24 hours after ovulation

![[Repro/Other/Media/Lecture Slides Photos/R1/Ovarian and Endometrial Cycle Phases - Diagram.webp|560]]

*Lecture Slides Photos, R1 · Ovarian and endometrial cycle phases, RLS p. 10*

![[Repro/Other/Media/Lecture Slides Photos/R1/Hormonal Changes During Menstrual Cycle - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Hormonal changes during the menstrual cycle, RLS p. 15*

![[Repro/Other/Media/Lecture Slides Photos/R1/Follicular Phase HPO Axis Feedback - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Follicular phase HPO axis feedback, RLS p. 18*

![[Repro/Other/Media/Lecture Slides Photos/R1/Luteal Phase HPO Axis Feedback - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Luteal phase HPO axis feedback, RLS p. 26*

![[Repro/Other/Media/Lecture Slides Photos/R1/Menstrual Cycle of the Uterine Endometrium - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Menstrual cycle of the uterine endometrium, RLS p. 30*

| ![[Repro/Other/Media/3rd Party/R1/Proliferative endometrium - Histology.webp\|330]] | ![[Repro/Other/Media/3rd Party/R1/Secretory endometrium - Histology.webp\|330]] |
|:--:|:--:|
| *3rd Party, R1 · Histology · Proliferative endometrium* | *3rd Party, R1 · Histology · Secretory endometrium* |

![[Repro/Other/Media/3rd Party/R1/Primary oocytes as ovarian reserve - Pearl.webp|560]]

*3rd Party, R1 and R4 · Pearl · Primary oocytes as ovarian reserve*

![[Repro/Other/Media/3rd Party/R1/Oocyte meiotic arrest mnemonic - Pearl.webp|560]]

*3rd Party, R1 · Pearl · Oocyte meiotic arrest mnemonic*

![[Repro/Other/Media/3rd Party/R1/Timing of oocyte vs sperm production - Pearl.webp|560]]

*3rd Party, R1, R2, and R4 · Pearl · Timing of oocyte vs sperm production*

*Further reading:* [[Repro/Other/Study Material/Concepts/HPG Axis Feedback and Pulsatility|HPG axis feedback and pulsatility]] · [[R1 Female Physiology - Detailed Notes|R1 detailed notes]] · [[R3 Physiology of the Menstrual Cycle - Detailed Notes|R3 detailed notes]]

## 5. Male gonad, spermatogenesis, and androgens

*The testis uses the same axis with two cell types that answer to different gonadotropins*

| Stage or signal | Distinction |
|---|---|
| **Spermatogenesis** | Mitosis, then meiosis I and II, then spermiogenesis |
| **Spermiogenesis** | **Haploid spermatid differentiates into a spermatozoon without further division** |
| **Epididymal head, body, tail** | Receipt, then motility and fertilizing maturation, then storage |
| **Testosterone to DHT** | 5α-reductase with external-genital and pubertal effects |
| **Testosterone to estradiol** | Aromatase with a testicular local role and a peripheral circulating contribution |

- **The lecturer specifically distinguishes spermiogenesis from spermatogenesis**
- **The lecturer highlights three DHT functions**
- **The lecturer contrasts pulsatile GnRH with continuous GnRH**
- Exogenous testosterone can increase peripheral androgen effects
    - **It also suppresses intratesticular testosterone and sperm production**
    - Continuous GnRH agonists such as leuprolide and goserelin are the suppressive application of continuous stimulation

![[Repro/Other/Media/Lecture Slides Photos/R2/Seminiferous Tubules Site of Spermatogenesis - Diagram.webp|640]]

*Lecture Slides Photos, R2 · Seminiferous tubules as the site of spermatogenesis, RLS p. 7*

![[Repro/Other/Media/Lecture Slides Photos/R2/Spermatogenesis Germ Cell Stages - Diagram.webp|640]]

*Lecture Slides Photos, R2 · Spermatogenesis germ cell stages, RLS p. 8*

![[Repro/Other/Media/Lecture Slides Photos/R2/Sertoli Cells in Seminiferous Tubule - Diagram.webp|460]]

*Lecture Slides Photos, R2 · Sertoli cells, Leydig cells, and seminiferous tubules, RLS p. 11*

![[Repro/Other/Media/3rd Party/R2/Page 649 - Spermatogenesis and Spermiogenesis - Diagram.webp|640]]

*3rd Party, R2 · Diagram · Spermatogenesis and spermiogenesis*

![[Repro/Other/Media/Lecture Slides Photos/R2/Androgenic Effects of Testosterone - Diagram.webp|660]]

*Lecture Slides Photos, R2 · Androgenic effects of testosterone, RLS p. 10*

![[Repro/Other/Media/3rd Party/R2/Overview of androgens - Table.webp|600]]

*3rd Party, R2 · Table · Overview of androgens*

![[Repro/Other/Media/Lecture Slides Photos/R2/Testosterone and Gonadotropins Across Lifespan - Diagram.webp|620]]

*Lecture Slides Photos, R2 · Testosterone and gonadotropins across the lifespan, RLS p. 28*

![[Repro/Other/Media/Lecture Slides Photos/R2/Negative Feedback Control of HPT Axis - Diagram.webp|600]]

*Lecture Slides Photos, R2 · Negative feedback control of the hypothalamic-pituitary-testis axis, RLS p. 29*

![[Repro/Other/Media/Lecture Slides Photos/R2/Clinical Significance of HPG Feedback Control - Diagram.webp|700]]

*Lecture Slides Photos, R2 · Clinical significance of HPG feedback control with exogenous testosterone, RLS p. 32*

![[Repro/Other/Media/3rd Party/R2/Gametes produced per primordial germ cell - Pearl.webp|560]]

*3rd Party, R2 · Pearl · Gametes produced per primordial germ cell*

![[Repro/Other/Media/3rd Party/R2/Spermatogonium and spermatozoon mnemonic - Pearl.webp|560]]

*3rd Party, R2 · Pearl · Spermatogonium and spermatozoon mnemonic*

![[Repro/Other/Media/3rd Party/R2/Ejaculatory pathway mnemonic (SEVEN UP) - Pearl.webp|560]]

*3rd Party, R2 · Pearl · Ejaculatory pathway mnemonic (SEVEN UP)*

![[Repro/Other/Media/3rd Party/R2/PDE-5 inhibitors and erection - Pearl.webp|560]]

*3rd Party, R2 · Pearl · PDE-5 inhibitors and erection*

![[Repro/Other/Media/3rd Party/R2/Male sexual response innervation mnemonic (Point, Squeeze, Shoot) - Pearl.webp|560]]

*3rd Party, R2 · Pearl · Male sexual response innervation mnemonic (Point, Squeeze, Shoot)*

![[Repro/Other/Media/3rd Party/R2/S2-S4 penile innervation mnemonic - Pearl.webp|560]]

*3rd Party, R2 · Pearl · S2-S4 penile innervation mnemonic*

*Further reading:* [[Repro/Other/Study Material/Concepts/Gonadal Steroid Cell Roles|gonadal steroid cell roles]] · [[Repro/Other/Study Material/Drugs/Testosterone|testosterone]] · [[Repro/Other/Study Material/Drugs/Leuprolide|leuprolide]] · [[Repro/Other/Study Material/Drugs/Goserelin|goserelin]] · [[R2 Male Physiology - Detailed Notes|R2 detailed notes]]

## 6. Menstrual disorders and disrupted feedback

*When the feedback loop is interrupted, the cycle changes, so link each disorder to its definition and its cause*

| Disorder | Definition | Key taught point |
|---|---|---|
| **Dysmenorrhea** | Severe painful cramping | **Primary is prostaglandin-mediated**<br>Secondary comes from other conditions |
| **Premenstrual syndrome** | Changes in the last week of the luteal phase | Starts around day 13<br>Resolves within 4 days of bleeding |
| **Menorrhagia** | Heavy bleeding | Average loss is 60 ml<br>**Heavy is more than 80 ml per cycle** |
| **Metrorrhagia** | Bleeding between periods | Can be light |
| **Primary amenorrhea** | **No cycle by age 16** | Causes include delayed puberty and Cushing's disease |
| **Secondary amenorrhea** | **Cycles stopped for at least 3 months** | Causes include weight loss, stress, and premature ovarian failure |
| **Oligomenorrhea** | **Cycles more than 35 days apart** | Usually seen in adolescents |

- Primary dysmenorrhea is treated with acetaminophen, ibuprofen, or naproxen
    - Secondary dysmenorrhea is treated according to its cause, such as surgery for endometriosis or fibroids
- **Several conditions suppress GnRH**
    - Stress acts through norepinephrine and beta endorphin
    - Hypothyroidism and TRH-secreting hypothalamic tumors act through TRH and prolactin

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

- **Oophorectomy removes ovarian steroids and inhibin, so GnRH, FSH, and LH rise**
- Exogenous FSH can restore ovarian function in severe stress
- The lecturer asks students to become familiar with the menstrual disorders and their causes
    - The details of each genetic defect are not required
    - **Their effect on the feedback loop is required**

![[Repro/Other/Media/Lecture Slides Photos/R3/Thyroid Axis Feedback Loop - Diagram.webp|560]]

*Lecture Slides Photos, R3 · Thyroid axis feedback loop, RLS p. 22*

![[Repro/Other/Media/3rd Party/R3/Prolactin & amenorrhea - Diagram.webp|420]]

*3rd Party, R3 and R6 · Diagram · Prolactin and amenorrhea*

![[Repro/Other/Media/3rd Party/R3/Hymen atresia - Pearl.webp|560]]

*3rd Party, R3 · Pearl · Hymen atresia*

*Further reading:* [[Repro/Other/Study Material/Concepts/GnRH Suppression Pathways|GnRH suppression pathways]] · [[Repro/Other/Study Material/Concepts/HPG Axis Feedback and Pulsatility|HPG axis feedback and pulsatility]] · [[R3 Physiology of the Menstrual Cycle - Detailed Notes|R3 detailed notes]]

## 7. Contraception and cycle pharmacology

*Contraceptives and related drugs work by manipulating the same cycle and feedback signals*

- The lecture compares combined estrogen and progestin methods with progestin-only choices
    - It also covers emergency levonorgestrel, the copper IUD, and mifepristone plus misoprostol
- **Mifepristone competitively blocks the progesterone receptor, and misoprostol is a prostaglandin E1 analog that softens and dilates the cervix and contracts the uterus**
- The named hormonal contraceptive product list is for recognition and not for memorization

> [!warning] Source-specific figures
> - Product durations and effectiveness figures are source-specific
> - They must not be treated as current prescribing guidance

![[Repro/Other/Media/3rd Party/R1/Estrogen and thrombosis risk - Pearl.webp|560]]

*3rd Party, R1 and R4 · Pearl · Estrogen and thrombosis risk*

![[Repro/Other/Media/3rd Party/R1/Copper IUD heavy menstrual bleeding (caution) - Pearl.webp|560]]

*3rd Party, R1 · Pearl · Copper IUD heavy menstrual bleeding (caution)*

![[Repro/Other/Media/3rd Party/R1/Overview of combined hormonal contraceptives - Table.webp|620]]

*3rd Party, R1 · Table · Overview of combined hormonal contraceptives*

![[Repro/Other/Media/3rd Party/R1/Emergency contraception - Table.webp|560]]

*3rd Party, R1 · Table · Emergency contraception*

*Further reading:* [[Repro/Other/Study Material/Drugs/Levonorgestrel|levonorgestrel]] · [[Repro/Other/Study Material/Drugs/Norgestrel|norgestrel]] · [[Repro/Other/Study Material/Drugs/Repro - Mifepristone|mifepristone]] · [[Repro/Other/Study Material/Drugs/Misoprostol|misoprostol]] · [[R1 Female Physiology - Detailed Notes|R1 detailed notes]]

## 8. Menopause

*Menopause is the end of the cycle story, since follicle loss removes the ovarian signals that the axis depends on*

> [!summary] Menopause core
> - **Menopause is reproductive senescence caused by follicle loss, with low estrogen, inhibin, and progestins and high FSH and LH**
> - **Postmenopause begins after one full year without a menstrual cycle**

| Topic | High-yield points |
|---|---|
| **Phases** | Perimenopause, menopause, postmenopause<br>Average age is about 51 to 52 |
| **Transition** | Begins up to 10 years before menopause<br>**Falling inhibin B raises FSH, shortens cycles, and accelerates follicle loss** |
| **Estrogen** | **Estrone is the major postmenopausal estrogen** |
| **Symptoms** | **HAVOCS**<br>Beneficial, short term, and long term groups |
| **Hot flashes** | **Narrowed thermoneutral zone**<br>**Less estrogen gives more norepinephrine and alpha-2 receptor activation** |
| **Osteoporosis** | **Bone resorption exceeds formation**<br>Estrogen loss removes the stimulus for bone formation |

- **Non-hormonal hot flash drugs block neurokinin B signaling**
    - **Veozah is an NK3 receptor antagonist**
    - **Elinzanetant blocks NK1 and NK3 receptors**
- Herbal remedies have variable doses and interact with drugs
    - They did not show a significant hot flash effect in the larger HALT trial
- **Hormone therapy relieves hot flashes, vaginal atrophy, and mood, and lowers osteoporosis risk**
    - **It is not effective for cardiovascular disease or dementia**
    - Oral and transdermal estrogen carry thromboembolism, endometrial hyperplasia, and breast cancer risks, so use is limited to women without a uterus
- **Bisphosphonates are toxic to osteoclasts and are contraindicated in renal insufficiency**
    - **Denosumab is an antibody that blocks RANKL binding to RANK**
- **Breast tenderness and hot flashes point to menopause rather than hypothyroidism**
    - Hypothyroidism is suggested by high TSH with low T4

![[Repro/Other/Media/Lecture Slides Photos/R4/Phases of Menopause - Diagram.webp|600]]

*Lecture Slides Photos, R4 · Phases of menopause, RLS p. 4*

![[Repro/Other/Media/Lecture Slides Photos/R4/Menopause Transition - Diagram.webp|700]]

*Lecture Slides Photos, R4 · Menopause transition, RLS p. 6, source Lentz Comprehensive Gynecology 6E and Te Velde et al. 1998*

![[Repro/Other/Media/Lecture Slides Photos/R4/Estrone Excretion Across Lifespan - Diagram.webp|560]]

*Lecture Slides Photos, R4 · Estrone as the major estrogen across the lifespan, RLS p. 7*

![[Repro/Other/Media/Lecture Slides Photos/R4/Menopause Hormone Levels LH and FSH - Diagram.webp|700]]

*Lecture Slides Photos, R4 · Menopause hormone levels for LH and FSH, RLS p. 8*

![[Repro/Other/Media/Lecture Slides Photos/R4/HAVOCS Symptoms of Menopause - Diagram.webp|560]]

*Lecture Slides Photos, R4 · HAVOCS and the timing of menopausal symptoms, RLS p. 10*

![[Repro/Other/Media/3rd Party/R4/Menopausal symptoms mnemonic (HAVOCS) - Pearl.webp|560]]

*3rd Party, R4 · Pearl · Menopausal symptoms mnemonic (HAVOCS)*

![[Repro/Other/Media/Lecture Slides Photos/R4/Hot Flash Thermoregulation Medial Preoptic Area - Diagram.webp|600]]

*Lecture Slides Photos, R4 · Thermoneutral zone narrowing in peri and postmenopausal hot flashes, RLS p. 11*

![[Repro/Other/Media/Lecture Slides Photos/R4/Menopause and Osteoporosis - Diagram.webp|700]]

*Lecture Slides Photos, R4 · Menopause leads to osteoporosis, RLS p. 17, source Cecil Essentials of Medicine ch. 75, the source slide clips some edge labels*

![[Repro/Other/Media/3rd Party/R4/Underlying physiology of menopause symptoms - Table.webp|620]]

*3rd Party, R4 · Table · Underlying physiology of menopause symptoms*

![[Repro/Other/Media/3rd Party/R4/Smoking and menopause onset - Pearl.webp|560]]

*3rd Party, R4 · Pearl · Smoking and menopause onset*

![[Repro/Other/Media/3rd Party/R4/Estrogen and colon cancer risk - Pearl.webp|560]]

*3rd Party, R4 · Pearl · Estrogen and colon cancer risk*

*Further reading:* [[Repro/Other/Study Material/Concepts/Estrogen Loss Consequences After Menopause|estrogen loss consequences after menopause]] · [[Repro/Other/Study Material/Drugs/Menopausal Hormone Therapy|menopausal hormone therapy]] · [[Repro/Other/Study Material/Drugs/Veozah|Veozah]] · [[Repro/Other/Study Material/Drugs/Elinzanetant|elinzanetant]] · [[Repro/Other/Study Material/Drugs/Bisphosphonates|bisphosphonates]] · [[Repro/Other/Study Material/Drugs/Denosumab|denosumab]] · [[R4 Menopause - Detailed Notes|R4 detailed notes]]

## 9. Sex determination and urogenital development

*Return to the gonad as an embryo to see how its two hormones assign phenotypic sex and shape the tract*

> [!summary] Development core
> - **Phenotypic sex follows the presence or absence of testes and their two hormones, testosterone and anti-Müllerian hormone**
> - **SRY drives testis development and WNT4 drives ovary development, then AMH, testosterone, and DHT set the ducts and external genitalia**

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

| Topic | High-yield points |
|---|---|
| **Duct fate** | **Sertoli AMH regresses the Müllerian duct**<br>**Testosterone keeps the Wolffian duct**<br>Estrogen and no testosterone form the female tract |
| **External genitalia** | **DHT masculinizes the tubercle, folds, and swellings**<br>Penis and clitoris, and scrotum and labia majora, are homologues |
| **Testis descent** | Inguinal region at 12 weeks<br>Canal by 28 weeks<br>Scrotum by 33 weeks |
| **Kidney stages** | Pronephros is vestigial<br>Mesonephros duct persists in the male<br>**Metanephros is the permanent kidney from week 5** |
| **Kidney induction** | **WT1 makes mesenchyme competent**<br>GDNF and HGF act on RET and MET<br>PAX2 condenses and WNT4 forms tubules |
| **Skin and breast** | Epidermis is ectoderm, dermis is mesenchyme, melanocytes are neural crest<br>Mammary lines persist as a thoracic portion |

### Gene cascades and organ origins

- **The kidney has two sources, metanephric mesoderm for the nephrons and the ureteric bud for the collecting system**
- Bladder forms from the urogenital sinus after the urorectal septum divides the cloaca
    - The prostate buds from the prostatic urethra
    - The trigone is mesodermal and then endodermal lined

### Disorders and anomalies

- **Congenital adrenal hyperplasia virilizes females through the ACTH-driven alternative androgen pathway**
    - **21-hydroxylase deficiency is 90% of CAH**
    - PORD can cause both 46,XX and 46,XY DSD
- Common anomalies follow their cause
    - Pelvic and horseshoe kidney come from ascent errors
    - Duplicated ureter comes from early bud splitting
    - Uterus didelphys and bicornis come from paramesonephric fusion failure
    - Hypospadias comes from incomplete urethral fold fusion
    - Indirect inguinal hernia and hydrocele come from a patent processus vaginalis
    - Polythelia and polymastia come from mammary line remnants

| Group | Conditions to recognize | Key point |
|---|---|---|
| **Kidney and ureter** | Renal agenesis and bilateral agenesis with Potter sequence<br>Multicystic dysplastic kidney | Failed bud and mesenchyme interaction<br>Potter sequence is anuria, oligohydramnios, and hypoplastic lungs |
| **Cystic kidney** | **ARPKD**<br>**ADPKD** | ARPKD gives very large kidneys and renal failure in infancy or childhood<br>ADPKD gives cysts from all nephron segments and renal failure in adulthood |
| **Kidney tumor syndromes** | Wilms tumor<br>WAGR and Denys–Drash syndromes | WT1 mutations on chromosome 11 |
| **Position and number** | Pelvic kidney<br>Horseshoe kidney<br>Duplicated ureter | Pelvic kidney fails to pass the arterial fork<br>Horseshoe kidney is held by the inferior mesenteric artery root |
| **Bladder and urachus** | Bladder and cloacal exstrophy<br>Urachal fistula, cyst, and sinus | Allantois remnants and ventral wall defects |
| **Sex development** | **5α-reductase deficiency**<br>**Complete androgen insensitivity**<br>Klinefelter, Turner, and Swyer syndromes<br>Ovotesticular DSD | 46,XX DSD follows high androgens<br>46,XY DSD follows low androgens<br>Androgen insensitivity has testes and AMH, so no uterus or tubes |
| **Genital tract and testis** | Hypospadias and epispadias<br>Cryptorchidism, hydrocele, indirect inguinal hernia<br>Uterus didelphys and bicornis | Hypospadias is ventral and epispadias is dorsal<br>Hydrocele and hernia follow a patent processus vaginalis |
| **Skin, hair, and breast** | Albinism, vitiligo, ichthyosis<br>Hypertrichosis and atrichia<br>Polythelia, polymastia, inverted nipple | Melanocytes are neural crest<br>Accessory nipples follow the mammary line |

- This is a textbook-chapter reading set with no lecturer emphasis
    - The anatomy half of the review title is not covered by the supplied chapters

![[Repro/Other/Media/Lecture Slides Photos/R5/Sexual Differentiation Pathway - Diagram.webp|480]]

*Lecture Slides Photos, R5 · Sexual differentiation pathway from indifferent gonad to phenotypic sex, RLS p. 5*

![[Repro/Other/Media/Lecture Slides Photos/R5/Sexually Indifferent Duct System - Diagram.webp|600]]

*Lecture Slides Photos, R5 · Sexually indifferent duct system, RLS p. 6*

![[Repro/Other/Media/Lecture Slides Photos/R5/Male and Female Genital Tract Development - Diagram.webp|640]]

*Lecture Slides Photos, R5 · Male and female genital tract development from the Wolffian and Müllerian ducts, RLS p. 7*

![[Repro/Other/Media/3rd Party/R5/Differences of sex development - Table.webp|620]]

*3rd Party, R5 · Table · Differences of sex development*

![[Repro/Other/Media/3rd Party/R5/Development of external genitalia - Table.webp|600]]

*3rd Party, R5 · Table · Development of external genitalia*

![[Repro/Other/Media/3rd Party/R5/Default sex in sexual development - Pearl.webp|560]]

*3rd Party, R5 · Pearl · Default sex in sexual development*

![[Repro/Other/Media/3rd Party/R2/Descent of testes - Diagram.webp|480]]

*3rd Party, R2 · Diagram · Descent of testes*

*Further reading:* [[Repro/Other/Study Material/Concepts/Phenotypic Sex Determination|phenotypic sex determination]] · [[Repro/Other/Study Material/Concepts/Ureteric Bud and Metanephric Mesenchyme Induction|ureteric bud and metanephric mesenchyme induction]] · [[Repro/Other/Study Material/Concepts/Alternative Androgen Pathway and CAH|alternative androgen pathway and CAH]] · [[Repro/Study Material/Conditions/Repro - Conditions Study Review|Conditions Study Review]] · [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · [[R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes|R8 detailed notes]]

## 10. Implantation, hCG, and the placenta

*Once sex is set and gametes meet, implantation starts a new hormone clock that hCG must rescue*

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

| Topic | High-yield points |
|---|---|
| **Implantation** | **5 to 7 days after ovulation**<br>Syncytiotrophoblast digests endometrium and decidua is the maternal side |
| **hCG** | **Starts day 8, and the urine test is positive by day 9**<br>**Prevents FSH and new follicles** |
| **Placenta** | **Villus is the fetal capillary and the intervillous space is the maternal capillary**<br>**Umbilical vein is oxygenated and umbilical arteries are deoxygenated** |

- hCG from the syncytiotrophoblast rescues the corpus luteum
    - hCG release that is not early or sufficient enough could be a major cause of early miscarriage
- Placental functions are transport, drainage, hormones, storage, and a protective barrier
    - Oxygen moves by passive diffusion
    - Glucose moves by facilitated diffusion
    - Amino acids move by active transport
- **The lecturer says students need to know the umbilical flow direction**
- The detail of villus development is not taught

![[Repro/Other/Media/Lecture Slides Photos/R5/Fertilization to Blastocyst Implantation - Diagram.webp|460]]

*Lecture Slides Photos, R5 · Fertilization to blastocyst implantation, RLS p. 11*

![[Repro/Other/Media/Lecture Slides Photos/R5/Trophoblast Development and Implantation - Diagram.webp|560]]

*Lecture Slides Photos, R5 · Trophoblast development and implantation across days 5 to 12, RLS p. 12*

![[Repro/Other/Media/Lecture Slides Photos/R5/Implantation Cytotrophoblast and Syncytiotrophoblast - Diagram.webp|420]]

*Lecture Slides Photos, R5 · Cytotrophoblast and syncytiotrophoblast at implantation, RLS p. 13*

![[Repro/Other/Media/3rd Party/R5/Cytotrophoblast vs syncytiotrophoblast mnemonic - Pearl.webp|560]]

*3rd Party, R5 · Pearl · Cytotrophoblast vs syncytiotrophoblast mnemonic*

![[Repro/Other/Media/Lecture Slides Photos/R5/HCG Rescue of Corpus Luteum Hormone Levels - Diagram.webp|440]]

*Lecture Slides Photos, R5 · Cycle hormone graph shown on the hCG rescue slide, RLS p. 14*

![[Repro/Other/Media/Lecture Slides Photos/R5/Maternal Placental Fetal Unit - Diagram.webp|620]]

*Lecture Slides Photos, R5 · Maternal–placental–fetal unit, RLS p. 15*

![[Repro/Other/Media/3rd Party/R5/Umbilical vein and artery blood flow direction - Pearl.webp|560]]

*3rd Party, R5 and R7 · Pearl · Umbilical vein and artery blood flow direction*

![[Repro/Other/Media/3rd Party/R5/Umbilical artery vs vein oxygenation - Pearl.webp|560]]

*3rd Party, R5 and R7 · Pearl · Umbilical artery vs vein oxygenation*

![[Repro/Other/Media/3rd Party/R5/Placental gas and nutrient exchange - Diagram.webp|640]]

*3rd Party, R5 · Diagram · Placental gas and nutrient exchange*

*Further reading:* [[Repro/Other/Study Material/Concepts/hCG Rescue and the Luteal-Placental Shift|hCG rescue and the luteal-placental shift]] · [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]]

## 11. Placental hormones and maternal adaptation

*After the placenta takes over, its hormones and the mother's adaptations keep the pregnancy going*

| Topic | High-yield points |
|---|---|
| **Placental hormones** | **hPL causes insulin resistance**<br>**Progesterone suppresses contraction**<br>**Estriol needs the fetal adrenal gland and liver** |
| **Cardiovascular** | **Cardiac output up about 40% in mid pregnancy**<br>**Blood volume up about 30%** |
| **Respiratory** | **Ventilation up about 50%**<br>**Respiratory alkalosis** |

- **The E/P ratio stays low in pregnancy and rises toward labor**
- **E3 to E2 indexes fetal health**
- The lecturer says students need to know how cardiac output differs between trimesters
- Textbook placental hormones beyond the five on the slide are not the focus

![[Repro/Other/Media/Lecture Slides Photos/R5/Steroid Synthesis Cholesterol to Estriol - Diagram.webp|340]]

*Lecture Slides Photos, R5 · Steroid synthesis from cholesterol to estriol, RLS p. 19*

![[Repro/Other/Media/Lecture Slides Photos/R5/Placental Steroid Synthesis Mother Placenta Fetus - Diagram.webp|440]]

*Lecture Slides Photos, R5 · Placental progesterone and estriol synthesis across mother, placenta, and fetus, RLS p. 19*

![[Repro/Other/Media/Lecture Slides Photos/R5/Hormones of Pregnancy - Diagram.webp|480]]

*Lecture Slides Photos, R5 · Hormones of pregnancy across weeks, RLS p. 20*

![[Repro/Other/Media/Lecture Slides Photos/R5/Hormone Levels During Pregnancy - Diagram.webp|560]]

*Lecture Slides Photos, R5 · hCG, estrogens, and progesterone across pregnancy to parturition, RLS p. 24*

![[Repro/Other/Media/3rd Party/R5/Unconjugated estriol in prenatal screening - Pearl.webp|560]]

*3rd Party, R5 · Pearl · Unconjugated estriol in prenatal screening*

![[Repro/Other/Media/3rd Party/R5/Insulin therapy for diabetes in pregnancy - Pearl.webp|560]]

*3rd Party, R5 · Pearl · Insulin therapy for diabetes in pregnancy*

![[Repro/Other/Media/3rd Party/R5/Physiological changes in pregnancy - Diagram.webp|640]]

*3rd Party, R5 · Diagram · Physiological changes in pregnancy*

![[Repro/Other/Media/3rd Party/R5/Maternal cardiopulmonary adaptations to pregnancy - Table.webp|560]]

*3rd Party, R5 · Table · Maternal cardiopulmonary adaptations to pregnancy*

![[Repro/Other/Media/3rd Party/R5/Hypercoagulability in pregnancy - Pearl.webp|560]]

*3rd Party, R5 · Pearl · Hypercoagulability in pregnancy*

*Further reading:* [[Repro/Other/Study Material/Concepts/Fetoplacental Estriol Synthesis|fetoplacental estriol synthesis]] · [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]]

## 12. Parturition

*Late pregnancy ends in labor, where the same estrogen, progesterone, and oxytocin signals now reinforce each other*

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

> [!summary] Parturition core
> - **Labor is a positive feedback cascade where prostaglandins, a rising estrogen to progesterone ratio, oxytocin, and CRH each potentiate the others**
> - The lecturer says each of the four hormones potentiates the others

| Topic | High-yield points |
|---|---|
| **Prostaglandins** | **PGE2 and PGI2 ripen and dilate the cervix**<br>**PGF2α contracts the uterus**<br>Prostaglandins upregulate oxytocin receptors |
| **E/P ratio** | **Functional progesterone withdrawal, with progesterone activity falling while its level stays high**<br>Estrogen adds gap junctions, PG synthesis, and PG and oxytocin receptors |
| **CRH axis** | Fetal and placental CRH drives ACTH, then fetal cortisol and placental estrogen |
| **Oxytocin** | **A potentiator and not essential, since labor still completes without the posterior pituitary**<br>Cervical stretch drives more oxytocin in a mechanical feedback loop |
| **Phases and stages** | **Four phases describe hormones and three clinical stages describe observed events**<br>Stage 1 covers phase 2 and most of phase 3 |

- **The most important prostaglandin action in active labor is cervical dilation and effacement by PGE2 and PGI2**
    - PGF2α contraction occurs in phases 1, 2, and 3
- Clinical stage 1 covers phase 2 and most of phase 3
    - **Stage 2 is delivery of the baby**
    - **Stage 3 is delivery of the placenta**
- **Phase 4 oxytocin constricts spiral arterioles to stop bleeding**
    - Falling estrogen and progesterone shrink the uterus and free prolactin to act

![[Repro/Other/Media/Lecture Slides Photos/R5/Fetal Hypothalamic Pituitary Adrenal Axis - Diagram.webp|480]]

*Lecture Slides Photos, R5 · Fetal hypothalamic–pituitary–adrenal axis, RLS p. 25, the source slide clips the right edge*

![[Repro/Other/Media/Lecture Slides Photos/R5/Cervical Stretch Oxytocin Positive Feedback - Diagram.webp|520]]

*Lecture Slides Photos, R5 · Cervical stretch and oxytocin positive feedback, RLS p. 26*

![[Repro/Other/Media/Lecture Slides Photos/R5/Phases of Parturition and Stages of Labor full slide - Diagram.webp|700]]

*Lecture Slides Photos, R5 · Phases of parturition and stages of labor, RLS p. 27*

![[Repro/Other/Media/3rd Party/R5/Cervical effacement & dilation - Diagram.webp|520]]

*3rd Party, R5 and R6 · Diagram · Cervical effacement and dilation*

![[Repro/Other/Media/3rd Party/R6/Hypothalamic-pituitary axis- oxytocin - Diagram.webp|420]]

*3rd Party, R6 · Diagram · Hypothalamic-pituitary axis, oxytocin*

*Further reading:* [[Repro/Other/Study Material/Concepts/Parturition and Lactation Positive Feedback|parturition and lactation positive feedback]] · [[Repro/Other/Study Material/Concepts/Phases of Parturition and Stages of Labor|phases of parturition and stages of labor]] · [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · [[R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes|R6 detailed notes]]

## 13. Lactation

*Delivery removes the placental steroid block, so lactation is the next link in the same oxytocin and prolactin story*

| Topic | High-yield points |
|---|---|
| **Onset** | **Estrogen and progesterone block prolactin until delivery** |
| **Milk cells** | **Epithelial cells make milk under prolactin**<br>**Myoepithelial cells eject it under oxytocin** |
| **Suckling** | **Suckling drives both prolactin and oxytocin** |

- **Prolactin makes milk, oxytocin ejects it, and suckling drives both**
- Prolactin and oxytocin suppress GnRH, FSH, and LH in a nursing mother
    - The suppression is not permanent and fades after several months, so **lactation is not a reliable contraceptive**
- Stress that suppresses prolactin lowers milk production
    - Stress that suppresses oxytocin impairs let-down
- **The lecturer names postpartum depression and sympathetic stimulation as the most important psychological inhibitors of lactation**

![[Repro/Other/Media/Lecture Slides Photos/R5/Lactation full slide - Diagram.webp|600]]

*Lecture Slides Photos, R5 · Lactation is blocked in pregnancy and starts after delivery, RLS p. 32*

![[Repro/Other/Media/Lecture Slides Photos/R6/Mammary Gland Structure and Milk Ejection full slide - Diagram.webp|700]]

*Lecture Slides Photos, R6 · Mammary gland structure and milk ejection, RLS p. 10*

![[Repro/Other/Media/3rd Party/R6/Normal breast - Diagram and Histology.webp|420]]

*3rd Party, R5 and R6 · Diagram and histology · Normal breast*

![[Repro/Other/Media/3rd Party/R5/Milk production - Diagram.webp|620]]

*3rd Party, R5 and R6 · Diagram · Milk production*

![[Repro/Other/Media/3rd Party/R6/Prolactin function - Diagram.webp|560]]

*3rd Party, R6 · Diagram · Prolactin function*

![[Repro/Other/Media/3rd Party/R6/Stimulation of milk production and ejection - Diagram.webp|620]]

*3rd Party, R6 · Diagram · Stimulation of milk production and ejection*

![[Repro/Other/Media/3rd Party/R5/Acidophil hormones (PiG on Acid) - Pearl.webp|560]]

*3rd Party, R5 and R6 · Pearl · Acidophil hormones (PiG on Acid)*

![[Repro/Other/Media/3rd Party/R5/Breast milk passive immunity - Pearl.webp|560]]

*3rd Party, R5 and R6 · Pearl · Breast milk passive immunity*

*Further reading:* [[Repro/Other/Study Material/Concepts/Parturition and Lactation Positive Feedback|parturition and lactation positive feedback]] · [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · [[R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes|R6 detailed notes]]

## 14. Fetal circulation and the transition at birth

*After delivery the newborn must switch from placental to pulmonary gas exchange, which is a pressure story that starts with the fetal circuit*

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

- **Fetal blood flows from the umbilical vein through the ductus venosus, right atrium, and foramen ovale to the left heart for the heart and brain**
    - Right ventricular output crosses the ductus arteriosus
    - Two-thirds of aortic blood returns to the placenta
- **High pulmonary resistance comes from several sources**
    - Compressed vessels and fluid-filled lungs
    - Hypoxic vasoconstriction
    - Low NO and PGI2 and high TXA2
- Fetal breathing aids lung development but is not gas exchange
- **The lecturer says students need to know how pulmonary and placental resistance set the fetal pressures**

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

- **Cord clamping raises systemic resistance and lung expansion drops pulmonary resistance 5 to 10 times, which reverses heart pressures and ends the fetal right-to-left shunts**
- **The foramen ovale shuts as a one-way valve**
- **The ductus arteriosus constricts as placental PGE2 stops and oxygen rises**
- A patent foramen ovale or ductus arteriosus fails to close, and the key puts the first effect on the right heart
    - **Indomethacin and ibuprofen promote ductal closure in premature infants**

![[Repro/Other/Media/Lecture Slides Photos/R7/Fetal Circulation - Diagram.webp|560]]

*Lecture Slides Photos, R7 · Fetal circulation, RLS p. 5*

![[Repro/Other/Media/Lecture Slides Photos/R7/Pulmonary Vascular Resistance Fetus to Adult - Diagram.webp|440]]

*Lecture Slides Photos, R7 · Pulmonary vascular resistance from fetus to adult, RLS p. 6, source Cabral and Belik 2013*

![[Repro/Other/Media/3rd Party/R7/Fetal circulatory shunts - Diagram.webp|520]]

*3rd Party, R7 · Diagram · Fetal circulatory shunts*

![[Repro/Other/Media/3rd Party/R7/Right vs left heart pressure in fetal circulation - Pearl.webp|560]]

*3rd Party, R7 · Pearl · Right vs left heart pressure in fetal circulation*

![[Repro/Other/Media/Lecture Slides Photos/R7/Transition to Neonatal Circulation full slide - Diagram.webp|700]]

*Lecture Slides Photos, R7 · Transition to the neonatal circulation after cord clamping, RLS p. 7, source Josephsen and Strand 2017*

![[Repro/Other/Media/Lecture Slides Photos/R7/Summary of Transition to Neonatal Circulation - Diagram.webp|640]]

*Lecture Slides Photos, R7 · Summary of the transition from fetal to neonatal circulation, RLS p. 9*

![[Repro/Other/Media/3rd Party/R7/Postnatal adaptation of fetal circulation - Table.webp|620]]

*3rd Party, R7 · Table · Postnatal adaptation of fetal circulation*

![[Repro/Other/Media/3rd Party/R7/Ductus arteriosus mnemonic - Pearl.webp|560]]

*3rd Party, R7 · Pearl · Ductus arteriosus mnemonic*

![[Repro/Other/Media/3rd Party/R7/Ductus arteriosus patency and prostaglandins (FEEtal) - Pearl.webp|560]]

*3rd Party, R7 · Pearl · Ductus arteriosus patency and prostaglandins (FEEtal)*

*Further reading:* [[Repro/Other/Study Material/Concepts/Fetal to Neonatal Circulatory Transition|fetal to neonatal circulatory transition]] · [[R7 Neo-Natal Physiology - Detailed Notes|R7 detailed notes]]

## 15. The newborn lung, heart, temperature, and bilirubin

*With the circuit switched, the newborn lung, heart, heat production, and bilirubin handling decide early adaptation*

| Topic | High-yield points |
|---|---|
| **APGAR** | Appearance, pulse, grimace, activity, respiration at 1 and 5 minutes<br>**7 to 10 normal, 4 to 6 moderately depressed, 0 to 3 resuscitate** |
| **Neonatal heart** | Less compliant and less contractile<br>**Parasympathetic dominant, so stress gives bradycardia and output depends on heart rate** |
| **Thermogenesis** | **Brown fat non-shivering thermogenesis through β receptors, T3, and UCP1** |
| **Jaundice** | More bilirubin from short red cell life<br>Less clearance from low UGT1A1, resolving in the first week |

- **Surfactant from type II cells at 24 to 28 weeks lowers surface tension, and its lack causes respiratory distress syndrome**
- **Few infants reach an APGAR of 10 at 1 minute, whereas most reach 10 at 5 minutes**
- Neonatal output is heart rate dependent because stroke volume is fixed
    - The rise in heart rate comes from adrenal catecholamines
- **Unconjugated bilirubin is neurotoxic and causes kernicterus**
    - Phototherapy makes water-soluble photoisomers
- Pathological jaundice causes need only be recognized by name
- **The lecturer says to focus on circulation and its transition and on the lung and surfactant**

![[Repro/Other/Media/Lecture Slides Photos/R7/Pulmonary Surfactant Alveolar Surface Tension - Diagram.webp|560]]

*Lecture Slides Photos, R7 · Pulmonary surfactant and alveolar surface tension, RLS p. 8*

![[Repro/Other/Media/3rd Party/R7/Stages of lung development - Diagram.webp|640]]

*3rd Party, R7 · Diagram · Stages of lung development*

![[Repro/Other/Media/3rd Party/R7/Antenatal glucocorticoids for fetal lung maturity - Pearl.webp|560]]

*3rd Party, R7 · Pearl · Antenatal glucocorticoids for fetal lung maturity*

![[Repro/Other/Media/Lecture Slides Photos/R7/Thermoregulation Control Pathways in Neonates - Diagram.webp|560]]

*Lecture Slides Photos, R7 · Control of heat production and heat loss, RLS p. 12*

![[Repro/Other/Media/Lecture Slides Photos/R7/Non-Shivering Thermogenesis via BAT full slide - Diagram.webp|700]]

*Lecture Slides Photos, R7 · Non-shivering thermogenesis through brown adipose tissue, RLS p. 13*

![[Repro/Other/Media/3rd Party/R7/Newborn protection against cooling - Pearl.webp|560]]

*3rd Party, R7 · Pearl · Newborn protection against cooling*

![[Repro/Other/Media/Lecture Slides Photos/R7/Bilirubin Metabolism - Diagram.webp|520]]

*Lecture Slides Photos, R7 · Bilirubin metabolism in adults, RLS p. 14*

![[Repro/Other/Media/Lecture Slides Photos/R7/Unconjugated vs Conjugated Bilirubin - Diagram.webp|440]]

*Lecture Slides Photos, R7 · Unconjugated versus conjugated bilirubin, RLS p. 14*

![[Repro/Other/Media/Lecture Slides Photos/R7/Neonatal Jaundice - Clinical Photo.webp|380]]

*Lecture Slides Photos, R7 · Jaundiced newborn, RLS p. 15*

![[Repro/Other/Media/3rd Party/R7/APGAR mnemonic - Pearl.webp|560]]

*3rd Party, R7 · Pearl · APGAR mnemonic*

![[Repro/Other/Media/3rd Party/R7/Calculation of the Apgar score - Table.webp|620]]

*3rd Party, R7 · Table · Calculation of the Apgar score*

*Further reading:* [[Repro/Other/Study Material/Concepts/Non-Shivering Thermogenesis|non-shivering thermogenesis]] · [[Repro/Other/Study Material/Concepts/Neonatal Bilirubin Metabolism|neonatal bilirubin metabolism]] · [[R7 Neo-Natal Physiology - Detailed Notes|R7 detailed notes]]

## 16. Breast and pelvic examination

*Clinical examination turns the anatomy and physiology above into a practiced sequence*

> [!summary] Task trainer core
> - The Oct 29 session practices breast and pelvic exams on task trainers before the GU/GYN standardized patient workshops
> - Patient-centered communication frames each step

| Exam | Sequence |
|---|---|
| **Breast** | Seated inspection, axillary nodes in four areas, supine palpation, nipple and areola |
| **Pelvic** | External exam, speculum exam, bimanual exam, then rectovaginal exam in the reading |

- **The vertical strip pattern is the best validated technique for detecting breast masses**
    - The trainers instructor calls the strip technique the recommended breast palpation method
- **Insert the speculum all the way before opening it**
    - **Cervical motion tenderness suggests cervicitis or pelvic inflammatory disease**
- Use only water-based lubricant on the models, and no Pap smear kits are used on them
- Words to use include palpate, examine, check, and relax your legs out to the side
- **Bearing down is increased intra-abdominal pressure and clamping down is levator ani contraction**
- All providers should have a chaperone for a pelvic exam
    - Wording should be neutral such as normal or healthy
    - Say foot pedal rather than stirrup
- A skilled OB/GYN feels normal ovaries only about half the time
- The normal ovary is about the size of an almond and the cervix feels like the tip of the nose

![[Repro/Other/Media/Lecture Slides Photos/RX/Speculum Types Graves Duckbill - Photo.webp|420]]

*Lecture Slides Photos, RX · A Graves or duckbill speculum, Stanford Medicine 25 pelvic exam page capture*

![[Repro/Other/Media/Lecture Slides Photos/RX/Pederson vs Graves Speculum Sizes - Diagram.webp|560]]

*Lecture Slides Photos, RX · Pederson versus Graves speculum, Stanford Medicine 25 pelvic exam page capture*

![[Repro/Other/Media/Lecture Slides Photos/RX/Position of Uterus - Diagram.webp|420]]

*Lecture Slides Photos, RX · Positions of the uterus from retroverted to anteverted, Stanford Medicine 25 pelvic exam page capture*

| ![[Repro/Other/Media/Lecture Slides Photos/RX/Lichen Sclerosis - Clinical Photo.webp\|215]] | ![[Repro/Other/Media/Lecture Slides Photos/RX/Yeast Vulvovaginitis - Clinical Photo.webp\|215]] | ![[Repro/Other/Media/Lecture Slides Photos/RX/Trichomonas Strawberry Cervix - Clinical Photo.webp\|215]] |
|:--:|:--:|:--:|
| *Lecture Slides Photos, RX · Lichen sclerosis* | *Lecture Slides Photos, RX · Yeast vulvovaginitis* | *Lecture Slides Photos, RX · Trichomonas infection with a strawberry cervix* |

*Further reading:* [[Repro/Other/Study Material/Concepts/Breast and Pelvic Exam Sequence|breast and pelvic exam sequence]] · [[RX Gyn Task Trainers Guide - Detailed Notes|RX detailed notes]]

## 17. Histology of the reproductive tract

*After the cycle, gametogenesis, and the placenta, the same structures are recognized on slides before disease changes them*

> [!summary] Exam core
> - **Recognize ovarian and endometrial structures on slides and tie them to function, since questions may give terms, labeled images, or unlabeled images**
> - **Straight glands mean proliferative endometrium and coiled glands with subnuclear vacuoles mean secretory endometrium**

| Topic | High-yield points |
|---|---|
| **Ovary** | Follicles only in the cortex, medulla has none<br>Germinal epithelium is simple cuboidal and does not make gametes |
| **Graafian follicle** | Primary oocyte before the LH surge, secondary oocyte in metaphase II after it<br>Theca interna androgens, granulosa aromatase estrogens, inhibin from granulosa cells |
| **Corpus luteum** | Pale granulosa lutein and darker theca lutein cells<br>Mainly progesterone, degenerates in 10 to 14 days to corpus albicans |
| **Endometrium** | Functionalis sheds and basalis regenerates<br>Proliferative has mitoses, secretory has coiled glands and edema |
| **Cervix** | Endocervix columnar, ectocervix non-keratinized squamous<br>Transformation zone sits between the original and new SCJ |
| **Testis and prostate** | Sertoli cells FSH and blood-testis barrier, Leydig cells LH and testosterone<br>p63 outlines prostate basal cells |

- Immature squamous cells of the transformation zone are most susceptible to HPV, and E6 and E7 act through p53 and RB
- Loss of prostate basal cell staining is suspicious and warrants further evaluation without being a diagnosis
    - Testicular atrophy loses the dense multilayered germinal epithelium

![[Repro/Other/Media/Lecture Slides Photos/R9/Proliferative vs Secretory vs Premenstrual Endometrium - Histology.webp|560]]

*Lecture Slides Photos, R9 · Proliferative, secretory, and premenstrual endometrium, RLS p. 25*

![[Repro/Other/Media/Lecture Slides Photos/R9/Graafian Follicle Labeled - Histology.webp|460]]

*Lecture Slides Photos, R9 · Labeled Graafian follicle for the testing example, RLS p. 7*

![[Repro/Other/Media/Lecture Slides Photos/R9/Cervical Squamocolumnar Junction Metaplasia - Histology.webp|460]]

*Lecture Slides Photos, R9 · Columnar glandular cells, squamocolumnar junction, and squamous metaplasia, RLS p. 30, Robbins Fig 22.12*

![[Repro/Other/Media/Lecture Slides Photos/R9/Normal Prostate p63 Immunostain - Histology.webp|460]]

*Lecture Slides Photos, R9 · First case with anti-p63 immunostain, RLS p. 42*

> [!note] What the lecturer stresses
> - The lecturer stresses telling the cycle phase from the endometrial glands, using the squamocolumnar junction as the remodeling interface, and checking nuclear size and staining on a Pap smear

*Further reading:* [[Repro/Other/Study Material/Concepts/Cervical Transformation Zone and HPV Susceptibility|Cervical Transformation Zone and HPV Susceptibility]] · [[R9 Reproductive Histology - Detailed Notes|R9 detailed notes]]

## 18. Puberty and its disorders

*Mature histology and feedback loops begin with puberty, so the axes and stages that start the cycle come next*

> [!summary] Exam core
> - **Adrenarche is the HPA axis and gonadarche is the HPG axis, and pulsatile GnRH during sleep starts gonadarche**
> - **Tanner 1 is prepubertal, hair and breast or genitals are staged separately, and delayed puberty is no breasts by 13, no menses by 15, or no testicular enlargement by 14**
> - **SMR 1 is prepubertal with no stage 0, and testicular enlargement or thelarche is the first definitive sign of central puberty**
> - **A GnRH agonist is continuous GnRH that downregulates receptors, is started only after puberty begins, and is not indefinite because bone needs sex steroids**

| Topic | High-yield points |
|---|---|
| **Adrenarche** | DHEA from the zona reticularis at 6 to 8 years<br>Pubic and axillary hair, odor, acne |
| **Gonadarche** | Thelarche, menarche, spermarche<br>FSH to Sertoli cells, LH to Leydig cells |
| **Timing** | Breast bud about 11, menarche about 2 years later<br>Boys start with testicular enlargement and have a larger growth spurt |
| **Delayed puberty** | Functional hypogonadotropic hypogonadism, constitutional delay with delayed bone age, IHH or Kallmann, gonadal insufficiency with high gonadotropins |
| **Precocious puberty** | Breast or pubic hair before 8, testes before 9, menarche before 10<br>Idiopathic central is most common and is treated with GnRH agonists |
| **Staging** | 3 mL testes with no hair is SMR 1, 10 mL with sparse coarse hair is SMR 3 |
| **Hair** | Stage 2 downy, stage 3 coarse and sparse, stage 4 adult in the pubic V, stage 5 to the thighs |
| **Breast** | Stage 2 bud, stage 3 whole mound, stage 4 mound on mound |
| **Drug** | Leuprolide every 1, 3, or 6 months, effective equally |
| **Monitoring** | LH, FSH, and sex steroids at baseline and on treatment, plus clinical response |

![[Repro/Other/Media/Lecture Slides Photos/R13/Sequence of Pubertal Events by Sex - Diagram.webp|560]]

*Lecture Slides Photos, R13 · Sequence of pubertal events in males and females, RLS p. 26*

![[Repro/Other/Media/Lecture Slides Photos/R14.2/SMR Female Breast and Pubic Hair Stages - Diagram.webp|420]]

*Lecture Slides Photos, R14.2 · Female breast and pubic hair stages, RLS p. 10*

- Anovulatory cycles are normal for 2 to 4 years after menarche, and prolonged heavy bleeding can cause severe anemia
- Screen the thyroid with any abnormal period
- Gender-affirming care is not on the exam per the lecturer

- Test questions give concordant findings and exact testicular volumes need not be memorized
- Treatment typically lasts about 2 years

> [!note] What the lecturer stresses
> - The lecturer says to store the HPG axis in your head and to record two Tanner stages, and says testicular volumes and the gender-affirming effect tables need not be memorized

*Further reading:* [[Repro/Other/Study Material/Concepts/Pubertal Axes Adrenarche and Gonadarche|pubertal axes]] · [[Repro/Other/Study Material/Concepts/Tanner Staging and Pubertal Sequence|Tanner staging]] · [[Repro/Other/Study Material/Concepts/Delayed Versus Precocious Puberty|delayed versus precocious puberty]] · [[Repro/Other/Study Material/Concepts/GnRH Agonist Mechanism and Monitoring|GnRH agonists]] · [[R13 Puberty and Transgender Health - Detailed Notes|R13 detailed notes]] · [[R14.2 Puberty Case Study - Detailed Notes|R14.2 detailed notes]]

## 19. Amenorrhea and the anovulation workup

*Once puberty has started the axis, failure of cycles is worked up from the pregnancy test and thyroid down to the uterus*

> [!summary] Exam core
> - **A regular cycle means the whole HPO axis works, so irregular cycles are worked up as anovulation from the head down after a pregnancy test, TSH, and prolactin**
> - **The progestin challenge sorts the cause, with bleeding meaning PMOS, no bleed after estrogen and progestin meaning Asherman syndrome, and high FSH meaning primary ovarian insufficiency**

| Topic | High-yield points |
|---|---|
| **Secondary amenorrhea** | 6 months or 3 cycles after menarche, pregnancy is the number one cause<br>Hypothalamic functional causes total 35% and PCOS is 30% alone |
| **Prolactinoma** | Galactorrhea, amenorrhea, infertility, headache, visual change<br>Dopamine agonists first, surgery only if medicine fails |
| **PMOS** | Two of androgen excess, ovulatory dysfunction, and polycystic ovaries<br>Insulin resistance, endometrial cancer from unopposed estrogen |
| **Asherman versus Sheehan** | Both follow postpartum hemorrhage, and the ability to breastfeed separates them |
| **POI** | Ovarian failure under 40 with high FSH, karyotype and FMR1 testing |
| **Primary amenorrhea** | By 15 with normal development or by 13 with none, worked up from the feet up<br>Uterus, vagina, breasts, and FSH, with 46,XY CAIS versus 46,XX Müllerian agenesis |

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    N0["Irregular cycles or no menses"]
    N1["Pregnancy test, TSH,<br/>and prolactin"]
    N2(["Bleeds after a<br/>progestin challenge?"])
    N3["Anovulation with estrogen present<br/>PMOS"]
    N4(["Bleeds after estrogen<br/>then progestin?"])
    N5["No outflow bleed<br/>Asherman syndrome"]
    N6(["FSH high?"])
    N7["Primary ovarian insufficiency"]
    N0 --> N1
    N1 --> N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N4
    N4 -->|"no"| N5
    N4 -->|"yes"| N6
    N6 -->|"yes"| N7
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class N3,N7 out
    class N5 warn
    class N0,N1,N2,N4,N6 dec
```

*Course study map of the secondary amenorrhea workup using the progestin challenge and FSH*

![[Repro/Other/Media/Lecture Slides Photos/R19/Primary Amenorrhea Algorithm - Algorithm.webp|620]]

*Lecture Slides Photos, R19 · Full primary amenorrhea algorithm, RLS p. 171*

- Turner syndrome is 45,X with streak gonads, no breasts, and high FSH, with coarctation, horseshoe kidney, hypothyroidism, and deafness
- Complete AIS has breasts from peripheral conversion, no pubic hair, normal to high testosterone, and gonadectomy at 16 to 18
- Imperforate hymen bulges with Valsalva, whereas a transverse vaginal septum does not

> [!note] What the lecturer stresses
> - The lecturer says secondary amenorrhea is much more clinically important, calls the three hypothalamic causes a very common test thing, and says Kallmann syndrome, the practice cases, the details of the May 2026 PMOS renaming, and the exact challenge duration are not required

*Further reading:* [[Repro/Other/Study Material/Concepts/Amenorrhea Algorithm Progestin Challenge and FSH|amenorrhea algorithm, progestin challenge, and FSH]] · [[R19 Clinical Gyn Primary and Secondary Amenorrhea - Detailed Notes|R19 detailed notes]]

## 20. Menopause in the clinic

*The same workup logic carries into the end of reproductive life, where flushing needs a broad differential before menopause is accepted*

> [!summary] Exam core
> - **Flushing needs a broad differential, with hypertension and spells pointing to pheochromocytoma, diarrhea to carcinoid, drenching night sweats to Hodgkin lymphoma or TB, and weight loss with tremor to hyperthyroidism, before perimenopause is accepted**
> - **Menopause is a retrospective clinical diagnosis from follicle loss, estradiol is the premenopausal estrogen and estrone the postmenopausal one, hormone therapy is only for intolerable symptoms, and paroxetine is the only FDA-approved nonhormonal drug**

| Topic | High-yield points |
|---|---|
| **Diagnosis** | 12 months without menses, FSH over 30, symptoms better than estradiol |
| **Physiology** | Atresia not ovulation, FSH rises years early, thermoneutral zone narrows |
| **Symptoms** | Vasomotor in 75%, genitourinary progressive in 10–40%, primary osteoporosis from osteoclasts |
| **POI** | Under 40, 1 in 100, idiopathic mostly, hormone replacement to about 50 |
| **Treatment** | Lifestyle first, hormones for intolerable symptoms, progestogen if uterus, under 60 or within 10 years |
| **Athlete** | Energy deficit, low pulsatile GnRH, check pregnancy, TSH, prolactin |

![[Repro/Other/Media/Lecture Slides Photos/R30/FSH and Estradiol Around Final Menstrual Period - Diagram.webp|460]]

*Lecture Slides Photos, R30 · FSH and estradiol around the final menstrual period, RLS p. 36*

- The lecturer calls the estradiol versus estrone question, clomiphene for PCOS infertility, and paroxetine test questions, and says the pheochromocytoma test statistics and rare flushing causes need not be memorized

*Further reading:* [[Repro/Other/Study Material/Concepts/Flushing Differential by Systemic Cause|Flushing Differential by Systemic Cause]] · [[Repro/Other/Study Material/Concepts/Hormone Therapy Timing Hypothesis and Contraindications|Hormone Therapy Timing Hypothesis and Contraindications]] · [[Repro/Other/Study Material/Drugs/Paroxetine|Paroxetine]] · [[R30 Mystery Illness - Detailed Notes|R30 detailed notes]]

## 21. Sex hormone pharmacology

*Cycle failure and menopause lead to the drugs that mimic, block, or suppress sex steroids*

> [!summary] Exam core
> - **Ethinyl estradiol and 19-nortestosterone progestins work orally because of the 17-ethinyl group, and combination pills block the mid-cycle estrogen positive feedback to prevent ovulation**
> - **Estrogen raises VTE risk that factor V Leiden multiplies, and smoking, diabetes, and hypercholesterolemia multiply the MI risk**
> - **The -lutamide antiandrogens block the androgen receptor, need a GnRH analog, and cause gynecomastia, abiraterone blocks 17-hydroxylase and needs prednisone, and finasteride and dutasteride block DHT formation without helping prostate cancer**
> - **Aromatase inhibitors are first line for postmenopausal ER-positive breast cancer with osteoporosis as the cost, tamoxifen raises VTE and uterine cancer risk, raloxifene suits osteoporosis, fulvestrant is a pure antagonist, and mifepristone then misoprostol ends pregnancy within 7 weeks**

### Estrogens, progestins, contraceptives, and androgens

| Topic | High-yield points |
|---|---|
| **SERMs** | Tamoxifen and raloxifene antagonize breast and agonize liver and bone<br>Fulvestrant is a pure antagonist<br>Clomiphene blocks estrogen negative feedback |
| **Estrogens** | Estradiol has poor oral bioavailability<br>Conjugated estrogens for oral HRT, esterified depots IM<br>DES in utero raises reproductive cancer risk |
| **Progestins** | 21-carbon, 19-nortestosterone, drospirenone, and ulipristal as an SPRM |
| **Contraceptives** | Pill fails about 9% in year one, IUDs and implants under 1%<br>Progestin-only for women who cannot take estrogen |
| **Risks** | No routine factor V Leiden screening<br>Pills contraindicated in the first 21 days postpartum |
| **Androgens** | Testosterone esters in oil, oral 17-alkylated drugs with liver toxicity<br>Danazol treats hereditary angioedema |

![[Repro/Other/Media/Lecture Slides Photos/R20/DVT Rate with Oral Contraceptives and Factor V Leiden - Diagram.webp|420]]

*Lecture Slides Photos, R20 · DVT rate with the pill and factor V Leiden, RLS p. 41*

- Pills lower endometrial and ovarian cancer risk and acne, and modestly raise breast and cervical cancer risk
- Hydroxyprogesterone caproate lowers preterm birth risk and tocolytics are limited to 48 hours
- The antiandrogen, antiestrogen, and abortifacient teaching is deferred to the next session

### Antagonists, synthesis inhibitors, and abortifacients

| Topic | High-yield points |
|---|---|
| **Antiandrogens** | Flutamide, bicalutamide, nilutamide, enzalutamide, castration-resistant prostate cancer |
| **Resistance** | Androgen receptor mutation turns the antagonist into an agonist |
| **Synthesis inhibitors** | Abiraterone with prednisone, ketoconazole, spironolactone for hirsutism |
| **5-alpha reductase inhibitors** | BPH and baldness, small PSA drop |
| **SERMs** | Tamoxifen, raloxifene, clomiphene, all raise VTE risk |
| **Aromatase inhibitors** | Anastrozole, letrozole, exemestane, adrenal androgens and adipose aromatase after menopause |
| **Fulvestrant** | Pure ER antagonist for resistant disease |
| **Abortion** | Mifepristone 600 micrograms, misoprostol 400 micrograms 2 days later, 95% effective in 7 weeks |

![[Repro/Other/Media/Lecture Slides Photos/R25/Aromatase Inhibitors Mechanism - Diagram.webp|560]]

*Lecture Slides Photos, R25 · Aromatase inhibitors and the androgen to estrogen conversion, RLS p. 66*

- Depression is not a relative contraindication to estrogen-containing contraceptives, and the adrenal is the postmenopausal androgen source

> [!note] What the lecturer stresses
> - The lecturer says the progestin-by-progestin differences and the conjugated estrogen dose need not be memorized
> - The lecturer says to remember the antagonist and aromatase inhibitor names, polls four exam facts, and says bazedoxifene will not be tested

*Further reading:* [[Repro/Other/Study Material/Concepts/Hormonal Contraceptive Methods Compared|contraceptive methods]] · [[Repro/Other/Study Material/Concepts/Estrogen Contraceptive Risk and Factor V Leiden|contraceptive risk]] · [[Repro/Other/Study Material/Concepts/Sex Steroid Receptors and SERMs|SERMs]] · [[Repro/Other/Study Material/Concepts/Breast Cancer Endocrine Therapy SERMs Aromatase Inhibitors and Fulvestrant|Breast Cancer Endocrine Therapy]] · [[Repro/Other/Study Material/Concepts/Prostate Cancer Antiandrogen Therapy and Resistance|Prostate Cancer Antiandrogen Therapy and Resistance]] · [[R20 Sex Hormones Pharm - Detailed Notes|R20 detailed notes]] · [[R25 Sex Hormones Pharmacology III - Detailed Notes|R25 detailed notes]]

## 22. Anatomy, anomalies, and imaging of the genitourinary tract

*Drug targets sit in structures whose development and imaging appearance explain the anomalies that follow*

> [!summary] Exam core
> - **Complete mole is diploid and paternal with no fetus, and partial mole is triploid with a nonviable fetus, a repeated Step 1 target**

| Topic | High-yield points |
|---|---|
| **Prostate and urethra** | Central zone closes prostatic ducts in urination<br>Prostate and bladder sphincters close the urethra in ejaculation |
| **XY tract** | SRY at 6 weeks, Sertoli AMH at 6 to 7 weeks, Leydig testosterone at 9 weeks |
| **Complete AIS** | 46,XY, testes, no uterus, blind pouch, 76% of AIS<br>Testosterone aromatized to estrogen gives breasts and bone mass |
| **Testis** | Gubernaculum pulls the testis down by week 33<br>Intravaginal torsion has a 4 to 6 hour window |
| **Müllerian anomalies** | Formation fails gives unicornuate, fusion fails gives didelphys or bicornuate, resorption fails gives septate<br>Look for unilateral renal agenesis |
| **Endometrium on US** | Thin early, triple line near ovulation, thick hyperechoic secretory |
| **1 CAIS** | Complete form most common, testes give hormones for body shape and bone mass, no endometrial cancer risk |

![[Repro/Other/Media/Lecture Slides Photos/R11/Mullerian Duct Anomalies Uterus full slide - Diagram.webp|620]]

*Lecture Slides Photos, R11 · Müllerian duct anomalies of the uterus, RLS p. 30*

![[Repro/Other/Media/Lecture Slides Photos/R32/CAIS Blind Ending Vaginal Pouch MRI - Radiograph.webp|330]] ![[Repro/Other/Media/Lecture Slides Photos/R32/CAIS Undescended Testes MRI - Radiograph.webp|330]]

*Lecture Slides Photos, R32 · CAIS sagittal MRI with blind-ending vaginal pouch (left) and axial MRI with undescended testes (right), RLS p. 2*

![[Repro/Other/Media/Lecture Slides Photos/R32/Bicornuate Uterus MRI - Radiograph.webp|330]] ![[Repro/Other/Media/Lecture Slides Photos/R32/Bicornuate Uterus HSG - Radiograph.webp|330]]

*Lecture Slides Photos, R32 · Bicornuate uterus on MRI (left) and hysterosalpingogram (right), RLS p. 13*

- A vaginal septum occurs in up to 70% of didelphys and can tear at first intercourse
- Factor V Leiden, antiphospholipid antibodies, and protein C antibodies are other causes of first trimester loss

> [!note] What the lecturer stresses
> - The lecturer says the menstrual cycle will be heavily tested, repeats Step 1 for the mole genetics and presentation, and says transvaginal image acquisition is not required
> - The annotated slides add that memorizing the term bell clapper deformity is not required and that detailed testicular hormonal regulation is beyond this lecture

*Further reading:* [[Repro/Other/Study Material/Concepts/Complete Versus Partial Hydatidiform Mole|Complete Versus Partial Hydatidiform Mole]] · [[Repro/Other/Study Material/Concepts/Mullerian Duct Anomalies and Their Clinical Consequences|Müllerian Duct Anomalies and Their Clinical Consequences]] · [[Repro/Other/Study Material/Concepts/Testicular Descent and Torsion|Testicular Descent and Torsion]] · [[R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes|R11 detailed notes]] · [[R32 GU Radiology Cases - Detailed Notes|R32 detailed notes]]

## 23. Genital infections and vulvovaginal lesions

*Normal vaginal flora and epithelium are the baseline for the infections and vulvar lesions that disrupt them*

> [!summary] Exam core
> - **Four infections each have a recognition clue, curdlike discharge with shish kebab for Candida, clue cells with pH above 4.5 for BV, yellow-green discharge with strawberry cervix for Trichomonas, and triple M for herpes**
> - **Classic VIN is HPV 16 positive and younger, and differentiated VIN is HPV negative, older, and p53 mutated**

| Topic | High-yield points |
|---|---|
| **Candida** | Diabetes, steroids, antibiotics, and OCPs predispose<br>PAS hyphae in keratin, microabscess prompts a search |
| **Bacterial vaginosis** | Lactobacilli fall and *Gardnerella* rises<br>Whiff test, clue cells covered past the cell margin |
| **Trichomonas** | Flagellated pear-shaped protozoan, 4 anterior and 1 posterior flagella<br>Wet mount motility, ghost-like on Pap, culture most sensitive |
| **Herpes** | Latent in lumbosacral ganglia<br>Biopsy the blister margin, Tzanck preparation |
| **Lichens** | Sclerosus has thin epidermis and pink sclerotic dermis<br>Simplex chronicus has acanthosis without atypia |
| **Condyloma** | HPV 6 and 11 with koilocytes<br>Do not confuse with syphilitic condyloma latum |
| **Vaginal tumors** | VAIN shows p16 block positivity<br>Clear cell carcinoma follows in utero DES<br>Vaginal squamous carcinoma is usually secondary |
| **2 Child with discharge** | Trichomonas, metronidazole once, treat partners, test for STIs, report |

![[Repro/Other/Media/Lecture Slides Photos/R10/Candida Shish Kebab Pap Smear - Histology.webp|420]]

*Lecture Slides Photos, R10 · Shish kebab pattern on Pap smear, RLS p. 13*

![[Repro/Other/Media/Lecture Slides Photos/R10/Clue Cells Wet Prep - Histology.webp|420]]

*Lecture Slides Photos, R10 · Clue cells and cells that are not clue cells on wet prep, RLS p. 21*

![[Repro/Other/Media/Lecture Slides Photos/R10/Trichomonas Pap Smear with Arrows - Histology.webp|420]]

*Lecture Slides Photos, R10 · Ghost-like Trichomonas marked by an arrow, RLS p. 28*

![[Repro/Other/Media/Lecture Slides Photos/R10/HSV Multinucleated Cell Molding - Histology.webp|420]]

*Lecture Slides Photos, R10 · Multinucleation, molding, and margination, RLS p. 35*

![[Repro/Other/Media/Lecture Slides Photos/R10/Classic vs Differentiated VIN full slide - Diagram.webp|620]]

*Lecture Slides Photos, R10 · Classic against differentiated VIN with their carcinomas, RLS p. 55*

- Extramammary Paget disease is an in situ neoplasm confirmed by mucicarmine or diastase-PAS, and wide excision is needed because it spreads laterally
- Papillary hidradenoma is benign and EMA, calponin, and SMA positive
    - Lichen sclerosus is not premalignant but slightly raises squamous cancer risk
- Ulcerated vulvar carcinoma can mimic an STD, so evaluation should not be delayed

> [!note] What the lecturer stresses
> - The lecturer says bold and red text marks the key words, calls shish kebab and yellow-green discharge keywords, and says the DES link must be remembered

*Further reading:* [[Repro/Other/Study Material/Concepts/Vaginitis and Genital Infection Discriminators|Vaginitis and Genital Infection Discriminators]] · [[Repro/Other/Study Material/Concepts/HPV-Positive and HPV-Negative Vulvar Neoplasia|HPV-Positive and HPV-Negative Vulvar Neoplasia]] · [[R10 Gyn Pathology I - Detailed Notes|R10 detailed notes]] · [[R29 GU and GI Diseases - Detailed Notes|R29 detailed notes]]

## 24. Cervical, uterine, and ovarian disease

*Infection and HPV lead into precancer and cancer of the cervix, then the endometrium and ovary where hormones and cell of origin decide the tumor*

> [!summary] Exam core
> - **HPV 6 and 11 are low risk and 16 and 18 are high risk, and vaccines never replace Pap screening**
> - **Type 1 endometrial carcinoma is estrogen driven from atypical hyperplasia, whereas type 2 serous carcinoma is TP53 mutated and aggressive**
> - **Ovarian cancer is silent and found late, with no screening in average-risk women, and a CA-125 to CEA ratio over 25 favors an ovarian primary, whereas endometrial cancer announces itself with postmenopausal bleeding and its incidence and mortality are rising**
> - **Germ cell tumors are named by marker, so LDH is dysgerminoma, AFP is yolk sac tumor, hCG is choriocarcinoma, and inhibin B with estradiol is granulosa cell tumor**
> - **Persistent high-risk HPV causes nearly all cervical cancers, E6 degrades p53 and E7 inactivates Rb, and any visible cervical lesion needs a biopsy and not just a Pap test**
> - **Stage IIIC1r cervical cancer is treated with definitive chemoradiation and not surgery, and GTN is suspected when hCG stays high after any pregnancy, with no biopsy of the vascular vaginal lesions**
> - **A malignant effusion that is CK7, PAX8, and CA125 positive and CDX2, TTF1, and calretinin negative is a Müllerian ovarian primary, here high-grade serous carcinoma with p16 and p53**
> - **A strawberry cervix with frothy green discharge in a child is Trichomonas and needs a mandated report, recurrent pneumothorax with painful menses is catamenial pneumothorax from endometriosis, and prostate cancer loses the basal layer**
> - **Ovarian tumors follow cell of origin, epithelial tumors are cystic with omental caking and ascites, sex cord–stromal tumors (Meigs fibroma) and Krukenberg tumors are solid, and seminoma is a homogeneous hypoechoic testicular mass most common at 15–35**
> - **Unilateral renal agenesis points to a Müllerian anomaly such as bicornuate uterus, a solid mass with ascites and pleural effusion is Meigs syndrome, and a polyp has a single feeding vessel whereas a myoma has diffuse flow**

### Cervical and vulvar disease from HPV

| Topic | High-yield points |
|---|---|
| **LSIL** | Productive HPV infection with koilocytes, mitoses in the lower third<br>Regress 60%, persist 30%, HSIL 10% |
| **HSIL** | Mitoses above the lower third, CIN 2 and 3<br>0.5 to 1% yearly progression, 10% to carcinoma in 10 years |
| **HPV** | About 40 types, about 15 oncogenic, 16 is squamous and 18 is adenocarcinoma, Gardasil-9 covers 9 types |
| **Dysplasia** | LSIL or CIN 1 usually regresses, HSIL or CIN 2/3 is excised, acetowhite from vinegar and yellow from Lugol |
| **Cervical cancer** | Squamous 70–80%, adenocarcinoma 20–25%, PET for nodes, IIIC1r gets chemoradiation |
| **Vulvar cancer** | Squamous 80–90%, melanoma 5%, HPV-associated or dVIN pathway, inguinal nodes first |
| **Vulvar Paget** | Usually in situ, wide local excision, recurrence up to about 60% |

![[Repro/Other/Media/Lecture Slides Photos/R12/Spectrum of CIN with caption - Histology.webp|560]]

*Lecture Slides Photos, R12 · Spectrum of CIN from normal epithelium to CIN III, RLS p. 26*

![[Repro/Other/Media/Lecture Slides Photos/R28/Vulvar Cancer Pathways HPV Associated vs Independent - Diagram.webp|620]]

*Lecture Slides Photos, R28 · HPV-associated and HPV-independent vulvar progression, RLS p. 19*

### Endometrial and uterine disease

| Topic | High-yield points |
|---|---|
| **Endometrial hyperplasia** | Prolonged estrogen, 1 to 3% cancer risk without atypia and 25 to 50% with atypia<br>PTEN, KRAS, and beta-catenin |
| **Endometrial carcinoma** | Type 1 endometrioid with PTEN, type 2 serous with TP53<br>No stroma between glands separates carcinoma from hyperplasia |
| **Postmenopausal bleeding** | Always evaluated, about 9% are endometrial cancer, ultrasound or endometrial sampling |
| **Endometrial cancer** | Obesity, diabetes, unopposed estrogen, EIN precursor, endometrioid about 80%, serous about 40% of deaths |
| **Treatment** | Hysterectomy with sentinel node mapping, adjuvant therapy by risk, recurrence at the vaginal cuff |
| **Uterus** | Fibroids by location, polyp has a single feeding vessel, saline sonography sorts cavity lesions |

![[Repro/Other/Media/Lecture Slides Photos/R27/Endometrial Hyperplasia Panels - Histology.webp|460]]

*Lecture Slides Photos, R27 · Panels A to D from proliferative endometrium to EIN, RLS p. 41*

![[Repro/Other/Media/Lecture Slides Photos/R32/Endometrial Polyp Single Feeding Vessel Ultrasound - Echo.webp|420]]

*Lecture Slides Photos, R32 · Endometrial polyp with a single feeding vessel on saline sonography, RLS p. 17*

### Ovarian tumors by cell of origin and marker

| Topic | High-yield points |
|---|---|
| **Ovarian epithelial** | Serous is the most common malignancy, with bilateral psammoma bodies<br>Type 2 high-grade serous arises from tubal STIC with p53 |
| **Endometriosis link** | Clear cell and endometrioid carcinomas of the ovary |
| **Germ cell** | Dysgerminoma matches seminoma<br>Yolk sac tumor shows Schiller-Duval bodies and AFP<br>Mature teratoma turns squamous carcinoma in about 1% |
| **Sex cord–stromal** | Granulosa cell tumor is estrogenic with Call-Exner bodies and inhibin<br>Sertoli-Leydig tumors are androgenic |
| **Metastatic** | Bilateral surface nodules, Krukenberg tumor with signet ring cells |
| **Ovarian histology** | About 90% epithelial, high-grade serous about 70% and likely tubal in origin, germ cell and sex cord–stromal under 5% each |
| **Endometriosis** | Raises clear cell and endometrioid ovarian cancer through endometriomas with ARID1A loss |
| **Germ cell tumors** | DEEP CT markers, Schiller-Duval bodies, fertility-sparing surgery, BEP |
| **Sex cord–stromal** | Granulosa estrogenic with Call-Exner bodies, Sertoli-Leydig androgenic, SCTAT with Peutz-Jeghers |
| **BRCA and Lynch** | BRCA1 17q and BRCA2 13q with risk-reducing BSO, Lynch with endometrial and colon cancer |
| **Ovary** | Epithelial 65–70%, mature teratoma cystic 95%, immature teratoma solid and malignant |
| **1 Pleural effusion** | Metastasis beats mesothelioma, high-grade serous carcinoma, BRCA about 90% of inherited cases |
| **3 Pneumothorax** | Vaginal endometriosis, catamenial pneumothorax, VATS |
| **6 Meigs** | Ovarian fibroma, ascites, transudative effusion that resolves after removal |
| **9 Follicle** | Hemorrhagic follicle is physiologic with a low-resistance active ovary |
| **10 Endometriosis** | Homogeneous endometrioma, adenomyosis in the junctional zone |

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    N0["Ovarian germ cell or<br/>stromal tumor"]
    N1["Dysgerminoma<br/>LDH"]
    N2["Yolk sac tumor<br/>AFP and Schiller-Duval bodies"]
    N3["Choriocarcinoma<br/>hCG"]
    N4["Granulosa cell tumor<br/>inhibin B and estradiol,<br/>Call-Exner bodies"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N4
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class N1,N2,N3,N4 out
    class N0 dec
```

*Course study map of ovarian tumor type by marker*

![[Repro/Other/Media/Lecture Slides Photos/R31/Epithelial Ovarian Tumors US and CT - Radiograph.webp|620]]

*Lecture Slides Photos, R31 · Complex mucinous epithelial tumor on ultrasound and CT, RLS p. 20*

![[Repro/Other/Media/Lecture Slides Photos/R32/Meigs Syndrome Ultrasound - Echo.webp|330]] ![[Repro/Other/Media/Lecture Slides Photos/R32/Meigs Syndrome Coronal CT - CT.webp|330]]

*Lecture Slides Photos, R32 · Solid ovarian mass on ultrasound (left) and coronal CT with effusion, mass, and ascites (right), RLS p. 15*

![[Repro/Other/Media/Lecture Slides Photos/R31/Mature Teratoma Gross - Gross.webp|330]] ![[Repro/Other/Media/Lecture Slides Photos/R31/Mature Teratoma CT - CT.webp|330]]

*Lecture Slides Photos, R31 · Mature teratoma gross specimen (left) and CT with fat and calcification (right), RLS p. 25*

![[Repro/Other/Media/Lecture Slides Photos/R12/Granulosa Cell Tumor Call-Exner Bodies - Histology.webp|420]]

*Lecture Slides Photos, R12 · Granulosa cell tumor with Call-Exner bodies, RLS p. 103*

![[Repro/Other/Media/Lecture Slides Photos/R29/Case 5 Bladder Biopsy 2 - Histology.webp|420]]

*Lecture Slides Photos, R29 · Case 5 bladder biopsy with muscle invasion, Case packet p. 11*

![[Repro/Other/Media/Lecture Slides Photos/R31/Germ Cell Tumor Classification Flowchart - Algorithm.webp|560]]

*Lecture Slides Photos, R31 · Germ cell tumor classification flowchart, RLS p. 23*

![[Repro/Other/Media/Lecture Slides Photos/R32/Bell Clapper Deformity and Torsion Illustration - Diagram.webp|460]]

*Lecture Slides Photos, R32 · Normal anatomy, bell clapper deformity, and torsion, RLS p. 6*

- Cervical screening cut deaths by 70 to 80% because lesions progress slowly and can be treated
    - Most HPV infections clear, 70% in 6 to 12 months and 90% in 24 months
- Fibroids are benign and estrogen sensitive, and leiomyosarcoma is rare, solitary, hemorrhagic, and mitotically active
    - Transformation of a fibroid to leiomyosarcoma is extremely rare
- Ovarian carcinoma is the deadliest pelvic cancer because 80% are found at stage III or IV
    - Stage I survival is 92% and there is no valid early detection

- The lecturer says the chemotherapy details, the stage-specific dysgerminoma plan, and the endometrial adjuvant risk tiers need not be memorized, but BEP may come up on exams

- The lecturer says the cervical staging details and the detailed GTN staging and scoring need not be memorized

- The lecturer calls sex cord–stromal tumors, Krukenberg tumors, Meigs syndrome, germ cell tumors, and their AFP and hCG markers Step 1 favorites, and says the minority-women mortality percentages need not be memorized

- The lecturer says Step 1 will ask direct versus indirect and femoral versus inguinal hernias and loves Meigs syndrome though it is rare

> [!note] What the lecturer stresses
> - The lecturer says to know at least a minimum base for every tumor, to remember only HPV 6, 11, 16, and 18, and that the screening guidelines, vaccine products, grading criteria, and immunostain panels are not for memorization
> - The lecturer calls inhibin, the BRCA chromosome locations, SCTAT with Peutz-Jeghers syndrome, and the ovarian mass with postmenopausal bleeding likely exam items

*Further reading:* [[Repro/Other/Study Material/Concepts/Cervical Squamous Lesions Screening and Vaccination|cervical lesions]] · [[Repro/Other/Study Material/Concepts/Type 1 and Type 2 Endometrial Carcinoma|endometrial carcinoma]] · [[Repro/Other/Study Material/Concepts/Unopposed Estrogen and Endometrial Neoplasia|unopposed estrogen]] · [[Repro/Other/Study Material/Concepts/Ovarian Tumors by Cell of Origin|ovarian tumors]] · [[Repro/Other/Study Material/Concepts/Ovarian Tumor Markers and Eponymous Histology|Ovarian Tumor Markers and Eponymous Histology]] · [[Repro/Other/Study Material/Concepts/Hereditary Gynecologic Cancer BRCA and Lynch|Hereditary Gynecologic Cancer BRCA and Lynch]] · [[Repro/Other/Study Material/Concepts/Cervical Cancer Staging and Treatment by Extent|Cervical Cancer Staging and Treatment by Extent]] · [[Repro/Other/Study Material/Concepts/Gestational Trophoblastic Neoplasia Clues and Molar Management|Gestational Trophoblastic Neoplasia Clues and Molar Management]] · [[Repro/Other/Study Material/Concepts/Case Review Immunostains and Basal Cell Markers|Case Review Immunostains and Basal Cell Markers]] · [[Repro/Other/Study Material/Concepts/Ovarian Mass Imaging Cystic Versus Solid Pattern|Ovarian Mass Imaging Cystic Versus Solid Pattern]] · [[Repro/Other/Study Material/Concepts/Postmenopausal Bleeding Imaging Polyp Versus Myoma Versus Hyperplasia|Postmenopausal Bleeding Imaging Polyp Versus Myoma Versus Hyperplasia]] · [[Repro/Other/Study Material/Concepts/Scrotal and Groin Swelling Imaging Discriminators|Scrotal and Groin Swelling Imaging Discriminators]] · [[Repro/Other/Study Material/Concepts/Adnexal Pain Hemorrhagic Follicle Versus Endometrioma and Adenomyosis|Adnexal Pain Hemorrhagic Follicle Versus Endometrioma and Adenomyosis]] · [[R12 Gyn Pathology II - Detailed Notes|R12 detailed notes]] · [[R27 Clinical GYN Oncology Part I - Detailed Notes|R27 detailed notes]] · [[R28 Clinical GYN Oncology Part II - Detailed Notes|R28 detailed notes]] · [[R29 GU and GI Diseases - Detailed Notes|R29 detailed notes]] · [[R31 Pathology of the GU System Radiology - Detailed Notes|R31 detailed notes]] · [[R32 GU Radiology Cases - Detailed Notes|R32 detailed notes]]

## 25. Trophoblastic disease and placental pathology

*Ovarian and endometrial neoplasia give way to the pregnancy-specific lesions of the placenta and its trophoblast*

> [!summary] Exam core
> - **Ectopic pregnancy is over 95% tubal, follows tubal damage such as PID, and can rupture at about 7 to 8 weeks with fatal hemorrhage**
> - **Complete mole is entirely paternal and p57 negative, partial mole is triploid 69 and p57 positive, and complete mole carries a 1 in 40 risk of choriocarcinoma**
> - **Septate uterus gives recurrent first trimester loss and is resectable, while bicornuate risks preterm labor**

| Topic | High-yield points |
|---|---|
| **Decidua** | Basalis under the placenta, capsularis around the sac, parietalis elsewhere |
| **Accreta spectrum** | Accreta to myometrium, increta into it, percreta through the serosa<br>Previous cesarean is the key risk and postpartum hemorrhage the threat |
| **Twins** | About 70% dizygotic and 30% monozygotic, membranes set by timing of the split |
| **Infection** | Ascending *E. coli*, *S. aureus*, GBS, hematogenous *Listeria*, syphilis, TORCH<br>PPROM before 32 weeks |
| **Complete mole** | 46,XX or XY paternal, avascular villi, circumferential trophoblast, p57 lost, 2.5% choriocarcinoma |
| **Partial mole** | 69 chromosomes, two villus populations, fetal parts, p57 retained |
| **Choriocarcinoma** | Hemorrhagic, hCG and keratin positive, no villi, early blood spread, chemosensitive |
| **Early pregnancy** | Yolk sac first sure sign at about 5.5 weeks<br>Cord replaces the yolk sac from week 5 |
| **GTD** | Mole snowstorm, hyperemesis, high beta hCG<br>Evacuate, follow serial beta hCG, use birth control |
| **Moles** | Complete 46,XX p57 negative, partial triploid p57 positive |
| **GTN** | Invasive mole, choriocarcinoma, PSTT, ETT, with hCG follow-up after suction D&C |

![[Repro/Other/Media/Lecture Slides Photos/R17/Origin of Complete and Partial Moles Diagram with Legend - Diagram.webp|560]]

*Lecture Slides Photos, R17 · Origin of complete and partial hydatidiform moles, RLS p. 15*

![[Repro/Other/Media/Lecture Slides Photos/R17/Complete Mole Vesicles Gross - Gross.webp|420]]

*Lecture Slides Photos, R17 · Complete mole vesicles, RLS p. 20*

![[Repro/Other/Media/Lecture Slides Photos/R17/Partial Mole Gross - Gross.webp|420]]

*Lecture Slides Photos, R17 · Partial mole, gross, RLS p. 27*

![[Repro/Other/Media/Lecture Slides Photos/R17/Ectopic Pregnancy Fallopian Tube Gross - Gross.webp|420]]

*Lecture Slides Photos, R17 · Tubal ectopic pregnancy, gross, RLS p. 7*

- Invasive mole has villi in the myometrium and persistently high hCG, whereas choriocarcinoma lacks villi
- Follow β-hCG after mole evacuation until zero for 6 months to a year

- Gestational choriocarcinoma follows a mole in 50%, miscarriage in 20%, ectopic in 2%, and term pregnancy in 20 to 30%
    - Survival is almost 100% for low risk and 94% for high risk

> [!note] What the lecturer stresses
> - The lecturer says ectopic pregnancy is critical for the exam, wants the hemorrhagic uterine mass after a mole read as choriocarcinoma, and wants complete mole, partial mole 69, and p57 known

*Further reading:* [[Repro/Other/Study Material/Concepts/Complete Versus Partial Hydatidiform Mole|complete versus partial hydatidiform mole]] · [[R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes|R11 detailed notes]] · [[R17 Placenta Pathology - Detailed Notes|R17 detailed notes]] · [[R28 Clinical GYN Oncology Part II - Detailed Notes|R28 detailed notes]]

## 26. Hypertension in pregnancy

*The failed placental remodeling that precedes preeclampsia leads into the classification, severity, and treatment of hypertension in pregnancy*

> [!summary] Exam core
> - **Gestational hypertension is new 140/90 after 20 weeks without proteinuria, preeclampsia adds proteinuria or organ dysfunction, and chronic hypertension predates pregnancy or 20 weeks**
> - **Severe preeclampsia means BP 160/110 or more, platelets under 100,000, transaminases twice normal, creatinine over 1.1, pulmonary edema, or headache and visual change, and it is treated by delivery, magnesium sulfate, and IV labetalol, hydralazine, or oral nifedipine**

| Topic | High-yield points |
|---|---|
| **Normal change** | Cardiac output up 30 to 50%, plasma volume up 40 to 50%, vascular resistance down 25 to 30%, so BP dips then recovers |
| **Measurement** | Cuff bladder 40% of arm circumference, small cuff overestimates by up to 30 mm Hg |
| **Burden** | Hypertension affects 12 to 22% and causes about 20% of US maternal deaths, with stroke 64% of preeclampsia deaths |
| **Mechanism** | Failed spiral artery remodeling, hypoxia, sFlt1, endothelial injury, thromboxane over prostacyclin, systemic vasospasm |
| **Risk ratios** | Renal disease 20:1, chronic hypertension 10:1, antiphospholipid 10:1, nulliparity 3:1 |
| **Eclampsia** | New grand mal seizure in preeclampsia, 1 in 1,000 deliveries, magnesium first |
| **HELLP** | Hemolysis, LDH 600 or more, liver enzymes twice normal, platelets under 100,000 in 20% of severe cases |
| **Magnesium** | Load 4 to 6 g then 1 to 2 g per hour, NMDA and calcium antagonism, toxicity at lost reflexes, calcium gluconate antidote |
| **Severe BP** | 160/110 persisting 15 minutes, treat within 60 minutes with labetalol 20, 40, 80 mg, hydralazine 5 or 10 mg, or oral nifedipine 10 mg |
| **Chronic hypertension** | Oral labetalol, extended-release nifedipine, or methyldopa, with hydrochlorothiazide second or third line |

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    N0(["Blood pressure 140/90 or more"])
    N1["Chronic hypertension<br/>before pregnancy or 20 weeks"]
    N2(["New after 20 weeks?"])
    N3["Gestational hypertension<br/>no proteinuria"]
    N4["Preeclampsia<br/>adds proteinuria or organ dysfunction"]
    N5["Severe features<br/>160/110, platelets under 100,000,<br/>transaminases twice normal"]
    N6["Delivery, magnesium sulfate,<br/>IV labetalol or hydralazine,<br/>or oral nifedipine"]
    N0 --> N1
    N0 --> N2
    N2 -->|"yes"| N3
    N3 -->|"plus proteinuria or<br/>organ dysfunction"| N4
    N4 --> N5
    N5 --> N6
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class N6 out
    class N5 warn
    class N0,N2 dec
```

*Course study map of the classification and severe-feature treatment of hypertension in pregnancy*

![[Repro/Other/Media/Lecture Slides Photos/R21/Normal Pregnancy vs Preeclampsia Placental Remodeling - Diagram.webp|560]]

*Lecture Slides Photos, R21 · Vessel remodeling, VEGF, PlGF, and sFlt1 in normal pregnancy and preeclampsia, RLS p. 29*

- Eclampsia treatment is left lateral position, airway, oxygen, magnesium load, a second 2 g load for recurrence, then a benzodiazepine or phenytoin
- Continue magnesium 24 hours after the last seizure or delivery

*Further reading:* [[Repro/Other/Study Material/Concepts/Hypertension in Pregnancy Classification and Preeclampsia Severity|Hypertension in Pregnancy Classification and Preeclampsia Severity]] · [[Repro/Other/Study Material/Concepts/Severe Hypertension and Eclampsia Management Sequence|Severe Hypertension and Eclampsia Management Sequence]] · [[Hypertensive Disorders of Pregnancy|Hypertensive Disorders comparator]] · [[R21 Clinical Obstetrics Hypertension in Pregnancy - Detailed Notes|R21 detailed notes]]

## 27. Labor assessment in the clinic

*After pregnancy complications, the clinical assessment of labor ties the phases of parturition to what the examiner measures*

> [!summary] Exam core
> - **Labor needs regular contractions and cervical change, and the three signs of placental separation are a lengthening cord, a gush of blood, and a changed uterus**
> - **Stage 1 is contractions to 10 cm, stage 2 is full dilation to delivery, and stage 3 is the placenta**

| Topic | High-yield points |
|---|---|
| **Phases and stages** | Four phases of parturition and three clinical stages, with labor starting at phase 2 |
| **Phase 1 to 2** | Prostaglandins and the estrogen to progesterone ratio rise through CRH, ACTH, and cortisol |
| **Phase 3** | Cervical stretch raises oxytocin in a positive feedback loop |
| **Exam** | Leopold maneuvers, fetal heart rate 110 to 150 with variability, dilation, effacement, station |
| **Newborn** | APGAR appearance, pulse, grimace, activity, respiration<br>Surfactant lack causes respiratory distress syndrome |

![[Repro/Other/Media/Lecture Slides Photos/R14.1/Labor Curve Phases and Stages - Diagram.webp|560]]

*Lecture Slides Photos, R14.1 · Labor curve with latent and active phases and the three stages, RLS p. 29*

- Station zero is at the ischial spines and a patient pushes only after full dilation
- Group B strep carriers are treated with antibiotics in labor

*Further reading:* [[Repro/Other/Study Material/Concepts/Labor Definition Cervical Change and Station|labor definition]] · [[Repro/Other/Study Material/Concepts/Phases of Parturition and Stages of Labor|phases of parturition]] · [[R14.1 Physiologist and Physician Clinical Case Studies - Detailed Notes|R14.1 detailed notes]]

## 28. Nutrition in pregnancy and lactation

*Labor ends the pregnancy that nutrition supports, so the targets, exposures, and complications of eating in pregnancy and lactation come next*

> [!summary] Exam core
> - **Weight gain follows prepregnancy BMI with 25–35 lb for normal and 11–20 lb for obese, extra calories begin in the second trimester at 300–350 and reach 450 in the third, and folic acid must start before pregnancy because the neural tube closes in the first 28 days**
> - **Anemia is hemoglobin under 11 g/dL, targets are iron 27 mg, vitamin D 600 IU, and calcium about 1,000 mg, and thiamine goes in before dextrose in hyperemesis**

| Topic | High-yield points |
|---|---|
| **Macronutrients** | Protein 75–100 g, carbohydrate 45–60% and at least 175 g, fiber 30 g, avoid ketogenic diets |
| **Avoid** | High-mercury fish, alcohol, caffeine over 200 mg, raw or unpasteurized foods, deli meats, home canning |
| **Morning sickness** | 50–80%, peaks at 8–12 weeks, small cold meals, iron at bedtime |
| **Hyperemesis** | Weight loss over 5%, B6 with doxylamine, IV care, thiamine before dextrose |
| **Gestational diabetes** | Screen at 24–28 weeks, diet first, half the plate vegetables |
| **Twins and lactation** | 300, 340, and 452 calories per baby, iron 60 mg later, lactation adds 330–400 kcal and iron falls to 9 mg |

![[Repro/Other/Media/Lecture Slides Photos/R33/Neural Tube Defects Before and After Folic Acid Fortification - Diagram.webp|460]]

*Lecture Slides Photos, R33 · Neural tube defects before and after folic acid fortification, RLS p. 7*

![[Repro/Other/Media/Lecture Slides Photos/R33/Safe Internal Temperatures for Food Safety - Diagram.webp|560]]

*Lecture Slides Photos, R33 · Safe internal temperatures by food type, RLS p. 24*

![[Repro/Other/Media/Lecture Slides Photos/R33/Micronutrient RDI Comparison Non-Pregnant Pregnant Lactation - Diagram.webp|420]]

*Lecture Slides Photos, R33 · Micronutrient RDI comparison for non-pregnant, pregnant, and lactating women, RLS p. 32*

- The lecturer calls starting folate before pregnancy is diagnosed extremely important and says ketogenic and very low carbohydrate diets can be dangerous

*Further reading:* [[Repro/Other/Study Material/Concepts/Pregnancy Nutrient Requirements by Trimester|Pregnancy Nutrient Requirements by Trimester]] · [[Repro/Other/Study Material/Concepts/Hyperemesis Gravidarum Stepwise Nutrition and Drug Management|Hyperemesis Gravidarum Stepwise Nutrition and Drug Management]] · [[Repro/Other/Study Material/Concepts/Foods and Exposures to Avoid in Pregnancy|Foods and Exposures to Avoid in Pregnancy]] · [[Repro/Other/Study Material/Drugs/Doxylamine and Pyridoxine|Doxylamine and Pyridoxine]] · [[R33 Nutrition And Pregnancy - Detailed Notes|R33 detailed notes]]

## 29. Breast disease

*From pregnancy and lactation, the breast has its own anatomy, benign mimics, cancers, imaging, and treatment sequence*

> [!summary] Exam core
> - **The TDLU is where cancer arises, fibrocystic changes carry no added risk, atypia raises risk 4 to 5 times, and carcinoma in situ 8 to 10 times**
> - **Axillary nodes are the most important prognostic factor, ER-positive tumors take tamoxifen, HER2-amplified tumors take trastuzumab, and inflammatory carcinoma mimics infection with a very poor prognosis**
> - **The breast is a modified apocrine sweat gland, about 90% of cancers are spontaneous so mammography stays the screening mainstay, and spontaneous unilateral bloody discharge is most often an intraductal papilloma**
> - **Workup is a clinical breast exam plus image-guided core needle biopsy, BI-RADS reports the imaging, and treatment is lumpectomy with sentinel node biopsy and radiation or mastectomy with reconstruction, with chemotherapy, hormonal, and targeted therapy by tumor biology and sometimes before surgery**
> - **The TDLU is the major source of intraductal breast cancer and it involutes with age, so persistent density hides cancer on mammography and raises risk, DCIS is about 1 in 5 breast cancers with an intact basement membrane, and ACR and SBI start mammography at 40 with no stop age**

| Topic | High-yield points |
|---|---|
| **Anatomy** | 15 to 25 lobes, TDLU of luminal and myoepithelial cells, male breast has ducts and no acini<br>Pregnancy causes lobular hyperplasia |
| **Presentation** | Pain rarely means cancer, spontaneous unilateral bloody discharge worries, 95% of masses are benign<br>Triple test of exam, mammogram, and biopsy halves open biopsies |
| **Inflammatory** | Acute mastitis is *Staphylococcus*, Zuska disease is squamous metaplasia with abscess and fistula, duct ectasia is a painless subareolar mass, fat necrosis follows trauma |
| **Benign mimics** | Sclerosing adenosis, radial scar, duct ectasia, fat necrosis, and fibroadenoma imitate cancer |
| **Hyperplasia** | Usual is streaming cells with irregular spaces, atypical is monomorphic cells with punched-out lumens |
| **Stromal** | Fibroadenoma is a mobile biphasic mass at 20 to 30, phyllodes is leaf-like at about 50 and recurs locally |
| **In situ** | DCIS is the direct precursor with comedo necrosis and branching calcifications, LCIS is a bilateral risk marker |
| **Invasive** | Ductal is about 70% with a spiculated desmoplastic mass, lobular is single file without calcifications |
| **Special types** | Medullary, tubular, and mucinous do well, inflammatory and metaplastic do poorly |
| **Paget disease** | Eczema-like nipple from DCIS up the ducts, HER2 positive, 50% invasive |
| **Male breast** | Gynecomastia is not a cancer risk, male carcinoma is rare, and Klinefelter raises risk |
| **Risk** | Age, density, early menarche, late menopause, nulliparity, BRCA, radiation |
| **Imaging** | Mammography with CC and MLO, ultrasound adjunct, MRI sensitive and costly, 3D tomosynthesis |
| **BI-RADS** | 0 incomplete, 3 probably benign, 4 suspicious, 5 over 95%, 6 proven |
| **Benign** | Cysts, gynecomastia, papilloma, galactocele, radial scar, fat necrosis, fibroadenoma versus phyllodes, mastitis |
| **Burden** | 1 in 8 lifetime risk, 61% localized at diagnosis, 98.6% five-year survival when localized |
| **Surgery** | Sentinel node biopsy avoids lymphedema, mastectomy still leaves about 3% risk |
| **Adjuvant** | Radiation after lumpectomy, chemotherapy by biology, hormonal therapy 5 to 10 years |
| **Future** | Genetic panels, PARP inhibitors, anti-HER2 drugs, pembrolizumab, neoadjuvant therapy |
| **Breast** | Invasive ductal up to 80%, risk assessment by 25, high-risk screening adds annual MRI |

![[Repro/Other/Media/Lecture Slides Photos/R18/Major Pathways of Breast Cancer Development - Diagram.webp|560]]

*Lecture Slides Photos, R18 · Major pathways of breast cancer development, RLS p. 47*

![[Repro/Other/Media/Lecture Slides Photos/R26/BI-RADS Assessment Categories - Diagram.webp|480]]

*Lecture Slides Photos, R26 · BI-RADS categories, RLS p. 11*

![[Repro/Other/Media/Lecture Slides Photos/R18/Invasive Carcinoma Mammogram Spiculated Mass - Radiograph.webp|420]]

*Lecture Slides Photos, R18 · Spiculated invasive carcinoma on mammography, RLS p. 56*

![[Repro/Other/Media/Lecture Slides Photos/R18/Inflammatory Carcinoma Clinical Photo - Clinical Photo.webp|420]]

*Lecture Slides Photos, R18 · Inflammatory carcinoma with a diffusely red swollen breast, RLS p. 66*

![[Repro/Other/Media/Lecture Slides Photos/R31/Breast Density Categories A-D - Radiograph.webp|560]]

*Lecture Slides Photos, R31 · Breast density categories A to D, RLS p. 5*

- ER-positive HER2-negative is 50 to 65% of cancers, HER2-positive 10 to 20%, and triple negative 10 to 20%
- BRCA1 is on chromosome 17 and BRCA2 on chromosome 13, with about 10% of cancers heritable

- The lecturer says the BRCA referral criteria need not be memorized

> [!note] What the lecturer stresses
> - The lecturer says the TDLU is where cancer arises, that inflammatory carcinoma must be kept in mind as a mimic, that usual and atypical hyperplasia should be compared, that popcorn calcifications mean a degenerating fibroadenoma, and that a 1 to 5% ER tumor is still positive
> - The lecturer calls breast embryology and bloody discharge test questions and says a clinical breast exam and core biopsy are essential

*Further reading:* [[Repro/Other/Study Material/Concepts/Breast Lesion Risk Ladder and Cancer Mimics|Breast Lesion Risk Ladder and Cancer Mimics]] · [[Repro/Other/Study Material/Concepts/Breast Cancer Receptor Subtypes and Targeted Therapy|Breast Cancer Receptor Subtypes and Targeted Therapy]] · [[Repro/Other/Study Material/Concepts/Breast Cancer Screening Imaging and BI-RADS|Breast Cancer Screening Imaging and BI-RADS]] · [[Repro/Other/Study Material/Concepts/Breast Cancer Surgery and Adjuvant Therapy Sequence|Breast Cancer Surgery and Adjuvant Therapy Sequence]] · [[R18 Pathology of Breast Diseases - Detailed Notes|R18 detailed notes]] · [[R26 Clinical Breast Diseases A Surgeon Perspective I - Detailed Notes|R26 detailed notes]] · [[R31 Pathology of the GU System Radiology - Detailed Notes|R31 detailed notes]]

## 30. Male genital, prostate, and scrotal disease

*Breast and pelvic disease have male counterparts in the prostate, testis, scrotum, and urethra*

> [!summary] Exam core
> - **Prostate adenocarcinoma is peripheral zone cancer diagnosed by glands with a single luminal cell layer and no basal cells, and Gleason 4+3 is worse than 3+4**
> - **Postpubertal testicular germ cell tumors are all malignant but highly curable, and seminoma is the most important type**
> - **BPH narrows the urethra to cause obstructive and irritative LUTS, the AUA score grades it 0 to 7, 8 to 19, and 20 to 35, and alpha blockers work in days whereas 5-alpha reductase inhibitors shrink the gland over months**
> - **Prostate cancer risk is low (all of PSA under 10, T1 or T2a, Gleason 6), intermediate (any of PSA 10 to 20, T2b or T2c, Gleason 7), or high (any of PSA over 20, T3, Gleason 8 to 10)**
> - **CAIS shows a blind-ending vaginal pouch and undescended testes, with seminoma risk rising after puberty, intravaginal torsion has 4 to 6 hours to save the testis, and indirect inguinal hernia is by far the most common hernia**

| Topic | High-yield points |
|---|---|
| **Prostatitis** | Acute and chronic bacterial from *E. coli*, enterococci, staphylococci<br>Granulomatous after BCG or TB |
| **BPH** | Nodular hyperplasia of the central gland, 50% at 50 and 80% at 80<br>α-blockers, 5-α-reductase inhibitors, TURP |
| **Prostate cancer** | Peripheral zone, PSA over 10, osteoblastic bone metastases<br>p63 and CK903 brown basal cells, AMACR red cancer |
| **Cryptorchidism and torsion** | Wait to one year, 3 to 5 times cancer risk<br>Torsion detorsion within 6 hours |
| **Germ cell tumors** | Seminoma OCT3/4 and CD117, embryonal CD30, yolk sac AFP and Schiller-Duval, choriocarcinoma hCG and hemorrhage |
| **Sex cord–stromal** | Leydig Reinke crystalloids and hormones, Sertoli a mass, 90% benign |
| **BPH** | Most common benign tumor in men, histologic 20% at 41 to 50 and over 90% above 80, symptomatic 25% at 55 and 50% at 75 |
| **Treatment drivers** | Severity, bother, and complications such as UTI, stones, hematuria, hydronephrosis |
| **PSA** | Prostate specific, not cancer specific, age-specific ranges, 3.5 per gram of intracapsular cancer |
| **Biopsy** | Indicated by high PSA or suspicious DRE, now mostly transperineal with MRI and ultrasound guidance |
| **Gleason** | Pattern 3 uniform glands, 4 fused or infiltrating, 5 no glands, score 6 to 10 |
| **Epididymo-orchitis** | Gonorrhea and chlamydia under 35, *E. coli*, *Pseudomonas*, *Proteus* over 35 |
| **Torsion** | Children, absent Doppler flow, detorsion with bilateral orchidopexy within hours |
| **Fournier gangrene** | Necrotizing fasciitis in older diabetic men, immediate debridement |
| **Painless masses** | Hernia most common, hydrocele, left varicocele (infertility), testicular tumor aged 20 to 35 |
| **Testis** | Undescended testis at least 4 times seminoma risk, AFP and hCG mark nonseminomatous tumors, survival over 95% |
| **Prostate** | Peripheral zone 70–80% of cancers, central zone under 5% but aggressive, transition zone BPH |
| **Urethra** | Male stricture from GC and tear from straddle injury, female diverticulum causes post-void dribbling |
| **2 Torsion** | Surgical emergency, ultrasound test of choice, bell clapper deformity raises risk |
| **3 Hernia** | Indirect is most common, direct from muscle weakness, femoral more likely in women but inguinal still commoner |
| **4 Hydrocele** | Fluid between tunica layers, communicating means a patent processus vaginalis |
| **4 Prostate** | BPH dual layer versus cancer single layer, p63 lost, racemase positive, TURP transition zone |

![[Repro/Other/Media/Lecture Slides Photos/R16/Testicular GCT Histogenesis - Diagram.webp|620]]

*Lecture Slides Photos, R16 · Histogenesis of testicular germ cell tumors, RLS p. 37*

![[Repro/Other/Media/Lecture Slides Photos/R22/Gleason Grade Score Group - Diagram.webp|560]]

*Lecture Slides Photos, R22 · Gleason grade, score, and grade group, RLS p. 41*

![[Repro/Other/Media/Lecture Slides Photos/R16/Seminoma Gross Cut Surface with caption - Gross.webp|420]]

*Lecture Slides Photos, R16 · Seminoma gross cut surface, RLS p. 38*

![[Repro/Other/Media/Lecture Slides Photos/R32/Testicular Torsion Intraoperative Photo - Clinical Photo.webp|420]]

*Lecture Slides Photos, R32 · Intraoperative photo of a torsed testicle, RLS p. 6*

- Orchitis causes under 35 are *Chlamydia* and gonorrhea and over 35 are *E. coli* and *Pseudomonas*
- Staging of testicular tumors is I confined to the testis, II retroperitoneal nodes below the diaphragm, III beyond, and seminoma cures over 95%

- Treatment by risk is active surveillance for low, prostatectomy or radiation for intermediate, and multimodal with hormonal therapy for high
- Ultrasound diagnoses scrotal conditions and CT and MRI are not used

- The lecturer says Step 1 will ask direct versus indirect and femoral versus inguinal hernias and loves Meigs syndrome though it is rare

> [!note] What the lecturer stresses
> - The lecturer stresses the single luminal cell layer, the dominant Gleason pattern, no treatment of cryptorchidism before one year, torsion as an emergency, seminoma, and the hemorrhagic look of choriocarcinoma
> - The lecturer says to read PSA with the patient's age, that an elevated PSA needs a biopsy, that the Gleason slide is important, that every cancer is placed in a risk group, and that torsion is an emergency

*Further reading:* [[Repro/Other/Study Material/Concepts/Testicular Germ Cell Tumors by Age and Lineage|testicular germ cell tumors]] · [[Repro/Other/Study Material/Concepts/Prostate Cancer Risk Stratification and Gleason Grade|Prostate Cancer Risk Stratification and Gleason Grade]] · [[Repro/Other/Study Material/Concepts/BPH Treatment by Severity and Mechanism|BPH Treatment by Severity and Mechanism]] · [[R16 GU Pathology II - Detailed Notes|R16 detailed notes]] · [[R22 Clinical GU I - Detailed Notes|R22 detailed notes]] · [[R29 GU and GI Diseases - Detailed Notes|R29 detailed notes]] · [[R31 Pathology of the GU System Radiology - Detailed Notes|R31 detailed notes]] · [[R32 GU Radiology Cases - Detailed Notes|R32 detailed notes]]

## 31. Bladder, penis, urinary infection, and incontinence

*Prostate and urethral disease lead into the bladder and the lower-tract infection and storage problems that follow*

> [!summary] Exam core
> - **Over 95% of urinary tract tumors are urothelial carcinomas, which present with painless hematuria and are multifocal and recurrent**
> - **Staging at initial diagnosis is the most important prognostic factor, and a high-grade cell appearance alone does not mean invasion**
> - **Uropathogenic *E. coli* causes about 85% of UTIs, *S. saprophyticus* is the classic young woman organism, sterile pyuria is the exam code for tuberculosis, and asymptomatic bacteriuria is treated only in pregnancy and before GU instrumentation**
> - **Urge incontinence is detrusor overactivity, stress incontinence is weak outlet support, overflow is failure to empty, and an infected obstructed kidney or ischemic priapism over 4 hours is an emergency**

| Topic | High-yield points |
|---|---|
| **Urothelial pathways** | Hyperplasia pathway about 80%, FGFR3, low-grade papillary, stable<br>Dysplasia pathway about 20%, RAS, PI3-kinase, p53, high grade, unstable |
| **Papillary outcomes** | Recurrence 30% PUNLMP, 45% low and high grade<br>Coexistent invasion under 10% low grade, up to 80% high grade |
| **Flat CIS** | No mass, velvety, poorly cohesive cells shed in urine, 20 to 80% progress |
| **Cytology** | Role is to flag high-grade carcinoma, FISH is the key ancillary test, and biopsy shows invasion |
| **Bladder base versus dome** | Base adenocarcinoma from cystitis glandularis, dome adenocarcinoma urachal |
| **Squamous bladder cancer** | Pure squamous is 2 to 7% with schistosomiasis, squamous differentiation in high-grade urothelial carcinoma is not pure squamous |
| **Penis** | Hypospadias ventral, epispadias dorsal with exstrophy, paraphimosis is an emergency, PeIN goes to HPV 16 and 18 squamous carcinoma in about 10% |
| **UTI definitions** | Complicated, recurrent (2 in 6 months or 3 in a year), and unresolved UTI, and sterile pyuria |
| **Treatment** | Supportive care, phenazopyridine, shortest antibiotic course up to 7 days, pyelonephritis 7 to 14 days |
| **Catheter UTI** | Biofilm after 48 hours, treat only if symptomatic, remove the catheter |
| **Obstructive pyelonephritis** | Stent or percutaneous nephrostomy plus antibiotics |
| **Urge incontinence** | OAB, beta-3 agonist or antimuscarinic, Botox, sacral neuromodulation |
| **Stress incontinence** | Pelvic floor therapy, bulking agent, mesh sling with about 90% cure, artificial sphincter in men |
| **Overflow** | Anticholinergics and Sudafed cause retention, clean intermittent catheterization |
| **Hematuria** | Risk stratified to find bladder and kidney cancer, CT urogram most sensitive |
| **Priapism** | Ischemic is painful, phenylephrine and shunt, high flow is non-ischemic |
| **Voiding trial** | Pass if more out than in with residual not rising |
| **5 Hematuria** | Urine cytology cannot show invasion, cystoscopy is gold standard, BCG for high-risk NMIBC |

![[Repro/Other/Media/Lecture Slides Photos/R15/Classification of Urothelial Lesions - Diagram.webp|620]]

*Lecture Slides Photos, R15 · Classification of urothelial lesions, RLS p. 22*

![[Repro/Other/Media/Lecture Slides Photos/R23/Nerve Pathways and OAB Treatment Mode of Action - Diagram.webp|560]]

*Lecture Slides Photos, R23 · Nerve pathways in bladder control and the mode of action of OAB drugs, RLS p. 25*

![[Repro/Other/Media/Lecture Slides Photos/R15/Low Grade Papillary Urothelial Carcinoma Histology with caption - Histology.webp|420]]

*Lecture Slides Photos, R15 · Low-grade papillary urothelial carcinoma, RLS p. 28*

- Malakoplakia is defective macrophage killing with Michaelis-Gutmann bodies and is treated with antibiotics
- Brunn nests deep in the lamina propria are benign and can mimic invasion
- Direct extension to the bladder comes from prostate, colorectal, and cervical squamous carcinoma, and metastasis from renal cell, breast, and gastric carcinoma

- Male stress incontinence is mostly iatrogenic after radical prostatectomy
- The lecturer says micturition innervation and the hematuria risk table need not be memorized

> [!note] What the lecturer stresses
> - The lecturer calls the roadmap the most important entities, and says local extension, staging, the cytologist's high-grade role, FISH, the bladder base versus dome adenocarcinoma idea, and shish kebab equals Candida are the points to remember
> - The lecturer says sterile pyuria and *S. saprophyticus* are favorite test items and that ischemic priapism is an emergency

*Further reading:* [[Repro/Other/Study Material/Concepts/Urothelial Carcinoma Grade Pathway and Invasion|urothelial carcinoma grade, pathway, and invasion]] · [[Repro/Other/Study Material/Concepts/Urinary Tract Infection Types and Management|Urinary Tract Infection Types and Management]] · [[Repro/Other/Study Material/Concepts/Urinary Incontinence Types Mechanism and Treatment|Urinary Incontinence Types Mechanism and Treatment]] · [[Urinary Tract Infection and Incontinence|comparator]] · [[Repro/Other/Study Material/Concepts/Case Review Immunostains and Basal Cell Markers|Case Review Immunostains and Basal Cell Markers]] · [[R15 GU Pathology I - Detailed Notes|R15 detailed notes]] · [[R23 Clinical GU II - Detailed Notes|R23 detailed notes]] · [[R29 GU and GI Diseases - Detailed Notes|R29 detailed notes]]

## 32. Urologic pharmacology

*Lower-tract infection and voiding problems end in the antimicrobials, bladder drugs, and prostate drugs that treat them*

> [!summary] Exam core
> - **Uncomplicated lower UTI takes nitrofurantoin, trimethoprim-sulfamethoxazole, or fosfomycin, and complicated or upper tract infection takes IV ceftriaxone or ciprofloxacin for 7 to 14 days**
> - **Urge incontinence is treated with M3-blocking antimuscarinics, mirabegron, or botulinum toxin A, nothing is approved for stress incontinence or works for overflow, and tamsulosin works in days whereas finasteride and dutasteride shrink the prostate over weeks**

| Topic | High-yield points |
|---|---|
| **Stones** | Water, less animal protein and oxalate, calcium from food, thiazides, allopurinol |
| **Nitrofurantoin** | Reactive intermediates in urine, not for upper tract |
| **Trimethoprim-sulfamethoxazole** | Folate inhibition, avoid in G6PD deficiency and pregnancy |
| **Fosfomycin** | MurA inhibitor, single powder dose |
| **Ceftriaxone and ciprofloxacin** | Cell wall synthesis versus DNA gyrase |
| **Stress incontinence** | Estrogen, pseudoephedrine, duloxetine, none approved |
| **Urge incontinence** | Oxybutynin, trospium, darifenacin, solifenacin, tolterodine, fesoterodine, mirabegron, botulinum toxin |
| **Mirabegron** | Beta-3 agonist, Gs, cAMP, hypertension |
| **BPH** | Tamsulosin alpha-1A and 1D, finasteride and dutasteride 5-alpha reductase |

![[Repro/Other/Media/Lecture Slides Photos/R24/Uncomplicated Lower UTI Antimicrobials - Diagram.webp|560]]

*Lecture Slides Photos, R24 · Antimicrobials for uncomplicated lower UTI, RLS p. 7*

- The syphilis, gonorrhea, chlamydia, and trichomonas antimicrobials are listed in the objectives and not taught

> [!note] What the lecturer stresses
> - The lecturer polls alpha-1 signaling, ceftriaxone and gyrase mechanisms, and norepinephrine at beta-3 receptors

*Further reading:* [[Repro/Other/Study Material/Drugs/Repro - Tamsulosin|Repro - Tamsulosin]] · [[Repro/Other/Study Material/Drugs/Oxybutynin|Oxybutynin]] · [[Repro/Study Material/Drugs/Repro - Drug Comparator|Drug Comparator]] · [[R24 Pharmacology Therapy for GU Disorders - Detailed Notes|R24 detailed notes]]

## 33. Retrieval checklist and scope limits

*Close by restating the priorities and the boundaries of what the course teaches*

- **Know the production sites of hormones and the cholesterol-derived steroid classes**
- **Trace the axis from GnRH to LH and FSH to gonadal steroids and inhibin, and name each feedback direction**
- **Link each menstrual disorder to its definition and cause**
- **Explain hCG rescue and the luteal to placental shift**
- **State the umbilical flow direction and how pulmonary and placental resistance set the fetal pressures**
- **Describe labor as a positive feedback cascade and lactation as prolactin plus oxytocin**
- **Recognize the cycle phase from endometrial glands, and tie follicle, corpus luteum, and cervical transformation zone slides to function**
- **Match each vaginal infection to its discharge, smear clue, and organism, and separate HPV-positive from HPV-negative vulvar neoplasia**
- **Place puberty by Tanner stage, split central from peripheral causes, and sort amenorrhea with the pregnancy test, TSH, prolactin, and progestin challenge**
- **State complete mole as paternal 46,XX with p57 loss and partial mole as triploid 69 with p57 retained, and know ectopic pregnancy is mostly tubal**
- **Classify hypertension in pregnancy, name the severe features, and treat with delivery, magnesium sulfate, and IV or oral antihypertensives**
- **Tie each ovarian tumor type to its marker and each cervical lesion to HPV 16 and 18 with E6 and E7**
- **Know the prostate zones, Gleason grade, the 4 to 6 hour torsion window, and the processus vaginalis conditions**
- **Match UTI organism, incontinence type, and drug class to mechanism**
- **State the pregnancy calorie, iron, folate, vitamin D, and calcium targets and the foods and exposures to avoid**

> [!note] Not tested or not taught
> - The half-lives and serum ranges in the hormone table are not prioritized
> - The named hormonal contraceptive product list is for recognition and not for memorization
> - The details of each genetic defect of the feedback loop are not required
> - Textbook placental hormones beyond the five on the slide are not the focus
> - The detail of villus development is not taught
> - Pathological jaundice causes need only be recognized by name
> - The embryology reading set is textbook-based with no lecturer emphasis
> - Screening guidelines, vaccine products, grading criteria, and immunostain panels are not for memorization
> - Testicular volumes and the gender-affirming effect tables are not required
> - Kallmann syndrome, the practice cases, the details of the PMOS renaming, and the exact challenge duration are not required
> - The BRCA referral criteria, chemotherapy details, endometrial adjuvant risk tiers, cervical staging details, and detailed GTN scoring are not required
> - The pheochromocytoma test statistics and rare flushing causes need not be memorized
> - Micturition innervation and the hematuria risk table need not be memorized
> - The minority-women mortality percentages need not be memorized
> - Bazedoxifene, the progestin-by-progestin differences, and the conjugated estrogen dose are not tested
> - The term bell clapper deformity and detailed testicular hormonal regulation are not required

| Drug | Class | Where it appears |
|---|---|---|
| **Leuprolide and goserelin** | GnRH agonists | Continuous stimulation suppresses LH and FSH |
| **Testosterone** | Androgen | Peripheral effects with suppressed sperm production |
| **Levonorgestrel and norgestrel** | Progestins | Emergency and progestin-only contraception |
| **Mifepristone** | Progesterone-receptor antagonist | Early pregnancy with misoprostol |
| **Misoprostol** | Prostaglandin E1 analog | Cervical softening and contractions |
| **Veozah and elinzanetant** | Neurokinin receptor antagonists | Non-hormonal hot flash treatment |
| **Menopausal hormone therapy** | Estrogen and estrogen-progestin | Symptoms and bone but not cardiovascular disease or dementia |
| **Bisphosphonates and denosumab** | Osteoclast toxin and RANKL antibody | Osteoporosis after menopause |
| **Doxylamine and pyridoxine** | Antihistamine and vitamin B6 | Nausea and vomiting of pregnancy after diet changes |
| **Magnesium sulfate** | NMDA and calcium antagonist | Severe preeclampsia and eclampsia |
| **Tamoxifen, raloxifene, and fulvestrant** | SERMs and a pure antagonist | Breast cancer and osteoporosis |
| **Aromatase inhibitors** | Estrogen synthesis blockers | Postmenopausal ER-positive breast cancer |
| **Tamsulosin, finasteride, and dutasteride** | Alpha blocker and 5-alpha reductase inhibitors | Benign prostatic hyperplasia |
| **Antimuscarinics, mirabegron, and botulinum toxin A** | Bladder drugs | Urge incontinence |

*Further reading:* [[Repro/Other/Study Material/Conditions/Repro - Conditions Index|Conditions Index]] · [[Repro/Other/Study Material/Drugs/Repro Drug Index|Drug Index]] · [[Repro/Other/Study Material/Concepts/Repro Concept Index|Concept Index]] · [[Repro/Other/Study Material/Organisms/Repro - Organisms Mentioned|Organisms Mentioned]] · [[Repro - Lecture Index|Repro - Lecture Index]]
