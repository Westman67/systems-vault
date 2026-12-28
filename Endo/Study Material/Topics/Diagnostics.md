---
title: Diagnostics
type: completed-topic
system: Endo
bucket: Diagnostics
status: complete
source: Endo/Other/Study Material/Topics/Endo - Diagnostics.md
cssclasses:
  - study-guide
aliases:
  - "Endo - Diagnostics - Completed"
---

# Diagnostics

> [!abstract] How to use this review
> - Start with the diagnostic question, pick the screening or confirmatory test that answers it, read the hormone pattern against its feedback axis or threshold, and verify clinical context before taking the next step
> - **Bold** highlights lecturer-emphasized rules, diagnostic thresholds, discriminating test patterns, and high-yield pitfalls
> - Navigate directly to the [[Endo/Other/Study Material/Topics/Endo - Diagnostics|running Diagnostics Topic]], the [[Endo/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]], and the [[Endo/Endo Hub|Endo Hub]]

## 1. General endocrine testing logic and assay interference

*Every endocrine workup pairs clinical history with feedback-axis localization, active-fraction awareness, and awareness of assay artifacts*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    S1["<b>History and physical exam</b><br/>review medications and biotin"] --> S2["<b>Pair pituitary and target hormones</b><br/>interpret trend against population norm"]
    S2 --> D1{"Direction of change?"}
    D1 -- "Opposite directions" --> O1["<b>Primary gland defect</b><br/>high tropic in deficiency<br/>suppressed tropic in excess"]
    D1 -- "Same direction or<br/>inappropriately normal tropic" --> O2["<b>Secondary or tertiary defect</b><br/>pituitary or hypothalamus"]
    S2 --> D2{"Suspected state?"}
    D2 -- "Hormone deficiency" --> O3["<b>Stimulation test</b><br/>cosyntropin, ITT, arginine"]
    D2 -- "Hormone excess" --> O4["<b>Suppression test</b><br/>dexamethasone, OGTT, saline"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class S1,S2 proc
    class D1,D2 dec
    class O1,O2,O3,O4 out
```

*Decision pathway · reading the hypothalamic–pituitary–target control chain and choosing dynamic tests*

### Reasoning order, axis localization, and assay classes

- **History and examination always precede laboratory testing**, followed by confirming how the patient responds to treatment
    - **Repeat borderline results** rather than acting on a single marginal value
    - Diagnostic cutoffs are **population norms**, so judge the individual patient and **follow the longitudinal trend**
- **Read the target-organ hormone alongside its controlling pituitary signal** to localize the lesion
    - **Primary defect** moves the pituitary hormone in the opposite direction (high pituitary signal in primary failure, suppressed pituitary signal in primary autonomy)
    - **Secondary (pituitary) or tertiary (hypothalamic) defect** leaves the pituitary hormone low or **inappropriately normal** despite a low target hormone
- **Use stimulation testing for suspected deficiency and suppression testing for suspected excess**
- **Only free hormone is biologically active and regulated**, while total hormone changes when binding proteins shift
    - **Estrogen in oral contraceptives or pregnancy** raises carrier proteins such as thyroxine-binding globulin (TBG), elevating total hormone while **free hormone stays normal**

| Assay class | Speed and sensitivity | Specificity and main limitation |
|---|---|---|
| **Bioassay** | Rapid and sensitive | **Not specific** and hard to standardize |
| **Chemical assay** | **Slow and insensitive** | Specific and accurate |
| **Radioimmunoassay (RIA)** | Rapid and sensitive | Reasonably specific binding assay measuring native concentration<br>Requires quality control and validated antibody specificity |

![[Endo/Other/Media/E4 - Physiology of the Hypothalamus and Pituitary/Primary Secondary Tertiary Endocrine Disease - Diagram.webp|520]]

*Lecture Slides, E4 · Primary, secondary, and tertiary localization across the control chain*

![[Endo/Other/Media/E2 - Introduction to Endocrine Physiology/Plasma GH ACTH and melatonin profiles - Diagram.webp|340]]

*Lecture Slides, E2 · Circadian and pulsatile hormone rhythms guiding timed sampling*

### Prohormone cleavage surrogates, resistance, and tumor markers

- **Cleavage products cosecreted with active hormones act as stable secretion surrogates**
    - **Copeptin** is cleaved and released in **equimolar amounts with vasopressin (AVP)** from the same precursor, marking AVP secretion to separate central from nephrogenic diabetes insipidus
    - **C-peptide** is released **1:1 with insulin**, with hyperglycemia plus **low C-peptide** indicating deficient insulin production and preserved or elevated C-peptide indicating impaired target responsiveness
- **Calcitonin** rises in parafollicular C-cell tumors, and **calcitonin immunohistochemistry (IHC)** identifies sparse C cells hidden on routine H&E staining
- **Receptor binding assays and genetic testing** evaluate suspected receptor-level hormone resistance

| Neuroendocrine or MEN syndrome marker | Diagnostic pattern |
|---|---|
| **C-peptide and sulfonylurea screen** | High insulin + **high C-peptide** + negative sulfonylurea screen = **insulinoma**<br>High insulin + **low C-peptide** = **exogenous insulin** |
| **Urinary 5-HIAA** | Confirms **carcinoid serotonin excess** |
| **Urinary VMA and HVA** | Mark **neuroblastoma** (paired with MIBG imaging) |
| **Calcitonin and metanephrines** | Elevated calcitonin (with hypocalcemia in some cases) and urinary/plasma metanephrines mark **medullary thyroid carcinoma and pheochromocytoma** in **MEN 2A and MEN 2B**<br>MEN 2B shows elevated calcitonin, elevated plasma metanephrines, and normal calcium |

![[Endo/Other/Media/E1 - Endocrine Histology/C-peptide and proinsulin processing - Diagram.webp|520]]

*Lecture Slides, E1 · Proinsulin cleavage into insulin and 1:1 C-peptide*

![[Endo/Other/Media/E1 - Endocrine Histology/Prohormone processing of vasopressin - Diagram.webp|560]]

*Lecture Slides, E1 · Preprovasopressin cleavage into equimolar AVP and copeptin*

### Drug interference, biotin artifact, and metabolic corrections

- **Non-endocrine medications** alter circulating hormone levels and cause **laboratory assay interference**
    - Evaluate suspected drug effects using **medication history, temporal relationships, dose–response relationships, and hormone patterns**
    - **High-dose biotin** interferes with **streptavidin–biotin immunoassays**, causing false thyroid test patterns
        - **Discontinue biotin and retest after 2 to 3 days**
    - **Chronic prednisone** produces a **low morning cortisol (2 µg/dL)** with **blunted ACTH stimulation**
    - **Amiodarone-induced thyroiditis** gives **high T4 and suppressed TSH**
- **Apply routine chemistry corrections** before diagnosing endocrine electrolyte disorders
    - **Correct serum sodium for hyperglycemia and hypertriglyceridemia**
    - **Correct serum calcium for serum albumin**
    - **Very high serum osmolality (> 300 mOsm/kg)** points to a hyperosmolar state

*Further reading:* [[Endo/Other/Study Material/Concepts/Prohormone Processing and Surrogate Markers|Surrogate marker concept]] · [[Endo/Other/Study Material/Concepts/Primary Secondary and Tertiary Endocrine Disorders|Primary, secondary, and tertiary disorders]] · [[Endo/Other/Study Material/Concepts/Endocrine Case Reasoning Patterns|Case reasoning concept]] · [[Endo/Other/Study Material/Concepts/Drug Effects on Endocrine Axes and Tests|Drug effects on endocrine axes and tests]] · [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes|Detailed E1 note]] · [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes|Detailed E2 note]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes|Detailed E9 note]] · [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes|Detailed E13 note]] · [[EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes|Detailed EX.9 note]] · [[EX.10 Unintended Effects of Medications and Supplements on Endocrine System Function and Laboratory Results - Detailed Notes|Detailed EX.10 note]]

## 2. Hypothalamus, pituitary, and water balance workup

*Applying the axis pairing rule to the sella sorts hypopituitarism, hyperprolactinemia, GH excess, and AVP-driven polyuria*

### Hypopituitarism axis testing and dynamic reserve

- **Hypopituitarism is confirmed by a low target-organ hormone paired with a low or inappropriately normal pituitary hormone**
- **Morning cortisol** is sampled early because of its **circadian rhythm**
- **The insulin tolerance test (ITT)** simultaneously tests **GH and ACTH–cortisol reserve**

| Pituitary axis | Confirmatory diagnostic pattern |
|---|---|
| **Adrenal (ACTH–cortisol)** | **Morning cortisol ≤ 3 µg/dL** or **< 18 µg/dL after cosyntropin** with low or inappropriately normal ACTH |
| **Thyroid (TSH–free T4)** | **Low free T4** with **low or inappropriately normal TSH** |
| **Gonadal (LH/FSH–sex steroid)** | **Low estradiol with unelevated FSH** in women, or **low testosterone with unelevated LH** in men |
| **Growth hormone (GH–IGF-1)** | **Low IGF-1** paired with an **abnormal GH stimulation test** |

### Hyperprolactinemia, acromegaly, and pituitary mass workup

- **Hyperprolactinemia sequence** starts by **repeating prolactin**, **checking TSH** (to rule out primary hypothyroidism raising TRH), excluding pregnancy, lactation, and dopamine-blocking medications, and obtaining **pituitary MRI (or CT)**
    - **Prolactin > 200 ng/mL favors a lactotroph macroadenoma (prolactinoma)** over stalk compression, hypothyroidism, microadenoma, pregnancy, stress, or medications, whose lower ranges overlap
    - **Macroprolactin** can falsely elevate measured serum prolactin without clinical hyperprolactinemia
- **Acromegaly screening, confirmation, and monitoring**
    - **Never use a random GH level** to diagnose acromegaly because GH is pulsatile
    - **Screen with an age- and sex-adjusted IGF-1**
        - An IGF-1 **~3× elevated** leads to **pituitary MRI**
    - **Confirm with a 75 g oral glucose tolerance test (OGTT)** measuring GH at **0, 30, 60, 90, and 120 minutes**
        - A **GH nadir < 1.0 ng/mL is normal**, whereas **failure to suppress** confirms acromegaly and **> 2.0 ng/mL occurs in 85%** of cases
    - **Follow-up monitoring** tracks **regular IGF-1 and GH** levels alongside **pituitary MRI** to assess tumor size
- **Pituitary imaging and surgical histopathology**
    - MRI classifies adenomas as **microadenoma (< 1 cm)** or **macroadenoma (> 1 cm)**
    - **Pituitary incidentalomas** require **hormone testing and formal visual field assessment**
    - **Reticulin stain** separates **hyperplasia** (intact reticulin framework) from **neoplasia** (disrupted reticulin)
    - **Immunohistochemistry for PIT1, TPIT, and SF1** assigns adenoma transcription-factor lineage

![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Hyperprolactinemia Workup Algorithm - Algorithm.webp|560]]

*Lecture Slides, E5 · Hyperprolactinemia diagnostic algorithm*

![[Endo/Other/Media/E11 - Pituitary Diseases/Serum Prolactin Ranges by Cause of Hyperprolactinemia - Diagram.webp|440]]

*Lecture Slides, E11 · Serum prolactin concentration ranges showing overlap below 200 ng/mL*

![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/PitNET MRI Microadenoma Macroadenoma Giant Adenoma - Radiograph.webp|620]]

*Lecture Slides, E5 · Pituitary MRI classification into microadenoma and macroadenoma*

![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Reticulin Stain Hyperplasia vs Neoplasia - Histology.webp|520]]

*Lecture Slides, E5 · Reticulin stain separating pituitary hyperplasia from neoplasia*

![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Pituitary Incidentaloma Evaluation and Management Algorithm - Algorithm.webp|640]]

*Lecture Slides, E5 · Evaluation and management algorithm for a pituitary incidentaloma*

### Polyuria, water deprivation, copeptin, and free-water deficit

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    P1["<b>Excessive fluid intake > 2 L/m²/day</b><br/>paired serum and urine osmolality"] --> D3{"Baseline osmolality?"}
    D3 -- "Uosm > 600 or<br/>Posm < 270" --> O5["<b>No diabetes insipidus</b>"]
    D3 -- "Posm > 300 and<br/>Uosm < 300" --> D4{"Aqueous vasopressin 1 U/m²<br/>or baseline copeptin"}
    D3 -- "Intermediate Uosm<br/>300 to 600" --> P2["<b>Monitored water deprivation</b><br/>8 to 10 h, stop for vital-sign change"] --> D4
    D4 -- "Uosm about doubles<br/>or saline copeptin < 4.9 pmol/L" --> O6["<b>Central DI (AVP deficiency)</b><br/>low copeptin"]
    D4 -- "Little/no Uosm rise or<br/>baseline copeptin > 21.4 pmol/L" --> O7["<b>Nephrogenic DI (AVP resistance)</b><br/>high copeptin"]
    D4 -- "Intermediate rise or<br/>saline copeptin > 4.9 pmol/L" --> O8["<b>Primary polydipsia</b><br/>or partial AVP deficiency"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class P1,P2 proc
    class D3,D4 dec
    class O5,O6,O7,O8 out
```

*Decision pathway · sorting polyuria and polydipsia using paired osmolality, water deprivation, and copeptin*

- **Excessive fluid intake threshold** is **> 2 L/m² per day**
- **Paired baseline serum and urine osmolality**
    - **Serum osmolality > 300 mOsm/kg with urine osmolality < 300 mOsm/kg** confirms **diabetes insipidus (AVP deficiency or resistance)**
    - **Urine osmolality > 600 mOsm/kg or serum osmolality < 270 mOsm/kg** excludes diabetes insipidus
    - Continue with dynamic testing when urine osmolality falls between **300 and 600 mOsm/kg**
- **Water deprivation test protocol**
    - Restrict water for **~8 to 10 hours in a monitored unit**
    - **Stop for vital-sign changes (hypovolemia), not body weight change alone**
    - In **AVP deficiency (AVP-D / central DI)**, urine stays dilute as plasma osmolality climbs
    - Administer **aqueous vasopressin 1 U/m²** (synthetic AVP analog)
        - **~Doubling of urine osmolality** confirms **central DI (AVP deficiency)**
        - **Little or no response** confirms **nephrogenic DI (AVP resistance)**
        - **Primary polydipsia** and **partial AVP deficiency** produce intermediate responses
- **Copeptin testing** replaces or complements water deprivation
    - **Baseline copeptin > 21.4 pmol/L** diagnoses **nephrogenic DI** without dehydration
    - **Hypertonic saline infusion with copeptin < 4.9 pmol/L** points to **central DI**, whereas **> 4.9 pmol/L** points to primary polydipsia

#### Free-water deficit

$$\text{Free-water deficit (L)} = 0.6 \times \text{lean body weight (kg)} \times \dfrac{[\mathrm{Na^+}]_{\text{serum}} - 140}{140}$$

- **Variables** are lean body weight in **kg**, measured serum sodium in **mmol/L**, and resulting water deficit in **L**
- **Worked example** for a 70 kg lean patient with serum Na⁺ **154 mmol/L**
    - $0.6 \times 70 \times \dfrac{154 - 140}{140} = \mathbf{4.2\text{ L}}$
- **Correction guardrail**
    - Assess volume status first and lower chronic hypernatremia **no faster than 0.5 mmol/L per hour** because idiogenic osmoles trigger cerebral edema with rapid correction

![[Endo/Other/Media/E7 - Posterior Pituitary Hormones/Water Deprivation Test Protocol - Diagram.webp|600]]

*Lecture Slides, E7 · Monitored water deprivation sampling schedule and stopping rules*

![[Endo/Other/Media/E7 - Posterior Pituitary Hormones/Urine Osmolality vs Serum Osmolality in AVP Deficiency full slide - Diagram.webp|620]]

*Lecture Slides, E7 · Urine osmolality versus serum osmolality in normal hydration, primary polydipsia, and DI*

*Further reading:* [[Endo/Other/Study Material/Concepts/Polyuria and Polydipsia Workup|Polyuria and Polydipsia Workup]] · [[Endo/Other/Study Material/Concepts/Acromegaly Diagnosis and Treatment|Acromegaly Diagnosis and Treatment]] · [[Endo/Other/Study Material/Concepts/Hypopituitarism Evaluation and Replacement|Hypopituitarism Evaluation and Replacement]] · [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes|Detailed E5 note]] · [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes|Detailed E7 note]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes|Detailed E9 note]] · [[Endo/Lecture/E11 Pituitary Diseases - Detailed Notes|Detailed E11 note]] · [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes|Detailed E13 note]] · [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes|Detailed EX.4 note]]

