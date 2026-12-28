---
title: Hormone Comparator
type: hormone-comparator
system: Repro
status: active
cssclasses:
  - study-guide
aliases:
  - "Repro - Hormone Comparator"
---

# Hormone Comparator

[[Repro/Repro Hub|Repro Hub]] · [[Repro/Other/Study Material/Drugs/Repro Drug Index|Drug Index]] · [[Repro/Lecture/Lecture Index|Lecture Index]]

> [!info] How to use this note
> One place to compare every Repro hormone, the enzymes that make and convert it, and the drugs that mimic or block it
> - Pathways come first and tables follow, so the diagrams carry the enzyme logic
> - **Solid arrows and boxes** were taught in the lectures, and **dashed arrows** or steps marked *not taught* are textbook backfill
> - Every row and diagram names the lectures that teach it, and each tag links to the detailed note
> - These are source-backed course notes, not current treatment guidance

**Bold** marks high-yield points carried over from the detailed notes

## 1. Steroid synthesis from cholesterol

### Core pathway and its enzymes

- All ovarian, testicular, adrenal, and placental sex steroids come from cholesterol through one shared pathway
- **Three enzyme families do the work**
    - 3β-hydroxysteroid dehydrogenase (3β-HSD) moves steroids from the Δ5 lane to the Δ4 lane
    - CYP17 carries 17α-hydroxylase and 17,20-lyase (desmolase) activity and builds androgens
    - Aromatase (CYP19) turns androgens into estrogens
- The R1 slide draws a Δ5 lane (pregnenolone to DHEA) beside a Δ4 lane (progesterone to androstenedione), and R2 and R5 draw only the Δ4 lane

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

- **Cholesterol is the precursor of the ovarian progestins, androgens, and estrogens**
- The two Δ routes meet at androstenedione, and R2 and R5 show only the Δ4 route through progesterone
- E2 and E1 interconvert, and estriol arises from either through 16α-hydroxylase
- DHT comes from testosterone through 5α-reductase and is about three times as potent, while androstenedione is a weak androgen at roughly one-tenth of testosterone
- Estradiol is the most potent estrogen, then estrone, then estriol, which is the weakest but rises about 1,000 fold in pregnancy

*Taught in [[Repro/Lecture/R1 Female Physiology - Detailed Notes|R1]], [[Repro/Lecture/R2 Male Physiology - Detailed Notes|R2]], [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5]], and [[Repro/Lecture/R9 Reproductive Histology - Detailed Notes|R9]]*

![[Repro/Other/Media/Lecture Slides Photos/R1/Ovarian Steroid Synthesis Pathway - Diagram.webp|640]]

*Lecture Slides Photos, R1 · Ovarian steroid synthesis pathway, RLS p. 20*

![[Repro/Other/Media/Lecture Slides Photos/R5/Steroid Synthesis Cholesterol to Estriol - Diagram.webp|340]]

*Lecture Slides Photos, R5 · Steroid synthesis from cholesterol to estriol, RLS p. 19*

### Two cells and two gonadotropins

- Estradiol needs two cell types because neither has every enzyme
- **Theca cells have LH receptors, sit near blood vessels, take up cholesterol, and make androgens, but lack aromatase**
- **Granulosa cells have both LH and FSH receptors, have aromatase, and lack 17α-hydroxylase and 17,20-desmolase**
- In the luteal phase theca-lutein and granulosa-lutein cells gain blood access and make progesterone, with granulosa-lutein cells also making estrogens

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

*Taught in [[Repro/Lecture/R1 Female Physiology - Detailed Notes|R1]] and [[Repro/Lecture/R9 Reproductive Histology - Detailed Notes|R9]]*

![[Repro/Other/Media/Lecture Slides Photos/R1/Two Cell Two Gonadotropin Hypothesis - Diagram.webp|600]]

*Lecture Slides Photos, R1 · Two-cell, two-gonadotropin hypothesis, RLS p. 22*

### Testis and male conversions

- LH drives Leydig cell testosterone and FSH drives Sertoli cell support
- **Aromatase converts testosterone to estradiol and 5α-reductase converts it to DHT**
- Testicular estradiol mainly supports local spermatogenesis, while extratesticular aromatase in skin, fat, vessels, and muscle supplies much of the circulating estradiol
- Androgen-binding protein holds testosterone in the tubule at about 50 to 100 times the circulating level
- **Inhibin B suppresses FSH and not LH**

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

