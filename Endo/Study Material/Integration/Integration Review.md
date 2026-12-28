---
title: Integration Review
type: completed-integration
system: Endo
layer: Integration
status: complete
source: Endo/Study Material/Integration/
cssclasses:
  - study-guide
aliases:
  - "Endo Integration - Completed"
---

# Integration Review

*Each integration question joins several lectures and several domains into one causal chain. The questions follow the reasoning chain of test, mechanism, consequence, and action, and every individual Integration note stays linked as the source layer*

**Bold** marks high-yield points. Arrows show the direction of change, with ↑ for elevated, ↓ for decreased, and ↔ for normal or inappropriately normal

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    C["<b>1. Calcium & PO₄</b><br/>PTH → urine Ca"] --> T["<b>2. Thyroid</b><br/>TSH/fT4 → RAIU"]
    T --> E["<b>3. Energy Balance</b><br/>fuel → incretins"]
    E --> W["<b>4. Water Balance</b><br/>DI vs SIADH"]
    W --> A["<b>5. Adrenal HPA</b><br/>ACTH → CAH/crisis"]
    A --> D["<b>6. DKA / HHS & DM</b><br/>NS→K→insulin · SGLT2/GLP-1"]
    D --> M["<b>7. MEN & NETs</b><br/>RET/pheo α→β · PNETs"]
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class C,T,E,W,A,D,M a
```

*Schematic · the seven reasoning chains*

## 1. Calcium, PTH, and phosphate workup

*Start from a high calcium, split on PTH, and let urine calcium, phosphate, and vitamin D choose the cause and the treatment*

### Hypercalcemia and Calcium-Phosphate Workup

*After the calcium is confirmed, which branch of PTH, urinary calcium, phosphate, and vitamin D names the cause and decides the treatment?*

> [!abstract]
> - Confirm true hypercalcemia with albumin-corrected or ionized Ca²⁺
> - Branch **first on PTH**
>     - **High or inappropriately normal PTH** points to **primary hyperparathyroidism (PHPT)** or **FHH**, which urinary Ca²⁺/Cr clearance separates before any surgery
>     - **Suppressed PTH** points to **PTHrP malignancy (~80%)**, **osteolysis (~20%)**, or **1,25-(OH)₂D excess** from granulomatous disease or lymphoma

- Calcium homeostasis runs on a three-organ loop of bone, kidney, and gut
    - The **calcium-sensing receptor (CaSR)** on parathyroid chief cells and renal tubular cells governs the loop
- Any hypercalcemia question collapses into two sequential splits
    - Is PTH appropriately suppressed, since a **normal PTH with high Ca²⁺ is inappropriately normal and therefore PTH-dependent**
    - If PTH-dependent, does the kidney excrete or retain Ca²⁺
- **PHPT raises urinary Ca²⁺** and causes stones
- **Inactivating *CASR* variants in FHH** fool both the parathyroid and the kidney into retaining Ca²⁺, so urine Ca²⁺ is low and **surgery is not indicated**

```mermaid
flowchart TD
    A["High serum Ca²⁺<br/>confirm with ionized Ca or albumin correction"] --> B{"Check intact PTH first"}
    B -->|"High or inappropriately normal"| C{"24 h urine Ca and Ca/Cr clearance ratio"}
    C -->|"High urine Ca<br/>ratio > 0.02"| D["<b>Primary hyperparathyroidism</b><br/>single adenoma 80–85%<br/>check MEN 1 or 2A if under 45 or multigland"]
    C -->|"Low urine Ca under 100 mg/d<br/>ratio < 0.01"| E["<b>FHH</b><br/>inactivating CaSR<br/>do not operate"]
    B -->|"Suppressed PTH"| F{"PTHrP, 25-OH-D, 1,25-(OH)₂D"}
    F -->|"High PTHrP<br/>low PO₄<br/>normal or low 1,25-D"| G["<b>Humoral hypercalcemia of malignancy</b><br/>~80% of malignancy"]
    F -->|"High 1,25-(OH)₂D<br/>high PO₄"| H["<b>Sarcoidosis or lymphoma</b><br/>macrophage 1α-hydroxylase"]
    F -->|"Normal PTHrP and D<br/>bone lesions"| I["<b>Osteolytic malignancy</b> ~20%<br/>drugs such as thiazides, vitamin D or A<br/>milk-alkali"]
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class D,E,G,H,I a
```

*Schematic · PTH-first sorting of hypercalcemia*

| Etiology | PTH | PO₄ | 1,25-(OH)₂D | Urine Ca²⁺ | Discriminating clue and management |
|---|---|---|---|---|---|
| **Primary hyperparathyroidism** | **↑** or **↔** | **↓** from renal wasting | **↑** | **↑** with stones | Single adenoma 80–85%, hyperplasia 10–15%, multiple adenomas ~5%, carcinoma <1%<br>Parathyroidectomy or monitoring<br>Genetic testing if age <45, multigland disease, carcinoma, or family history (MEN 1 or 2A) |
| **FHH (inactivating *CASR*)** | **↔** or mild **↑** | **↔** or mild **↓** | **↔** | **↓** under 100 mg/day, Ca/Cr ratio <0.01 | Autosomal dominant with mild longstanding Ca²⁺ (<11 mg/dL) and a family history<br>**No treatment and avoid surgery** |
| **PTHrP malignancy** | **↓** | **↓** | **↔** or **↓** | **↑** | ~80% of malignancy hypercalcemia, for example squamous cell, renal, bladder, and ovarian in the revised deck<br>Rapid and severe, often ~14 mg/dL |
| **Osteolytic malignancy** | **↓** | **↔** or **↑** | **↓** | **↑** | ~20% of malignancy hypercalcemia<br>Local bone destruction suppresses PTH |
| **Sarcoidosis or lymphoma** | **↓** | **↑** | **↑** | **↑** | Extrarenal macrophage 1α-hydroxylase activates vitamin D without PTH control<br>Responds to **prednisone 20–40 mg/day** |
| **Secondary HPT in CKD** *(contrast)* | **↑** appropriately | **↑** from retention | **↓** from high FGF23 and lost renal 1α-hydroxylase | **↓** | **Hypocalcemia** drives the compensatory PTH rise<br>Cinacalcet sensitizes the CaSR |

#### Why the pattern occurs

- **Phosphate splits PHPT and PTHrP from sarcoidosis**
    - PTH and PTHrP both act on renal proximal tubules to waste phosphate, so PO₄ falls
    - Calcitriol in sarcoidosis increases gut absorption of both Ca²⁺ and PO₄ while suppressing PTH, so PO₄ rises
- **FHH mimics PHPT in blood but diverges in urine**
    - Inactivating CaSR variants raise the calcium set-point in the parathyroid, so PTH stays unsuppressed
    - The same variants raise it in the renal thick ascending limb, so Ca²⁺ is aggressively reabsorbed and urine Ca²⁺ is low
- **Continuous PTH destroys bone while intermittent PTH builds it**
    - Sustained PTH elevation drives osteoblast RANKL expression and osteoclast resorption in the ribs, clavicles, pelvis, and mandible
    - Intermittent low-dose PTH analogs (teriparatide, abaloparatide) are anabolic
    - See [[Endo/Other/Study Material/Concepts/Bone Remodeling and PTH Timing|Bone Remodeling and PTH Timing]]

#### What changes when

- **Severe acute hypercalcemia with a shortened QT or an MI-like ECG** follows the time-staged sequence
    1. **IV normal saline** immediately restores volume and promotes calciuresis
    2. **Subcutaneous calcitonin** bridges rapidly for **24–48 hours** before tachyphylaxis
    3. **IV zoledronic acid** gives durable osteoclast inhibition that takes **3–4 days** to peak
    4. **Prednisone 20–40 mg/day** if granulomatous disease or lymphoma, and **dialysis** as a last resort
- **Alkalosis or hypoalbuminemia**
    - Low albumin lowers *total* Ca²⁺ without changing *ionized* Ca²⁺
    - Acute alkalosis lowers *ionized* Ca²⁺ because H⁺ leaves albumin and frees binding sites for Ca²⁺
    - See [[Endo/Other/Study Material/Concepts/Serum Calcium Fractions and pH Effects|Serum Calcium Fractions and pH Effects]]
- **Thiazide diuretics** increase distal renal Ca²⁺ reabsorption and can unmask underlying primary hyperparathyroidism
- **Refractory hypocalcemia** calls for a check of **Mg²⁺**, because severe hypomagnesemia impairs both PTH secretion and the target-organ response to PTH

#### Common confusions and exceptions

- **Order PTH before PTHrP**, and never jump to PTHrP before proving PTH is suppressed
- **Rule out FHH before parathyroidectomy**, because removing parathyroids in FHH fails to cure the hypercalcemia and risks permanent hypoparathyroidism
- Genetic testing cutoffs differ slightly across lectures
    - One lecture cites age <30 for PHPT genetic testing, alongside family history, an atypical adenoma, or suspected MEN 1, MEN 2A, or jaw tumor syndrome
    - Another cites age <45, multigland disease, carcinoma, or family history
    - Remember both thresholds as red flags for hereditary disease
- For renal tubular handling of calcium and magnesium, see [[Renal/Renal Hub|Renal Hub]]

#### Retrieval prompts

- A patient has Ca²⁺ 10.8 mg/dL, normal PTH, and 24-hour urine Ca²⁺ 60 mg/day. What is the mechanism and why is surgery contraindicated
- Why does sarcoidosis cause hyperphosphatemia alongside hypercalcemia, whereas PHPT and PTHrP cause hypophosphatemia
- Sequence the 3-step acute inpatient treatment of severe hypercalcemia by onset time

*Further reading:* [[Endo/Study Material/Integration/Hypercalcemia and Calcium-Phosphate Workup|Hypercalcemia and Calcium-Phosphate Workup]] · [[Endo/Other/Study Material/Concepts/Hypercalcemia Mechanisms|Hypercalcemia Mechanisms]] · [[Endo/Other/Study Material/Concepts/Familial Hypocalciuric Hypercalcemia Versus Primary Hyperparathyroidism|FHH Versus Primary Hyperparathyroidism]] · [[Endo/Other/Study Material/Concepts/Serum Calcium Fractions and pH Effects|Serum Calcium Fractions and pH Effects]] · [[Endo/Other/Study Material/Concepts/Bone Remodeling and PTH Timing|Bone Remodeling and PTH Timing]] · [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes|E14]] · [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes|E16]] · [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes|E17]] · [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes|E19]] · [[Endo/Lecture/E23 Mineral Metabolism Disorders - Clinical Case Study - Detailed Notes|E23]] · [[Endo/Lecture/EX RXBricks/EX.7 Calcium and Phosphate Metabolism - Detailed Notes|EX.7]] (review questions 2, 3, 5–12) · [[Endo/Lecture/EX RXBricks/EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes|EX.9]] (review questions 1, 8) · [[Endo/Lecture/E36 Quiz 2 - Detailed Notes#Question routes by topic|E36 Quiz 2 review]] (Q4–Q5, Q7–Q8, Q10, and Q14 rehearse the pathway from calcium and PTH to phosphate, urinary calcium, and calcitriol)

## 2. Thyroid tests, uptake, and treatment selection

*Once the calcium chain has shown how a set-point and a feedback hormone sort a disease, the thyroid axis repeats the same logic with TSH, free T₄, and uptake choosing the drug*

### Thyroid Function Tests, Uptake, and Treatment Selection

*Which combination of TSH, free T₄, and 24-hour RAIU identifies the mechanism, and which drug matches that mechanism?*

> [!abstract]
> - Screen with **TSH**, the most sensitive test when the pituitary is intact, plus **free T₄**
> - Split thyrotoxicosis by **24-hour RAIU**
>     - **High uptake** means overproduction, treated with thioamides, RAI, or surgery
>     - **Low uptake** means leakage or exogenous hormone, treated with **beta-blockers only and NO thioamides**
> - Match the drug to onset speed, pregnancy trimester, and orbitopathy

- Every thyroid workup connects three layers
    1. **Axis level (TSH versus free T₄)**
        - Opposite directions mean primary thyroid disease
        - The same direction means central pituitary or hypothalamic disease
    2. **Synthesis versus leakage (RAIU)**
        - High uptake means the gland is actively making hormone, diffuse in Graves and focal hot in toxic MNG or adenoma
        - Low or absent uptake means preformed hormone is leaking out in thyroiditis or coming from outside
    3. **Drug step matches mechanism**
        - Thioamides block *new* synthesis through TPO, so they take **3–4 weeks** and **do nothing** in destructive thyroiditis
        - Iodide blocks *release* within **1–7 days**
        - Beta-blockers blunt adrenergic symptoms immediately in *every* hyperthyroid state

![[Endo/Other/Media/Concept Diagrams/Thyroid Lab and Uptake Decision Tree.excalidraw.svg|800]]

*Thyroid lab and uptake decision tree · editable source [[Endo/Other/Media/Concept Diagrams/Thyroid Lab and Uptake Decision Tree.excalidraw.md|open in Excalidraw]]*

| Clinical pattern | TSH | Free T₄ and T₃ | 24 h RAIU | Key marker or clue | First-line mechanism-matched therapy |
|---|---|---|---|---|---|
| **Graves disease** | **↓** | **↑↑** | **High and diffuse** | TRAb or TSI (~90%), TPO (60–80%), proptosis | Beta-blocker plus **methimazole** (PTU in the 1st trimester), or **I-131 RAI**, or surgery<br>One lecture notes RAI is most common in the US and another lists methimazole first<br>Prefer methimazole over RAI in active orbitopathy and use teprotumumab for orbitopathy |
| **Toxic MNG or toxic adenoma** | **↓** | **↑** | **High and focal** | Hot nodule or nodules with suppressed surrounding tissue | Beta-blocker plus definitive **RAI** or surgery<br>Thioamides do not induce remission |
| **Subacute or painless thyroiditis** | **↓** early | **↑** early | **Low or absent** | High **thyroglobulin**<br>Tender with high ESR in De Quervain | **Beta-blocker** plus NSAIDs or steroids for pain<br>**NO thioamides** because preformed hormone is leaking |
| **Exogenous thyrotoxicosis** | **↓** | **↑** | **Absent** | **Low** serum thyroglobulin | Stop exogenous thyroid hormone or supplements<br>Beta-blocker if symptomatic |
| **TSH-secreting pituitary adenoma** | **↑** or **↔** | **↑** | **High** | Pituitary MRI and elevated α-subunit | Pituitary-directed therapy with surgery or a somatostatin analog |
| **Primary hypothyroidism (Hashimoto)** | **↑** | **↓** | Low and not needed | TPO Ab (>90%) and heterogeneous ultrasound | **Levothyroxine (T₄)** once daily on an empty stomach<br>Monitor by **TSH**<br>Start low and go slow in the elderly or CAD |
| **Central hypothyroidism** | **↓** or **↔** | **↓** | Not indicated | Pituitary lesion and **unreliable TSH** | **Levothyroxine** monitored by **free T₄**<br>Rule out and replace cortisol first |
| **Thyroid nodule** | Check TSH first | not applicable | Scan **only if TSH ↓** | Hot is autonomous and rarely malignant<br>Cold carries 5–10% cancer risk and needs ultrasound plus FNA | FNA cytology guides surveillance versus surgery<br>Post-op **thyroglobulin** tracks recurrence, watching for anti-Tg interference |

#### Why the pattern occurs

- **Thioamides lag 3–4 weeks while iodide works in 1–7 days**
    - Thyroid follicles store weeks of preformed T₄ and T₃ in colloid
    - Methimazole and PTU inhibit **TPO** and so block iodination and coupling of *new* hormone without stopping release of stored colloid
    - Potassium iodide inhibits organification (Wolff-Chaikoff) *and* colloid proteolysis, which rapidly halts hormone release until the gland escapes after 2–8 weeks
- **Serum thyroglobulin separates thyroiditis from exogenous hormone**
    - Both give low TSH, high free T₄, and low or absent RAIU
    - Destructive thyroiditis spills endogenous colloid, so **thyroglobulin rises**
    - Exogenous T₄ suppresses the gland, so **thyroglobulin falls**
- **Estrogen and pregnancy raise total T₄ without hyperthyroidism**
    - Estrogen increases hepatic TBG, so total T₄ rises while **free T₄** stays normal and the patient is euthyroid

#### What changes when

- **Pregnancy**
    - **1st trimester hyperthyroidism** uses **PTU** to avoid methimazole embryopathy
    - **2nd and 3rd trimesters** switch to **methimazole** to avoid the PTU boxed-warning hepatotoxicity
    - **Radioactive iodine (I-131)** is strictly **contraindicated** in pregnancy
- **Thyroid storm** combines four agents
    - **Thioamide**, with PTU preferred because it also blocks D1
    - **Iodide**, given ≥1 hour *after* the thioamide so the iodine is not used to synthesize more hormone
    - **High-dose propranolol**, which blocks β-receptors and peripheral T₄→T₃
    - **Hydrocortisone**, which blocks T₄→T₃ and covers relative adrenal insufficiency
- **Myxedema coma** needs **IV T₄ load plus IV corticosteroids**
- **Asthma or severe bronchospasm in hyperthyroidism** substitutes **diltiazem or verapamil** for beta-blockers
- **Levothyroxine drug interactions**
    - Aluminum antacids ↓ absorption
    - Carbamazepine ↑ metabolism
    - Amiodarone ↓ T₄→T₃ conversion
    - Overreplacement causes subclinical hyperthyroidism and then osteoporosis and fractures
- **Drug and supplement effects on thyroid tests**
    - **Lithium** impairs iodine uptake, organification, and thyroglobulin processing and causes hypothyroidism
    - **Amiodarone** causes cellular toxicity and inflammatory thyroiditis
    - High-dose **biotin** interferes with streptavidin-biotin thyroid assays, so stop it and retest after 2–3 days

#### Common confusions and exceptions

- **Agranulocytosis** is the most serious adverse effect of *both* methimazole and PTU, so warn patients to stop and check a CBC for fever or sore throat
- **RAI can worsen Graves orbitopathy** by spiking TRAb, so use thioamides in active eye disease and counsel smoking cessation
- Both Graves preferences are valid depending on pregnancy, orbitopathy, and patient preference
- Thyroid cancer exam scope
    - Fine molecular genetics details are not tested
    - Core types and spread patterns are high yield
    - **Papillary** spreads by lymphatics and shows Orphan Annie nuclei and psammoma bodies
    - **Follicular** spreads hematogenously
    - **Medullary** arises from C cells with calcitonin, amyloid, and RET
    - **Anaplastic** is aggressive and affects the elderly

#### Retrieval prompts

- A patient has suppressed TSH, high free T₄, and absent 24-hour RAIU. Which single lab separates painless thyroiditis from factitious levothyroxine use
- Why must potassium iodide be given *at least 1 hour after* a thioamide in thyroid storm
- Why do you monitor levothyroxine with TSH in Hashimoto thyroiditis but with free T₄ in hypopituitarism

*Further reading:* [[Endo/Study Material/Integration/Thyroid Function Tests, Uptake, and Treatment Selection|Thyroid Function Tests, Uptake, and Treatment Selection]] · [[Endo/Other/Study Material/Concepts/Thyroid Function Test and Uptake Patterns|Thyroid Function Test and Uptake Patterns]] · [[Endo/Other/Study Material/Concepts/Antithyroid Drugs and Thyroid Hormone Therapy|Antithyroid Drugs and Thyroid Hormone Therapy]] · [[Endo/Other/Study Material/Concepts/Thyroid Hormone Synthesis and Its Interference|Thyroid Hormone Synthesis and Its Interference]] · [[Endo/Other/Study Material/Concepts/Thyroid Nodule Work-up and Thyroid Cancer Staging|Thyroid Nodule Work-up and Thyroid Cancer Staging]] · [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes|E10]] · [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes|E12]] · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes|E15]] · [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes|E18]] · [[Endo/Lecture/EX RXBricks/EX.6 All About the Thyroid - Detailed Notes|EX.6]] (review questions 1–10, with Q11–Q17 unkeyed) · [[Endo/Lecture/EX RXBricks/EX.10 Unintended Effects of Medications and Supplements on Endocrine System Function and Laboratory Results - Detailed Notes|EX.10]] (review questions 2, 4, 7) · [[Endo/Lecture/E36 Quiz 2 - Detailed Notes#Question routes by topic|E36 Quiz 2 review]] (Q6, Q13, and Q20–Q25 connect thyroid hormone synthesis with thyroid autoimmunity, histologic clues, and replacement)

## 3. Energy balance, fuel switching, and anti-obesity therapy

*After the diagnostic chains, the last chain moves from hormones that sort a disease to hormones that set fuel use and body weight, ending in the drugs that act on them*

### Energy Homeostasis, Fuel Switching, and Anti-Obesity Therapy

*Why does the insulin-to-glucagon balance govern short-term fuel choice while hypothalamic circuits defend long-term weight, and where do the drugs intervene?*

> [!abstract]
> - Short-term fuel selection follows the **insulin-to-glucagon and catecholamine ratio**, from glycogen to fatty acids to ketones
> - Long-term body weight is defended by **hypothalamic appetite circuits** with ghrelin on one side and leptin, insulin, PYY, and GLP-1 on the other
> - Caloric restriction triggers neurohormonal adaptation that drives regain, which is why incretin therapies (**semaglutide, tirzepatide**) outperform lifestyle alone

- Energy homeostasis runs on **two time horizons**
    1. **Minutes to days (fuel switching)**
        - Preserve blood glucose for the brain and RBCs while muscle and liver shift to fat and eventually ketones
        - Only the **liver** exports glucose to blood, and the kidney adds 20–30% in prolonged starvation
        - **Muscle glycogen** is strictly local
        - **Glucose can become fat, but fat cannot become glucose**
    2. **Weeks to years (body-weight defense)**
        - Adipose stores signal long-term sufficiency through **leptin**
        - Gut hormones gate meal size, with **ghrelin** for hunger and **PYY, GLP-1, CCK, and insulin** for satiety
        - Weight loss drops leptin and resting energy expenditure, which pushes the body back toward the defended set-point unless pharmacotherapy or surgery resets the signal

![[Endo/Other/Media/Concept Diagrams/Fuel Switching Timeline.excalidraw.svg|800]]

*Fuel switching timeline · editable source [[Endo/Other/Media/Concept Diagrams/Fuel Switching Timeline.excalidraw.md|open in Excalidraw]]*

| State | Dominant hormones | Primary fuel | Key physiological rule |
|---|---|---|---|
| **Fed** | **↑ Insulin**, ↓ glucagon | Glucose to glycogen and fat | Only **adipose and skeletal muscle** express insulin-dependent **GLUT4** |
| **Early fasting (12–18 h)** | ↓ Insulin, **↑ glucagon** | **Hepatic glycogenolysis** | Liver glycogen exports glucose<br>Glucagon acts on liver and **not** skeletal muscle |
| **Prolonged fasting (>2–3 days)** | ↓↓ Insulin, ↑↑ glucagon | **Fatty acids**, then **ketones** | Brain adapts to ketones over ~2–3 days<br>Kidney supplies 20–30% of glucose in long starvation<br>RQ drops from ~1.0 toward ~0.7 |
| **Sprint (high intensity)** | **Epinephrine** | **Muscle glycogen** | Fat alone supports only ~50% of maximal effort |
| **Prolonged steady exercise** | ↓ Insulin, ↑ glucagon plus catecholamines | Glycogen, then **fatty acids** | Plasma glucose stays constant while insulin falls |

| Signal or drug class | Site and mechanism | Net effect, placebo-subtracted | Key safety limit or exam cue |
|---|---|---|---|
| **Ghrelin** *(endogenous)* | Stomach stimulates hypothalamic NPY neurons<br>Rises ~30 min before meals and with sleep loss | Hunger, with ↑↑ in **Prader-Willi syndrome** | Inhibited by PYY |
| **Leptin and insulin** *(endogenous)* | Fat (long term) and pancreas (short term) act on the arcuate nucleus and inhibit NPY | Satiety<br>Ventromedial nucleus is satiety and lateral nucleus is hunger | Weight loss drops leptin and causes adaptive thermogenesis, so weight is regained |
| **Orlistat** | GI lumen **pancreatic lipase inhibitor**, with ~30% of fat unabsorbed | ~4% at 1 yr | Fecal fat GI events and **loss of fat-soluble vitamins A, D, E, K** |
| **Sympathomimetics** | CNS ↑ norepinephrine | 2–10 kg | Approved for **3 months**<br>Insomnia, palpitations, HTN |
| **Naltrexone and bupropion** | Hypothalamus activates **POMC** neurons and blocks POMC autoinhibition, sustaining α-MSH | ~6.3% at 56 wk | Uncontrolled HTN, chronic opioid use, angle-closure glaucoma |
| **Phentermine and topiramate** | CNS ↑ NE plus GABA and glutamate modulation plus carbonic anhydrase inhibition | ~9% at 108 wk | **Cleft lip and palate**, glaucoma, metabolic acidosis |
| **Liraglutide and semaglutide** | **GLP-1 receptor agonist** that ↓ hypothalamic appetite, slows gastric emptying, ↑ insulin, and ↓ glucagon | ~6.1% (liraglutide) and **~13%** (semaglutide) | Transient nausea and GI symptoms<br>Semaglutide is weekly or oral |
| **Tirzepatide** | **Dual GIP and GLP-1 receptor agonist** | **~18%** | GI events during dose escalation |
| **Orforglipron** | Oral nonpeptide GLP-1 agonist | ~9% | GI side effects |
| **Bariatric surgery** *(benchmark)* | Anatomic change plus a gut hormone shift | **25–35%** | Highest durability and magnitude |

#### Why the pattern occurs

- **Weight regain after dieting**
    - Fat loss reduces circulating **leptin** and removes inhibition of orexigenic NPY pathways
    - **Ghrelin** rises and satiety hormones (PYY, GLP-1) fall
    - **Adaptive thermogenesis** lowers resting energy expenditure
    - The brain defends the higher weight as if it were starvation
- **GLP-1 and GIP agonists break the regain loop**
    - They supply sustained pharmacologic satiety signaling at the hypothalamus and delay gastric emptying
    - They counteract the post-weight-loss hunger surge instead of relying on willpower alone

#### Common confusions and exceptions

- Exam-scope cue
    - Detailed leptin to POMC versus NPY and AgRP molecular cascades are *not* required for the module exam
    - Knowing POMC activation for **naltrexone and bupropion** and **setmelanotide** is part of the pharmacology
    - Setmelanotide treats POMC, PCSK1, or LEPR deficiency and Bardet-Biedl syndrome
- **Metformin** is *not* an FDA-approved anti-obesity medication in the lecture list
- **Hypothalamic lesion quick check**
    - **Lateral** nucleus lesion causes anorexia
    - **Ventromedial** nucleus lesion causes hyperphagia and obesity
- Pipeline context
    - Triple agonists such as **retatrutide** combine GLP-1, GIP, and glucagon activity
    - Amylin combinations are also in development

#### Retrieval prompts

- Why does plasma glucose stay steady during prolonged exercise even though plasma insulin falls
- A patient loses 12% of body weight by calorie restriction alone and rapidly regains it. Name 3 neurohormonal changes driving that regain
- Rank orlistat, naltrexone/bupropion, phentermine/topiramate, semaglutide, tirzepatide, and bariatric surgery by approximate weight-loss efficacy, and name one unique safety limit for each

*Further reading:* [[Endo/Study Material/Integration/Energy Homeostasis, Fuel Switching, and Anti-Obesity Therapy|Energy Homeostasis, Fuel Switching, and Anti-Obesity Therapy]] · [[Endo/Other/Study Material/Concepts/Fuel Use in Fed Fasting and Exercise States|Fuel Use in Fed Fasting and Exercise States]] · [[Endo/Other/Study Material/Concepts/Appetite Hormones and Hypothalamic Nuclei|Appetite Hormones and Hypothalamic Nuclei]] · [[Endo/Other/Study Material/Concepts/Anti-Obesity Medication Mechanisms and Efficacy|Anti-Obesity Medication Mechanisms and Efficacy]] · [[Endo/Other/Study Material/Concepts/Weight Regain and Neurohormonal Adaptation|Weight Regain and Neurohormonal Adaptation]] · [[Endo/Lecture/E20 Physiology of Energy Homeostasis - Integration of Metabolism - Detailed Notes|E20]] · [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes|E21]] · [[Endo/Lecture/E22 Body Weight Control - Detailed Notes|E22]] · [[Endo/Lecture/EX RXBricks/EX.12 Energy Homeostasis, Endocrine Pancreas and Neurohormonal Regulation of Appetite - Detailed Notes|EX.12]] (review questions 1–14 on ghrelin, leptin, adiponectin, VMH and LH nuclei, GLP-1 and GIP, sprint, fasting, and exercise fuel switching, and GLUT4) · [[Endo/Lecture/E36 Quiz 2 - Detailed Notes#Question routes by topic|E36 Quiz 2 review]] (Q11, Q16, Q19, and Q26–Q29 connect fed and fasting switches, local versus exported glucose, and leptin-linked appetite and energy expenditure)

## 4. SIADH, diabetes insipidus, and water balance workup

*Split dysnatremias and polyuria through one collecting-duct receptor switch (V2 → AQP2), then pair desmopressin/copeptin testing with slow chronic correction rules*

### SIADH, Diabetes Insipidus, and Water Balance Workup

> [!abstract]
> - AVP (made in SON/PVN, co-released with **copeptin**) responds to a **1–2% osmolality rise** before thirst (~288–294 mOsm/kg), inserting apical **AQP2** via V<sub>2</sub>/cAMP/PKA.
> - **Central DI** (↓ AVP, U<sub>osm</sub> ~doubles post-dDAVP, stimulated copeptin <4.9 pmol/L) separates from **nephrogenic DI** (↑↑ copeptin >21.4 pmol/L, minimal dDAVP response; lithium, hypercalcemia, hypokalemia) and **primary polydipsia**.
> - **SIADH** causes euvolemic hypotonic hyponatremia with concentrated urine and ↑ U<sub>Na</sub> (SCLC, CNS/lung, SSRIs/carbamazepine/cyclophosphamide/NSAIDs); avoid early long-acting dDAVP in the **post-op triphasic response** (DI → SIADH → permanent DI).

*Further reading:* [[Endo/Study Material/Integration/SIADH, Diabetes Insipidus, and Water Balance Workup|SIADH, Diabetes Insipidus, and Water Balance Workup]] · [[Endo/Study Material/Conditions/Comparator/Pituitary and Water Balance Disorders|Pituitary and Water Balance Disorders]] · [[Endo/Other/Study Material/Concepts/AVP Deficiency Versus SIADH|AVP Deficiency Versus SIADH]] · [[Endo/Other/Study Material/Concepts/Postoperative Triphasic AVP Response|Postoperative Triphasic AVP Response]] · [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes|E7]] · [[Endo/Lecture/E11 Pituitary Diseases - Detailed Notes|E11]] · [[Endo/Lecture/EX RXBricks/EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes|EX.5]] · [[Renal/Renal Hub|Renal Hub]] · [[Pulmonary/Pulmonary Hub|Pulmonary Hub]]

## 5. Cushing syndrome and adrenal insufficiency workup

*Confirm cortisol excess or deficiency first, use plasma ACTH to separate pituitary/ectopic from adrenal disease, and pair aldosterone/K⁺ with CAH precursor blocks*

### Cushing Syndrome and Adrenal Insufficiency Workup

> [!abstract]
> - Confirm Cushing with ≥2 abnormal screens (1 mg overnight DST >1.8 µg/dL, 24h UFC, late-night salivary cortisol) after excluding exogenous steroids, then branch on **ACTH** (<5 pg/mL = adrenal; >20 pg/mL = pituitary Cushing disease vs. ectopic ACTH on high-dose DST/IPSS).
> - **Primary AI (Addison)** loses cortisol + aldosterone (↓ Na⁺, ↑ K⁺, ↑↑ ACTH/MSH hyperpigmentation → hydrocortisone + fludrocortisone); **central AI** preserves aldosterone (glucocorticoid only). Treat acute crisis immediately with **IV NS + D5 + high-dose IV hydrocortisone**.
> - CAH blocks split cleanly: **21-OH** (↑ 17-OHP, salt-wasting + virilization), **11β-OH** (↑ DOC → HTN, ↓ K⁺ + virilization), **17α-OH** (↑ DOC → HTN, ↓ K⁺ + ↓ sex steroids).

*Further reading:* [[Endo/Study Material/Integration/Cushing Syndrome and Adrenal Insufficiency Workup|Cushing Syndrome and Adrenal Insufficiency Workup]] · [[Endo/Study Material/Conditions/Comparator/Adrenal Disorders|Adrenal Disorders]] · [[Endo/Study Material/Drugs/Drug Comparator|Drug Comparator]] · [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes|E24]] · [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes|E25]] · [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes|E27]] · [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes|E30]] · [[Endo/Lecture/EX RXBricks/EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes|EX.8]]

## 6. DKA, HHS, and diabetes therapy escalation

*Separate insulin-absent ketoacidosis (DKA) from insulin-sufficient hyperosmolarity (HHS), sequence resuscitation safely, and choose T2DM drugs by cardiorenal goals*

### DKA, HHS, and Diabetes Therapy Escalation

> [!abstract]
> - **DKA** (↑ AG metabolic acidosis, ↑ ketones/β-hydroxybutyrate; or euglycemic DKA on SGLT2i) vs. **HHS** (extreme glucose/osmolality without significant ketosis); treat in strict order: **IV normal saline first → verify/replace K⁺ → IV regular insulin infusion (no pediatric bolus) → dextrose when glucose falls**.
> - Escalate T2DM therapy around organ protection: **metformin** (1st-line E29, hold if eGFR <30), **SGLT2i** (HF + CKD; watch Fournier's gangrene & euglycemic DKA), **GLP-1/GIP agonists** (ASCVD + weight + CKD; thyroid C-cell/MTC boxed warning), **DPP-4i** (weight neutral), **SUs** (prolonged hypoglycemia → octreotide; masked by propranolol), **TZDs** (worsen CHF, fractures).

*Further reading:* [[Endo/Study Material/Integration/DKA, HHS, and Diabetes Therapy Escalation|DKA, HHS, and Diabetes Therapy Escalation]] · [[Endo/Study Material/Conditions/Comparator/Diabetes Mellitus|Diabetes Mellitus]] · [[Endo/Study Material/Drugs/Drug Comparator|Drug Comparator]] · [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes|E28]] · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|E31]] · [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes|E32]] · [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|E35]] · [[Endo/Lecture/EX RXBricks/EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes|EX.11]]

## 7. MEN syndromes and neuroendocrine tumor pathways

*Link germline tumor-suppressor vs. RET gain-of-function genetics to mandatory pre-op pheochromocytoma screening and functional PNET/carcinoid markers*

### MEN Syndromes and Neuroendocrine Tumor Pathways

> [!abstract]
> - **MEN 1** (*MEN1*/menin, 11q13: parathyroid, pituitary, pancreatic NETs) & **MEN 4** (*CDKN1B*/p27) vs. **HPT-JT** (*CDC73*/parafibromin: 10–15% parathyroid carcinoma, jaw lesions) vs. **MEN 2A/2B** (*RET* 10q11.2 gain-of-function RTK: MTC + pheochromocytoma ± parathyroid in 2A vs. mucosal neuromas + marfanoid + normal Ca²⁺ in 2B).
> - **MTC rule:** Offer germline *RET* testing to all MTC patients, follow **calcitonin/CEA** (I-131 & Tg useless), **exclude pheochromocytoma before thyroid surgery**, and treat pheochromocytoma with **α-blockade (phenoxybenzamine) BEFORE β-blockade**.
> - Functional NET clues: **insulinoma** (↑ insulin + ↑ C-peptide), **exogenous insulin** (↑ insulin + ↓ C-peptide), **glucagonoma** (necrolytic migratory erythema), **VIPoma** (WDHA), **carcinoid** (flushing, diarrhea, wheezing, tricuspid murmur, ↑ 5-HIAA).

*Further reading:* [[Endo/Study Material/Integration/MEN Syndromes and Neuroendocrine Tumor Pathways|MEN Syndromes and Neuroendocrine Tumor Pathways]] · [[Endo/Study Material/Conditions/Comparator/MEN Syndromes and Neuroendocrine Tumors|MEN Syndromes and Neuroendocrine Tumors]] · [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes|E17]] · [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes|E18]] · [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes|E25]] · [[Endo/Lecture/EX RXBricks/EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes|EX.9]] · [[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]]
