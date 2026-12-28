---
title: Physiology
type: completed-topic
system: Repro
bucket: Physiology
status: complete
source: Repro/Other/Study Material/Topics/Repro - Physiology.md
cssclasses:
  - study-guide
aliases:
  - "Repro - Physiology - Completed"
---

# Physiology

> [!abstract] How to use this review
> - Follow reproductive physiology from the hypothalamic–pituitary–gonadal axis through the female cycle, the male gonad, disrupted feedback, menopause, sex development, pregnancy, labor, lactation, and the fetus and newborn
> - **Bold** marks high-yield mechanisms, values, and distinctions
> - Picture captions retain the original lecture or 3rd-party source
> - The [[Repro/Other/Study Material/Topics/Repro - Physiology|running Physiology Topic]] remains the source-audit layer

<!-- exam-guidance:R0:emphasized:start -->
- **Explicitly testable.** Everything taught in the physiology lectures, including the recordings, is fair game for the physiology quiz
  <!-- emphasis-id:R0-EMPH-01 -->
    - *Source* [[R0 Repro Syllabus - Detailed Notes|R0 detailed notes]] · transcript p. 10
<!-- exam-guidance:R0:emphasized:end -->

## 1. The hypothalamic–pituitary–gonadal axis

*Start with the shared control loop that both sexes use, because every later section is a variation on it*

### Pulsatile signals and the two feedback directions

- **Pulsatile GnRH supports gonadotropin secretion and continuous stimulation eventually suppresses it**
- LH and FSH from the pituitary drive the gonads, and gonadal steroids and inhibin feed back on the axis
    - Testosterone and estradiol restrain the HPG axis in the male
    - **Inhibin B selectively restrains FSH**
- Kisspeptin neurons set the direction of estrogen feedback
    - **Moderate estradiol suppresses kisspeptin neurons**
    - **Sustained high estradiol stimulates them**
    - Stimulation gives rapid GnRH pulses and the LH surge

<!-- exam-guidance:R2:emphasized:start -->
- **Explicitly emphasized.** Distinguish pulsatile from continuous GnRH stimulation
  <!-- emphasis-id:R2-EMPH-03 -->
    - *Source* [[R2 Male Physiology - Detailed Notes|R2 detailed notes]] · Lecture Slides p. 26
<!-- exam-guidance:R2:emphasized:end -->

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

![[Repro/Other/Media/Lecture Slides Photos/R2/Kisspeptin and GnRH Neuron Pathway - Diagram.webp|380]]

*Lecture Slides Photos, R2 · Kisspeptin and GnRH neuron pathway, RLS p. 27*