## 3. Thyroid function tests, autoantibodies, uptake, and nodule evaluation

*Thyroid testing starts with TSH and free T4 to place the defect, then pairs autoantibodies, uptake scans, ultrasound, and FNA*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    T1["<b>TSH + free T4 screen</b><br/>add free T3 if T3 toxicosis suspected"] --> D5{"TSH and free T4 pattern?"}
    D5 -- "High TSH, low free T4" --> O9["<b>Primary hypothyroidism</b><br/>check anti-TPO antibodies"]
    D5 -- "Low/normal TSH, low free T4" --> O10["<b>Central hypothyroidism</b><br/>monitor with free T4, not TSH"]
    D5 -- "High/normal TSH, high T3/T4" --> O11["<b>TSH-secreting pituitary adenoma</b>"]
    D5 -- "Low TSH, high T4 or T3" --> D6{"RAIU or stimulating TRAb"}
    D6 -- "Diffuse high uptake or +TRAb" --> O12["<b>Graves disease</b>"]
    D6 -- "Focal or patchy high uptake" --> O13["<b>Toxic adenoma or toxic MNG</b>"]
    D6 -- "Low or absent uptake" --> O14["<b>Destructive thyroiditis or<br/>exogenous thyroid hormone</b><br/>high vs low thyroglobulin"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class T1 proc
    class D5,D6 dec
    class O9,O10,O11,O12,O13,O14 out
```

*Decision pathway · interpreting thyroid function panels, central exceptions, and RAIU patterns*

### Thyroid function panels and central exceptions

- **TSH with free T4 is sufficient to screen**, even though a full thyroid panel includes free and total T3 and T4, reverse T3, TSH, anti-TPO, and anti-thyroglobulin antibodies
    - **TSH is the most sensitive test of thyroid status when the pituitary is intact** and monitors **levothyroxine dosing in primary hypothyroidism** (recheck **about 1 month** after a dose change)
- **Central hypothyroidism is the key exception** because **free T4 is low with a low or inappropriately normal TSH**
    - **Use free T4, not TSH**, to monitor replacement
- **Special thyroid patterns and pitfalls**
    - **Low-normal T4 with a very high TSH** reflects extreme pituitary stimulation of a failing thyroid
    - **T3 toxicosis** shows **suppressed TSH with normal free T4**, requiring **free T3** measurement
    - **Subclinical hyperthyroidism** (including levothyroxine overtreatment) shows **suppressed TSH with normal free T4 and T3**
    - **TSH-secreting adenoma** gives **high (or inappropriately normal) TSH with high T3 and T4**
    - **TBG shifts** alter total T4 and T3 while **free hormone stays normal**
    - **Abnormal thyroid tests in critical illness** require clinical context rather than reflex treatment
    - **Thyroid storm** presents clinically with fever plus cardiac and CNS signs alongside thyrotoxic labs

### Autoantibodies, thyroglobulin, and radioactive iodine uptake (RAIU)

| Biomarker or scan | Diagnostic role and key findings | Pitfall or contrast |
|---|---|---|
| **Anti-TPO antibodies** | **Most commonly ordered** antibody<br>**> 90% positive in Hashimoto thyroiditis** | Also elevated in 60–80% of Graves disease<br>Hashitoxicosis shows painless goiter, **normal ESR**, +anti-TPO, +anti-Tg, TSH, and free T4 (contrast celiac tTG, endomysial, and gliadin antibodies) |
| **TSH-receptor antibodies (TRAb)** | **Define Graves disease**<br>**Stimulating TRAb assays** offer a radiation-free alternative to RAIU | Distinguishes Graves from thyroiditis without nuclear imaging |
| **Anti-thyroglobulin antibodies (TgAb)** | Follow-up adjunct after **differentiated thyroid cancer** | **Can falsely lower serum thyroglobulin assays**<br>Not ordered to diagnose autoimmune thyroiditis |
| **Serum thyroglobulin** | **High in destructive thyroiditis**, **low with exogenous thyroid hormone**<br>Follows treated differentiated thyroid cancer | Not a diagnostic test for a new thyroid nodule |

| Condition | RAIU pattern | TSH and context |
|---|---|---|
| **Graves disease** | **Diffuse increased uptake** | Low TSH, high T4/T3, positive TRAb |
| **Toxic adenoma** | **Focal elevated uptake** | Low TSH, high T4/T3, hot nodule |
| **Multinodular goiter** | **Patchy or irregular nodular uptake** | Euthyroid or low TSH if toxic (Plummer) |
| **Medullary thyroid cancer** | **Normal uptake** | C-cell origin, elevated calcitonin |
| **Destructive thyroiditis** | **Low or absent uptake** | Subacute granulomatous (tender, high ESR), postpartum, or Hashitoxicosis leakage<br>Does not respond to thioamides |
| **Hashimoto and atrophic thyroiditis** | **Low uptake** | High TSH, low T4, +anti-TPO |
| **Iodine deficiency** | **Low uptake** (listed in practice question bank) | Endemic colloid goiter context |
| **Exogenous thyroid hormone** | **Low or absent uptake** | Low TSH, **low serum thyroglobulin** |

![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Thyroid Autoantibody Summary - Diagram.webp|620]]

*Lecture Slides, E12 · Summary of anti-TPO, TSH-receptor, and anti-thyroglobulin antibody testing*

![[Endo/Other/Media/EX.6 - All About the Thyroid/RAIU scan patterns.webp|560]]

*Brick, EX.6 · Radioactive iodine uptake scan patterns separating Graves, toxic nodules, and low-uptake causes*

| ![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Multinodular Goiter RAIU Patchy Uptake - Radiograph.webp\|300]] | ![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Toxic Multinodular Goiter RAIU Hot Nodules - Radiograph.webp\|300]] |
|:--:|:--:|
| *Lecture Slides, E12 · Patchy RAIU uptake in multinodular goiter* | *Lecture Slides, E12 · Focal hot nodules in toxic multinodular goiter* |

### Thyroid imaging, nodule FNA, and cancer staging

- **Nodule evaluation sequence** runs **history and physical exam → TSH and thyroid ultrasound → FNA if indicated → selected molecular or serum tests**
    - **Ultrasound** evaluates nodules and goiter size, while **CT or MRI** evaluates **retrosternal goiter**
    - **Low TSH in a nodule workup** directs a **radionuclide scan**, where **hot nodules are rarely malignant** and **cold nodules are mostly benign** (cold does not prove cancer)
- **Fine-needle aspiration (FNA) pathology and limitations**
    - **Papillary thyroid carcinoma** shows diagnostic nuclear features (**Orphan Annie optically clear nuclei, nuclear grooves, intranuclear pseudoinclusions**), **psammoma bodies**, **RET/PTC**, and typically **normal TFTs**
    - **Follicular and oncocytic (Hürthle) neoplasms** **cannot be separated into adenoma versus carcinoma on FNA alone** because malignancy requires **capsular or vascular invasion** seen only on surgical histology
- **Medullary carcinoma and MEN 2 workup** uses **calcitonin, CEA, germline RET mutation testing, and plasma or urinary metanephrines** (to exclude pheochromocytoma before thyroid surgery)
- **Cancer staging and risk stratification**
    - **AJCC TNM staging predicts mortality (death)**
    - **ATA risk stratification predicts recurrence or persistence**

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Diagnostic Approach to a Thyroid Nodule - Algorithm.webp|560]]

*Lecture Slides, E18 · Stepwise diagnostic approach to a thyroid nodule*

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Radionuclide Scanning in Thyroid Nodules - Diagram.webp|560]]

*Lecture Slides, E18 · Hot versus cold nodule interpretation on radionuclide scanning*

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Papillary Thyroid Carcinoma Histology Panels - Histology.webp|420]]

*Lecture Slides, E18 · Papillary carcinoma nuclear grooves, optically clear nuclei, pseudoinclusions, and psammoma bodies*

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Follicular Thyroid Carcinoma Vascular Invasion - Histology.webp|420]]

*Lecture Slides, E18 · Capsular vascular invasion required on surgical histology to diagnose follicular carcinoma*

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/AJCC TNM Staging and ATA Recurrence Risk - Diagram.webp|560]]

*Lecture Slides, E18 · AJCC mortality staging versus ATA recurrence risk*

*Further reading:* [[Endo/Other/Study Material/Concepts/Thyroid Function Test and Uptake Patterns|Thyroid Function Test and Uptake Patterns]] · [[Endo/Other/Study Material/Concepts/Thyroid Nodule Work-up and Thyroid Cancer Staging|Thyroid Nodule Work-up and Thyroid Cancer Staging]] · [[Endo/Other/Study Material/Concepts/Thyroid Hormone Transport and Action|Transport and action]] · [[Endo/Other/Study Material/Concepts/Thyroiditis and Goiter Pathology Compared|Thyroiditis and Goiter Pathology Compared]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes|Detailed E9 note]] · [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes|Detailed E10 note]] · [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes|Detailed E12 note]] · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes|Detailed E15 note]] · [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes|Detailed E18 note]] · [[EX.6 All About the Thyroid - Detailed Notes|Detailed EX.6 note]] · [[EX.10 Unintended Effects of Medications and Supplements on Endocrine System Function and Laboratory Results - Detailed Notes|Detailed EX.10 note]]

## 4. Calcium, albumin correction, PTH, vitamin D, and DXA testing

*Correct total calcium for albumin first, check direct ionized calcium when albumin or pH shifts, and always read PTH against concurrent calcium*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    C1["<b>Total calcium + serum albumin</b><br/>calculate corrected calcium<br/>order ionized Ca if albumin or pH very abnormal"] --> D7{"Corrected or ionized Ca?"}
    D7 -- "Low Ca" --> P3["<b>Order PTH, 25(OH)D, PO₄, Mg together</b><br/>plus ECG for QT prolongation"]
    P3 --> O15["<b>Low PTH + high PO₄</b><br/>hypoparathyroidism"]
    P3 --> O16["<b>High PTH + high PO₄</b><br/>CKD or pseudohypoparathyroidism<br/>high PTH + low PO₄ = vitamin D deficiency"]
    D7 -- "High Ca" --> D8{"Intact PTH (2× ≥ 2 wk apart)"}
    D8 -- "High or inappropriately normal PTH" --> P4["<b>24-h urine Ca, Ca/Cr clearance ratio</b><br/>plus family history"]
    P4 --> O17["<b>Low urine Ca (< 100 mg/d or ratio < 0.01)</b><br/>FHH, avoid surgery"]
    P4 --> O18["<b>Elevated urine Ca + low PO₄</b><br/>Primary hyperparathyroidism"]
    D8 -- "Suppressed PTH" --> O19["<b>Order PTHrP, 25(OH)D, 1,25(OH)₂D</b><br/>malignancy or granulomatous disease"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class C1,P3,P4 proc
    class D7,D8 dec
    class O15,O16,O17,O18,O19 out
```

*Decision pathway · albumin correction followed by PTH-anchored workup of hypocalcemia and hypercalcemia*

### Albumin correction, ionized calcium, and acid–base shifts

- **Ionized calcium is the active free fraction (~50% of total serum calcium)**
- **Always order serum albumin with calcium** and **report corrected calcium** before interpreting a high or low total calcium

$$\text{Corrected calcium (mg/dL)} = \text{measured total calcium (mg/dL)} + 0.8 \times \bigl(4.0 - \text{serum albumin (g/dL)}\bigr)$$

- **Variables** are measured total calcium in **mg/dL** and serum albumin in **g/dL**
- **Worked example** for measured calcium **7.6 mg/dL** and albumin **2.2 g/dL**
    - $7.6 + 0.8 \times (4.0 - 2.2) = \mathbf{9.0\text{ mg/dL}}$ (pseudohypocalcemia from hypoalbuminemia)
- **Protein and acid–base artifacts requiring direct ionized calcium**
    - **Hypoalbuminemia** lowers total measured calcium while ionized calcium remains normal (**pseudohypocalcemia**)
    - **Hyperalbuminemia** overestimates total calcium while ionized calcium stays normal
    - **Multiple myeloma globulins** can bind calcium and elevate total calcium without raising ionized calcium
    - **Acidemia increases ionized calcium** because H⁺ displaces Ca²⁺ from albumin
        - **Correcting significant acidosis such as DKA can unmask hypocalcemia**
    - **Acute alkalemia lowers ionized calcium** despite normal total calcium

![[Endo/Other/Media/EX.7 - Calcium and Phosphate Metabolism/Calcium fractions in blood.webp|440]]

*Brick, EX.7 · Total serum calcium split into ionized, protein-bound, and complexed fractions*

![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Albumin Binding of Calcium in Acidemia and Alkalemia - Diagram.webp|420]]

