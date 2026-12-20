---
title: Pregnancy Physiology, Placental Pathology, GTD, and Hypertensive Disorders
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
  - R5
  - R6
  - R7
  - R11
  - R17
  - R21
  - R33
cssclasses:
  - study-guide
---

# Pregnancy Physiology, Placental Pathology, GTD, and Hypertensive Disorders

> [!summary]
> Early pregnancy hinges on **syncytiotrophoblast β-hCG** rescuing the corpus luteum until the **luteal-placental shift**, while **fetoplacental estriol** requires intact fetal adrenal DHEA-S + placental aromatase. **hPL** drives maternal insulin resistance, **progesterone** drives respiratory alkalosis and ↓ SVR, and birth triggers the **fetal-to-neonatal circulatory/lung transition**. High-stakes clinical complications split cleanly by bleeding/ultrasound (**ectopic, complete [46,XX/XY, p57-] vs. partial [69, p57+] mole, choriocarcinoma, previa vs. abruption vs. accreta**) and by **pregnancy hypertension timing + severe features** (**MgSO<sub>4</sub>** seizure prophylaxis + **labetalol / nifedipine / hydralazine**).

## Mental model

Pregnancy physiology and obstetrics connect three stages:
1. **Endocrine & maternal adaptation:** **hCG** sustains luteal progesterone until week ~8–10; **hPL** spares maternal glucose/amino acids for the fetus via **insulin resistance** (most important pathophysiologic pregnancy change); **progesterone** sensitizes medullary chemoreceptors to CO<sub>2</sub> (**chronic respiratory alkalosis** + renal HCO<sub>3</sub><sup>-</sup> compensation) and relaxes smooth muscle (**↓ SVR, ↑ CO +30–50%, ↑ GFR / ↓ BUN & Cr, physiological dilutional anemia**).
2. **Placental bleeding & GTD sorting:** Early bleeding + snowstorm US = **hydatidiform mole** (**complete = empty egg + sperm [46,XX/XY paternal, p57 negative, high GTN risk]** vs. **partial = egg + 2 sperm [69,XXY/XXX, fetal parts, p57 retained]**); third-trimester bleeding splits by pain (**previa = painless** vs. **abruption = painful rigid uterus** vs. **accreta = prior C-section scar retention/PPH**).
3. **Hypertensive spectrum (cutoff 140/90 mmHg):** Split first by **gestational age (<20 weeks = chronic HTN; ≥20 weeks = gestational HTN or preeclampsia)**, then by **proteinuria/end-organ damage**, and finally by **severe features (≥160/110, platelets <100k, AST/ALT >2×, Cr >1.1, pulmonary edema, headache/visual changes)**.

```mermaid
flowchart TD
    A{"Obstetric Emergency / Finding"} -->|"1st/2nd Trimester Bleeding +<br/>↑↑ β-hCG / Snowstorm US"| B{"Karyotype, Fetal Parts & p57"}
    B -->|"46,XX/XY (all paternal),<br/>NO fetus, p57 LOST"| C["<b>Complete Mole</b><br/>15–20% GTN risk →<br/>follow serial β-hCG"]
    B -->|"69,XXY/XXX (triploid),<br/>fetal parts, p57 RETAINED"| D["<b>Partial Mole</b><br/>Lower GTN risk"]
    C -->|"Plateau/rising β-hCG,<br/>hemorrhagic mass, NO villi"| E["<b>Choriocarcinoma</b><br/>Hematogenous (lung/brain); chemo"]
    A -->|"3rd Trimester Vaginal Bleeding"| F{"Painful Rigid Uterus?"}
    F -->|"NO (painless, bright red)"| G["<b>Placenta Previa</b><br/>Avoid digital cervical exam!"]
    F -->|"YES (painful, contractions,<br/>fetal distress)"| H["<b>Placental Abruption</b><br/>HTN/cocaine/trauma; DIC risk"]
    A -->|"BP ≥140/90 after 20 wks"| I{"Proteinuria or End-Organ Injury?"}
    I -->|"NO"| J["<b>Gestational HTN</b>"]
    I -->|"YES"| K{"Severe Features?<br/>(≥160/110, Plt <100k, ↑ LFT/Cr,<br/>pulm edema, HA/visual)"}
    K -->|"NO"| L["Preeclampsia w/o Severe Features<br/>Deliver at 37 wks"]
    K -->|"YES (or HELLP / Seizure)"| M["<b>Severe Preeclampsia / Eclampsia / HELLP</b><br/><b>MgSO4</b> (Ca gluconate antidote) +<br/>IV <b>Labetalol / Hydralazine / PO Nifedipine</b> + Deliver"]
```

## Master synthesis

### 1. Pregnancy Physiology, Nutrition & Fetal-Neonatal Transition