![[Repro/Other/Media/Lecture Slides Photos/R1/Hypothalamic and Pituitary Hormones - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Hypothalamic and pituitary hormone flow, RLS p. 9*

![[Repro/Other/Media/Lecture Slides Photos/R1/LH and FSH Secretion Throughout Life - Diagram.webp|640]]

*Lecture Slides Photos, R1 · LH and FSH secretion throughout life, RLS p. 8*

*Further reading* [[R1 Female Physiology - Detailed Notes|R1]] · [[R2 Male Physiology - Detailed Notes|R2]] · [[R3 Physiology of the Menstrual Cycle - Detailed Notes|R3]] · [[Repro/Other/Study Material/Concepts/HPG Axis Feedback and Pulsatility|HPG Axis Feedback and Pulsatility]]

## 2. The female cycle

*With the feedback rules in hand, follow one ovarian and endometrial cycle*

### Ovarian and endometrial cycles

- FSH and LH coordinate the whole cycle
    - They drive follicle growth and estradiol production
    - A positive-feedback LH surge triggers luteinization
    - The corpus luteum then secretes progesterone
- The uterus cycles through three states
    - Menses
    - **Estrogen-driven proliferation**
    - **Progesterone-driven secretion**
- The 28-day diagram is illustrative, not a fixed duration

<!-- exam-guidance:R1:emphasized:start -->
- **Explicitly emphasized.** Know production sites and serum-detection distinction for the principal HPO hormones
  <!-- emphasis-id:R1-EMPH-01 -->
    - *Source* [[R1 Female Physiology - Detailed Notes|R1 detailed notes]] · transcript pp. 5–6
- **Explicitly emphasized.** Know cholesterol as the ovarian steroid precursor and the 17α-hydroxylase/17,20-desmolase and aromatase conversions
  <!-- emphasis-id:R1-EMPH-02 -->
    - *Source* [[R1 Female Physiology - Detailed Notes|R1 detailed notes]] · transcript p. 6
<!-- exam-guidance:R1:emphasized:end -->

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

### Corpus luteum feedback and the next cycle

- Corpus luteum progesterone, estradiol, and inhibin keep LH and FSH near basal levels
- **Corpus luteum death releases FSH and starts the next cycle**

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

### Ovarian steroid synthesis

- **Cholesterol is the ovarian steroid precursor**
    - The taught conversions are 17α-hydroxylase with 17,20-desmolase and aromatase

![[Repro/Other/Media/Lecture Slides Photos/R1/Two Cell Two Gonadotropin Hypothesis - Diagram.webp|600]]

*Lecture Slides Photos, R1 · Two-cell, two-gonadotropin hypothesis, RLS p. 22*

![[Repro/Other/Media/Lecture Slides Photos/R1/Ovarian Steroid Synthesis Pathway - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Ovarian steroid synthesis pathway, RLS p. 20*

![[Repro/Other/Media/Lecture Slides Photos/R1/Synthesis of Ovarian Progesterone - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Synthesis of ovarian progesterone in the luteal phase, RLS p. 25*

![[Repro/Other/Media/3rd Party/R1/Estrogen synthesis - Diagram.webp|560]]

*3rd Party, R1 · Diagram · Estrogen synthesis*

![[Repro/Other/Media/3rd Party/R1/Physiological effects of LH and FSH - Table.webp|620]]

*3rd Party, R1 · Table · Physiological effects of LH and FSH*

![[Repro/Other/Media/3rd Party/R1/Overview of female sex hormones - Table.webp|600]]

*3rd Party, R1 · Table · Overview of female sex hormones*

![[Repro/Other/Media/3rd Party/R1/Proliferative endometrium - Histology.webp|300]]

*3rd Party, R1 · Histology · Proliferative endometrium*

![[Repro/Other/Media/3rd Party/R1/Secretory endometrium - Histology.webp|300]]

*3rd Party, R1 · Histology · Secretory endometrium*

![[Repro/Other/Media/3rd Party/R2/Androstenedione and testosterone sources - Pearl.webp|600]]

*3rd Party, R1 · Pearl · Androstenedione and testosterone sources*

*Further reading* [[R1 Female Physiology - Detailed Notes|R1]] · [[R3 Physiology of the Menstrual Cycle - Detailed Notes|R3]]

## 3. Male reproductive physiology

*The testis uses the same axis with two cell types that answer to different gonadotropins*

### Leydig and Sertoli cell roles

- **LH activates Leydig cell testosterone production**
- **FSH activates Sertoli cell support**
    - It drives androgen-binding protein and inhibin
    - It drives local aromatase and therefore testicular estradiol
- Testosterone and estradiol restrain the axis, whereas inhibin B restrains FSH selectively

### Spermatogenesis and sperm maturation

- Spermatozoa mature in the epididymis

<!-- exam-guidance:R2:emphasized:start -->
- **Explicitly emphasized.** Distinguish spermiogenesis from the full spermatogenesis process
  <!-- emphasis-id:R2-EMPH-01 -->
    - *Source* [[R2 Male Physiology - Detailed Notes|R2 detailed notes]] · transcript p. 3 and Lecture Slides p. 8
<!-- exam-guidance:R2:emphasized:end -->

![[Repro/Other/Media/Lecture Slides Photos/R2/Seminiferous Tubules Site of Spermatogenesis - Diagram.webp|640]]

*Lecture Slides Photos, R2 · Seminiferous tubules as the site of spermatogenesis, RLS p. 7*

![[Repro/Other/Media/Lecture Slides Photos/R2/Spermatogenesis Germ Cell Stages - Diagram.webp|640]]

*Lecture Slides Photos, R2 · Spermatogenesis germ cell stages, RLS p. 8*

![[Repro/Other/Media/Lecture Slides Photos/R2/Sertoli Cells in Seminiferous Tubule - Diagram.webp|460]]

*Lecture Slides Photos, R2 · Sertoli cells, Leydig cells, and seminiferous tubules, RLS p. 11*

![[Repro/Other/Media/3rd Party/R2/Spermiogenesis - Diagram.webp|520]]

*3rd Party, R2 · Diagram · Spermiogenesis*

![[Repro/Other/Media/3rd Party/R2/Page 649 - Spermatogenesis and Spermiogenesis - Diagram.webp|640]]

*3rd Party, R2 · Diagram · Spermatogenesis and spermiogenesis*

### DHT and testosterone actions

<!-- exam-guidance:R2:emphasized:start -->
- **Explicitly emphasized.** Know the lecturer's three highlighted DHT roles in fetal external-genital development, contribution to testicular descent, and pubertal maturation
  <!-- emphasis-id:R2-EMPH-02 -->
    - *Source* [[R2 Male Physiology - Detailed Notes|R2 detailed notes]] · Lecture Slides p. 22
<!-- exam-guidance:R2:emphasized:end -->

![[Repro/Other/Media/Lecture Slides Photos/R2/Sex Hormone Synthesis Pathways in Testes - Diagram.webp|640]]

*Lecture Slides Photos, R2 · Sex hormone synthesis pathways in the testes, RLS p. 20*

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

*Further reading* [[R2 Male Physiology - Detailed Notes|R2]] · [[Repro/Other/Study Material/Concepts/Gonadal Steroid Cell Roles|Gonadal Steroid Cell Roles]]

## 4. Disrupted feedback loops

*Each abnormal loop is a change in one input to the same GnRH, LH, and FSH circuit*

- **Stress, hypothyroidism, and TRH-secreting hypothalamic tumors suppress GnRH**
- **Oophorectomy removes ovarian feedback and raises GnRH, FSH, and LH**
- Understand how the genetic defects affect the feedback loop without memorizing each defect's details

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

![[Repro/Other/Media/Lecture Slides Photos/R3/Thyroid Axis Feedback Loop - Diagram.webp|560]]

*Lecture Slides Photos, R3 · Thyroid axis feedback loop, RLS p. 22*

![[Repro/Other/Media/3rd Party/R3/Prolactin & amenorrhea - Diagram.webp|340]]

*3rd Party, R3 · Diagram · Prolactin and amenorrhea*

*Further reading* [[R3 Physiology of the Menstrual Cycle - Detailed Notes|R3]]

## 5. Menopause

*Menopause is the same axis after the ovarian follicles run out*

### Follicle depletion and the hormonal shift

- Follicle depletion lowers estrogen, inhibin, and progestins
    - FSH and LH therefore rise
    - **The pituitary still responds to GnRH**
- The transition begins with falling inhibin B and shorter cycles
    - These accelerate follicle loss
- **Estrone becomes the major estrogen**

![[Repro/Other/Media/Lecture Slides Photos/R4/Menopause Transition - Diagram.webp|700]]

*Lecture Slides Photos, R4 · Menopause transition, RLS p. 6, source Lentz Comprehensive Gynecology 6E and Te Velde et al. 1998*

![[Repro/Other/Media/Lecture Slides Photos/R4/Estrone Excretion Across Lifespan - Diagram.webp|560]]

*Lecture Slides Photos, R4 · Estrone as the major estrogen across the lifespan, RLS p. 7*

![[Repro/Other/Media/Lecture Slides Photos/R4/Menopause Hormone Levels LH and FSH - Diagram.webp|700]]

*Lecture Slides Photos, R4 · Menopause hormone levels for LH and FSH, RLS p. 8*

![[Repro/Other/Media/3rd Party/R4/Underlying physiology of menopause symptoms - Table.webp|620]]

*3rd Party, R4 · Table · Underlying physiology of menopause symptoms*

### Hot flashes and bone loss

- Falling estrogen narrows the hypothalamic thermoneutral zone
    - It acts through norepinephrine and alpha-2 receptor activation
    - **This produces hot flashes**
- Estrogen loss removes the stimulus for bone formation
    - **Osteoclast activity continues**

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

![[Repro/Other/Media/Lecture Slides Photos/R4/Hot Flash Thermoregulation Medial Preoptic Area - Diagram.webp|600]]

*Lecture Slides Photos, R4 · Thermoneutral zone narrowing in peri and postmenopausal hot flashes, RLS p. 11*

![[Repro/Other/Media/Lecture Slides Photos/R4/Menopause and Osteoporosis - Diagram.webp|700]]

*Lecture Slides Photos, R4 · Menopause leads to osteoporosis, RLS p. 17, source Cecil Essentials of Medicine ch. 75, the source slide clips some edge labels*

![[Repro/Other/Media/3rd Party/R4/Menopausal changes due to decreased estrogen - Diagram.webp|520]]

*3rd Party, R4 · Diagram · Menopausal changes due to decreased estrogen*

*Further reading* [[R4 Menopause - Detailed Notes|R4]] · [[Repro/Other/Study Material/Concepts/Estrogen Loss Consequences After Menopause|Estrogen Loss Consequences After Menopause]]

## 6. Sex determination and the development of the sex organs

*Genetic sex sets the gonad and the gonad's hormones set the phenotype*

### What determines phenotypic sex

- **Phenotypic sex follows the presence or absence of testes**
    - Testicular anti-Müllerian hormone regresses the Müllerian duct
    - Testosterone maintains the Wolffian duct

<!-- exam-guidance:R5:emphasized:start -->
- **Explicitly emphasized.** Be able to answer what determines phenotypic sex, which is the presence or absence of testes and the two hormones testosterone and anti-Müllerian hormone
  <!-- emphasis-id:R5-EMPH-01 -->
    - *Source* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · Part 1 transcript pp. 1–4
- **Explicitly emphasized.** Sertoli cells release anti-Müllerian hormone only during embryogenesis, whereas Leydig cells release testosterone throughout male life
  <!-- emphasis-id:R5-EMPH-02 -->
    - *Source* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · Part 1 transcript p. 2
- **Explicitly emphasized.** Only the Y chromosome contains the testis-determining gene, and the X chromosome contains no ovary-determining gene
  <!-- emphasis-id:R5-EMPH-03 -->
    - *Source* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · Part 1 transcript p. 2
<!-- exam-guidance:R5:emphasized:end -->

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

![[Repro/Other/Media/3rd Party/R5/Default sex in sexual development - Pearl.webp|580]]

*3rd Party, R5 · Pearl · Default sex in sexual development*

### Gene cascades and organ formation

- **SRY with SOX9 and SF1 builds the testis**
- **WNT4 with DAX1 builds the ovary**
- **Sertoli AMH, Leydig testosterone, and DHT set the ducts and external genitalia**
- Epidermis is ectodermal, dermis is mesenchymal, and melanocytes come from neural crest
- The kidney forms from metanephric mesoderm for nephrons and the ureteric bud for the collecting system
    - WT1, GDNF with RET, FGF2, BMP7, WNT9B, PAX2, and WNT4 coordinate their induction

*Further reading* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5]] · [[R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes|R8]] · [[Repro/Other/Study Material/Concepts/Phenotypic Sex Determination|Phenotypic Sex Determination]] · [[Repro/Other/Study Material/Concepts/Ureteric Bud and Metanephric Mesenchyme Induction|Ureteric Bud and Metanephric Mesenchyme Induction]]

## 7. hCG, the placenta, and placental hormones

*Pregnancy hormone support passes from the corpus luteum to the placenta*

### hCG and the luteal–placental shift

- **hCG from the syncytiotrophoblast rescues the corpus luteum**
- The rescue lasts until the luteal-placental shift at about 8 weeks

<!-- exam-guidance:R5:emphasized:start -->
- **Explicitly emphasized.** hCG rescues the corpus luteum, and late or insufficient hCG release could be a major cause of early miscarriage
  <!-- emphasis-id:R5-EMPH-04 -->
    - *Source* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · Part 2 transcript p. 3
<!-- exam-guidance:R5:emphasized:end -->

![[Repro/Other/Media/Lecture Slides Photos/R5/Fertilization to Blastocyst Implantation - Diagram.webp|460]]

*Lecture Slides Photos, R5 · Fertilization to blastocyst implantation, RLS p. 11*

![[Repro/Other/Media/Lecture Slides Photos/R5/Trophoblast Development and Implantation - Diagram.webp|560]]

*Lecture Slides Photos, R5 · Trophoblast development and implantation across days 5 to 12, RLS p. 12*

![[Repro/Other/Media/Lecture Slides Photos/R5/Implantation Cytotrophoblast and Syncytiotrophoblast - Diagram.webp|420]]

*Lecture Slides Photos, R5 · Cytotrophoblast and syncytiotrophoblast at implantation, RLS p. 13*

![[Repro/Other/Media/Lecture Slides Photos/R5/HCG Rescue of Corpus Luteum Hormone Levels - Diagram.webp|440]]

*Lecture Slides Photos, R5 · Cycle hormone graph shown on the hCG rescue slide, RLS p. 14*

![[Repro/Other/Media/3rd Party/R5/Cytotrophoblast vs syncytiotrophoblast mnemonic - Pearl.webp|580]]

*3rd Party, R5 · Pearl · Cytotrophoblast vs syncytiotrophoblast mnemonic*

### Umbilical blood flow

<!-- exam-guidance:R5:emphasized:start -->
- **Explicitly emphasized.** Know the direction of umbilical blood flow and the reversed oxygenation of the umbilical vein and arteries compared with systemic vessels
  <!-- emphasis-id:R5-EMPH-05 -->
    - *Source* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · Part 2 transcript p. 4
<!-- exam-guidance:R5:emphasized:end -->

![[Repro/Other/Media/Lecture Slides Photos/R5/Maternal Placental Fetal Unit - Diagram.webp|620]]

*Lecture Slides Photos, R5 · Maternal–placental–fetal unit, RLS p. 15*

![[Repro/Other/Media/3rd Party/R5/Umbilical vein and artery blood flow direction - Pearl.webp|580]]

*3rd Party, R5 · Pearl · Umbilical vein and artery blood flow direction*

![[Repro/Other/Media/3rd Party/R5/Umbilical artery vs vein oxygenation - Pearl.webp|580]]

*3rd Party, R5 · Pearl · Umbilical artery vs vein oxygenation*

![[Repro/Other/Media/3rd Party/R5/Placental gas and nutrient exchange - Diagram.webp|640]]

*3rd Party, R5 · Diagram · Placental gas and nutrient exchange*

### Placental hormones

- The placenta makes progesterone alone
- **Estriol needs the fetal adrenal gland and liver**

<!-- exam-guidance:R5:emphasized:start -->
- **Explicitly emphasized.** The five placental hormone groups on the slide are the important ones, hCG, hPL, prostaglandins, and progesterone with estrogen
  <!-- emphasis-id:R5-EMPH-06 -->
    - *Source* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · Part 2 transcript pp. 4–5
<!-- exam-guidance:R5:emphasized:end -->

![[Repro/Other/Media/Lecture Slides Photos/R5/Steroid Synthesis Cholesterol to Estriol - Diagram.webp|340]]

*Lecture Slides Photos, R5 · Steroid synthesis from cholesterol to estriol, RLS p. 19*

![[Repro/Other/Media/Lecture Slides Photos/R5/Placental Steroid Synthesis Mother Placenta Fetus - Diagram.webp|440]]

*Lecture Slides Photos, R5 · Placental progesterone and estriol synthesis across mother, placenta, and fetus, RLS p. 19*

![[Repro/Other/Media/Lecture Slides Photos/R5/Hormones of Pregnancy - Diagram.webp|480]]

*Lecture Slides Photos, R5 · Hormones of pregnancy across weeks, RLS p. 20*

![[Repro/Other/Media/Lecture Slides Photos/R5/Hormone Levels During Pregnancy - Diagram.webp|560]]

*Lecture Slides Photos, R5 · hCG, estrogens, and progesterone across pregnancy to parturition, RLS p. 24*

![[Repro/Other/Media/3rd Party/R5/Unconjugated estriol in prenatal screening - Pearl.webp|580]]

*3rd Party, R5 · Pearl · Unconjugated estriol in prenatal screening*

*Further reading* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5]] · [[Repro/Other/Study Material/Concepts/hCG Rescue and the Luteal-Placental Shift|hCG Rescue and the Luteal-Placental Shift]] · [[Repro/Other/Study Material/Concepts/Fetoplacental Estriol Synthesis|Fetoplacental Estriol Synthesis]]

## 8. Maternal adaptation to pregnancy

*The mother's metabolism, circulation, and breathing shift to serve the fetus*

- **hPL insulin resistance is the key maternal metabolic change**
- **Progesterone sensitization of the respiratory center to CO2 causes respiratory alkalosis**

<!-- exam-guidance:R5:emphasized:start -->
- **Explicitly emphasized.** hPL-driven maternal insulin resistance is its most important function and the most important pathophysiological change in pregnancy
  <!-- emphasis-id:R5-EMPH-07 -->
    - *Source* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · Part 2 transcript pp. 6 and 8
- **Explicitly emphasized.** Understand how maternal cardiac output differs across the trimesters rather than assuming it stays elevated
  <!-- emphasis-id:R5-EMPH-08 -->
    - *Source* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · Part 2 transcript p. 9
- **Explicitly emphasized.** Progesterone-increased respiratory center sensitivity to CO2 is the main reason for respiratory alkalosis in pregnancy
  <!-- emphasis-id:R5-EMPH-09 -->
    - *Source* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · Part 2 transcript p. 9
<!-- exam-guidance:R5:emphasized:end -->

![[Repro/Other/Media/3rd Party/R5/Physiological changes in pregnancy - Diagram.webp|640]]

*3rd Party, R5 · Diagram · Physiological changes in pregnancy*

![[Repro/Other/Media/3rd Party/R5/Maternal cardiopulmonary adaptations to pregnancy - Table.webp|480]]

*3rd Party, R5 · Table · Maternal cardiopulmonary adaptations to pregnancy*

![[Repro/Other/Media/3rd Party/R5/Pulmonary changes in pregnancy - Table.webp|560]]

*3rd Party, R5 · Table · Pulmonary changes in pregnancy*

![[Repro/Other/Media/3rd Party/R5/Lung volume changes in pregnancy - Diagram.webp|520]]

*3rd Party, R5 · Diagram · Lung volume changes in pregnancy*

![[Repro/Other/Media/3rd Party/R5/Renal adaptations during pregnancy - Diagram.webp|420]]

*3rd Party, R5 · Diagram · Renal adaptations during pregnancy*

![[Repro/Other/Media/3rd Party/R5/Hematologic changes of pregnancy - Table.webp|340]]

*3rd Party, R5 · Table · Hematologic changes of pregnancy*

![[Repro/Other/Media/3rd Party/R5/Hypercoagulability in pregnancy - Pearl.webp|580]]

*3rd Party, R5 · Pearl · Hypercoagulability in pregnancy*

*Further reading* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5]]