*Taught in [[Repro/Lecture/R2 Male Physiology - Detailed Notes|R2]]*

![[Repro/Other/Media/Lecture Slides Photos/R2/Sex Hormone Synthesis Pathways in Testes - Diagram.webp|640]]

*Lecture Slides Photos, R2 · Sex hormone synthesis pathways in the testes, RLS p. 20*

### Fetoplacental estriol

- **The placenta makes progesterone alone from maternal cholesterol but cannot make estrogen alone**
- It lacks 17α-hydroxylase, 17,20-lyase, and 16α-hydroxylase, so the fetal adrenal gland and liver supply them
- hCG stimulates maturation of the fetal adrenal gland and liver, so placental estrogen depends on fetal organ development and progesterone does not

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

*Taught in [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5]]*

![[Repro/Other/Media/Lecture Slides Photos/R5/Placental Steroid Synthesis Mother Placenta Fetus - Diagram.webp|440]]

*Lecture Slides Photos, R5 · Placental progesterone and estriol synthesis across mother, placenta, and fetus, RLS p. 19*

### Adrenal block and the alternative androgen pathway

- Fetal external genitalia form in weeks 7 to 12, when a pituitary–adrenal alternative pathway makes androgens including DHT in both sexes
- Females are protected by a loop in which rising cortisol inhibits ACTH
- **Congenital adrenal hyperplasia (CAH) breaks that loop, and 21-hydroxylase deficiency causes about 90 percent of cases**
- PORD disrupts 21-hydroxylase and 17α-hydroxylase and can appear as 46,XX or 46,XY DSD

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

| Other enzyme disruption taught | Consequence |
|---|---|
| PORD disrupts 21-hydroxylase and 17α-hydroxylase | Low testosterone in 46,XY DSD<br>17OHP accumulation also feeds the alternative androgen pathway |
| 17α-hydroxylase deficiency | Low prenatal and pubertal sex steroids |


*Course study map of CAH, PORD, and the alternative androgen pathway*

*Taught in [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes|R8]], with the pathway steps beyond the reading's text drawn from textbook backfill*

## 2. Hormone axes and feedback

### Female axis

- Kisspeptin neurons stimulate GnRH neurons, and estrogen and leptin influence that stimulation
- Estrogen and progestins usually suppress hypothalamic and pituitary LH and FSH output
- **Sustained high estradiol from the dominant follicle is the positive feedback exception that produces the LH surge**
- Inhibin suppresses FSH and activin promotes FSH, though plasma activin stays relatively unchanged across the cycle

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

*Taught in [[Repro/Lecture/R1 Female Physiology - Detailed Notes|R1]] and [[Repro/Lecture/R3 Physiology of the Menstrual Cycle - Detailed Notes|R3]], with menopause in [[Repro/Lecture/R4 Menopause - Detailed Notes|R4]]*

### Pregnancy, labor, and lactation

- hCG acts like LH and rescues the corpus luteum, and the luteal-placental shift hands hormone production to the placenta at about 8 to 10 weeks
- **Parturition is a positive feedback cascade in which each hormone potentiates the others**
- **Lactation starts after birth because falling estrogen and progesterone lift the block on prolactin**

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

*Taught in [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5]], [[Repro/Lecture/R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes|R6]], and [[Repro/Lecture/R14.1 Physiologist and Physician Clinical Case Studies - Detailed Notes|R14.1]], which adds that oxytocin is made in the hypothalamus, released from the posterior pituitary, and facilitates but is not required for parturition*

### Puberty axes

- R13 and R14.2 separate the adrenal and gonadal axes of puberty
- **Adrenarche is HPA-driven and makes pubic and axillary hair and acne, whereas gonadarche is HPG-driven and starts when sleep-related pulsatile GnRH appears**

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

*Taught in [[Repro/Lecture/R13 Puberty and Transgender Health - Detailed Notes|R13]] and [[Repro/Lecture/R14.2 Puberty Case Study - Detailed Notes|R14.2]]*

### Prostaglandins