| Domain | Key adaptation / mechanism | Clinical / Step 1 rule |
|---|---|---|
| **Placental endocrinology** | **hCG** (α-subunit shared with LH/FSH/TSH) rescues corpus luteum; **hPL** induces maternal insulin resistance; **fetoplacental estriol** requires fetal adrenal **DHEA-S → placental 16α-OH / sulfatase / aromatase** | Low estriol signals fetal adrenal/placental defect or placental sulfatase deficiency |
| **Cardiopulmonary & renal** | **↑ Plasma volume (+40–50%) > ↑ RBC mass (+20–30%)** = physiologic anemia; **↑ CO** (drops supine from IVC compression); **↓ SVR**; **↑ GFR** → **↓ BUN/Cr**; progesterone → **respiratory alkalosis** | Normal pregnant BUN/Cr is *lower* than nonpregnant; avoid supine hypotension (left lateral decubitus) |
| **Parturition & lactation** | **Labor = regular contractions + cervical change**; **PGE<sub>2</sub>/PGI<sub>2</sub>** ripen cervix; **oxytocin** positive feedback (Ferguson reflex); **prolactin** drives milk synthesis while **oxytocin** drives myoepithelial ejection | High estrogen/progesterone inhibit prolactin action until delivery; **SNS stress/postpartum depression** inhibit prolactin & oxytocin; **3 signs of placental separation** |
| **Nutrition & teratogens (R33 / R0)** | Start **folate BEFORE pregnancy** (prevents NTDs); **avoid ketogenic/very low-carb/paleo diets** (glucose is primary fetal fuel); avoid warfarin, isotretinoin, ACEi/ARBs, TMP-SMX near term | Iron needs increase; screen for GDM (hPL-driven) |
| **Neonatal transition (R7)** | 1st breath drops **PVR** and raises PaO<sub>2</sub> → closes **foramen ovale** (↑ LA > RA pressure) & **ductus arteriosus** (↑ O<sub>2</sub> + ↓ PGE<sub>2</sub>); cord clamp closes **ductus venosus**; **brown fat UCP-1** non-shivering thermogenesis | **Neonates respond to stress/hypoxia with BRADYCARDIA** (not tachycardia); few hit Apgar 10 at 1 min; **pathologic jaundice** (<24h, conjugated, >5 mg/dL/day) vs. physiologic (>24h) |

### 2. Hydatidiform Moles, Bleeding Emergencies & Hypertensive Disorders

| Condition | Defining pathology / labs | Management & high-yield trap |
|---|---|---|
| **Tubal ectopic pregnancy** | >95% in fallopian tube (PID/tubal scar risk); amenorrhea + pain + bleeding + +β-hCG with empty uterus | Ruptures ~7–8 weeks → surgical emergency; **methotrexate** if stable/unruptured |
| **Complete vs. partial mole** | **Complete:** **46,XX/46,XY** (empty egg + 1 or 2 sperm, all paternal), snowstorm US, ↑↑ β-hCG, **no fetus**, **p57 LOST**, 15–20% GTN risk<br>**Partial:** **69,XXX/XXY** (2 sperm + 1 egg), abnormal fetus present, **p57 RETAINED**, lower GTN | D&C evacuation + **serial β-hCG monitoring** (avoid pregnancy during follow-up) |
| **Choriocarcinoma vs. invasive mole** | **Invasive mole:** hydropic villi invade myometrium; **Choriocarcinoma:** malignant trophoblasts, **NO villi**, markedly **hemorrhagic**, ↑↑ β-hCG, early hematogenous (lung) mets | Chemotherapy-sensitive (gestational responds well; non-gestational ovarian/testicular GCT is less chemosensitive) |
| **Placenta accreta spectrum** | Loss of decidua basalis (Nitabuch layer) → villi attach to (**accreta**), invade (**increta**), or perforate (**percreta**) myometrium | Strongest risk = **prior C-section + placenta previa**; life-threatening PPH → often **hysterectomy** |
| **Hypertensive disorders (R21)** | **Chronic HTN:** <20 wks<br>**Gestational HTN:** ≥20 wks, no proteinuria/organ injury<br>**Preeclampsia:** ≥140/90 after 20 wks + proteinuria or severe features (**≥160/110, Plt <100k, LFT >2×, Cr >1.1, pulm edema, HA/vision**)<br>**Eclampsia:** seizures; **HELLP:** LDH ≥600, ↑ AST/ALT, Plt <100k | **Chronic/maintenance:** oral **[[Repro/Other/Study Material/Drugs/Labetalol\|labetalol]]** (avoid in asthma), **ER [[Repro/Other/Study Material/Drugs/Nifedipine\|nifedipine]]**, **[[Repro/Other/Study Material/Drugs/Methyldopa\|methyldopa]]**<br>**Severe/eclampsia:** **IV [[Repro/Other/Study Material/Drugs/Magnesium Sulfate\|magnesium sulfate]]** (antidote = **calcium gluconate** for lost DTRs/respiratory arrest) + **IV labetalol / hydralazine / PO nifedipine** + **delivery** (definitive cure); **low-dose aspirin** prevents in high-risk |

## Why the pattern occurs