*Lecture Slides, E16 · H⁺ competition on albumin raising ionized calcium in acidemia and lowering it in alkalemia*

### Hypocalcemia, hypercalcemia, FHH, and physical signs

- **Hypocalcemia panel** orders **PTH, vitamin D, phosphate, and magnesium together** plus an **ECG for QT prolongation**
    - **Low calcium + high PTH + high phosphate** fits **chronic kidney disease (CKD)**
    - **Vitamin D status** is assessed with **serum 25(OH)D (calcifediol)** rather than active **1,25(OH)₂D (calcitriol)**
    - **Monitor plasma calcium carefully for several weeks after thyroidectomy**
- **Hypercalcemia workup** confirms **intact PTH on two occasions at least 2 weeks apart**, always read against concurrent calcium
    - **PTH should be suppressed in hypercalcemia**, so a **normal PTH alongside high calcium is inappropriately normal** and points to PTH-mediated disease
    - **Hypercalcemia + high PTH + low phosphate** fits **primary hyperparathyroidism**
    - **Order PTHrP only when PTH is suppressed**
- **Exclude FHH before parathyroidectomy** using **24-hour urinary calcium**, **calcium-to-creatinine clearance ratio**, and **family history**
    - **FHH profile** shows mildly elevated serum calcium (**usually < 12 mg/dL**), **inappropriately normal or mildly high PTH**, **low urine calcium (< 100 mg/day or Ca/Cr clearance ratio < 0.01)**, normal or low phosphate, and normal vitamin D

