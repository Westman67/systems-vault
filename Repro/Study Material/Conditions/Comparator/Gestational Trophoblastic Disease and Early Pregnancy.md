---
title: Gestational Trophoblastic Disease and Early Pregnancy
type: condition-comparator
system: Repro
topic: Gestational trophoblastic disease and early pregnancy
status: active
cssclasses:
  - study-guide
---

# Gestational Trophoblastic Disease and Early Pregnancy

[[Repro/Repro Hub|Repro Hub]] · [[Repro/Study Material/Conditions/Comparator/Condition Comparators|Condition Comparators]] · [[Repro/Study Material/Conditions/Conditions Study Review|Conditions Study Review]] · [[Repro/Study Material/Drugs/Hormone Comparator|Hormone Comparator]]

> [!info] How to use this note
> Compare the molar pregnancies, trophoblastic neoplasms, and the early pregnancy conditions taught in R5 and R11 by genetics, hormone drivers, and clinical clues
> - Start with the matrix, then read the flowchart for the group you are comparing
> - **Solid arrows were taught in the lectures** and a dashed arrow or a *not taught* label is textbook backfill
> - Each section cites its lecture source and the Conditions Study Review keeps the exact entries
> - These are source-backed course comparisons, not clinical guidance

**Bold** marks high-yield points carried over from the detailed notes

The lecturer calls hydatidiform moles a repeated Step 1 target and says UWorld and Step 1 like to test the genetic makeup
- Placenta previa, abruption, vasa previa, ectopic pregnancy, and hypertension in pregnancy are named in R0 but not yet taught, so they are not compared here

## 1. Matrix of the conditions compared

| Condition | Defining feature as taught | Cause or driver | Lecture |
|---|---|---|---|
| **Complete hydatidiform mole** | Diploid, entirely paternal, no fetus | A sperm fertilizes an empty egg | [[Repro/Lecture/R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes\|R11]], [[Repro/Lecture/R17 Placenta Pathology - Detailed Notes\|R17]], [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes\|R28]] |
| **Partial hydatidiform mole** | Triploid, abnormal nonviable fetus | Two sperm fertilize one egg | [[Repro/Lecture/R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes\|R11]], [[Repro/Lecture/R17 Placenta Pathology - Detailed Notes\|R17]], [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes\|R28]] |
| **Gestational trophoblastic neoplasia** | Almost always malignant | Includes invasive moles, choriocarcinoma, PSTT, and ETT | [[Repro/Lecture/R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes\|R11]], [[Repro/Lecture/R17 Placenta Pathology - Detailed Notes\|R17]], [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes\|R28]] |
| **Gestational choriocarcinoma** | Malignant trophoblastic cancer of the placenta | Follows a mole, miscarriage, ectopic pregnancy, or term pregnancy | [[Repro/Lecture/R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes\|R11]], [[Repro/Lecture/R17 Placenta Pathology - Detailed Notes\|R17]] |
| **Non-gestational choriocarcinoma** | Germ cell tumor of the testis or ovary | Covered in the next lecture | [[Repro/Lecture/R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes\|R11]] |
| **Invasive mole** | Hydropic villi invade the myometrium with persistently high hCG | Behaves malignantly without looking malignant and responds to chemotherapy | [[Repro/Lecture/R17 Placenta Pathology - Detailed Notes\|R17]], [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes\|R28]] |
| **Placental site and epithelioid trophoblastic tumors** | Intermediate trophoblast tumors with no villi, aggressive | Do not necessarily follow a molar pregnancy | [[Repro/Lecture/R28 Clinical GYN Oncology Part II - Detailed Notes\|R28]] |
| **Tubal ectopic pregnancy** | Over 95% of ectopic pregnancies, in the fallopian tube | PID and tubal damage, with rupture at about 7 to 8 weeks and methotrexate if not excised | [[Repro/Lecture/R17 Placenta Pathology - Detailed Notes\|R17]] |
| **Placenta accreta spectrum** | Placenta attached to, invading, or perforating the myometrium | Previous cesarean scar, postpartum hemorrhage, and possible hysterectomy | [[Repro/Lecture/R17 Placenta Pathology - Detailed Notes\|R17]] |
| **Early miscarriage** | Pregnancy lost early | Late or low hCG, low progesterone, septate uterus, or thrombophilia | [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]], [[Repro/Lecture/R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes\|R11]] |
| **Diabetogenicity of pregnancy** | Insulin resistance that can become diabetes | Human placental lactogen | [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]] |
| **Respiratory alkalosis of pregnancy** | Low PCO2 from over-exhaling | Progesterone raises respiratory center sensitivity to CO2 | [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes\|R5]] |