## 9. Parturition and lactation

*Labor is a self-reinforcing loop and lactation is released by the fall of placental steroids*

### Labor as positive feedback

- **Labor is a positive feedback cascade**
    - Prostaglandins ripen the cervix
    - A rising estrogen to progesterone ratio builds contractile readiness
    - Oxytocin drives contraction
    - Cervical stretch raises oxytocin further
- Estrogen acts through nuclear receptors to raise gap junction, prostaglandin synthesis, and receptor gene expression
- Labor still completes without the posterior pituitary but takes longer
- Clinical stage 1 covers phase 2 and most of phase 3
    - Stage 2 is delivery of the baby
    - Stage 3 is delivery of the placenta

<!-- exam-guidance:R5:emphasized:start -->
- **Explicitly emphasized.** Cervical dilation and effacement become particularly important during active labor, although prostaglandin activity begins in earlier phases
  <!-- emphasis-id:R5-EMPH-11 -->
    - *Source* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · Lecture Slides p. 30, annotation attributing the emphasis to the lecturer
<!-- exam-guidance:R5:emphasized:end -->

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

![[Repro/Other/Media/Lecture Slides Photos/R5/Fetal Hypothalamic Pituitary Adrenal Axis - Diagram.webp|480]]

*Lecture Slides Photos, R5 · Fetal hypothalamic–pituitary–adrenal axis, RLS p. 25, the source slide clips the right edge*