- PGE2 and PGI2 ripen and dilate the cervix, and PGF2α contracts the uterus
- Placental PGE2 keeps the ductus arteriosus dilated before birth, and its loss with cord clamping helps close it
- Primary dysmenorrhea is caused by prostaglandins during menstruation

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

*Taught in [[Repro/Lecture/R3 Physiology of the Menstrual Cycle - Detailed Notes|R3]], [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5]], [[Repro/Lecture/R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes|R6]], and [[Repro/Lecture/R7 Neo-Natal Physiology - Detailed Notes|R7]]*

### Thyroid and prolactin links

- Hypothyroidism removes T3 and T4 feedback, so TRH rises, prolactin rises, GnRH falls, and LH and FSH fall
- In the neonate norepinephrine raises TSH and activates DIO2, and T3 upregulates UCP1 for heat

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

*Taught in [[Repro/Lecture/R3 Physiology of the Menstrual Cycle - Detailed Notes|R3]] and [[Repro/Lecture/R7 Neo-Natal Physiology - Detailed Notes|R7]]*

## 3. Hormone comparison tables

### Hypothalamic and pituitary hormones

| Hormone | Class and source | Controlled by | Main actions | Drugs and targets | Lectures |
|---|---|---|---|---|---|
| **Kisspeptin** | Peptide from hypothalamic neurons | Estrogen and leptin influence it | Stimulates GnRH neurons and raises pulsatile GnRH at puberty<br>Deficient signaling gives hypogonadotropic hypogonadism and excess gives central precocious puberty | None taught | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]] |
| **GnRH** | Decapeptide from the hypothalamus | Kisspeptin and sex steroid feedback | Pulses of 5 to 25 minutes every 60 to 90 minutes drive LH and FSH<br>Continuous exposure desensitizes the receptor and suppresses LH and FSH | [[Repro/Other/Study Material/Drugs/Leuprolide\|Leuprolide]] and [[Repro/Other/Study Material/Drugs/Goserelin\|Goserelin]] as continuous agonists | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]], [[Repro/Lecture/R3 Physiology of the Menstrual Cycle - Detailed Notes\|R3]], [[Repro/Lecture/R13 Puberty and Transgender Health - Detailed Notes\|R13]], [[Repro/Lecture/R14.2 Puberty Case Study - Detailed Notes\|R14.2]], [[Repro/Lecture/R20 Sex Hormones Pharm - Detailed Notes\|R20]] |
| **LH** | Glycoprotein from anterior pituitary gonadotrophs | GnRH pulses and the estradiol positive feedback surge | Theca androgens, Leydig testosterone, ovulation, and luteinization<br>hCG acts like LH | None taught | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]], [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R13 Puberty and Transgender Health - Detailed Notes\|R13]] |
| **FSH** | Glycoprotein from anterior pituitary gonadotrophs | GnRH, with inhibin suppressing and activin promoting | Follicle recruitment and granulosa estradiol, inhibin, and activin<br>Sertoli support, androgen-binding protein, inhibin, and testicular aromatase<br>R30 gives normal premenopausal FSH of about 5 to 9, FSH rising years before the final period, over 30 as the menopause value, and day 3 FSH over 10 as declining ovarian reserve | Exogenous FSH restores ovarian function in severe stress | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]], [[Repro/Lecture/R3 Physiology of the Menstrual Cycle - Detailed Notes\|R3]], [[Repro/Lecture/R13 Puberty and Transgender Health - Detailed Notes\|R13]], [[Repro/Lecture/R30 Mystery Illness - Detailed Notes\|R30]] |
| **Prolactin** | Anterior pituitary | PIH (hypothalamic dopamine) holds it down, and estrogen and progesterone block its breast action in pregnancy | Milk synthesis and secretion into the alveolar lumen<br>High levels inhibit GnRH | None taught | [[Repro/Lecture/R3 Physiology of the Menstrual Cycle - Detailed Notes\|R3]], [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes\|R6]] |
| **Oxytocin** | Posterior pituitary, made in the hypothalamus | Cervical stretch, suckling, and estrogen and prostaglandin upregulation of its receptor | Potentiates labor without being strictly required<br>Contracts myoepithelial cells for milk let-down | Oxytocin infusion appears in a practice question | [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes\|R6]], [[Repro/Lecture/R14.1 Physiologist and Physician Clinical Case Studies - Detailed Notes\|R14.1]] |
| **Neurokinin B** | Peptide from hypothalamic neurons | Secretion rises when estrogen falls | Binds NK1R, NK2R, and NK3R with the highest affinity for NK3R, and takes part in hot flashes | [[Repro/Other/Study Material/Drugs/Veozah\|Veozah]] blocks NK3R and [[Repro/Other/Study Material/Drugs/Elinzanetant\|Elinzanetant]] blocks NK1R and NK3R | [[Repro/Lecture/R4 Menopause - Detailed Notes\|R4]] |
| **Leptin** | Fat-cell hormone | Body fat | Accelerates hypothalamic GnRH pulses and links fat and exercise to the timing of menarche | None taught | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R13 Puberty and Transgender Health - Detailed Notes\|R13]] |
| **GH and IGF1** | Pituitary growth hormone and its mediator | Puberty | Transient fall in insulin sensitivity with more insulin secretion, and growth through bone formation and somatic growth<br>Low-dose androgen with growth hormone helps height in Turner syndrome | None taught | [[Repro/Lecture/R13 Puberty and Transgender Health - Detailed Notes\|R13]], [[Repro/Lecture/R20 Sex Hormones Pharm - Detailed Notes\|R20]] |
| **CRH, ACTH, and cortisol** | Hypothalamic and placental CRH, pituitary ACTH, adrenal cortisol | Fetal and placental CRH near term, with cortisol feeding back on ACTH | Raise estrogen and functional progesterone withdrawal in labor<br>Cortisol restrains ACTH and androgen output in the fetus | High-dose mifepristone blocks the glucocorticoid receptor | [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes\|R6]], [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]], [[Repro/Lecture/R14.1 Physiologist and Physician Clinical Case Studies - Detailed Notes\|R14.1]] |
| **TRH, TSH, T4, and T3** | Hypothalamus, pituitary, and thyroid | T3 and T4 negative feedback | Hypothyroidism raises prolactin and suppresses GnRH<br>T3 upregulates UCP1 in brown fat | None taught | [[Repro/Lecture/R3 Physiology of the Menstrual Cycle - Detailed Notes\|R3]], [[Repro/Lecture/R7 Neo-Natal Physiology - Detailed Notes\|R7]] |