| Physical sign | Elicitation and diagnostic meaning |
|---|---|
| **Chvostek sign** | Facial nerve tap produces ipsilateral facial twitching (**hypocalcemia**) |
| **Trousseau sign** | Blood pressure cuff inflation induces carpal/wrist spasm (**hypocalcemia**) |
| **Pemberton sign** | Arm elevation causes SVC facial congestion (**substernal goiter**) |
| **Von Graefe sign** | Upper eyelid lag on downward gaze (**Graves disease**) |

![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/PTH versus Serum Calcium Quadrants - Diagram.webp|420]]

*Lecture Slides, E16 · Diagnostic quadrants plotting intact PTH against concurrent serum calcium*

![[Endo/Other/Media/E23 - Mineral Metabolism Disorders - Clinical Case Study/Hypercalcemia Diagnostic Testing - Algorithm.webp|620]]

*Lecture Slides, E23 · Stepwise vs concurrent hypercalcemia testing algorithm*

| ![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Hypocalcemia Arm with Blood Pressure Cuff - Diagram.webp\|220]] | ![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Hypocalcemia Facial Tap Illustration - Diagram.webp\|220]] |
|:--:|:--:|
| *Lecture Slides, E16 · Trousseau sign carpal spasm* | *Lecture Slides, E16 · Chvostek sign facial twitch* |