![[Repro/Other/Media/Lecture Slides Photos/R5/Cervical Stretch Oxytocin Positive Feedback - Diagram.webp|520]]

*Lecture Slides Photos, R5 · Cervical stretch and oxytocin positive feedback, RLS p. 26*

![[Repro/Other/Media/Lecture Slides Photos/R5/Phases of Parturition and Stages of Labor full slide - Diagram.webp|700]]

*Lecture Slides Photos, R5 · Phases of parturition and stages of labor, RLS p. 27*

![[Repro/Other/Media/3rd Party/R5/Cervical effacement & dilation - Diagram.webp|520]]

*3rd Party, R5 · Diagram · Cervical effacement and dilation*

### Lactation

- **Lactation needs prolactin for milk synthesis**
- **Lactation needs oxytocin for let-down**

![[Repro/Other/Media/Lecture Slides Photos/R5/Lactation full slide - Diagram.webp|600]]

*Lecture Slides Photos, R5 · Lactation is blocked in pregnancy and starts after delivery, RLS p. 32*

![[Repro/Other/Media/Lecture Slides Photos/R5/Mammary Gland Structure and Milk Ejection - Diagram.webp|700]]

*Lecture Slides Photos, R5 · Mammary gland structure and milk ejection, RLS p. 33*

![[Repro/Other/Media/3rd Party/R5/Milk production - Diagram.webp|620]]