### Gonadal steroids and peptides

| Hormone | Class and source | Controlled by | Main actions | Drugs and targets | Lectures |
|---|---|---|---|---|---|
| **Estradiol (E2)** | Steroid from granulosa cells, luteal cells, testis, and peripheral aromatase | FSH and LH through aromatase | Endometrial proliferation, and the sustained high level triggers the LH surge<br>R12 links prolonged estrogen stimulation to endometrial hyperplasia and type 1 endometrioid carcinoma and describes leiomyomas as estrogen sensitive<br>Binds nuclear receptors in breast, uterus, brain, and skin<br>R27 links obesity, diabetes, and long-term unopposed estrogen to endometrial cancer, and estrogen from granulosa and theca cell tumors causes postmenopausal bleeding and endometrial hyperplasia<br>R30 teaches that follicle loss lowers estradiol, which produces menopause, and that estradiol is unreliable for diagnosing perimenopause | Estrogens in [[Repro/Other/Study Material/Drugs/Menopausal Hormone Therapy\|Menopausal Hormone Therapy]] | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]], [[Repro/Lecture/R4 Menopause - Detailed Notes\|R4]], [[Repro/Lecture/R9 Reproductive Histology - Detailed Notes\|R9]], [[Repro/Lecture/R12 Gyn Pathology II - Detailed Notes\|R12]], [[Repro/Lecture/R13 Puberty and Transgender Health - Detailed Notes\|R13]], [[Repro/Lecture/R27 Clinical GYN Oncology Part I - Detailed Notes\|R27]], [[Repro/Lecture/R30 Mystery Illness - Detailed Notes\|R30]] |
| **Estrone (E1)** | Steroid from peripheral aromatization of androstenedione | Ovary, adrenal, and fat | **The major estrogen after menopause**<br>R27 teaches that postmenopausal adipose tissue is the main estrogen source because aromatase converts androstenedione to estrone and then estradiol<br>R30 calls estrone the most important postmenopausal estrogen, made in peripheral fat from adrenal androstenedione, with estradiol the most important premenopausal estrogen as a test question | Estrogen therapy | [[Repro/Lecture/R4 Menopause - Detailed Notes\|R4]], [[Repro/Lecture/R20 Sex Hormones Pharm - Detailed Notes\|R20]], [[Repro/Lecture/R27 Clinical GYN Oncology Part I - Detailed Notes\|R27]], [[Repro/Lecture/R30 Mystery Illness - Detailed Notes\|R30]] |
| **Estriol (E3)** | Weakest estrogen, made by placenta with fetal adrenal and liver | Fetal organ development and hCG | Rises about 1,000 fold in pregnancy, and the E3 to E2 ratio indexes fetal health | None taught | [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]] |
| **Progesterone** | Steroid from corpus luteum and placenta | LH, then hCG, then the placenta | Secretory endometrium and suppression of uterine contraction<br>Raises respiratory center sensitivity to CO2<br>Blocks prolactin action in pregnancy<br>Basal temperature rises 0.5 to 1°F after ovulation | [[Repro/Other/Study Material/Drugs/Norgestrel\|Norgestrel]] and [[Repro/Other/Study Material/Drugs/Levonorgestrel\|Levonorgestrel]] as progestins, [[Repro/Other/Study Material/Drugs/Repro - Mifepristone\|Mifepristone]] as receptor blocker | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes\|R6]] |
| **Testosterone** | Steroid from Leydig cells and theca cells | LH | Spermatogenesis and androgenic effects, and it is the source of estradiol and DHT<br>R27 names testosterone as the marker of the androgenic Sertoli-Leydig cell tumor that causes virilization | [[Repro/Other/Study Material/Drugs/Testosterone\|Testosterone]], with exogenous use suppressing GnRH, LH, and FSH | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]], [[Repro/Lecture/R13 Puberty and Transgender Health - Detailed Notes\|R13]], [[Repro/Lecture/R20 Sex Hormones Pharm - Detailed Notes\|R20]], [[Repro/Lecture/R27 Clinical GYN Oncology Part I - Detailed Notes\|R27]] |
| **DHT** | Steroid made by 5α-reductase | Testosterone supply | **Three functions are external genital development, a contribution to testicular descent, and puberty maturation**<br>About three times as potent as testosterone | 5α-reductase inhibitors are mentioned for prostatic enlargement | [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]], [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]], [[Repro/Lecture/R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes\|R11]] |
| **Androstenedione and DHEA** | Androgen precursors from theca cells and the adrenal gland | LH and ACTH | Weak androgens that feed estrogen and testosterone synthesis | None taught | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]], [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R13 Puberty and Transgender Health - Detailed Notes\|R13]] |
| **Inhibin A and B** | Peptide from granulosa and Sertoli cells | FSH | Suppresses pituitary FSH and does not suppress LH, and falls early in the menopausal transition<br>R27 uses inhibin A and B as markers of granulosa cell tumor, with inhibin B the more sensitive | None taught | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]], [[Repro/Lecture/R4 Menopause - Detailed Notes\|R4]], [[Repro/Lecture/R27 Clinical GYN Oncology Part I - Detailed Notes\|R27]] |
| **Activin** | Peptide from granulosa cells | FSH | Promotes FSH release, with plasma levels relatively unchanged across the cycle | None taught | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]] |
| **Anti-Müllerian hormone** | Peptide from Sertoli cells | SF1 and SOX9 in the fetal testis | Regresses the Müllerian duct, and in menopause its fall is labeled the best indicator of follicular reserve | None taught | [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]], [[Repro/Lecture/R4 Menopause - Detailed Notes\|R4]], [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **Sex hormone-binding globulin** | Carrier protein from the liver | Estrogen stimulates its synthesis | Binds 38 percent of plasma estrogen, with 60 percent on albumin and about 2 percent free | None taught | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R4 Menopause - Detailed Notes\|R4]], [[Repro/Lecture/R20 Sex Hormones Pharm - Detailed Notes\|R20]] |