![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Hypocalcemia ECG - EKG.webp|520]]

*Lecture Slides, E16 · Hypocalcemia ECG showing QT interval prolongation*

![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Hypercalcemia ECG Changes - EKG.webp|420]]

*Lecture Slides, E16 · Hypercalcemia ECG showing QT interval shortening and ST changes*

### Parathyroid carcinoma criteria, germline testing, and DXA thresholds

- **Definitive diagnosis of parathyroid carcinoma** requires **unequivocal invasion** (vascular, lymphatic, perineural, or adjacent structures) **or metastasis**
    - **Pleomorphism, mitoses, thick fibrous bands, necrosis, and tumor cells inside the capsule do not prove carcinoma** (parathyroid adenomas can show pleomorphism and mitoses)
    - **Immunohistochemistry** confirms parathyroid origin and assists benign-versus-malignant classification
- **Genetic counseling and germline testing indications** in primary hyperparathyroidism
    - Offer for **age < 45**, **several glands affected**, **parathyroid carcinoma**, **failed parathyroidectomy**, **other endocrine/associated tumors**, **family history**, or **first-degree relative with a known mutation**
    - Testing confirms the diagnosis, guides tumor screening, and identifies **carriers and non-carriers among relatives**
- **DXA bone mineral density thresholds**
    - **Osteoporosis** is diagnosed at a **DXA T-score ≤ −2.5** (or fragility fracture)
    - **Osteopenia** is a **DXA T-score below −1.0 and above −2.5**

![[Endo/Other/Media/E17 - Parathyroid Pathology and MEN 1 Syndrome/Parathyroid Carcinoma Invasion into Thyroid Gland - Histology.webp|420]]

*Lecture Slides, E17 · Unequivocal thyroid invasion proving parathyroid carcinoma*

![[Endo/Other/Media/E17 - Parathyroid Pathology and MEN 1 Syndrome/Gene Testing Approach in Primary Hyperparathyroidism - Algorithm.webp|460]]

*Lecture Slides, E17 · Algorithm for genetic counseling and germline testing in primary hyperparathyroidism*

![[Endo/Other/Media/E23 - Mineral Metabolism Disorders - Clinical Case Study/DXA BMD Example - Diagram.webp|560]]

*Lecture Slides, E23 · DXA printout showing young-adult T-score and age-matched Z-score*

*Further reading:* [[Endo/Other/Study Material/Concepts/Serum Calcium Fractions and pH Effects|Serum Calcium Fractions and pH Effects]] · [[Endo/Other/Study Material/Concepts/Familial Hypocalciuric Hypercalcemia Versus Primary Hyperparathyroidism|Familial Hypocalciuric Hypercalcemia Versus Primary Hyperparathyroidism]] · [[Endo/Other/Study Material/Concepts/Osteoporosis Diagnosis and Treatment Thresholds|Osteoporosis Diagnosis and Treatment Thresholds]] · [[Endo/Other/Study Material/Concepts/Hypercalcemia Mechanisms|Hypercalcemia Mechanisms]] · [[Endo/Other/Study Material/Concepts/Hypocalcemia Causes and Management|Hypocalcemia Causes and Management]] · [[Endo/Other/Study Material/Concepts/Parathyroid Tumors and Familial Hyperparathyroidism|Parathyroid Tumors and Familial Hyperparathyroidism]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes|Detailed E9 note]] · [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes|Detailed E14 note]] · [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes|Detailed E16 note]] · [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes|Detailed E17 note]] · [[Endo/Lecture/E23 Mineral Metabolism Disorders - Clinical Case Study - Detailed Notes|E23 detailed note]] · [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes|Detailed EX.7 note]]

## 5. Adrenal axis screening, localization, and catecholamine testing

*Adrenal diagnostics follow the cortical zones and medulla by pairing basal hormones with suppression, stimulation, and imaging*

<!-- exam-guidance:E30:emphasized:start -->
- **Explicitly emphasized.** **Exogenous glucocorticoid use is the commonest Cushing syndrome cause**, and **ACTH classifies the etiology** after confirming hypercortisolism <!-- emphasis-id:E30-EMPH-01 -->
    - Source [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes.md|E30 lecture note]] · RLS p. 37
- **Explicitly emphasized.** For an incidental adrenal nodule, **assess imaging for cancer before screening a benign-appearing adenoma for hormonal hyperfunction** <!-- emphasis-id:E30-EMPH-03 -->
    - Source [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes.md|E30 lecture note]] · RLS p. 37
<!-- exam-guidance:E30:emphasized:end -->

<!-- exam-guidance:E24:emphasized:start -->
- **Explicitly emphasized.** **Cortisol is reduced in every congenital adrenal hyperplasia shown**, which is a big hallmark <!-- emphasis-id:E24-EMPH-14 -->
    - Source [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes.md|E24 lecture note]] · Tran 2 p. 3, RLS p. 61
- **Explicitly testable.** **21-hydroxylase, 11-beta-hydroxylase, and 17-alpha-hydroxylase deficiencies** and where those enzymes sit can be asked on the exam and boards <!-- emphasis-id:E24-EMPH-15 -->
    - Source [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes.md|E24 lecture note]] · Tran 2 pp. 5–6, RLS pp. 63–66