*3rd Party, R5 · Diagram · Milk production*

*Further reading* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5]] · [[Repro/Other/Study Material/Concepts/Parturition and Lactation Positive Feedback|Parturition and Lactation Positive Feedback]] · [[Repro/Other/Study Material/Concepts/Phases of Parturition and Stages of Labor|Phases of Parturition and Stages of Labor]]

## 10. Fetal and neonatal physiology

*At birth the circulation, lungs, heart, and heat balance each switch from fetal to neonatal operation*

### Fetal circulation and the pressure basis of shunting

- Fetal circulation uses three shunts
    - The ductus venosus
    - The foramen ovale
    - The ductus arteriosus
- **High pulmonary resistance raises right heart pressure while the low-resistance placenta lowers left heart pressure**
    - This sets up the right-to-left shunt

<!-- exam-guidance:R7:emphasized:start -->
- **Explicitly emphasized.** Focus on comparing fetal and neonatal circulation with their transition, and on fetal versus neonatal lung function with the role of surfactant
  <!-- emphasis-id:R7-EMPH-01 -->
    - *Source* [[R7 Neo-Natal Physiology - Detailed Notes|R7 detailed notes]] · transcript p. 13 and Lecture Slides p. 16
- **Explicitly emphasized.** Know that high pulmonary vascular resistance raises right heart pressure and low placental resistance lowers left heart pressure, which sets up the right-to-left shunt
  <!-- emphasis-id:R7-EMPH-02 -->
    - *Source* [[R7 Neo-Natal Physiology - Detailed Notes|R7 detailed notes]] · transcript pp. 2–3 and Lecture Slides p. 5
<!-- exam-guidance:R7:emphasized:end -->

![[Repro/Other/Media/Lecture Slides Photos/R7/Fetal Circulation - Diagram.webp|560]]

*Lecture Slides Photos, R7 · Fetal circulation, RLS p. 5*

![[Repro/Other/Media/Lecture Slides Photos/R7/Pulmonary Vascular Resistance Fetus to Adult - Diagram.webp|440]]

*Lecture Slides Photos, R7 · Pulmonary vascular resistance from fetus to adult, RLS p. 6, source Cabral and Belik 2013*

![[Repro/Other/Media/3rd Party/R7/Fetal circulatory shunts - Diagram.webp|520]]

*3rd Party, R7 · Diagram · Fetal circulatory shunts*

![[Repro/Other/Media/3rd Party/R7/Right vs left heart pressure in fetal circulation - Pearl.webp|580]]

*3rd Party, R7 · Pearl · Right vs left heart pressure in fetal circulation*

### The transition at birth

- Cord clamping raises systemic resistance
- Lung expansion drops pulmonary resistance 5 to 10 times
- The foramen ovale closes as a one-way valve
- The ductus arteriosus constricts as placental PGE2 stops and arterial oxygen rises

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

![[Repro/Other/Media/Lecture Slides Photos/R7/Transition to Neonatal Circulation full slide - Diagram.webp|700]]

*Lecture Slides Photos, R7 · Transition to the neonatal circulation after cord clamping, RLS p. 7, source Josephsen and Strand 2017*

![[Repro/Other/Media/Lecture Slides Photos/R7/Summary of Transition to Neonatal Circulation - Diagram.webp|640]]

*Lecture Slides Photos, R7 · Summary of the transition from fetal to neonatal circulation, RLS p. 9*

![[Repro/Other/Media/3rd Party/R7/Postnatal adaptation of fetal circulation - Table.webp|620]]

*3rd Party, R7 · Table · Postnatal adaptation of fetal circulation*

![[Repro/Other/Media/3rd Party/R7/Ductus arteriosus patency and prostaglandins (FEEtal) - Pearl.webp|580]]

*3rd Party, R7 · Pearl · Ductus arteriosus patency and prostaglandins (FEEtal)*

### Fetal breathing, surfactant, and the newborn heart

- Fetal breathing matters for lung development but is not gas exchange, which the placenta does
- **Surfactant from type II cells at 24 to 28 weeks lowers surface tension**
- Neonatal hearts are less compliant and less contractile with parasympathetic dominance
    - Output depends on heart rate
    - **Stress causes bradycardia**

<!-- exam-guidance:R7:emphasized:start -->
- **Explicitly emphasized.** Fetal breathing matters for lung development but is not involved in gas exchange, which is done by the placenta
  <!-- emphasis-id:R7-EMPH-03 -->
    - *Source* [[R7 Neo-Natal Physiology - Detailed Notes|R7 detailed notes]] · transcript pp. 5–6
- **Explicitly emphasized.** The most important difference between neonatal and adult hearts is the neonatal bradycardic response to stress against the adult tachycardic response
  <!-- emphasis-id:R7-EMPH-05 -->
    - *Source* [[R7 Neo-Natal Physiology - Detailed Notes|R7 detailed notes]] · transcript p. 9
<!-- exam-guidance:R7:emphasized:end -->

![[Repro/Other/Media/Lecture Slides Photos/R7/Pulmonary Surfactant Alveolar Surface Tension - Diagram.webp|560]]

*Lecture Slides Photos, R7 · Pulmonary surfactant and alveolar surface tension, RLS p. 8*

![[Repro/Other/Media/3rd Party/R7/Stages of lung development - Diagram.webp|640]]

*3rd Party, R7 · Diagram · Stages of lung development*

![[Repro/Other/Media/3rd Party/R7/Antenatal glucocorticoids for fetal lung maturity - Pearl.webp|580]]