### Pregnancy and neonatal hormones

| Hormone | Class and source | Controlled by | Main actions | Drugs and targets | Lectures |
|---|---|---|---|---|---|
| **hCG** | Hormone from syncytiotrophoblast, starting about 8 days after ovulation | Implantation | **Acts like LH and rescues the corpus luteum**<br>Detected in urine about 9 days after ovulation<br>Promotes fetal testosterone and AMH, matures the fetal adrenal and liver, and is immunosuppressive<br>R28 uses persistently high hCG after any pregnancy as the clue to GTN, and markedly high hCG can stimulate thyroid receptors so TSH is checked | Basis of the early pregnancy test | [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes\|R28]] |
| **hPL** | Placental hormone also called human chorionic somatomammotropin | Not described | **Insulin resistance is the key metabolic change of pregnancy**<br>Raises fetal glucose uptake, makes fatty acids and ketones, and prepares the breast | None taught | [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]] |
| **PGE2 and PGI2** | Prostaglandins from the placenta | Estrogen raises synthases and receptors | Cervical ripening and dilation, and ductus arteriosus patency before birth | [[Repro/Other/Study Material/Drugs/Misoprostol\|Misoprostol]] as a PGE1 analog, with NSAIDs blocking production | [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes\|R6]], [[Repro/Lecture/R7 Neo-Natal Physiology - Detailed Notes\|R7]], [[Repro/Lecture/R14.1 Physiologist and Physician Clinical Case Studies - Detailed Notes\|R14.1]] |
| **PGF2α** | Prostaglandin from the placenta | Estrogen raises synthases and receptors | Uterine contraction | NSAIDs block production | [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes\|R6]], [[Repro/Lecture/R14.1 Physiologist and Physician Clinical Case Studies - Detailed Notes\|R14.1]] |

