---
title: R1 - Female Physiology - Detailed Notes
lecture_id: R1
module: Reproductive Module
system: Repro
exam_unit: Unit 1 - Week 1 HPG Physiology, Pregnancy, Embryology and Early Pathology
type: detailed-lecture-note
status: complete
source_manifest: Repro/Other/Production/R1 - Female Physiology/lecture-manifest.json
cssclasses:
  - study-guide
---

# R1 — Female Physiology

> [!summary] Lecture in one minute
> - Puberty activates hypothalamic GnRH and pituitary LH/FSH, which establish ovarian cycling
> - FSH supports follicle growth and granulosa-cell estradiol synthesis
> - LH drives theca androgen supply, the LH surge, ovulation, and luteinization
> - Falling luteal progesterone and estrogen produce menses
> - Estrogen drives endometrial proliferation and progesterone drives secretory differentiation
> - The final part compares contraceptive mechanisms and selected agents

**Bold** marks high-yield points the sources support

*Short parenthetical definitions follow the lecture sources where they define a term and use standard vocabulary otherwise*

*Sources RLS pp. 2–3, 10, 14, 21–22, 29, and 33–39, transcript pp. 1–12*

## Core teaching

### The reproductive axis and puberty

#### Onset of puberty

- The ovaries, fallopian tubes, uterus, vagina, and external genitalia change from embryonic life through aging
    - They cycle during adult reproductive years

- Puberty is the transition from juvenile to adult reproductive function

![[Repro/Other/Media/Lecture Slides Photos/R1/Female Reproductive System Sagittal Section - Diagram.webp|560]]

*Lecture Slides Photos, R1 · Female reproductive system sagittal section, RLS p. 4*

- In girls the lecture distinguishes three puberty landmarks
    - **Menarche** is the beginning of menstrual cycles, marked by the first menstrual period
    - **Thelarche** is the onset of breast development
    - **Adrenarche** is increased adrenal androgen (male-type sex steroid) secretion

![[Repro/Other/Media/3rd Party/R1/Female sexual maturity rating (Tanner stages) - Diagram.webp|400]]

*3rd Party, R1 · Diagram · Female sexual maturity rating (Tanner stages)*

- Nutrition, genes, exercise, and fat deposition influence timing

- The lecturer links leptin (a hormone made by fat cells that signals energy stores) to the timing of menarche
    - Higher leptin in overweight girls is associated with earlier menarche
    - Lower leptin in athletes is associated with later menarche
    - Leptin is described as accelerating hypothalamic GnRH (gonadotropin-releasing hormone) pulses

![[Repro/Other/Media/3rd Party/R1/Normal pubertal growth in girls - Diagram.webp|420]]

*3rd Party, R1 · Diagram · Normal pubertal growth in girls*

- **Kisspeptin neurons stimulate GnRH neurons**
    - Kisspeptin is a peptide secreted by hypothalamic neurons that stimulate nearby neurons to secrete GnRH
    - Estrogen and leptin influence this stimulation

- Mature hypothalamic neurons release GnRH in pulses
    - Pituitary LH (luteinizing hormone) and FSH (follicle-stimulating hormone) pulses occur during REM sleep in the lecturer's account

![[Repro/Other/Media/3rd Party/R1/Early menstrual cycles and HPG axis immaturity - Pearl.webp|620]]

*3rd Party, R1 · Pearl · Early menstrual cycles and HPG axis immaturity*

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

*Sources RLS pp. 3–8 and transcript pp. 1–2*

#### Gonadotropin levels across life

| Life stage | LH and FSH pattern in the lifetime graph |
|---|---|
| Gestation | Rise |
| Childhood | Low levels |
| Reproductive years | Cycling |
| Senescence (aging beyond the reproductive years) | **High**, because ovarian feedback wanes |

- **LH and FSH are the gonadotropins, the pituitary hormones that act on the gonads (ovaries or testes)**

- The RLS describes low childhood estrogen from liver and adrenal sources as sufficient for suppression
    - It emphasizes changing feedback sensitivity later in life

- GnRH acts on anterior-pituitary gonadotrophs (the pituitary cells that make LH and FSH)

- FSH supports follicular granulosa cells (the cells lining the follicle around the oocyte)