*3rd Party, R7 · Pearl · Antenatal glucocorticoids for fetal lung maturity*

### Thermogenesis, jaundice, and the Apgar score

- Neonates make heat by brown fat non-shivering thermogenesis through UCP1
- Physiologic jaundice reflects fast red cell turnover with low UGT1A1

<!-- exam-guidance:R0:emphasized:start -->
- **Explicitly emphasized.** The Apgar score comes up on Step 1, as the lecturer's Step 1 statement and not a statement about this module's exam
  <!-- emphasis-id:R0-EMPH-06 -->
    - *Source* [[R0 Repro Syllabus - Detailed Notes|R0 detailed notes]] · transcript p. 8
<!-- exam-guidance:R0:emphasized:end -->

<!-- exam-guidance:R7:emphasized:start -->
- **Explicitly emphasized.** Few infants reach an APGAR of 10 at 1 minute, whereas most reach 10 at 5 minutes
  <!-- emphasis-id:R7-EMPH-04 -->
    - *Source* [[R7 Neo-Natal Physiology - Detailed Notes|R7 detailed notes]] · transcript p. 1
<!-- exam-guidance:R7:emphasized:end -->

![[Repro/Other/Media/Lecture Slides Photos/R7/Thermoregulation Control Pathways in Neonates - Diagram.webp|560]]

*Lecture Slides Photos, R7 · Control of heat production and heat loss, RLS p. 12*

![[Repro/Other/Media/Lecture Slides Photos/R7/Non-Shivering Thermogenesis via BAT full slide - Diagram.webp|700]]

*Lecture Slides Photos, R7 · Non-shivering thermogenesis through brown adipose tissue, RLS p. 13*

![[Repro/Other/Media/Lecture Slides Photos/R7/Bilirubin Metabolism - Diagram.webp|520]]

*Lecture Slides Photos, R7 · Bilirubin metabolism in adults, RLS p. 14*

![[Repro/Other/Media/Lecture Slides Photos/R7/Unconjugated vs Conjugated Bilirubin - Diagram.webp|440]]

*Lecture Slides Photos, R7 · Unconjugated versus conjugated bilirubin, RLS p. 14*

![[Repro/Other/Media/Lecture Slides Photos/R7/Neonatal Jaundice - Clinical Photo.webp|380]]

*Lecture Slides Photos, R7 · Jaundiced newborn, RLS p. 15*

![[Repro/Other/Media/3rd Party/R7/Calculation of the Apgar score - Table.webp|620]]

*3rd Party, R7 · Table · Calculation of the Apgar score*

*Further reading* [[R7 Neo-Natal Physiology - Detailed Notes|R7]] · [[Repro/Other/Study Material/Concepts/Fetal to Neonatal Circulatory Transition|Fetal to Neonatal Circulatory Transition]] · [[Repro/Other/Study Material/Concepts/Non-Shivering Thermogenesis|Non-Shivering Thermogenesis]] · [[Repro/Other/Study Material/Concepts/Neonatal Bilirubin Metabolism|Neonatal Bilirubin Metabolism]]

## 11. Histology of the gonads and endometrium

*Cycle physiology is recognized microscopically in the follicle, the testis, and the endometrium*

- Follicles sit only in the ovarian cortex and the medulla is stroma, vessels, and nerves
- Primordial follicles hold a primary oocyte arrested in prophase I inside flattened follicular cells, and the Graafian follicle holds a primary oocyte until the LH surge completes meiosis I and leaves a secondary oocyte arrested in metaphase II. Theca interna cells make androgens under LH and mural granulosa cells aromatize them to estrogen under FSH, and granulosa cells make **inhibin **that suppresses pituitary FSH. After ovulation the follicle becomes the corpus luteum with pale granulosa lutein cells and darker theca lutein cells that mainly make progesterone, and it degenerates in **10 to 14 days** to the corpus albicans
- Estrogen drives proliferative endometrium with straight glands and mitoses, and progesterone drives secretory endometrium with coiled glands, subnuclear vacuoles in a piano-key pattern, and stromal edema
- The stratum functionalis sheds in menses and the stratum basalis regenerates it
- The testis has Sertoli cells with FSH receptors and Leydig cells with LH receptors, and the lactating breast makes milk under prolactin and ejects it by oxytocin acting on myoepithelial cells

**Emphasized exam content**

<!-- exam-guidance:R9:emphasized:start -->
*Source [[R9 Reproductive Histology - Detailed Notes|R9 detailed notes]]*
- Recognize ovarian structures histologically and connect their appearance and location to physiological function, with exam questions that may give terminology alone, labeled images, or unlabeled images. [R9 Lecture Slides p. 5] <!-- emphasis-id:R9-EMPH-01 -->
- Whether a Graafian follicle holds a primary or secondary oocyte depends on timing relative to the LH surge. [R9 Lecture Slides pp. 8–9] <!-- emphasis-id:R9-EMPH-02 -->
- Recognize the menstrual cycle phase from histological sections by the changes in the endometrial glands. [R9 Lecture Slides p. 17] <!-- emphasis-id:R9-EMPH-03 -->
- Distinguish proliferative from secretory endometrium, mainly by the change from relatively straight glands to coiled glands. [R9 Lecture Slides p. 17] <!-- emphasis-id:R9-EMPH-04 -->
- Subnuclear secretory vacuoles with a piano-key pattern are an important recognition feature of early secretory endometrium. [R9 Lecture Slides p. 18] <!-- emphasis-id:R9-EMPH-05 -->
<!-- exam-guidance:R9:emphasized:end -->

![[Repro/Other/Media/Lecture Slides Photos/R11/Normal Ovary Follicle Stages - Diagram.webp|560]]

*Lecture Slides Photos, R11 · Follicle stages within the ovary, RLS p. 36*

*Further reading:* [[R9 Reproductive Histology - Detailed Notes|R9]]

## 12. Imaging of the cycle and anatomy

*The same cycle appears on ultrasound and in the anatomy of the male and female tracts*