## 4. Enzymes at a glance

| Enzyme | Reaction | Where it acts | When missing or blocked | Drugs | Lectures |
|---|---|---|---|---|---|
| **CYP11A1 side-chain cleavage** | Cholesterol to pregnenolone | Steroid-making cells | Not taught | None | Textbook backfill |
| **3β-HSD** | Δ5 to Δ4 steps such as pregnenolone to progesterone and DHEA to androstenedione | Gonads and adrenal, with type 2 raising cortisol in the alternative pathway loop | Not described in the lectures | None | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **17α-hydroxylase and 17,20-lyase (CYP17)** | Progestins to androgens, as one enzyme with two activities | Theca cells, Leydig cells, and fetal adrenal | Absent from granulosa cells and the placenta<br>17α-hydroxylase deficiency lowers sex steroids and PORD disrupts it | None | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]], [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **17β-HSD** | Androstenedione to testosterone and estrone to estradiol | Gonads | Not described in the lectures | None | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]], [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R9 Reproductive Histology - Detailed Notes\|R9]] |
| **Aromatase (CYP19)** | Androgens to estrogens | Granulosa cells, Sertoli cells, placenta, adipose tissue, skin, vessels, muscle, and breast fat | Lacking in theca cells<br>Absent testicular aromatase still leaves most estrogen from extratesticular sources | Aromatase inhibitors are named on the R0 list | [[Repro/Lecture/R1 Female Physiology - Detailed Notes\|R1]], [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]], [[Repro/Lecture/R4 Menopause - Detailed Notes\|R4]], [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R9 Reproductive Histology - Detailed Notes\|R9]] |
| **5α-reductase** | Testosterone to DHT | Peripheral target tissues | Deficiency gives undervirilization and sometimes cryptorchidism | 5α-reductase inhibitors for prostatic enlargement | [[Repro/Lecture/R2 Male Physiology - Detailed Notes\|R2]], [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]], [[Repro/Lecture/R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes\|R11]] |
| **16α-hydroxylase** | Estrone and estradiol to estriol | Fetal liver | The placenta lacks it | None | [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]] |
| **Sulfatase** | Removes sulfate from fetal DHEA-sulfate products | Placenta | Not described in the lectures | None | [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]] |
| **21-hydroxylase** | Adrenal step toward cortisol, using 17OHP | Adrenal gland | Deficiency causes about 90 percent of CAH with 17OHP buildup | None | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **11β-hydroxylase** | Adrenal cortisol synthesis | Adrenal gland | A rarer CAH form with similar biochemical and genital effects | None | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **Cytochrome P450 oxidoreductase** | Supports 21-hydroxylase and 17α-hydroxylase | Testis and adrenal | PORD gives 46,XX or 46,XY DSD | None | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **5'-deiodinase (DIO2)** | T4 to T3 | Brown fat and peripheral tissue | Not described in the lectures | None | [[Repro/Lecture/R7 Neo-Natal Physiology - Detailed Notes\|R7]] |
| **PG synthases** | Make PGE2, PGI2, and PGF2α | Placenta and uterus | Their inhibition promotes ductal closure in about 70 percent of premature infants | Indomethacin and ibuprofen, with naproxen for dysmenorrhea | [[Repro/Lecture/R3 Physiology of the Menstrual Cycle - Detailed Notes\|R3]], [[Repro/Lecture/R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes\|R6]], [[Repro/Lecture/R7 Neo-Natal Physiology - Detailed Notes\|R7]] |