- **Explicitly testable.** **Explaining Addison disease versus Cushing syndrome findings** is probably on the exam and is board material <!-- emphasis-id:E24-EMPH-16 -->
    - Source [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes.md|E24 lecture note]] · Tran 2 p. 12, RLS pp. 76–81
<!-- exam-guidance:E24:emphasized:end -->

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A1["<b>Suspected Cushing syndrome</b><br/>exclude exogenous glucocorticoids"] --> A2["<b>Screen (2+ abnormal tests)</b><br/>1 mg overnight dex (> 1.8 µg/dL)<br/>24-h urine free cortisol<br/>midnight salivary cortisol"]
    A2 --> D9{"Plasma ACTH?"}
    D9 -- "< 5 pg/mL" --> O20["<b>ACTH-independent</b><br/>adrenal CT"]
    D9 -- "> 29 pg/mL" --> P5["<b>ACTH-dependent</b><br/>pituitary MRI, 8 mg dex, IPSS"]
    P5 --> O21["<b>Suppression + IPSS gradient</b><br/>Cushing disease (pituitary)"]
    P5 --> O22["<b>No suppression, no gradient</b><br/>ectopic ACTH tumor"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class A1,A2,P5 proc
    class D9 dec
    class O20,O21,O22 out
```

*Decision pathway · screening for hypercortisolism and localizing the source with ACTH and dynamic suppression*

### Adrenal insufficiency and Addison versus Cushing discrimination

- **Measure cortisol with plasma ACTH first**
    - **Low cortisol + high ACTH** = **primary adrenal insufficiency (Addison disease)**
    - **Low cortisol + low ACTH** = **pituitary or hypothalamic (central) insufficiency**
    - **Epinephrine falls with cortisol deficiency while norepinephrine does not** because cortical cortisol induces medullary PNMT
- **Stepwise adrenal insufficiency workup**
    - **8 am (morning) cortisol** (< 3 µg/dL confirms, > 15 µg/dL excludes)
    - **Short synacthen (250 µg cosyntropin) stimulation test** with **plasma ACTH** (normal peak cortisol > 18 µg/dL, or > 14 µg/dL on newer assays)
    - Follow with **anti-21-hydroxylase (adrenal) antibodies**
    - If antibodies are negative in a male, check **plasma very long chain fatty acids (VLCFA)** for adrenoleukodystrophy
    - Obtain **adrenal imaging** for hemorrhage, infiltration, or metastasis

| Discriminator | Primary adrenal insufficiency (Addison) | Cushing syndrome |
|---|---|---|
| **Cortisol and ACTH** | Low cortisol, **high ACTH** (hyperpigmentation) | **High cortisol**, ACTH low (exogenous/adrenal) or high (pituitary/ectopic) |
| **Blood pressure and K⁺** | Hypotension, **hyperkalemia**, salt craving, hyponatremia | **Hypertension**, hypokalemia (excess cortisol saturates 11β-HSD2) |
| **Metabolic and body clues** | Weight loss, anorexia, hypoglycemia | **Central obesity, wide purple striae, hyperglycemia**, proximal weakness |

![[Endo/Other/Media/E25 - Adrenal Pathology/Adrenal Insufficiency Diagnostic Workup - Algorithm.webp|640]]

*Lecture Slides, E25 · Diagnostic workup algorithm for suspected adrenal insufficiency*

### Cushing syndrome screening and localization

- **Exclude exogenous glucocorticoids first**, as iatrogenic steroid exposure is the commonest cause
- **Three first-line screening tests** (abnormal on at least two confirms endogenous hypercortisolism)
    - **Overnight 1 mg dexamethasone suppression test** (abnormal 8 am cortisol **> 1.8 µg/dL**)
    - **24-hour urinary free cortisol**
    - **Midnight salivary cortisol**
- **Localization after confirmation**
    - **Plasma ACTH < 5 pg/mL** → **ACTH-independent** (adrenal CT)
    - **Plasma ACTH > 29 pg/mL** (or > 20 pg/mL in case studies) → **ACTH-dependent** → **pituitary MRI**, **high-dose (8 mg) dexamethasone suppression**, and **inferior petrosal sinus sampling (IPSS)**

![[Endo/Other/Media/E25 - Adrenal Pathology/Cushing Syndrome Diagnostic Workup - Algorithm.webp|640]]

*Lecture Slides, E25 · Screening and ACTH-based localization algorithm for Cushing syndrome*

### Primary aldosteronism screening and confirmation

<!-- exam-guidance:E25:emphasized:start -->
- **Explicitly emphasized.** A **morning aldosterone above 30 ng/dL** and an **aldosterone-to-renin ratio above 30** suggest primary hyperaldosteronism, and a **large blood pressure fall after one month of spironolactone** supports it <!-- emphasis-id:E25-EMPH-02 -->
    - Source [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes.md|E25 lecture note]] · Lecture Slides p. 9, RLS p. 14
<!-- exam-guidance:E25:emphasized:end -->

- **Screen hypertensive patients** (especially young or resistant hypertension) with **morning aldosterone, plasma renin, and the aldosterone-to-renin ratio (ARR)**
- **Confirmatory suppression tests** demonstrate autonomous aldosterone when levels fail to suppress after **captopril**, **oral or IV saline loading**, or **fludrocortisone suppression**

![[Endo/Other/Media/E25 - Adrenal Pathology/Primary Aldosteronism Diagnostic Criteria - Algorithm.webp|640]]

*Lecture Slides, E25 · Primary aldosteronism screening and confirmatory criteria*

### Congenital adrenal hyperplasia (CAH) enzyme testing

- **Newborn screening** measures **17-hydroxyprogesterone (17-OHP)** with **cosyntropin stimulation** to detect classic and nonclassic **21-hydroxylase deficiency**
- **Then check aldosterone with renin, androgen precursors, steroid intermediates, and genotype** as indicated

| CAH enzyme defect | Cortisol | Blood pressure and K⁺ | Androgens | Key diagnostic marker |
|---|---|---|---|---|
| **21-hydroxylase** | **Low** | **Low BP (salt wasting), high K⁺** | **High** (virilization) | **17-hydroxyprogesterone** |
| **11β-hydroxylase** | **Low** | **High BP (DOC), low K⁺** | **High** (virilization) | **11-deoxycortisol and DOC** |
| **17α-hydroxylase** | **Low** | **High BP (DOC), low K⁺** | **Low** (no puberty) | **DOC and corticosterone** |

![[Endo/Other/Media/E25 - Adrenal Pathology/CAH Newborn Screening - Algorithm.webp|620]]

*Lecture Slides, E25 · Newborn screening and cosyntropin stimulation algorithm for CAH*

### Adrenal incidentaloma, pheochromocytoma, and neuroblastoma

- **Incidental adrenal mass (> 1 cm)** follows **imaging malignancy assessment first**, then **hormonal hyperfunction screening**
    - **Biopsy** only when metastasis is suspected and **only after excluding pheochromocytoma**
- **Pheochromocytoma testing** pairs **plasma free or 24-hour urinary metanephrines** (and **urinary VMA**) with **CT/MRI**, reserving **MIBG** imaging for extra-adrenal or metastatic localization
- **Neuroblastoma testing** pairs **urinary VMA and HVA** with **MIBG** imaging

![[Endo/Other/Media/E25 - Adrenal Pathology/OG Pheochromocytoma Evaluation - Algorithm.webp|560]]

*Lecture Slides, E25 · Biochemical screening, imaging, and MIBG localization for suspected pheochromocytoma*

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Adrenal Adenoma - CT.webp\|220]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Adrenocortical Carcinoma - CT.webp\|220]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Pheochromocytoma T1 MRI - Radiograph.webp\|220]] |
|:--:|:--:|:--:|
| *Lecture Slides, E25 · Benign adrenal adenoma on CT* | *Lecture Slides, E25 · Heterogeneous adrenocortical carcinoma on CT* | *Lecture Slides, E25 · Bright T2/T1 pheochromocytoma on MRI* |

*Further reading:* [[Endo/Other/Study Material/Concepts/Adrenal Steroidogenesis and CAH Patterns|Adrenal Steroidogenesis and CAH Patterns]] · [[Endo/Other/Study Material/Concepts/Adrenal Excess and Insufficiency Patterns|Adrenal Excess and Insufficiency Patterns]] · [[Endo/Other/Study Material/Concepts/Adrenal Trophic Stimulation and Gland Morphology|Adrenal Trophic Stimulation and Gland Morphology]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes|Detailed E9 note]] · [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes|Detailed E24 note]] · [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes|Detailed E25 note]] · [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes|E30 lecture note]] · [[EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes|Detailed EX.9 note]]

## 6. Body composition, energy balance, and diabetes/DKA diagnostics

*Anthropometric screening confirms excess adiposity rather than BMI alone, and glycemic diagnosis separates beta-cell failure, resistance, and DKA versus HHS*

### Obesity screening, BMI limits, and body composition

<!-- exam-guidance:E21:emphasized:start -->
- **Explicitly emphasized.** **BMI screens and does not diagnose**, so **confirm adiposity, assess complications, function, and patient goals** <!-- emphasis-id:E21-EMPH-02 -->
    - Source [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes.md|E21 lecture note]] · RLS p. 57
<!-- exam-guidance:E21:emphasized:end -->

<!-- exam-guidance:E22:emphasized:start -->
- **Explicitly emphasized.** **An ideal body weight must be judged against an outcome**, and the lecture focuses on ideal for **health and mortality**, so ask ideal for what <!-- emphasis-id:E22-EMPH-02 -->
    - Source [[Endo/Lecture/E22 Body Weight Control - Detailed Notes.md|E22 lecture note]] · RLS p. 9, Lecture Slides p. 6, Tran pp. 3–4
- **Explicitly emphasized.** **BMI is a good start and the most used index but is not sufficient**, so a **high BMI means other measures are needed** to find the cause <!-- emphasis-id:E22-EMPH-03 -->
    - Source [[Endo/Lecture/E22 Body Weight Control - Detailed Notes.md|E22 lecture note]] · RLS pp. 10, 25–29, Lecture Slides pp. 6, 14–17, Tran pp. 4, 8–10
<!-- exam-guidance:E22:emphasized:end -->

$$\mathrm{BMI}\ (\mathrm{kg/m^2}) = \dfrac{\text{weight (kg)}}{\text{height (m)}^2}$$

- **Normal BMI range is 18.5 to 24.9 kg/m²** (set by lowest mortality), and it **assumes excess weight is fat**
    - **At BMI 30**, **sensitivity is 43% and specificity 96%**, so **a BMI below 30 does not exclude excess fat**
    - **At BMI 25**, **sensitivity is 86% and specificity 72%**
    - **Devine's formula** estimates ideal body weight from **height and sex**
- **Confirm adiposity and fat distribution** using **waist circumference** (measured at the **iliac crest at the end of normal expiration**), **waist-to-hip ratio (WHR)**, **bioelectrical impedance analysis (BIA)**, or **DEXA (the gold standard)**
- **Targeted physical exam and baseline laboratory panel** in obesity evaluation
    - Look for **striae and a dorsocervical pad** (hypercortisolemia), **acanthosis nigricans** (insulin resistance), and **goiter with slow reflexes** (hypothyroidism)
    - **Basic labs** include **CBC, CMP, lipid profile, hemoglobin A1c, and TSH**
- **Metabolic syndrome** is diagnosed by **any three of five** criteria (waist circumference, triglycerides, HDL, blood pressure, and fasting glucose)

![[Endo/Other/Media/E21 - Obesity Medicine/Waist Circumference Measurement - Diagram.webp|480]]

*Lecture Slides, E21 · Measuring waist circumference at the iliac crest at the end of normal expiration*

![[Endo/Other/Media/E22 - Body Weight Control/BMI as Screen for Body Fat Table - Diagram.webp|640]]

*Lecture Slides, E22 · Sensitivity and specificity of BMI at 25 and 30 as a screen for body fat*

![[Endo/Other/Media/E22 - Body Weight Control/Abdominal Fat MRI Obese Woman vs Man - Radiograph.webp|600]]

*Lecture Slides, E22 · Axial MRI showing subcutaneous versus visceral fat distribution*

### Endogenous insulin secretion and hypoglycemia markers

<!-- exam-guidance:E28:emphasized:start -->
- **Explicitly emphasized.** **C-peptide is clinically important as the index of the body's own insulin production and secretion** <!-- emphasis-id:E28-EMPH-04 -->
    - Source [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes.md|E28 lecture note]] · Tran p. 2, RLS p. 6
<!-- exam-guidance:E28:emphasized:end -->

- **C-peptide** is **cosecreted 1:1 with insulin**, has a **longer half-life**, and undergoes **little hepatic extraction**, indexing endogenous insulin secretion
    - **Hypoglycemia differentiation** separates **insulinoma** (high insulin, **high C-peptide**, negative sulfonylurea screen) from **exogenous insulin** (high insulin, **low C-peptide**)
    - **Hyperglycemia differentiation** pairs **low insulin with low C-peptide** in **type 1 diabetes**
- **Oral versus IV glucose challenge** shows that **an oral glucose load releases far more insulin** than a matched IV load because of **incretin hormones**

### Diabetes diagnosis, HbA1c, complications, and hyperglycemic crises

<!-- exam-guidance:E31:emphasized:start -->
- **Explicitly emphasized.** **Diagnose monogenic diabetes correctly**, because **insulin is usually not needed** <!-- emphasis-id:E31-EMPH-03 -->
    - Source [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran p. 4, RLS p. 18
- **Explicitly emphasized.** **In type 2 diabetes, begin microvascular screening at diagnosis** <!-- emphasis-id:E31-EMPH-07 -->
    - Source [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran p. 14, RLS pp. 60, 73
<!-- exam-guidance:E31:emphasized:end -->

<!-- exam-guidance:E32:emphasized:start -->
- **Explicitly emphasized.** **Diagnostic numbers are population norms**, so **judge the individual patient and follow the trend** <!-- emphasis-id:E32-EMPH-02 -->
    - Source [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes.md|E32 lecture note]] · Tran p. 3, LS p. 5
- **Explicitly emphasized.** **A1c forms without an enzyme, depends on substrate concentration, and is irreversible for the life of the red cell** <!-- emphasis-id:E32-EMPH-03 -->
    - Source [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes.md|E32 lecture note]] · Tran p. 4, RLS p. 8
- **Explicitly emphasized.** **Normal ketones and bicarbonate show the hyperosmolar crisis is not ketoacidosis** <!-- emphasis-id:E32-EMPH-10 -->
    - Source [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes.md|E32 lecture note]] · Tran p. 18, RLS p. 33
<!-- exam-guidance:E32:emphasized:end -->

| Diagnostic category | Fasting glucose (mg/dL) | 2-hour OGTT after 75 g (mg/dL) | HbA1c | Random glucose with symptoms |
|---|---|---|---|---|
| **Prediabetes** | **100–125** (> 100) | **140–199** (140–200) | **5.7–6.4%** | |
| **Diabetes mellitus** | **≥ 126** (> 125)<br>on > 1 occasion | **≥ 200** (> 200) | **≥ 6.5%** (> 6.5% in EX.11) | **≥ 200 mg/dL** with polydipsia, polyuria, polyphagia, weight loss |

- **Screening and confirmatory rules**
    - Confirm asymptomatic diabetes on a **second test**
    - **Screen adults from age 35**, or **earlier with overweight plus a risk factor**
    - **Islet autoantibodies** confirm autoimmune (type 1) diabetes, while their **absence in a young lean patient with an autosomal dominant family history** prompts **monogenic diabetes genetic testing**
- **Glycemic monitoring modalities**
    - **HbA1c** is the most accurate **2–3 month glycemic index** linearly related to fasting glucose, whereas single fasting or fingerstick glucose and urine glucose capture only one moment
    - **Urine dipstick glucose** spills only above the renal threshold (**> 240 mg/dL** in practice review) and **OGTT is cumbersome for routine follow-up**
    - **Fingerstick meters** measure **capillary blood**, whereas **continuous glucose monitors (CGM)** measure **interstitial glucose** with **trend arrows and time in range**
- **Baseline diabetes evaluation and microvascular screening**
    - At diagnosis check **glucose, HbA1c, urine albumin, kidney function, lipids, liver tests, and a baseline EKG**
    - **Albuminuria (spot albumin-to-creatinine ratio)** classifies **30–299 mg/g as moderately increased** and **≥ 300 mg/g as severely increased**
        - Confirm with **at least two more samples over 3–6 months**
    - **A routine urine dipstick misses microalbuminuria**

![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Diabetes Diagnostic Test Thresholds Table - Diagram.webp|640]]

*Lecture Slides, E31 · Normal, prediabetes, and diabetes diagnostic thresholds*

![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Albuminuria Classification Table - Diagram.webp|600]]

*Lecture Slides, E31 · Spot albumin-to-creatinine ratio categories for diabetic nephropathy screening*

| ![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Nonproliferative Diabetic Retinopathy Fundus with caption - Clinical Photo.webp\|220]] | ![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Proliferative Diabetic Retinopathy NVD Fundus with caption - Clinical Photo.webp\|220]] | ![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Diabetic Traction Retinal Detachment Fundus with caption - Clinical Photo.webp\|220]] |
|:--:|:--:|:--:|
| *Lecture Slides, E31 · Nonproliferative diabetic retinopathy* | *Lecture Slides, E31 · Proliferative retinopathy with disc neovascularization* | *Lecture Slides, E31 · Diabetic traction retinal detachment* |

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    G1["<b>Severe hyperglycemia</b><br/>check glucose, osmolality, electrolytes,<br/>venous pH, β-hydroxybutyrate, anion gap"] --> D10{"Ketones and HCO₃⁻?"}
    D10 -- "β-hydroxybutyrate 5 mmol/L,<br/>pH 7.2, HCO₃⁻ 9, AG 27" --> O23["<b>Diabetic ketoacidosis (DKA)</b><br/>course example glucose 415 mg/dL"]
    D10 -- "Ketones 2.3 (normal), HCO₃⁻ 23,<br/>serum osmolality 340 mOsm/kg" --> O24["<b>Hyperosmolar hyperglycemic state (HHS)</b><br/>course example glucose 842, BUN 57, Cr 2.4"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    class G1 proc
    class D10 dec
    class O23,O24 warn
```

*Decision pathway · separating diabetic ketoacidosis from hyperosmolar hyperglycemic state using course crisis labs*

#### Anion gap

$$\text{Anion gap (mEq/L)} = [\mathrm{Na^+}] - \left([\mathrm{Cl^-}] + [\mathrm{HCO_3^-}]\right)$$

- **Variables** are serum **$\mathrm{Na^+}$**, **$\mathrm{Cl^-}$**, and **$\mathrm{HCO_3^-}$** measured in **mEq/L**
- **Course DKA lab check** gives $132 - (96 + 9) = \mathbf{27\text{ mEq/L}}$ from sodium **132**, chloride **96**, and bicarbonate **9 mEq/L**
    - Paired with **glucose 415 mg/dL**, **venous pH 7.2**, and **β-hydroxybutyrate 5 mmol/L**
- **Course HHS contrast** confirms nonketotic hyperosmolality
    - **Glucose 842 mg/dL**, **serum osmolality 340 mOsm/kg**, **bicarbonate 23 mEq/L**, **ketones 2.3 mg/dL**, **BUN 57 mg/dL**, and **creatinine 2.4 mg/dL**

![[Endo/Other/Media/EX.11 - Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications/Table 1 Diabetic ketoacidosis (DKA) vs hyperosmolar hyperglycemic state (HHS).webp|600]]

*Brick, EX.11 · Laboratory and clinical comparison of diabetic ketoacidosis and hyperosmolar hyperglycemic state*

*Further reading:* [[Endo/Other/Study Material/Concepts/Obesity Evaluation and Clinical Staging|Obesity Evaluation and Clinical Staging]] · [[Endo/Other/Study Material/Concepts/BMI Limits and Body Composition|BMI Limits and Body Composition]] · [[Endo/Other/Study Material/Concepts/Type 1 Versus Type 2 Diabetes Mellitus|Type 1 Versus Type 2 Diabetes Mellitus]] · [[Endo/Other/Study Material/Concepts/Diabetic Complications and Screening|Diabetic Complications and Screening]] · [[Endo/Study Material/Conditions/Comparator/Diabetes Mellitus|Diabetes Mellitus Condition Comparator]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes|Detailed E9 note]] · [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes|Detailed E21 note]] · [[Endo/Lecture/E22 Body Weight Control - Detailed Notes|Detailed E22 note]] · [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes|Detailed E28 note]] · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|Detailed E31 note]] · [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes|Detailed E32 teaching]] · [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|Detailed E35 teaching]] · [[EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes|Detailed EX.9 note]] · [[Endo/Lecture/EX RXBricks/EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes|Detailed EX.11 note]]