- **Why p57 immunohistochemistry separates complete from partial moles:** *CDKN1C* (encoding p57) is a **paternally imprinted (maternally expressed)** gene. Complete moles have *zero* maternal DNA and therefore **lose p57 staining**, whereas partial moles retain one maternal chromosome set and **retain p57**.
- **Why fetal circulation flips at birth:** In utero, fluid-filled alveoli cause hypoxic pulmonary vasoconstriction (**high PVR**), while the low-resistance placenta drops systemic resistance (**low SVR**), shunting blood **right-to-left** through the foramen ovale and ductus arteriosus. Lung expansion + oxygenation drops PVR below SVR, reversing left atrial pressure > right atrial pressure to shut the foramen ovale, while high O<sub>2</sub> and lost placental PGE<sub>2</sub> constrict the ductus arteriosus.
- **Why preeclampsia triggers stroke, HELLP, and renal endotheliosis:** Abnormal spiral artery remodeling causes placental hypoperfusion and anti-angiogenic endothelial injury → vasospasm, capillary leak (pulmonary edema), glomerular endotheliosis (proteinuria, ↑ Cr), and hepatic/microangiopathic platelet destruction (HELLP). **Stroke accounts for ~64% of preeclampsia deaths.**

## What changes when...

- **Magnesium sulfate toxicity during eclampsia prophylaxis:** Monitor deep tendon reflexes, respiratory rate, and urine output closely. Loss of patellar reflexes occurs first, followed by respiratory depression and cardiac arrest → **stop MgSO<sub>4</sub> immediately and give IV calcium gluconate**.
- **Acute severe hypertension (≥160/110 mmHg) in pregnancy:** Use **IV [[Repro/Other/Study Material/Drugs/Labetalol|labetalol]]**, **IV [[Repro/Other/Study Material/Drugs/Hydralazine|hydralazine]]**, or **oral immediate-release [[Repro/Other/Study Material/Drugs/Nifedipine|nifedipine]]** (*never* sublingual nifedipine; avoid labetalol in asthma; **never** give ACE inhibitors/ARBs in pregnancy).
- **Diabetic mother / ketogenic diet in pregnancy:** Ketones cross the placenta and correlate with adverse neurodevelopmental outcomes, whereas unrestrained hPL + high fat can worsen insulin resistance and macrosomia.

## Common confusions and exceptions

- **Umbilical vessels reverse oxygenation:** The **umbilical vein** carries **oxygenated** blood from placenta to fetus (via ductus venosus → IVC); the **two umbilical arteries** carry **deoxygenated** blood back to the placenta.
- **Complete vs. partial mole chromosome count trap:** Remember the **partial** mole actually has the **higher chromosome count (69)**, whereas the **complete** mole is **46** (entirely paternal).
- **Cross-system links:** See [[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] for fetal shunts (PDA/ASD), maternal hemodynamics, and antihypertensives; see [[Renal/Renal Hub|Renal Hub]] for pregnancy GFR rise, glomerular endotheliosis, and contraindicated RAAS drugs.

## Retrieval prompts

- A 26-year-old G1P0 at 14 weeks has severe nausea/vomiting, uterine size larger than dates, β-hCG 240,000, snowstorm ultrasound, and absent fetal parts. What is the karyotype, p57 immunostain result, and mandatory post-evacuation follow-up?
- A patient at 34 weeks on MgSO<sub>4</sub> for preeclampsia with BP 168/112 develops absent patellar reflexes and respiratory rate 8/min. What immediate antidote do you give, and which three antihypertensives are safe acutely?
- Trace how the first neonatal breath closes both the foramen ovale and ductus arteriosus.

## Sources

- [[Repro/Lecture/R5 Physiology of Pregnancy (Part 1 and 2) - Detailed Notes|R5]] · [[Repro/Lecture/R6 Physiology of Pregnancy (Part 3 and 4) - Detailed Notes|R6]] · [[Repro/Lecture/R7 Neo-Natal Physiology - Detailed Notes|R7]] · [[Repro/Lecture/R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes|R11]] · [[Repro/Lecture/R17 Placenta Pathology - Detailed Notes|R17]] · [[Repro/Lecture/R21 Clinical Obstetrics Hypertension in Pregnancy - Detailed Notes|R21]] · [[Repro/Lecture/R33 Nutrition And Pregnancy - Detailed Notes|R33]]
- Comparators & Concepts: [[Repro/Study Material/Conditions/Comparator/Gestational Trophoblastic Disease and Early Pregnancy|Gestational Trophoblastic Disease and Early Pregnancy]], [[Repro/Study Material/Conditions/Comparator/Hypertensive Disorders of Pregnancy|Hypertensive Disorders of Pregnancy]], [[Repro/Study Material/Conditions/Comparator/Neonatal and Menopausal Conditions|Neonatal and Menopausal Conditions]], [[Repro/Other/Study Material/Concepts/Complete Versus Partial Hydatidiform Mole|Complete Versus Partial Hydatidiform Mole]], [[Repro/Other/Study Material/Concepts/Fetal to Neonatal Circulatory Transition|Fetal to Neonatal Circulatory Transition]]