## 5. Which drug acts where

- Each drug mimics, blocks, or overrides one hormone or enzyme from the pathways above
- The R0 Step 1 list also names SERMs, aromatase inhibitors, anti-progestins, anti-androgens, and tocolytics without teaching their target pathways, so no target arrow is inferred here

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

| Drug or class | Acts on | Effect as taught | Note |
|---|---|---|---|
| [[Repro/Other/Study Material/Drugs/Leuprolide\|Leuprolide]] and [[Repro/Other/Study Material/Drugs/Goserelin\|Goserelin]] | GnRH receptor | Initial testosterone flare, then desensitization and lower LH, FSH, and testosterone | Used in prostate cancer, central precocious puberty, and as puberty blockers after central puberty begins, [[Repro/Lecture/R31 Pathology of the GU System Radiology - Detailed Notes\|R31]] |
| [[Repro/Other/Study Material/Drugs/Norgestrel\|Norgestrel]] and [[Repro/Other/Study Material/Drugs/Levonorgestrel\|Levonorgestrel]] | Progesterone receptor as progestins | Suppress pituitary FSH and LH and the midcycle surge, and thicken cervical mucus | Combined pills add an estrogen with 21 active and 7 placebo days |
| [[Repro/Other/Study Material/Drugs/Repro - Mifepristone\|Mifepristone]] | Progesterone receptor, and glucocorticoid receptor at high dose | Competitive receptor blocker used with misoprostol in the first 10 weeks | The RLS phrase about blocking progesterone production conflicts with this mechanism |
| [[Repro/Other/Study Material/Drugs/Misoprostol\|Misoprostol]] | Prostaglandin receptors | PGE1 analog that softens and dilates the cervix and contracts the uterus | Also lowers gastric acid for ulcer prevention |
| [[Repro/Other/Study Material/Drugs/Testosterone\|Testosterone]] | Androgen receptor and the HPG axis | Keeps peripheral effects but suppresses GnRH, LH, FSH, and sperm production | Subfertility can follow despite high androgen |
| [[Repro/Other/Study Material/Drugs/Menopausal Hormone Therapy\|Menopausal Hormone Therapy]] | Estrogen receptor | Relieves hot flashes and vaginal atrophy, and lowers osteoporosis risk | Does not treat cardiovascular disease or dementia |
| [[Repro/Other/Study Material/Drugs/Ethinyl Estradiol\|Ethinyl Estradiol]] with a progestin | Estrogen and progesterone receptors | Block the mid-cycle estrogen positive feedback on the hypothalamus so ovulation fails | R20 says estrogen is the primary ingredient for stopping ovulation |
| [[Repro/Other/Study Material/Drugs/Clomiphene\|Clomiphene]] | Estrogen receptor as a SERM | Blocks estrogen negative feedback so LH and FSH rise and ovulation can occur | Used in some infertile women |
| [[Repro/Other/Study Material/Drugs/Medroxyprogesterone Acetate\|Medroxyprogesterone Acetate]] | Progesterone receptor | Blunts GnRH and the LH surge as a contraceptive and differentiates the endometrium in replacement therapy | Weight gain and bone loss with long depot use |
| [[Repro/Other/Study Material/Drugs/Ulipristal Acetate\|Ulipristal Acetate]] | Progesterone receptor as a selective modulator | Prevents ovulation and impairs implantation | Prescription emergency contraceptive |
| [[Repro/Other/Study Material/Drugs/Danazol\|Danazol]] | Androgen receptor and the pituitary | Lowers LH and FSH and, at high dose, raises complement C1 inhibitor | Mechanism for C1 inhibitor is not androgenic and needs the 17-alkyl group |
| [[Repro/Other/Study Material/Drugs/Veozah\|Veozah]] and [[Repro/Other/Study Material/Drugs/Elinzanetant\|Elinzanetant]] | NK3R, and NK1R for elinzanetant | Block neurokinin B signaling in hot flashes | Non-hormonal |
| [[Repro/Other/Study Material/Drugs/Bisphosphonates\|Bisphosphonates]] and [[Repro/Other/Study Material/Drugs/Denosumab\|Denosumab]] | Osteoclasts, and RANKL for denosumab | Reduce bone resorption after estrogen loss | Downstream of estrogen and not a hormone comparator target |