*Sources R5 RLS pp. 14, 18, and 23 and R11 RLS pp. 31 and 39–45 and transcript pp. 14–16*

## Clue to condition maps

Each map starts from what the ultrasound, labs, or patient show and ends at the condition it points to, and dashed gray boxes are conditions on another comparator page.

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

*Clue map from a high beta hCG to the mole and neoplasia types*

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

*Clue map of early and late pregnancy complications*

## 2. Complete versus partial mole

- **Complete moles are diploid and all paternal, and partial moles are triploid**
- Both share the classic presentation, and the lecturer says hyperemesis follows from the very high beta hCG
- A rising beta hCG after evacuation means transformation into GTN, which needs chemotherapy

| Feature | Complete mole | Partial mole |
|---|---|---|
| Karyotype | **Diploid**, 46,XX or 46,XY | **Triploid**, 69,XXY, 69,XXX, or 69,XYY |
| Origin | Entirely paternal, a sperm fertilizes an empty egg | Maternal and paternal, two sperm fertilize one normal egg |
| Fetal tissue | Completely absent | Often present but highly abnormal and nonviable |
| Gross | Swollen grape-like villi | Vesicular and normal villi, blood clots, and a fetus |
| Risk of GTN | High, 15 to 20 percent | Low, 1 to 5 percent |

- Moles have a bimodal age pattern, in the very young and the very old
- Beta hCG can reach 500,000 to a million against a usual peak of about 125,000 to 200,000

![[Repro/Other/Media/Lecture Slides Photos/R11/Complete and Partial Mole Genetics Table - Table.webp|700]]

*Lecture Slides Photos, R11 · Genetic makeup, fetal tissue, and malignancy risk, RLS p. 43*

![[Repro/Other/Media/Lecture Slides Photos/R11/Complete Mole Gross - Gross.webp|300]]

*Lecture Slides Photos, R11 · Complete mole with grape-like villi, RLS p. 44*

![[Repro/Other/Media/Lecture Slides Photos/R11/Partial Mole Gross - Gross.webp|300]]

*Lecture Slides Photos, R11 · Partial mole with a non-viable fetus, RLS p. 44*

![[Repro/Other/Media/Lecture Slides Photos/R11/Complete Mole Ultrasound Snowstorm - EM.webp|420]]

*Lecture Slides Photos, R11 · Complete mole on ultrasound, RLS p. 44*

![[Repro/Other/Media/Lecture Slides Photos/R11/Partial Mole Ultrasound - EM.webp|420]]

*Lecture Slides Photos, R11 · Partial mole on ultrasound, RLS p. 44*

*Sources R11 RLS pp. 43–44 and transcript pp. 14–15*

## 3. Trophoblastic disease and choriocarcinoma

- GTD is a group of rare diseases in which abnormal trophoblast cells grow after conception, and most are benign
- **Benign forms are hydatidiform moles, and gestational trophoblastic neoplasia is almost always malignant**

| Preceding event of gestational choriocarcinoma | Share of cases |
|---|---|
| Hydatidiform molar pregnancy | 50 percent |
| Miscarriage | 20 percent |
| Ectopic pregnancy | 2 percent |
| Normal term pregnancy | 20 to 30 percent |

![[Repro/Other/Media/3rd Party/R11/Choriocarcinoma - Histology.webp|460]]

*3rd Party, R11 · Histology · Choriocarcinoma*

![[Repro/Other/Media/3rd Party/R11/Choriocarcinoma cannonball lung metastases - Radiograph.webp|460]]

*3rd Party, R11 · Radiograph · Choriocarcinoma cannonball lung metastases, lung metastases are not taught in R11*

*Sources R11 RLS pp. 40–42 and transcript pp. 14–15*

## 4. Early pregnancy loss and pregnancy physiology that becomes disease

- **hCG rescues the corpus luteum, so hCG that is not early or sufficient enough could be a major cause of early miscarriage**
- **Increased insulin resistance from hPL is the most important pathophysiological change in pregnancy**

| Condition | Driver | What the lecture adds |
|---|---|---|
| Early miscarriage | Late or low hCG, low progesterone, septate uterus, or thrombophilia | Exogenous progesterone is sometimes given for low progesterone |
| Diabetogenicity of pregnancy | hPL reduces maternal insulin sensitivity | Not every pregnant woman develops diabetes, and a strong response can cause a huge fetus |
| Respiratory alkalosis of pregnancy | Progesterone raises sensitivity of the respiratory center to CO2 | A large uterus pushing up the diaphragm gives rapid shallow breathing |