- The male urethra carries urine and semen, and the central zone closes the prostatic ducts in urination while the prostate and bladder sphincters close the urethra in ejaculation
- Seminal vesicles make most of the semen, the ampulla of the vas stores sperm, and sperm mature along the epididymis within the tunica vaginalis
- The ovary has a follicle-bearing cortex and a medulla with neurovascular structures, and oocytes fall from 1 to 2 million at birth to under 1,000 at menopause
- SRY, Sertoli AMH at **6 to 7 weeks**, and Leydig testosterone at **9 weeks** build the XY tract, and without them the Müllerian ducts form the tubes, uterus, and upper third of the vagina
- The endometrium is thin and echogenic early proliferative, shows a triple line near ovulation, and is thick and hyperechoic in the secretory phase, and the corpus luteum makes the progesterone that prepares implantation
- In early pregnancy the yolk sac is the first unequivocal sign at about **5.5 weeks** and the umbilical cord replaces it from week 5

- Each month one ovary is the active ovary and the other rests, and the resting ovary shows a high-resistance waveform whereas the active ovary has a low-resistance pattern with markedly increased flow to the dominant follicle
- The dominant follicle has one of the highest blood flows in the body apart from syncytiotrophoblast and is supposed to rupture at about **14 days**, sending blood into the peritoneum or into the follicle to make a hemorrhagic follicle
- A trilaminar endometrium is the typical look of ovulation

**Emphasized exam content**

<!-- exam-guidance:R11:emphasized:start -->
*Source [[R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes|R11 detailed notes]]*
- During urination the central zone closes the prostatic ducts, and during ejaculation the prostate and bladder sphincters close the urethra. [R11 Transcript p. 3, RLS p. 7] <!-- emphasis-id:R11-EMPH-01 -->
- The menstrual cycle is heavily tested and will be taught in depth by others. [R11 Transcript p. 12] <!-- emphasis-id:R11-EMPH-02 -->
<!-- exam-guidance:R11:emphasized:end -->

![[Repro/Other/Media/Lecture Slides Photos/R11/Menstrual Cycle Hormones and Endometrium - Diagram.webp|560]]

*Lecture Slides Photos, R11 · Hormones, follicle, and endometrium across the cycle, RLS p. 34*

*Further reading:* [[R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes|R11]] · [[R32 GU Radiology Cases - Detailed Notes|R32]]

## 13. Puberty and its hormonal axes

*Pubertal timing and the two axes behind it complete the account of the HPG axis*

- Adrenarche is the HPA axis and gives pubic and axillary hair, oily skin, odor, and acne, whereas gonadarche is the HPG axis and gives thelarche, menarche, and spermarche
- Sleep-related pulsatile GnRH starts gonadarche and constant GnRH does not
- FSH acts on Sertoli cells and seminiferous tubules and LH on Leydig cells
- Estradiol drives breast development and the growth spurt and later fuses growth plates, and testosterone drives penile growth, voice deepening, hair, and muscle
- Girls start earlier, with breast budding about **2 years** before menarche, and boys have a larger peak height velocity
- Growth hormone and IGF1, leptin, thyroid hormone, and cortisol add to growth and fat

- Puberty is starting earlier, and the sequence is thelarche, pubic hair, growth spurt, and menarche in girls and testicular enlargement, voice change, penile growth, and pubic hair in boys
- Testicular enlargement or thelarche is the first definitive sign of central puberty, and pubic hair alone cannot establish it because adrenarche acts independently
- Pulsatile GnRH overnight starts puberty

**Emphasized exam content**

<!-- exam-guidance:R13:emphasized:start -->
*Source [[R13 Puberty and Transgender Health - Detailed Notes|R13 detailed notes]]*
- Adrenarche and gonadarche are different axes, and pubic hair does not come from gonadarche. [R13 Transcript p. 1] <!-- emphasis-id:R13-EMPH-01 -->
- Store the HPG axis in your head and ask where in the cascade a pubertal problem lies. [R13 Transcript p. 2] <!-- emphasis-id:R13-EMPH-02 -->
- Pulsatile GnRH released during sleep starts puberty and constant GnRH does not. [R13 Transcript p. 2, Lecture Slides p. 8] <!-- emphasis-id:R13-EMPH-03 -->
- FSH goes with Sertoli cells and LH with Leydig cells. [R13 Transcript p. 3] <!-- emphasis-id:R13-EMPH-04 -->
<!-- exam-guidance:R13:emphasized:end -->

**Emphasized exam content**

<!-- exam-guidance:R14.2:emphasized:start -->
*Source [[R14.2 Puberty Case Study - Detailed Notes|R14.2 detailed notes]]*
- Expect a board question on how puberty starts, whose answer is pulsatile GnRH release overnight. [R14.2 Transcript p. 20] <!-- emphasis-id:R14.2-EMPH-06 -->
<!-- exam-guidance:R14.2:emphasized:end -->

![[Repro/Other/Media/Lecture Slides Photos/R13/Adrenarche vs Gonadarche Hormonal Axes - Diagram.webp|560]]

*Lecture Slides Photos, R13 · The two hormonal systems of puberty, RLS p. 3*

*Further reading:* [[R13 Puberty and Transgender Health - Detailed Notes|R13]] · [[R14.2 Puberty Case Study - Detailed Notes|R14.2]]

## 14. Menopause and hypothalamic amenorrhea

*The end and the suppression of the cycle both trace back to the GnRH pulse*

- Menopause is diagnosed retrospectively after **12 months** without a period and follows follicle loss by atresia, which lowers estradiol and raises FSH and LH, whereas estrone from fat becomes the main postmenopausal estrogen
- FSH rises years before the final period, with over 30 as the menopause value and day 3 FSH over 10 as declining reserve
- Vasomotor symptoms come from a narrowed thermoneutral zone, vaginal and urinary symptoms keep worsening, and estrogen loss raises osteoclast resorption and worsens the lipid profile
- In the athlete, an energy deficit suppresses pulsatile GnRH, so LH, FSH, estradiol, and leptin are low

**Emphasized exam content**

<!-- exam-guidance:R30:emphasized:start -->
*Source [[R30 Mystery Illness - Detailed Notes|R30 detailed notes]]*
- The most important estrogen is estradiol before menopause and estrone after menopause, and this is a test question. [R30 Transcript p. 5] <!-- emphasis-id:R30-EMPH-01 -->
- Estrone is made in peripheral fat from androstenedione, which is worth knowing. [R30 Transcript p. 5, RLS p. 36] <!-- emphasis-id:R30-EMPH-02 -->
- Oocytes are lost by atresia and not by ovulation, so taking pills does not save eggs or delay menopause. [R30 Transcript p. 6, RLS p. 35] <!-- emphasis-id:R30-EMPH-03 -->
- A day 3 FSH over 10 and relative infertility come long before menopause, and this is important to know. [R30 Transcript pp. 6–7] <!-- emphasis-id:R30-EMPH-04 -->
- Increased osteoclastic bone resorption is the cause of primary osteoporosis, and this is an important point. [R30 Transcript p. 9, RLS p. 57] <!-- emphasis-id:R30-EMPH-06 -->
<!-- exam-guidance:R30:emphasized:end -->