## 6. Where the lectures differ

- **17,20-desmolase versus 17,20-lyase**
    - The R1 slide writes 17,20-desmolase and equates it with 17α-hydroxylase as one enzyme
    - R2, R5, and R8 write 17,20-lyase and describe CYP17 with two activities
    - This note shows the lyase name with desmolase as an alias and treats them as the same activity
- **Route to androstenedione**
    - R1 draws a Δ5 lane through DHEA and a Δ4 lane through 17α-hydroxyprogesterone
    - R2 and R5 draw progesterone straight to androstenedione through CYP17
- **Estriol enzyme**
    - The R1 slide draws estriol from E1 and E2 without naming an enzyme
    - R5 names 16α-hydroxylase in the fetal liver
- **Peripheral aromatization**
    - The R2 practice key puts peripheral aromatization at about 80 to 90 percent of circulating estradiol
    - The R5 practice key gives about 60 to 80 percent of normal estrogen with absent testicular aromatase
    - Both numbers are preserved and neither is reconciled from outside sources
- **Testicular volume by Tanner stage**
    - R13 reads under 3, 4 to 6, 8 to 10, 12 to 15, and over 20 mL
    - R14.2 shows 3, 4, 10, 16, and 25 mL on its chart
    - Both are kept and neither is memorized per the lecturers
- **Conjugated estrogen dose**
    - The R20 slide reads 0.3 to 0.6 mg a day and the transcript reads 3 to 6 mg a day
    - The lecturer says the number need not be memorized
- **Mifepristone mechanism**
    - See the Source Conflicts in [[Repro/Lecture/R1 Female Physiology - Detailed Notes|R1]]

## Related

- [[Repro/Other/Study Material/Drugs/Repro Drug Index|Drug Index]]
- [[Repro/Other/Study Material/Concepts/Gonadal Steroid Cell Roles|Gonadal Steroid Cell Roles]]
- [[Repro/Other/Study Material/Concepts/HPG Axis Feedback and Pulsatility|HPG Axis Feedback and Pulsatility]]
- [[Repro/Other/Study Material/Concepts/GnRH Suppression Pathways|GnRH Suppression Pathways]]
- [[Repro/Other/Study Material/Concepts/Fetoplacental Estriol Synthesis|Fetoplacental Estriol Synthesis]]
- [[Repro/Other/Study Material/Concepts/Alternative Androgen Pathway and CAH|Alternative Androgen Pathway and CAH]]
- [[Repro/Other/Study Material/Concepts/hCG Rescue and the Luteal-Placental Shift|hCG Rescue and the Luteal-Placental Shift]]
- [[Repro/Other/Study Material/Concepts/Parturition and Lactation Positive Feedback|Parturition and Lactation Positive Feedback]]
- [[Repro/Other/Study Material/Concepts/Estrogen Loss Consequences After Menopause|Estrogen Loss Consequences After Menopause]]
- [[Repro/Other/Study Material/Concepts/Non-Shivering Thermogenesis|Non-Shivering Thermogenesis]]
- [[Repro/Other/Study Material/Topics/Repro - Physiology|Physiology Topic]]
- [[Repro/Other/Study Material/Topics/Repro - Pharmacology|Pharmacology Topic]]
- [[Repro/Repro Hub|Repro Hub]]