*Sources R5 RLS pp. 14, 18, and 23 and transcript, and R11 RLS p. 31 and transcript p. 11*

### What R17 adds to the moles and choriocarcinoma

| Feature | Complete mole | Partial mole | Invasive mole | Choriocarcinoma |
|---|---|---|---|---|
| **Villi** | Avascular and enlarged | Two populations with capillaries | Hydropic villi inside the myometrium | No villi |
| **Chromosomes** | 46 all paternal | 69 triploid | Either type | Not taught |
| **p57** | Lost | Retained | Not taught | Not taught |
| **Follow-up** | β-hCG to zero for 6 to 12 months | β-hCG, 5 to 10% persistent | Persistent hCG | hCG marker and metastatic scan |

![[Repro/Other/Media/Lecture Slides Photos/R17/Complete Mole Histology - Histology.webp|520]]

*Lecture Slides Photos, R17 · Complete mole, large edematous avascular villi, RLS p. 21*

*Sources R17 RLS pp. 14–34, Lecture Slides pp. 14–34, and transcript pp. 7–13*

### Clues, risk, and follow-up of GTN

- **R28 teaches that GTN is suspected when hCG stays high after any pregnancy, with lung (most common) and vaginal metastases, and vaginal lesions are very vascular so they are not biopsied**
- A histologic diagnosis is not required to treat GTN, and metastatic or non-metastatic status guides treatment

| Feature | R17 | R28 |
|---|---|---|
| **Complete mole risk of GTN** | 15 to 20 percent | 15–20 percent |
| **Partial mole risk** | 5 to 10 percent persistent | About 0.5–5 percent postmolar GTN |
| **Complete mole follow-up** | β-hCG to zero for 6 to 12 months | hCG every 1–2 weeks until normal, then monthly for 3 months |
| **Partial mole follow-up** | β-hCG follow-up | One confirmatory normal hCG |
| **Pathology** | p57 lost versus retained, 46 paternal versus 69 triploid | Adds 46,XX versus 69,XXY, focal versus diffuse villi, and PSTT hPL positive with low hCG |

- R28 management is suction D&C as soon as safely possible, hysterectomy if childbearing is complete, TSH and the pre-op panel, ultrasound guidance, and reliable contraception during follow-up
- A plateau or rise in hCG after evacuation means postmolar GTN, and the lecturer says detailed GTN staging is beyond the lecture

![[Repro/Other/Media/Lecture Slides Photos/R28/GTD Classification - Diagram.webp|460]]

*Lecture Slides Photos, R28 · GTD classification, RLS p. 26*

*Sources R28 RLS pp. 23–28, Lecture Slides pp. 15–20, and transcript pp. 5–7. R17 and R28 give different partial mole risk and follow-up figures, and both are kept*

## 5. Exam discriminators

| If the question says | Think | Why |
|---|---|---|
| Diploid and entirely paternal | Complete mole | A sperm fertilized an empty egg |
| Triploid, 69,XXY | Partial mole | Two sperm fertilized one egg |
| Snowstorm on ultrasound with hyperemesis | Hydatidiform mole | Very high beta hCG |
| No fetal tissue and a 15 to 20 percent risk of GTN | Complete mole | The high-risk form |
| hCG still high 5 months after a term birth with lung metastases and vascular vaginal lesions | Gestational trophoblastic neoplasia | Do not biopsy the vaginal lesions, and no histology is needed to treat |
| Focal villi, fetal tissue, triploid, p57 positive | Partial mole | Complete moles are p57 negative |
| A rising beta hCG after mole evacuation | Gestational trophoblastic neoplasia | It needs chemotherapy |
| Malignant trophoblastic cancer after a mole in half of cases | Gestational choriocarcinoma | Mole 50 percent, miscarriage 20 percent |
| Insulin resistance driven by the placenta | hPL | The diabetogenic effect of pregnancy |
| Over-exhaling in pregnancy | Progesterone | Respiratory alkalosis from CO2 sensitivity |
| Repeated loss at 8 to 10 weeks | Septate uterus | The septum can be resected |

## Related

- [[Repro/Study Material/Conditions/Comparator/Condition Comparators|Condition Comparators hub]]
- [[Repro/Other/Study Material/Concepts/Complete Versus Partial Hydatidiform Mole|Complete Versus Partial Hydatidiform Mole]]
- [[Repro/Other/Study Material/Concepts/hCG Rescue and the Luteal-Placental Shift|hCG Rescue and the Luteal-Placental Shift]]
- [[Urogenital Malformations|Urogenital Malformations]] for the septate uterus
- [[Repro/Other/Study Material/Topics/Repro - Pathology|Pathology Topic]]