## 7. Scope boundaries

*Diagnostic items explicitly marked as non-memorization boundaries, thinking aids, or non-applicable test choices*

### Pituitary, thyroid, and parathyroid testing boundaries

- **Random GH levels** are not diagnostic in acromegaly workups and should not be ordered
- **Thyroglobulin antibodies** are not ordered to diagnose autoimmune thyroid disease, and **serum thyroglobulin** is not a screening test for a new thyroid nodule
- **Do not memorize** the **parathyroid carcinoma suspicion flowchart** as a rote checklist
    - Use it only as a thinking aid alongside unequivocal invasion or metastasis criteria
- **PTHrP** should not be ordered before intact PTH confirms suppressed PTH-independent hypercalcemia

### Diabetes testing boundaries

<!-- exam-guidance:E31:not-required:start -->
- **Do not memorize.** The **names of the type 1 diabetes autoantibodies** do not need to be known <!-- emphasis-id:E31-EMPH-14 -->
    - Source [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran p. 2, RLS p. 12
<!-- exam-guidance:E31:not-required:end -->

*Further reading:* [[Endo/Other/Study Material/Topics/Endo - Diagnostics|running Diagnostics Topic]] · [[Endo/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]] · [[Endo/Endo Hub|Endo Hub]] · [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes|Detailed E12 note]] · [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes|Detailed E17 note]] · [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes|Detailed E18 note]] · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|Detailed E31 note]]