*Further reading:* [[R30 Mystery Illness - Detailed Notes|R30]]

## 15. Labor phases with the clinical case and pregnancy nutrition

*Applied cases and maternal adaptations extend the parturition and pregnancy sections*

- The patient moves from phase 1 to phase 2 as prostaglandins rise and the estrogen to progesterone ratio increases through CRH, ACTH, and cortisol, called functional progesterone withdrawal
- Estrogen upregulates gap junctions, prostaglandin synthesis and receptors, and oxytocin receptors
- In phase 3 cervical stretch triggers oxytocin release through neurogenic signaling in a positive feedback loop, and oxytocin is made in the hypothalamus and released from the posterior pituitary

- Labor is a positive feedback cascade in which prostaglandins, a rising estrogen to progesterone ratio, oxytocin, and CRH each potentiate the others
- PGE2 and PGI2 ripen and dilate the cervix, and PGF2α contracts the uterus
- A rising E/P ratio is functional progesterone withdrawal, and estrogen acts through nuclear receptors to raise gap junctions, PG synthesis, and PG and oxytocin receptors
- Fetal and placental CRH drives ACTH, cortisol, and placental estrogen
- Oxytocin potentiates labor but is not essential, because labor still completes after posterior pituitary removal in animals
- Cervical stretch adds a mechanical positive feedback loop through neurogenic oxytocin release
- Four phases of parturition describe the hormones, and clinical stage 1 covers phase 2 and most of phase 3, stage 2 is delivery of the baby, and stage 3 is delivery of the placenta
- Falling estrogen and progesterone after delivery lift the block on prolactin, so prolactin makes milk, oxytocin ejects it, and suckling drives both

- Maternal body water expands by about 6–8 liters from plasma, amniotic fluid, and fetal tissue, and fluid turnover rises with a higher metabolic rate and more renal and skin losses
- Plasma volume rises more than red cell mass, so hemodilution can lower hemoglobin, and iron demand rises
- Calcium crosses the placenta by active transport with demand peaking in the third trimester, and intestinal calcium absorption roughly doubles through vitamin D, estrogen, and placental hormones
- Placental hormones drive nausea and vomiting, which peak at **8–12 weeks**, and progesterone relaxes the lower esophageal valve so heartburn peaks in the third trimester

**Emphasized exam content**

<!-- exam-guidance:R6:emphasized:start -->
*Source [[R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes|R6 detailed notes]]*
- Remember that each of the four progressive hormonal changes, prostaglandins, the estrogen to progesterone ratio, oxytocin, and CRH, potentiates the function of the others. [R6 transcript p. 1, RLS p. 1] <!-- emphasis-id:R6-EMPH-01 -->
- Cervical dilation and effacement by PGE2 and PGI2 are the most important prostaglandin action in active labor, although prostaglandin activity begins in earlier phases. [R6 transcript p. 4, Lecture Slides p. 7] <!-- emphasis-id:R6-EMPH-02 -->
- Postpartum depression and sympathetic nervous system stimulation are the most important psychological factors that inhibit prolactin or oxytocin release. [R6 transcript p. 6] <!-- emphasis-id:R6-EMPH-03 -->
<!-- exam-guidance:R6:emphasized:end -->

*Further reading:* [[R14.1 Physiologist and Physician Clinical Case Studies - Detailed Notes|R14.1]] · [[R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes|R6]] · [[R33 Nutrition And Pregnancy - Detailed Notes|R33]]

## 16. Scope boundaries

*Items the lecturers set aside, grouped by subject*

### Exam format

<!-- exam-guidance:R0:not-required:start -->
- **Not tested.** Histology, radiology, and anatomy are not on the physiology quiz
  <!-- emphasis-id:R0-EMPH-02 -->
    - *Source* [[R0 Repro Syllabus - Detailed Notes|R0 detailed notes]] · transcript p. 10
<!-- exam-guidance:R0:not-required:end -->

### Hormone reference values

<!-- exam-guidance:R1:not-required:start -->
- **Do not memorize.** Do not memorize the half-lives or serum concentration ranges in the R1 RLS hormone table
  <!-- emphasis-id:R1-EMPH-03 -->
    - *Source* [[R1 Female Physiology - Detailed Notes|R1 detailed notes]] · transcript pp. 5–6
<!-- exam-guidance:R1:not-required:end -->

### Genetic defects of the feedback loop

<!-- exam-guidance:R3:not-required:start -->
- **Understand rather than memorize.** Understand rather than memorize the details of each genetic defect, but know that they affect the feedback loop
  <!-- emphasis-id:R3-EMPH-02 -->
    - *Source* [[R3 Physiology of the Menstrual Cycle - Detailed Notes|R3 detailed notes]] · transcript p. 6 and Lecture Slides p. 24
<!-- exam-guidance:R3:not-required:end -->

### Placental development

<!-- exam-guidance:R5:not-required:start -->
- **Background/context only.** Detail on how chorionic villi develop and how the full placenta forms is not taught, and the focus is placental function
  <!-- emphasis-id:R5-EMPH-10 -->
    - *Source* [[R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5 detailed notes]] · Part 2 transcript p. 3
<!-- exam-guidance:R5:not-required:end -->

### Neonatal jaundice causes

<!-- exam-guidance:R7:not-required:start -->
- **Background/context only.** Students only need to be familiar with the names of the pathological causes of neonatal jaundice for now
  <!-- emphasis-id:R7-EMPH-06 -->
    - *Source* [[R7 Neo-Natal Physiology - Detailed Notes|R7 detailed notes]] · transcript p. 13 and Lecture Slides p. 15
<!-- exam-guidance:R7:not-required:end -->

## Related

- [[Repro/Repro Hub|Repro Hub]]
- [[Repro/Other/Study Material/Study Guide/Repro - Running Study Guide|Running Study Guide]]
- [[Repro/Other/Study Material/Concepts/Repro Concept Index|Concept Index]]