- LH supports theca androgen production (theca cells form the follicle's outer layer)
    - Granulosa cells then convert androgen to estrogen

- Luteal cells (the hormone-secreting cells of the corpus luteum) produce progestins (progesterone and related progesterone-like steroids)

![[Repro/Other/Media/Lecture Slides Photos/R1/LH and FSH Secretion Throughout Life - Diagram.webp|640]]

*Lecture Slides Photos, R1 · LH and FSH secretion throughout life, RLS p. 8*

![[Repro/Other/Media/Lecture Slides Photos/R1/Hypothalamic and Pituitary Hormones - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Hypothalamic and pituitary hormone flow, RLS p. 9*

*Sources RLS pp. 8–9 and transcript p. 2*

### Two simultaneous cycles

| Ovarian event | Endometrial event | Main teaching |
|---|---|---|
| Follicular phase, variable duration | Menses, then proliferative phase from about day 5 | FSH recruitment and rising estradiol support rebuilding |
| Ovulation near day 14 in the 28-day example | Transition toward secretory phase | High dominant-follicle estradiol precedes the LH surge |
| Luteal phase | Secretory phase | Corpus luteum progesterone supports glandular secretion |

- The RLS uses a 28-day **example**, not a fixed length for every person

- The ovarian cycle has follicular and luteal phases
    - The **follicular phase** runs from the start of menses to ovulation, while follicles grow
    - The **luteal phase** runs from ovulation to the next menses, while the corpus luteum is active
    - The uterine cycle has menses, proliferative, and secretory phases
        - **Menses** begins the endometrial cycle with degeneration of the endometrium (the uterine lining), the period
        - The **proliferative phase** is regrowth of the lining, and the **secretory phase** is when its glands secrete

- The follicular phase can vary

![[Repro/Other/Media/Lecture Slides Photos/R1/Ovarian and Endometrial Cycle Phases - Diagram.webp|560]]

*Lecture Slides Photos, R1 · Ovarian and endometrial cycle phases, RLS p. 10*

*Sources RLS pp. 10, 13–15, and 29–30, transcript p. 3*

#### Follicular phase through ovulation and the corpus luteum

- FSH recruits follicles (brings a group of them into growth) and stimulates granulosa estradiol (the main estrogen), inhibin, and activin
    - **Inhibin restrains FSH**
    - **Activin promotes FSH**
    - Inhibin and activin are peptide hormones made by granulosa cells

![[Repro/Other/Media/3rd Party/R1/Steps of folliculogenesis - Table.webp|640]]

*3rd Party, R1 · Table · Steps of folliculogenesis*

- With falling FSH, most recruited follicles undergo atresia (death of the ovum and degeneration of its follicle)
    - One dominant follicle (the follicle that dominates the other immature follicles) sustains estradiol production

![[Repro/Other/Media/Lecture Slides Photos/R1/Hormonal Changes During Menstrual Cycle - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Hormonal changes during the menstrual cycle, RLS p. 15*

- **Rising estradiol switches to positive pituitary feedback and produces an LH surge**
    - The LH surge is the abrupt midcycle peak of LH
    - Ovulation (release of the oocyte from the follicle) follows about **36 hours later** in this lecture

![[Repro/Other/Media/3rd Party/R1/Ovulation - Diagram.webp|360]]

*3rd Party, R1 · Diagram · Ovulation*

- LH transforms theca and granulosa cells into the corpus luteum (luteinization)
    - The corpus luteum, Latin for "yellow body," is the structure that forms from the follicle after ovulation
    - It is a temporary endocrine organ producing progesterone and estrogen

- Without pregnancy, luteal regression (involution of the corpus luteum) lowers these hormones
    - The fall permits the next cycle

- The RLS states a fertilization window of less than four days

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

*Sources RLS pp. 14–16 and 24–26, transcript pp. 3–4 and 7–8*

#### Fetal and recruitment timing

- FSH is detectable by five months of fetal development
    - It is necessary for primordial follicle (immature follicle) development

- Some follicles undergo atresia in fetal life and childhood
    - Surviving follicles can develop after puberty

- The RLS says primary follicles (the stage after primordial follicles) are recruited during the luteal phase

- Dominant-follicle maturation follows FSH, then estradiol, then LH

- Estrogen and inhibin favor the dominant follicle over others

*Sources RLS p. 24*

![[Repro/Other/Media/3rd Party/R1/Primary oocytes as ovarian reserve - Pearl.webp|620]]

*3rd Party, R1 · Pearl · Primary oocytes as ovarian reserve*

#### Feedback control

- The hypothalamic–pituitary–ovarian (HPO) axis is the chain from hypothalamic GnRH to pituitary LH/FSH to ovarian hormones, with feedback running back to the brain

- Ovarian estrogen and progestins usually suppress hypothalamic and pituitary LH/FSH output

- **The dominant follicle's sustained estradiol rise is the lecture's positive-feedback exception before ovulation**

- The RLS describes elevated follicular progesterone as supporting the LH surge

- The RLS describes high luteal progesterone as negative feedback

- Inhibin suppresses FSH and activin stimulates it
    - The lecturer says plasma activin is relatively unchanged across the cycle
    - The lecturer puts more emphasis on inhibin changes

![[Repro/Other/Media/Lecture Slides Photos/R1/Follicular Phase HPO Axis Feedback - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Follicular phase HPO axis feedback, RLS p. 18*

![[Repro/Other/Media/Lecture Slides Photos/R1/Luteal Phase HPO Axis Feedback - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Luteal phase HPO axis feedback, RLS p. 26*

*Sources RLS pp. 15–18 and 26, transcript pp. 4–5 and 8*

![[Repro/Other/Media/3rd Party/R1/Physiological effects of LH and FSH - Table.webp|620]]

*3rd Party, R1 · Table · Physiological effects of LH and FSH*

### Ovarian cell roles and steroid synthesis

#### Cell roles

| Cell | Hormones or contribution |
|---|---|
| **Theca** | LH-responsive androgen supply, including androstenedione, DHEA (dehydroepiandrosterone), and testosterone |
| **Granulosa** | FSH/LH-responsive aromatase, estradiol and estrone, inhibin, and activin |
| **Theca-lutein** | Progesterone and 17α-hydroxyprogesterone |
| **Granulosa-lutein** | Estrogens and progesterone |

- The "-lutein" cells are the luteinized forms of theca and granulosa cells found in the corpus luteum

- **Cholesterol feeds progesterone, androgen, and estrogen synthesis**

- The lecture groups 17α-hydroxylase and 17,20-desmolase activity (enzyme steps that turn progestin precursors into androgens) in androgen production
    - It groups aromatase (the enzyme that converts androgens into estrogens) in estrogen production

- Theca cells are near blood vessels and take up circulating cholesterol
    - They lack aromatase

- Granulosa cells have aromatase
    - They lack the 17α-hydroxylase/17,20-desmolase activity described here

- Both cell types and both gonadotropins therefore support follicular estrogen production

- In the luteal phase, increased vascular access supports progesterone synthesis in both luteinized cell types

![[Repro/Other/Media/Lecture Slides Photos/R1/Two Cell Two Gonadotropin Hypothesis - Diagram.webp|600]]

*Lecture Slides Photos, R1 · Two-cell, two-gonadotropin hypothesis, RLS p. 22*

![[Repro/Other/Media/Lecture Slides Photos/R1/Synthesis of Ovarian Progesterone - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Synthesis of ovarian progesterone in the luteal phase, RLS p. 25*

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

*Sources RLS pp. 17, 20–22, and 25, transcript pp. 6–8*

#### Steroid pathway labels

- The RLS pathway labels pregnenolone, 17α-hydroxypregnenolone, 17α-hydroxyprogesterone, DHEA, androstenedione, androstenediol, testosterone, estrone, estradiol, and estriol

- It depicts 3β-hydroxysteroid dehydrogenase at the pregnenolone-to-progesterone step

- It depicts 17β-hydroxysteroid dehydrogenase in the two-cell diagram

- It depicts aromatase in androgen-to-estrogen steps

- The diagram labels 17α-hydroxylase and 17,20-desmolase as one enzyme's activities

- Pregnenolone is the first steroid made from cholesterol
    - Estrone, estradiol, and estriol are the three main estrogens

![[Repro/Other/Media/Lecture Slides Photos/R1/Ovarian Steroid Synthesis Pathway - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Ovarian steroid synthesis pathway, RLS p. 20*

*Sources RLS pp. 20 and 22*

#### Estrogen transport and action

- **The RLS gives plasma estrogen binding as 60% albumin, 38% sex hormone-binding globulin, and about 2% free**

- Albumin is the most abundant plasma protein, and sex hormone-binding globulin (SHBG) is a carrier protein that binds sex steroids in blood

- Women have about twice as much SHBG
    - Estrogen stimulates SHBG synthesis, which is part of the reason
    - Synthesis is mainly in liver with contributions from brain, uterus, and placenta

- Estrogen enters cells and binds nuclear receptors (receptors inside the cell that act on gene transcription) to change transcription

- Its major targets here are breast and uterus
    - Brain and dermal (skin) effects are also mentioned

![[Repro/Other/Media/3rd Party/R1/Estrogen table - Diagram.webp|620]]

*3rd Party, R1 · Table · Estrogen, adds potency, pregnancy, and receptor detail beyond R1*

*Sources RLS p. 23 and transcript p. 7*

#### Hormone classes and the production-site emphasis

- The RLS hormone table lists these classes
    - GnRH is a hypothalamic decapeptide (a peptide of 10 amino acids)
    - LH and FSH are anterior-pituitary glycoproteins (proteins with attached sugar chains)
    - Estrogen and progesterone are steroids (lipid hormones built from cholesterol)
    - Inhibin is a granulosa-derived peptide

- **The lecturer explicitly says to know the production sites and that GnRH is not assayed in serum in this teaching**

- **The lecturer says not to learn the table's half-lives or serum-concentration ranges**
    - The numeric ranges are not promoted into the exam layer

| Hormone | Half-life | Serum concentration shown |
|---|---|---|
| GnRH | 2–4 min | N/A |
| FSH | 1.5–4 hr | 5–25 mIU/mL |
| LH | 20–30 min | 5–25 mIU/mL |
| Estrogen | 2–3 hr | 20–400 pg/mL |
| Progesterone | 5 min | 0.1–30 ng/mL |
| Inhibin A | 30–60 min for inhibin | 10–60 pg/mL |
| Inhibin B | 30–60 min for inhibin | 10–150 pg/mL |

*Sources RLS p. 19 and transcript pp. 5–6*

![[Repro/Other/Media/3rd Party/R1/Overview of female sex hormones - Table.webp|620]]

*3rd Party, R1 · Table · Overview of female sex hormones*

### Endometrium and basal body temperature

#### Endometrial cycle

- Maternal placental estrogen initiates endometrial development in utero (in the womb)

- Falling estrogen and progesterone lead to menstrual shedding

- In the proliferative phase rising estrogen promotes epithelial (surface and gland-lining cell) and stromal (supporting connective tissue) growth and extracellular-matrix (the protein scaffold between cells) production

- Rising progesterone reduces epithelial proliferation
    - Stromal growth continues
    - Progesterone promotes secretory activity

- The RLS endometrial figure aligns menses, proliferation, ovulation, and secretion with the ovarian cycle

![[Repro/Other/Media/Lecture Slides Photos/R1/Menstrual Cycle of the Uterine Endometrium - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Menstrual cycle of the uterine endometrium, RLS p. 30*

*Sources RLS pp. 28–30 and transcript pp. 8–9*

![[Repro/Other/Media/3rd Party/R1/Proliferative endometrium - Histology.webp|320]]

*3rd Party, R1 · Histology · Proliferative endometrium*

![[Repro/Other/Media/3rd Party/R1/Secretory endometrium - Histology.webp|320]]

*3rd Party, R1 · Histology · Secretory endometrium*

#### Basal body temperature

- Basal body temperature is the body's lowest temperature, usually measured immediately after waking

- A progesterone-associated **0.5–1°F** rise is detectable about **24 hours after ovulation**

- Temperature falls with corpus-luteum regression
    - Continued luteal activity in early pregnancy keeps it elevated during the first trimester

- The lecturer describes temperature tracking as an ovulation and gestational-age tool

*Sources RLS pp. 30–31 and transcript p. 9*

### Contraceptive and medication teaching

#### Methods and combined hormonal pills

- The lecture groups these methods
    - temperature tracking
    - condoms and diaphragms
    - combined hormonal pills, patches, and rings
    - progestin-only pills
    - injections and implants
    - hormonal or copper IUDs

![[Repro/Other/Media/3rd Party/R1/Contraception methods & adverse effects - Table.webp|560]]

*3rd Party, R1 · Table · Contraception methods & adverse effects*

![[Repro/Other/Media/3rd Party/R1/Overview of combined hormonal contraceptives - Table.webp|620]]

*3rd Party, R1 · Table · Overview of combined hormonal contraceptives*

![[Repro/Other/Media/3rd Party/R1/Diaphragm contraceptive - Diagram.webp|440]]

*3rd Party, R1 · Diagram · Diaphragm contraceptive*

- Combined estrogen–progestin pills are illustrated with **21 active days and 7 placebo days**

![[Repro/Other/Media/3rd Party/R1/Contraindications for the use of combined hormonal contraceptives - Table.webp|640]]

*3rd Party, R1 · Table · Contraindications for the use of combined hormonal contraceptives*

- **Suppression of pituitary FSH/LH and the midcycle surge prevents ovulation**
    - Progestin also thickens cervical mucus and alters the endometrium

- The lecturer names thromboembolic disease (blood clots that form and travel through the circulation) and hypertension as examples where a progestin-only pill may be considered instead of estrogen-containing pills

![[Repro/Other/Media/3rd Party/R1/Estrogen and thrombosis risk - Pearl.webp|620]]

*3rd Party, R1 · Pearl · Estrogen and thrombosis risk*

- Reported adverse effects and risks include vomiting, headache, depression, sleep problems, bloating, blood-pressure rise, weight gain, and venous clots
    - A reported cervical-cancer association is especially noted after **more than five years** of use

*Sources RLS pp. 32–34 and transcript pp. 9–10*

#### Named examples

| Example named by the lecturer | Taught distinguishing point |
|---|---|
| Vaginal ring, NuvaRing | Estrogen and progestin, three weeks in and fourth week out |
| Patch | Estrogen and progestin, weekly for three weeks then one week off |
| Nexplanon implant | Progestin-only radiopaque (visible on X-ray) arm rod, taught as three years |
| Depo-Provera injection | Progestin injection, taught as four times yearly |
| Mirena and Skyla IUDs | Progestin IUDs, taught as five and three years, respectively |
| Norgestrel pill, Opill | OTC (over-the-counter) progestin-only pill<br>Described as available since early 2024<br>Up to 98% effective with daily same-time use<br>St. John's wort interaction |
| Levonorgestrel, Plan B One-Step | Emergency pill containing 1.5 mg<br>Described as 95% effective within 24 hours |
| Copper IUD, Paragard | Nonhormonal inflammatory response involving neutrophils, monocytes, and macrophages<br>Lecturer says placement within five days for emergency use<br>12-year ordinary-contraception duration |

- The lecturer explicitly says the list of individual hormonal contraceptives is for recognition, not memorization

*Sources RLS pp. 35–37 and transcript pp. 10–11*

![[Repro/Other/Media/3rd Party/R1/Copper IUD - Diagram.webp|480]]

*3rd Party, R1 · Diagram · Copper IUD*

![[Repro/Other/Media/3rd Party/R1/Levonorgestrel IUD - Diagram.webp|480]]

*3rd Party, R1 · Diagram · Levonorgestrel IUD*

![[Repro/Other/Media/3rd Party/R1/Subdermal progestin implant - Diagram.webp|420]]

*3rd Party, R1 · Diagram · Subdermal progestin implant*

![[Repro/Other/Media/3rd Party/R1/Emergency contraception - Table.webp|560]]

*3rd Party, R1 · Table · Emergency contraception*

#### Mifepristone and misoprostol

- **Mifepristone competitively binds the intracellular progesterone receptor**
    - It was formerly RU-486 and is listed with the brand Mifeprex

![[Repro/Other/Media/3rd Party/R1/Antiprogestins table - Diagram.webp|620]]

*3rd Party, R1 · Table · Antiprogestins, also names ulipristal, which R1 does not teach*

- **Misoprostol is a prostaglandin E1 analog (a drug that mimics prostaglandin E1)**
    - It causes cervical softening, dilation, and uterine contractions

- The lecture presents their combined use during the **first 10 weeks of gestation**

- High-dose mifepristone is mentioned for glucocorticoid-receptor antagonism (blocking the cortisol receptor) for hyperglycemia in Cushing syndrome (a state of chronic cortisol excess)

- Misoprostol is mentioned for prevention of medication-associated ulcers through reduced gastric acid

*Sources RLS pp. 38–39 and transcript pp. 11–12*

![[Repro/Other/Media/3rd Party/R1/Drugs influencing the function of the hypothalamic-pituitary-gonadal-axis - Diagram.webp|640]]

*3rd Party, R1 · Diagram · Drugs influencing the function of the hypothalamic-pituitary-gonadal-axis*

## Conditions Mentioned

| Condition as taught | Kind | Role | Lecture context | Source location(s) |
|---|---|---|---|---|
| Thromboembolic disease | clinical disorder | Incidental | Example affecting estrogen-containing contraceptive selection | RLS p. 33 |
| Hypertension | clinical disorder | Incidental | Contraceptive selection and potential blood-pressure adverse effect | RLS pp. 33–34 |
| Cervical cancer | malignancy | Incidental | Reported longer-use contraceptive risk | RLS p. 34 |
| Medication-associated ulcer | clinical condition | Incidental | Misoprostol prevention example | RLS p. 39 |
| Cushing syndrome | endocrine disorder | Incidental | High-dose mifepristone example | RLS p. 39 |
| Hyperglycemia | metabolic condition | Incidental | RLS treatment target in Cushing example; transcript conflicts | RLS p. 39; transcript p. 12 |

## Emphasized Exam Content

- Know where GnRH, FSH, LH, estrogen, progesterone, and inhibin are produced <!-- emphasis-id:R1-EMPH-01 -->
    - The lecturer notes that GnRH is not measured in serum in this teaching
    - *Transcript pp. 5–6*
- Know that cholesterol is the precursor for ovarian progestins, androgens, and estrogens <!-- emphasis-id:R1-EMPH-02 -->
    - 17α-hydroxylase/17,20-desmolase activity and aromatase are the emphasized conversions
    - *Transcript p. 6*
- Recognize named hormonal contraceptive methods and their hormonal category <!-- emphasis-id:R1-EMPH-04 -->
    - The lecturer does not require memorizing the product list
    - *Transcript p. 10*

## Not Required

- Do not memorize the half-lives or serum-concentration ranges in the RLS p. 19 hormone table <!-- emphasis-id:R1-EMPH-03 -->
    - *Transcript pp. 5–6*
- Do not memorize the list of individual hormonal contraceptive products <!-- emphasis-id:R1-EMPH-05 -->
    - Recognize that they are hormonal methods
    - *Transcript p. 10*

## Source Conflicts

- Mifepristone mechanism wording
    - The RLS phrase “blocking progesterone production” is mechanistically inconsistent with its receptor-antagonist description
    - The receptor action is kept as the supported mechanism
    - *Sources RLS pp. 38–39*
- Hyperglycemia versus hypoglycemia in the Cushing example
    - The transcript says “hypoglycemia” while the RLS says “hyperglycemia”
    - This note follows the clearly printed RLS term and records the discrepancy rather than silently merging them
    - *Sources RLS p. 39 and transcript pp. 11–12*

## Related

- [[Repro/Other/Study Material/Study Guide/Repro - Running Study Guide|Running Study Guide]]
- [[Repro/Other/Study Material/Conditions/Repro - Conditions Index|Conditions Index]]
- [[Repro/Other/Study Material/Topics/Repro - Physiology|Physiology Topic]]
- [[Repro/Other/Study Material/Topics/Repro - Pharmacology|Pharmacology Topic]]
- [[Repro/Other/Study Material/Concepts/Repro Concept Index|Concept Index]]
- [[Repro/Other/Study Material/Drugs/Repro Drug Index|Drug Index]]
- [[Repro/Lecture/Lecture Index|Lecture Index]]
- [[Repro/Repro Hub|Repro Hub]]

## Mnemonics

> Added from external reference libraries (First Aid 2023, GuruPrep); not part of the lecture. Trust the lecture where they differ. Full lists: [[Repro/Study Material/Mnemonics|Mnemonics]].

- **Estradiol two ovaries** (Estrogen): Estradiol primary ovarian estrogen. *(First Aid p.670, Reproductive)*
- **Mittel middle hurts** (Ovulation): Mittelschmerz ovulatory pain. *(First Aid p.671, Reproductive)*
