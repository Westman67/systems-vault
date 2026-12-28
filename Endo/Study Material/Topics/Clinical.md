---
title: Clinical
type: completed-topic
system: Endo
bucket: Clinical
status: complete
source: Endo/Other/Study Material/Topics/Endo - Clinical.md
cssclasses:
  - study-guide
aliases:
  - "Endo - Clinical - Completed"
---

# Clinical

> [!abstract] How to use this review
> - Start with the clinical presentation, red flags, and bedside clues, then move through differential diagnosis, severity thresholds, first-line treatment, and escalation
> - Organized by endocrine axis and clinical problem rather than lecture chronology, consolidating all clinical teaching from the [[Endo/Other/Study Material/Topics/Endo - Clinical|running Clinical Topic]] alongside verified figures from the [[Endo/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
> - **Bold** marks high-yield clinical clues, diagnostic thresholds, first-line choices, emergency sequences, and lecturer-emphasized exam priorities
> - Link out to Concept, Drug, and Comparator notes for deeper mechanisms and complete pharmacology tables, or return to [[Endo/Other/Study Material/Topics/Endo Topics Index|Topics Index]] and [[Endo/Endo Hub|Endo Hub]]

## 1. Hypothalamic, pituitary, and water balance presentations

*Start at the top of the endocrine hierarchy, where pituitary masses, stalk compression, prolactin or growth hormone excess, and water-balance failure present as visual, reproductive, growth, or electrolyte disorders.*

<!-- exam-guidance:E34:emphasized:start -->
- **Explicitly emphasized** — **In men with hyperprolactinemia, galactorrhea is rare and hypogonadism (decreased libido, infertility, lower lean muscle mass) is typical**, and **estrogen is the active sex steroid in bone in men as well as women** <!-- emphasis-id:E34-EMPH-02 -->
    - Source [[Endo/Lecture/E34 Endocrine Mystery Illness Exercise - Detailed Notes.md|E34 lecture note]] · Tran pp. 2–3, RLS pp. 16–19
- **Explicitly emphasized** — **GH-secreting macroadenoma before epiphyseal fusion causes gigantism, with acromegalic cardiomyopathy, refractory arthropathy, obstructive sleep apnea (OSA), and up to 40% risk of type 2 diabetes** <!-- emphasis-id:E34-EMPH-05 -->
    - Source [[Endo/Lecture/E34 Endocrine Mystery Illness Exercise - Detailed Notes.md|E34 lecture note]] · Tran pp. 5–6, RLS pp. 29–35
<!-- exam-guidance:E34:emphasized:end -->

### Sellar mass effects and hypopituitarism

- **Anterior pituitary macroadenomas (> 1 cm)** cause four structural syndromes
    - **Compression of normal anterior pituitary** leads to **hypopituitarism**, losing **gonadotrophs (FSH and LH) and somatotrophs (GH) earliest** while **thyrotrophs (TSH) and corticotrophs (ACTH) hold out longest**
    - **Stalk compression** impairs tonic hypothalamic dopamine delivery, causing **stalk-effect hyperprolactinemia**
    - **Optic chiasm compression** produces **bitemporal hemianopsia** or superior temporal quadrantanopsia
    - **Headaches** are nonspecific and often resolve after resection
- **Nonfunctioning pituitary adenomas are almost always gonadotroph adenomas** without clinical hypergonadism
- **Central diabetes insipidus is very rare from an anterior pituitary adenoma** even with stalk compression, whereas **suprasellar lesions such as craniopharyngioma** frequently damage posterior AVP neurons
- **Pituitary apoplexy** (sudden hemorrhage into an adenoma causing worst headache of life and visual defects) is a **neurosurgical and endocrine emergency** requiring immediate **corticosteroid replacement** and decompression
- **Confirm each lost pituitary axis by measuring the pituitary hormone alongside its target-organ hormone**, and **always start glucocorticoid replacement before levothyroxine** to avoid precipitating adrenal crisis

| Lost axis | Confirming findings | Clinical replacement |
|---|---|---|
| **Adrenal** | Morning cortisol **3 mcg/dL or less**, or **under 18 mcg/dL** after cosyntropin, with low or inappropriately normal ACTH | **Hydrocortisone or prednisone** first<br>no fludrocortisone needed in central disease |
| **Thyroid** | Low **free T4** with low or inappropriately normal **TSH** | **Levothyroxine** titrated to upper-normal free T4<br>after glucocorticoids are started |
| **Gonadal** | Low estradiol with unelevated FSH, or low testosterone with unelevated LH | Estrogen with progesterone, testosterone, or gonadotropins for fertility |
| **Growth hormone** | Low **IGF-1** and abnormal stimulation test | Recombinant GH while growth plates remain open or for adult body composition |

![[Endo/Other/Media/E34 - Endocrine Mystery Illness Exercise/Large Sellar Mass Gadolinium MRI with caption - Radiograph.webp|560]]

*Lecture Slides, E34 · Coronal and sagittal gadolinium MRI of a large gonadotroph macroadenoma elevating the optic chiasm*

### Hyperprolactinemia and prolactinoma management

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    P1["<b>Elevated prolactin</b>"] --> P2["Exclude pregnancy, lactation,<br/>D2-blocker drugs, severe primary hypothyroidism,<br/>and renal failure"]
    P2 --> P3{"Pituitary MRI findings<br/>and prolactin level"}
    P3 -- "Micro- or macroprolactinoma<br/>(often above 200 ng/mL)" --> P4["<b>Dopamine agonist first-line</b><br/>cabergoline or bromocriptine"]
    P3 -- "Stalk deviation with<br/>modest prolactin rise" --> P5["<b>Stalk effect from sellar mass</b><br/>evaluate axes and chiasm"]
    P4 --> P6{"Pregnancy confirmed?"}
    P6 -- "Yes" --> P7["<b>Stop dopamine agonist</b><br/>monitor headaches and visual fields"]
    P6 -- "Asymptomatic microadenoma,<br/>no fertility goal" --> P8["Observe or use combined OCPs<br/>reserve surgery if refractory"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    class P1,P2,P5 proc
    class P3,P6 dec
    class P4,P8 out
    class P7 warn
```

*Decision pathway · working up hyperprolactinemia and managing prolactinomas before and during pregnancy*

> [!example] Course case · 29-year-old woman with prolactin microadenoma
> - Presents with **2 years of infertility**, **anovulation** (irregular heavy anovulatory cycles), and **1 month of bilateral galactorrhea**
> - Labs show **prolactin 95 μg/L**, **negative hCG**, and **normal TSH, testosterone, and IGF-1**, excluding pregnancy, primary hypothyroidism, PCOS, and acromegaly
> - Brain MRI shows a **0.6 cm (6 mm) pituitary microadenoma without stalk deviation**, and she takes no dopamine-blocking drugs, confirming a **prolactin-secreting microadenoma**

- **Hyperprolactinemia suppresses hypothalamic Kiss1 neurons, kisspeptin, and GnRH, lowering LH and FSH**
    - Causes **hypogonadotropic hypogonadism** and **estrogen-deficiency osteoporosis in both women and men**
    - **Premenopausal women** commonly have galactorrhea, irregular anovulatory cycles, and infertility
    - **Men** rarely have galactorrhea and present with **decreased libido, infertility, and reduced lean muscle mass**
- **Exclude non-prolactinoma causes** before attributing hyperprolactinemia to a tumor
    - **Dopamine D2 antagonists** include first-generation antipsychotics, **risperidone, paliperidone**, and regular **metoclopramide**, alongside clomipramine and methyldopa
    - **Severe primary hypothyroidism** raises TRH to stimulate lactotrophs, while **stalk compression**, estrogen, and renal insufficiency also raise prolactin
    - Familial prolactinomas warrant screening for **autosomal dominant MEN1**
- **First-line therapy for macroprolactinomas, neurologic compression, hypogonadism, bone risk, or bothersome galactorrhea is a dopamine agonist** (**cabergoline** or bromocriptine) rather than surgery
    - **Cabergoline shrinks prolactinomas in about 85%**, normalizing prolactin and restoring ovulation
    - **Stop cabergoline or bromocriptine once pregnancy is confirmed** and monitor pregnancy by **headaches and visual fields rather than serum prolactin**
    - Asymptomatic microprolactinomas with regular menses may be observed or treated with combined oral contraceptives, reserving **transsphenoidal surgery** for agonist-refractory or invasive macroadenomas

![[Endo/Other/Media/E34 - Endocrine Mystery Illness Exercise/Lactotroph Macroadenoma Shrinkage with Cabergoline with caption - Radiograph.webp|560]]

*Lecture Slides, E34 · Serial gadolinium MRI showing dramatic macroprolactinoma shrinkage and prolactin drop from 7248 to 9.2 ng/mL on cabergoline*

### Growth hormone excess and acromegaly or gigantism

> [!example] Course case · Pituitary gigantism in a 17-year-old
> - Presents at **7 ft 3 in** after 6 years of rapid linear growth, enlarged hands and feet, hyperhidrosis, **frontal bossing, prominent jaw, macroglossia, teeth gaps**, and **bitemporal hemianopsia** from a **GH-secreting macroadenoma**
> - Open epiphyses produce **gigantism**, whereas closed adult epiphyses produce **acromegaly** (thickened nose, ears, fingers, and jaw without increased height)

- **Screen suspected GH excess with an age- and sex-adjusted serum IGF-1**, because random GH fluctuates and is non-diagnostic
- **Confirm with a 75 g oral glucose tolerance test**, where **failure of GH to suppress below 1.0 ng/mL** (staying above 2.0 ng/mL in 85%) confirms autonomous secretion
- **Monitor systemic complications** including **acromegalic cardiomyopathy**, **refractory arthropathy** (often persists despite GH control), **obstructive sleep apnea**, and **up to 40% risk of type 2 diabetes**
- **Transsphenoidal surgery is first-line** (curing over 85% of microadenomas, 40–50% of macroadenomas, and ~20% with GH > 30 ng/mL or cavernous sinus invasion), with **octreotide**, **pegvisomant**, or dopamine agonists for residual disease

![[Endo/Other/Media/E11 - Pituitary Diseases/Facial Features of Acromegaly - Clinical Photo.webp|380]]

*Lecture Slides, E11 · Facial features of acromegaly showing thickened nose, prominent jaw, prognathism, and frontal bossing*

### Water balance emergencies, DI, SIADH, and postoperative course

| Clinical state | Serum and urine pattern | Diagnostic discriminator | Bedside management and escalation |
|---|---|---|---|
| **AVP deficiency (central DI)** | Hypernatremia or high-normal Na⁺<br>**serum osmolality > 300, urine < 300 mOsm/kg** | **Aqueous vasopressin about doubles urine osmolality**<br>low copeptin | **Desmopressin** (V2-selective)<br>**restrict fluid after dosing** to prevent fatal hyponatremia |
| **AVP resistance (nephrogenic DI)** | Hypernatremia with dilute polyuria | **Minimal response to aqueous vasopressin**<br>**baseline copeptin > 21.4 pmol/L** | Correct hypercalcemia, hypokalemia, or lithium exposure<br>ensure free-water access |
| **SIADH** | **Hyponatremia** with concentrated urine despite low tonicity | Exclude hypovolemia, adrenal insufficiency, and hypothyroidism | **Fluid restriction** or **tolvaptan** (V2 blocker)<br>**correct Na⁺ slowly** to prevent osmotic demyelination |

- **Chronic hypernatremia must be corrected no faster than 0.5 mmol/L per hour**, because rapid lowering draws water into brain cells holding idiogenic osmoles and causes **cerebral edema**
- **Postoperative transsphenoidal surgery can trigger a triphasic water-balance response**
    - **Phase 1 (0.5–2 days)** is transient DI from edema and vascular shock, **phase 2 (1–10 days)** is **SIADH** from stored AVP leaking from dying neurons, and **phase 3** is **permanent DI** if 80–90% of AVP neurons are lost
    - **Avoid long-acting desmopressin early postoperatively** because abrupt transition into phase 2 SIADH risks dangerous hyponatremia

![[Endo/Other/Media/E7 - Posterior Pituitary Hormones/Triple Phase Response After Neurosurgery - Diagram.webp|560]]

*Lecture Slides, E7 · Triphasic water-balance response after pituitary surgery moving from early DI to SIADH to permanent DI*

*Further reading:* [[Endo/Other/Study Material/Concepts/Hypopituitarism Evaluation and Replacement|Hypopituitarism Evaluation and Replacement]] · [[Endo/Other/Study Material/Concepts/Acromegaly Diagnosis and Treatment|Acromegaly Diagnosis and Treatment]] · [[Endo/Other/Study Material/Concepts/AVP Deficiency Versus SIADH|AVP Deficiency Versus SIADH]] · [[Endo/Other/Study Material/Concepts/Polyuria and Polydipsia Workup|Polyuria and Polydipsia Workup]] · [[Endo/Other/Study Material/Concepts/Hypernatremia Evaluation and Correction|Hypernatremia Evaluation and Correction]] · [[Endo/Other/Study Material/Concepts/Postoperative Triphasic AVP Response|Postoperative Triphasic AVP Response]] · [[Endo/Study Material/Conditions/Comparator/Pituitary and Water Balance Disorders|Pituitary and Water Balance Comparator]] · [[Endo/Lecture/E34 Endocrine Mystery Illness Exercise - Detailed Notes|Detailed E34 teaching]] · [[Endo/Lecture/E11 Pituitary Diseases - Detailed Notes|Detailed E11 note]] · [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes|Detailed E5 note]] · [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes|Detailed E6 note]] · [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes|Detailed E7 note]]

## 2. Thyroid and parathyroid-bone clinical care

*Move from central pituitary control to peripheral neck and skeletal disorders, where thyroid emergencies, nodule workup, albumin-corrected calcium, PTH, and fracture risk drive surgical versus medical care.*

### Thyroid replacement, antithyroid selection, and emergencies

- **Hypothyroidism** is treated with **once-daily oral levothyroxine on an empty stomach** titrated to TSH
    - Start slowly in older patients or those with cardiac disease, and expect higher dose needs in **pregnancy** (rising TBG) or with aluminum antacids and carbamazepine
    - **Myxedema coma** (hypothermia, hypoventilation, altered mental status) is a medical emergency treated with **IV levothyroxine loading plus IV corticosteroids**
- **Hyperthyroidism management** depends on etiology, pregnancy, and orbitopathy
    - **Methimazole** is preferred for most patients, whereas **propylthiouracil (PTU) is preferred in the first trimester of pregnancy** despite its hepatotoxicity boxed warning
    - **Agranulocytosis** is the most dangerous thioamide toxicity, so **stop the drug immediately and check a CBC if fever or sore throat develops**
    - **Beta-blockers** control adrenergic symptoms in all hyperthyroid states (use diltiazem or verapamil if asthma precludes beta-blockade)
    - **Destructive thyroiditis** (subacute granulomatous de Quervain with high ESR/pain treated by NSAIDs/steroids, or painless postpartum thyroiditis) leaks stored hormone and receives **supportive care rather than thioamides or radioactive iodine**
    - **Radioactive iodine** is contraindicated in pregnancy and can worsen **Graves orbitopathy**, which improves with **smoking cessation** and **teprotumumab**
- **Thyroid storm** (fever, tachycardia/arrhythmias/heart failure, agitation/delirium/coma) is treated immediately with **a thioamide first, iodide (SSKI or Lugol solution) 1 hour later, propranolol, and IV hydrocortisone**

![[Endo/Other/Media/E15 - Treatment of Thyroid Disorders/Thyroid Storm Drugs and Doses Table - Diagram.webp|600]]

*Lecture Slides, E15 · Thyroid storm clinical features and sequence of antithyroid, beta-blocker, iodide, and hydrocortisone therapy*

### Thyroid nodule evaluation and cancer care

- **Work up a thyroid nodule in sequence** with history and neck exam, **TSH**, and **neck ultrasound**
    - If **TSH is suppressed**, order a **radionuclide uptake scan** (hot nodules are rarely malignant, whereas cold nodules are mostly benign and still require ultrasound/FNA triage)
    - **Fine-needle aspiration (FNA)** diagnoses **papillary thyroid carcinoma** (nuclear grooves, Orphan Annie nuclei, psammoma bodies) but cannot distinguish follicular/oncocytic adenoma from carcinoma because surgical histology is needed to prove **capsular or vascular invasion**
- **High-acuity neck mass emergencies**
    - **Anaplastic thyroid carcinoma** presents in older adults as a rapidly enlarging hard mass with stridor, dysphagia, or hoarseness, so **secure the airway first** and test for *BRAF* V600E (dabrafenib plus trametinib)
    - **Primary thyroid lymphoma** (linked to Hashimoto thyroiditis) also grows rapidly and is diagnosed by **core biopsy** for lymphoma therapy rather than routine thyroidectomy
- **Medullary thyroid carcinoma** arises from C cells, is followed with **calcitonin and CEA**, requires **germline *RET* testing**, and mandates **excluding pheochromocytoma before thyroid surgery in MEN2**

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Diagnostic Approach to a Thyroid Nodule - Algorithm.webp|640]]

*Lecture Slides, E18 · Stepwise clinical diagnostic approach to a thyroid nodule*

### Corrected calcium, hypercalcemia, and PHPT surgical criteria

$$\text{Corrected calcium (mg/dL)} = \text{measured total calcium (mg/dL)} + 0.8 \times \bigl(4.0 - \text{serum albumin (g/dL)}\bigr)$$

- **Always measure albumin with total calcium**, or order **ionized calcium** directly when albumin or acid-base status is abnormal (acidemia raises and alkalemia lowers ionized calcium)
    - Worked check from the clinical case session (`7.6 mg/dL` total calcium with `2.2 g/dL` albumin) yields $7.6 + 0.8 \times (4.0 - 2.2) = \mathbf{9.0\ \text{mg/dL}}$, revealing **pseudohypocalcemia from hypoalbuminemia** rather than true hypocalcemia

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    C1["<b>Hypercalcemia confirmed</b><br/>corrected Ca over 10.5 mg/dL<br/>(symptoms often over 12 mg/dL)"] --> C2["<b>Order concurrent intact PTH</b><br/>and serum phosphate"]
    C2 -- "PTH high or<br/>inappropriately normal" --> C3["<b>PTH-mediated</b><br/>check 24-h urine Ca and family history"]
    C2 -- "PTH suppressed" --> C4["<b>Non-PTH-mediated</b><br/>evaluate malignancy (PTHrP, osteolysis),<br/>calcitriol, vitamin D, drugs"]
    C3 -- "Low urine Ca<br/>(clearance ratio 0.01 or less)" --> C5["<b>FHH (CaSR defect)</b><br/>no parathyroidectomy"]
    C3 -- "Elevated urine Ca<br/>or any 1 PHPT criterion" --> C6["<b>Primary hyperparathyroidism</b><br/>parathyroidectomy if any 1 surgical criterion"]
    C1 -. "Severe (14 mg/dL or more) or<br/>symptomatic" .-> C7["<b>Treat simultaneously</b><br/>IV saline, SC calcitonin (24–48 h),<br/>IV zoledronic acid (3–4 days)"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    class C1,C3,C4 proc
    class C2 dec
    class C5,C6 out
    class C7 warn
```

*Decision pathway · albumin-corrected hypercalcemia workup, FHH exclusion, and acute severity escalation*

- **Asymptomatic primary hyperparathyroidism (PHPT) warrants parathyroid surgery if any one criterion is met**
    - **Serum calcium** more than **1 mg/dL above the upper limit of normal**
    - **Skeleton** with DXA **T-score −2.5 or lower** at lumbar spine, total hip, femoral neck, or distal third radius, or a **vertebral fracture** on imaging (use **Z-scores** in premenopausal women and men under 50)
    - **Kidney** with **eGFR below 60 mL/min/1.73 m²**, 24-hour urine calcium **above 250 mg/day in women or 300 mg/day in men**, or **nephrolithiasis or nephrocalcinosis**
    - **Age under 50 years** (plus surveillance impractical/declined or patient preference absent contraindications)
- **Before parathyroidectomy, always exclude familial hypocalciuric hypercalcemia (FHH)** using 24-hour urinary calcium, fractional excretion (<= 0.01), and family history, because **FHH requires no surgery**
    - Screen for hereditary syndromes (MEN1, MEN2A, MEN4, HPT-JT) when age is under 45, multiple glands are involved, parathyroid carcinoma is suspected, or family history is positive
- **Severe hypercalcemia (>= 14 mg/dL or acute neuro/cardiac/renal symptoms)** requires simultaneous evaluation and treatment with **IV normal saline**, **subcutaneous calcitonin** (acts rapidly over 24–48 h before tachyphylaxis), and **IV zoledronic acid** (acts in 3–4 days), with dialysis as a last resort

![[Endo/Other/Media/E23 - Mineral Metabolism Disorders - Clinical Case Study/Asymptomatic PHPT Surgical Indications - Table.webp|620]]

*Lecture Slides, E23 · Surgical indications in asymptomatic primary hyperparathyroidism*

### Hypocalcemia stabilization and osteoporosis treatment thresholds

- **Hypocalcemia** lowers neuronal sodium-channel threshold, producing **perioral/acral paresthesias**, **Chvostek** and **Trousseau signs**, **carpopedal spasm, laryngospasm, bronchospasm, seizures**, and **QT prolongation on ECG**
    - **Order PTH, phosphate, vitamin D, and magnesium** first, because **both low and high magnesium suppress PTH** and hypocalcemia will not resolve until **hypomagnesemia is corrected**
    - **Postoperative hypocalcemia** typically develops within **24–48 hours** after thyroidectomy or parathyroidectomy
    - **Administer IV calcium** for **carpopedal spasm, laryngospasm, bronchospasm, seizures, prolonged QTc, or acute corrected calcium 7.5 mg/dL or lower** (do not give IV calcium for asymptomatic mild hypocalcemia)
    - Chronic **hypoparathyroidism or renal failure** requires **calcitriol plus oral calcium** because 1-alpha-hydroxylation fails
- **Osteoporosis is diagnosed by a fragility fracture or DXA T-score of −2.5 or lower** (osteopenia is −1.0 to −2.5)
    - **Start pharmacologic treatment** in postmenopausal women and men age 50 or older who meet **any** threshold below
    - History of **hip or vertebral fracture**
    - Femoral-neck or spine **T-score −2.5 or lower** after excluding secondary causes (hyperthyroidism, PHPT, glucocorticoids, malabsorption)
    - **Osteopenia (T-score between −1.0 and −2.5)** when calculated **10-year hip fracture risk is 3% or more** or **10-year major osteoporotic fracture risk is 20% or more**
- **Match osteoporosis therapy to kidney function, GI tolerance, and fracture severity**
    - **Nitrogen bisphosphonates** (alendronate, zoledronic acid) are first-line but are **avoided below eGFR 30**, require empty-stomach upright dosing, and carry rare **osteonecrosis of the jaw** (extract teeth 3–6 months before starting) and atypical femur fractures
    - Use **IV zoledronic acid/ibandronate or SC denosumab** for severe GERD, and choose **denosumab** when **eGFR is below 30**
    - For severe osteoporosis with fractures, build bone first with **teriparatide or abaloparatide** (up to 2 years) or **romosozumab** (anti-sclerostin, 12 months), then consolidate with an antiresorptive
    - **Paget disease** (men > 60 with elevated ALP) is treated with **bisphosphonates** and **not denosumab**

| ![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Hypocalcemia Arm with Blood Pressure Cuff - Diagram.webp\|260]] | ![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Hypocalcemia Facial Tap Illustration - Diagram.webp\|260]] |
|:--:|:--:|
| *Lecture Slides, E16 · Trousseau sign with cuff-induced carpal spasm* | *Lecture Slides, E16 · Chvostek sign on facial nerve tapping* |

![[Endo/Other/Media/E23 - Mineral Metabolism Disorders - Clinical Case Study/Osteoporosis Pharmacotherapy Thresholds - Table.webp|600]]

*Lecture Slides, E23 · Pharmacologic treatment thresholds in osteoporosis and osteopenia*

*Further reading:* [[Endo/Other/Study Material/Concepts/Thyroid Function Test and Uptake Patterns|Thyroid Function Test and Uptake Patterns]] · [[Endo/Other/Study Material/Concepts/Thyroid Nodule Work-up and Thyroid Cancer Staging|Thyroid Nodule Work-up and Thyroid Cancer Staging]] · [[Endo/Other/Study Material/Concepts/Antithyroid Drugs and Thyroid Hormone Therapy|Antithyroid Drugs and Thyroid Hormone Therapy]] · [[Endo/Other/Study Material/Concepts/Serum Calcium Fractions and pH Effects|Serum Calcium Fractions and pH Effects]] · [[Endo/Other/Study Material/Concepts/Familial Hypocalciuric Hypercalcemia Versus Primary Hyperparathyroidism|FHH Versus Primary Hyperparathyroidism]] · [[Endo/Other/Study Material/Concepts/Hypocalcemia Causes and Management|Hypocalcemia Causes and Management]] · [[Endo/Other/Study Material/Concepts/Osteoporosis Diagnosis and Treatment Thresholds|Osteoporosis Diagnosis and Treatment Thresholds]] · [[Endo/Other/Study Material/Concepts/Osteoporosis and Paget Disease Drug Therapy|Osteoporosis and Paget Disease Drug Therapy]] · [[Endo/Study Material/Integration/Thyroid Function Tests, Uptake, and Treatment Selection|Thyroid Integration]] · [[Endo/Study Material/Integration/Hypercalcemia and Calcium-Phosphate Workup|Hypercalcemia Integration]] · [[Endo/Study Material/Conditions/Comparator/Thyroid Disorders|Thyroid Comparator]] · [[Endo/Study Material/Conditions/Comparator/Calcium and Bone Disorders|Calcium and Bone Comparator]] · [[Endo/Lecture/E23 Mineral Metabolism Disorders - Clinical Case Study - Detailed Notes|E23 detailed note]] · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes|E15 detailed note]] · [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes|E16 detailed note]] · [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes|E18 detailed note]] · [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes|E19 detailed note]]

## 3. Adrenal disorders, crisis, and incidentaloma management

*Follow the adrenal layers from cortex to medulla, pairing blood pressure, potassium, skin, and imaging clues to distinguish primary versus central adrenal insufficiency, Cushing syndrome, CAH, hyperaldosteronism, pheochromocytoma, and incidentalomas.*

<!-- exam-guidance:E30:emphasized:start -->
- **Explicitly emphasized** — **Hyperpigmentation and hyperkalemia distinguish primary from central adrenal insufficiency, and only primary disease needs mineralocorticoid replacement** <!-- emphasis-id:E30-EMPH-02 -->
    - Source [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes.md|E30 lecture note]] · RLS p. 37
<!-- exam-guidance:E30:emphasized:end -->
<!-- exam-guidance:E24:emphasized:start -->
- **Explicitly testable** — **Explaining Addison disease versus Cushing syndrome findings** is probably on the exam and is board material <!-- emphasis-id:E24-EMPH-16 -->
    - Source [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes.md|E24 lecture note]] · Tran 2 p. 12, RLS pp. 76–81
<!-- exam-guidance:E24:emphasized:end -->
<!-- exam-guidance:E25:emphasized:start -->
- **Explicitly emphasized** — **Lesion size, hormonal function, and suspicious imaging characteristics decide whether an adrenocortical adenoma is observed or resected** <!-- emphasis-id:E25-EMPH-04 -->
    - Source [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes.md|E25 lecture note]] · Lecture Slides p. 31, RLS p. 43
- **Explicitly emphasized** — **Pheochromocytoma must be excluded before thyroid surgery in MEN2 because anesthesia and surgical manipulation can precipitate a catecholamine crisis, and alpha-blockade comes before beta-blockade** (recalled from the E18 emphasis) <!-- emphasis-id:E25-EMPH-08 -->
    - Source [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes.md|E25 lecture note]] · Lecture Slides p. 42, RLS pp. 55–56
<!-- exam-guidance:E25:emphasized:end -->

### Addison disease versus Cushing syndrome and adrenal crisis

| Feature | **Addison disease (Patient A)** | **ACTH-dependent Cushing syndrome (Patient C)** |
|---|---|---|
| **Weight and body habitus** | **Weight loss** (15 lb), extreme fatigue, sparse axillary/pubic hair | **Central weight gain** (30 lb in face/trunk), **thin weak limbs** |
| **Skin clues** | **Pigmented creases**, buccal/knuckle hyperpigmentation (POMC/MSH) | **Wide purple striae (> 1 cm)**, facial plethora, easy bruising |
| **Blood pressure** | **Orthostatic hypotension** (90/60 lying, 70/35 standing) | **Hypertension (165/105)** |
| **Electrolytes and glucose** | **Na⁺ 126**, **K⁺ 5.7 (hyperkalemia)**, **glucose 50 (hypoglycemia)** | Na⁺ 140, **K⁺ 3.0 (hypokalemia)**, **glucose 155 (hyperglycemia)** |
| **ACTH and mechanism** | **Very high ACTH**, low cortisol and aldosterone | **High ACTH** with no exogenous steroid history, likely pituitary adenoma |

> [!example] Course case · Postoperative adrenal crisis vs primary and central insufficiency
> - A **32-year-old postoperative patient** develops **fluid-unresponsive hypotension**, **Na⁺ 133**, **K⁺ 5.8**, 6 months of weakness, and 15 lb weight loss, fitting **acute primary adrenal crisis** triggered by surgical stress
> - **Treat acute crisis immediately** with **IV normal saline with dextrose** and **high-dose IV hydrocortisone** (covers both glucocorticoid and mineralocorticoid receptors, e.g., 100 mg every 6 hours until stable), then taper to oral replacement

- **Confirm chronic adrenal insufficiency** using **8 am cortisol** (**< 3 mcg/dL confirms**, **> 15 mcg/dL rules out**, 3–15 mcg/dL requires **250 mcg IV cosyntropin** with peak **< 18 mcg/dL** or < 14 mcg/dL on newer assays)
    - **Hyperpigmentation, salt craving, and hyperkalemia distinguish primary from central adrenal insufficiency**, while **hyponatremia occurs in both** because cortisol deficiency disinhibits ADH
    - **Primary disease requires hydrocortisone (or prednisone) PLUS fludrocortisone**, whereas **central disease needs only glucocorticoid** (spares RAAS-driven aldosterone)
    - Educate every patient on **stress dosing, medical alert identification, and family IM emergency glucocorticoid injection**
- **Waterhouse-Friderichsen syndrome** presents in an infant or child with **petechiae, purpura fulminans, shock, DIC, and meningococcemia**, reflecting **bilateral adrenal hemorrhage** requiring immediate antibiotics and stress-dose hydrocortisone
- **Work up suspected Cushing syndrome** (such as a 29-year-old woman with 25 lb weight gain, depression, and irregular menses) by first **excluding exogenous glucocorticoids** (most common cause overall)
    - Screen with at least **two unequivocally abnormal tests** from **1 mg overnight dexamethasone** (8 am cortisol > 1.8 mcg/dL), **24-hour urine free cortisol**, or **late-night salivary cortisol**
    - Measure **plasma ACTH** to localize
        - **ACTH < 5 pg/mL** points to adrenal CT (ACTH-independent)
        - **ACTH > 20–29 pg/mL** points to pituitary MRI, high-dose 8 mg dexamethasone suppression, and inferior petrosal sinus sampling

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Addison Disease Hand Hyperpigmentation - Clinical Photo.webp\|330]] | ![[Endo/Other/Media/E24 - Physiology of the Adrenal Glands/Cushing Syndrome Purple Striae - Clinical Photo.webp\|330]] |
|:--:|:--:|
| *Lecture Slides, E25 · Hand hyperpigmentation in primary adrenal insufficiency* | *Lecture Slides, E24 · Wide purple abdominal striae in Cushing syndrome* |

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Waterhouse-Friderichsen Adrenal Hemorrhage - Gross.webp\|330]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Meningococcemia Petechial Rash - Clinical Photo.webp\|330]] |
|:--:|:--:|
| *Lecture Slides, E25 · Bilateral hemorrhagic adrenal glands in Waterhouse-Friderichsen syndrome* | *Lecture Slides, E25 · Petechial rash of meningococcemia* |

### Resistant hypertension, primary aldosteronism, CAH, and pheochromocytoma

| Presentation | Key diagnostic test and pattern | Definitive management |
|---|---|---|
| **Young patient with resistant hypertension** (with or without low K⁺) | **Morning aldosterone and plasma renin** (high aldosterone, **suppressed renin**, ARR > 20–30)<br>confirm with salt load, captopril, or fludrocortisone | **Unilateral adenoma** treated with **adrenalectomy**<br>**Bilateral hyperplasia** treated with **spironolactone or eplerenone** |
| **Episodic headache, palpitations, diaphoresis, paroxysmal/resistant HTN** | **Plasma free metanephrines** (or 24-h urine metanephrines)<br>localize with CT/MRI or MIBG | **Alpha-blockade (phenoxybenzamine) BEFORE beta-blockade**, then resection<br>**exclude before MEN2 thyroid surgery** |
| **Girl with clitoral hypertrophy and salt-wasting crisis** | **Elevated 17-hydroxyprogesterone** (classic **21-hydroxylase deficiency**)<br>hypotension, high K⁺, high renin | **Glucocorticoid (hydrocortisone in children) plus fludrocortisone**<br>prevents first-month adrenal crisis |
| **Hypertension, hypokalemia, virilization vs absent puberty** | High DOC, low renin/aldosterone<br>high androgens (**11β-hydroxylase**) vs **low androgens / amenorrhea (17α-hydroxylase)** | **Glucocorticoid** suppresses ACTH-driven DOC excess and hypertension |

- **Undertreated men with 21-hydroxylase deficiency** (such as the 34-year-old man nonadherent to hydrocortisone and fludrocortisone with orthostasis and bilateral firm tender testicular masses) develop **testicular adrenal rest tumors** and infertility that can **regress with glucocorticoid suppression of ACTH**

### Adrenal incidentaloma, adrenocortical carcinoma, and neuroblastoma

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    I1["<b>Adrenal incidentaloma (over 1 cm)</b>"] --> I2["<b>1. Assess CT imaging first</b><br/>size, borders, attenuation, washout"]
    I2 -- "Smooth, under 4 cm,<br/>under 10 HU, over 50% washout" --> I3["<b>2. Screen hormone function</b><br/>1 mg dex, ARR if HTN, metanephrines"]
    I2 -- "Over 4 cm or<br/>suspicious / irregular / over 10 HU" --> I4["<b>Surgical resection</b><br/>high carcinoma concern<br/>(exclude pheo first)"]
    I3 -- "Nonfunctional" --> I5["<b>Observe</b><br/>repeat CT and hormone labs"]
    I3 -- "Functional hormone excess" --> I6["<b>Resection or targeted therapy</b><br/>alpha then beta blockade if pheo"]
    I2 -. "Suspected extra-adrenal<br/>metastasis only" .-> I7["<b>Biopsy ONLY after<br/>pheochromocytoma excluded</b>"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    class I1,I3 proc
    class I2 dec
    class I4,I5,I6 out
    class I7 warn
```

*Decision pathway · evaluating an adrenal incidentaloma by imaging malignancy risk first and hormone function second*

- **Always assess imaging for cancer first and then screen hormone function** for any incidental adrenal mass > 1 cm (such as a 2.1 cm incidental left nodule)
    - **Observe** a **small (< 4 cm), nonfunctional adenoma with benign imaging** (smooth, homogeneous, unenhanced attenuation **< 10 HU**, washout **> 50%**)
    - **Resect** any mass **over 4 cm**, any **functional lesion**, or any mass with **suspicious imaging**
    - **Virilization or feminization with an adrenal mass is a red flag for adrenocortical carcinoma**, and **biopsy is used only for suspected metastasis and never before excluding pheochromocytoma**
- **Childhood neuroblastoma** presents with an **abdominal mass**, **opsoclonus-myoclonus**, **Horner syndrome**, or **raccoon eyes** (periorbital ecchymoses) and elevated urinary **HVA and VMA**
    - **Stage 4S neuroblastoma in an infant is observed** because it frequently **regresses spontaneously**, whereas *MYCN* amplification predicts poor prognosis

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Adrenal Adenoma - CT.webp\|330]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Adrenocortical Carcinoma - CT.webp\|330]] |
|:--:|:--:|
| *Lecture Slides, E25 · Small circumscribed adrenal adenoma on CT* | *Lecture Slides, E25 · Large heterogeneous left adrenocortical carcinoma on CT* |

![[Endo/Other/Media/E25 - Adrenal Pathology/OG Pheochromocytoma Evaluation - Algorithm.webp|600]]

*Lecture Slides, E25 · Evaluation and perioperative blockade pathway for suspected pheochromocytoma*

*Further reading:* [[Endo/Other/Study Material/Concepts/Adrenal Excess and Insufficiency Patterns|Adrenal Excess and Insufficiency Patterns]] · [[Endo/Other/Study Material/Concepts/Adrenal Steroidogenesis and CAH Patterns|Adrenal Steroidogenesis and CAH Patterns]] · [[Endo/Other/Study Material/Concepts/Adrenal Tumor Malignancy Criteria and Neuroblastic Tumors|Adrenal Tumor Malignancy Criteria and Neuroblastic Tumors]] · [[Endo/Study Material/Conditions/Comparator/Adrenal Disorders|Adrenal Comparator]] · [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes|Detailed E24 note]] · [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes|Detailed E25 note]] · [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes|Detailed E27 note]] · [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes|Detailed E30 note]]

## 4. Obesity medicine and patient-centered weight care

*Shift from single-gland hormone syndromes to energy homeostasis, where patient-centered communication, clinical adiposity staging, set-point defense, and multimodal medical or surgical therapy guide long-term care.*

<!-- exam-guidance:E21:emphasized:start -->
- **Explicitly emphasized** — **Treat the person and not the number** by asking permission to discuss weight, using **person-first language**, and using **shared decision making** <!-- emphasis-id:E21-EMPH-03 -->
    - Source [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes.md|E21 lecture note]] · RLS p. 57
- **Explicitly emphasized** — **Lifestyle includes behavior and not just diet and exercise**, and **self-monitoring, problem-solving, goal-setting, and relapse prevention** are essential <!-- emphasis-id:E21-EMPH-04 -->
    - Source [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes.md|E21 lecture note]] · RLS p. 58
- **Explicitly emphasized** — **Treatment is individualized and longitudinal** and combines **nutrition, activity, behavioral therapy, medication, and metabolic or bariatric surgery** based on severity, complications, preferences, and access <!-- emphasis-id:E21-EMPH-05 -->
    - Source [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes.md|E21 lecture note]] · RLS p. 58
<!-- exam-guidance:E21:emphasized:end -->

### Patient-centered evaluation, BMI limits, and clinical staging

- **Weight stigma harms physical and mental health**, so use **person-first language** ("a person with obesity", never "obese" or "morbid"), ask permission before discussing weight, and ensure appropriately sized equipment
- **BMI screens and does not diagnose excess adiposity** (at BMI 30, sensitivity is **43%** and specificity **96%**)
    - BMI misclassifies **hypermuscular athletes** and misses **sarcopenic obesity** (muscle replaced by fat with normal weight)
    - **Confirm excess adiposity** using **waist circumference** (measured snug and parallel to the floor at the **iliac crest at the end of normal expiration**), waist-to-hip ratio, bioelectrical impedance, or **DEXA**
- **Clinical staging separates preclinical from clinical obesity**
    - **Preclinical obesity** is confirmed excess adiposity with **preserved organ function** and minimal or absent clinical manifestations
    - **Clinical obesity** is confirmed excess adiposity with **altered organ function, end-organ damage, or limitations of daily activity** (such as type 2 diabetes, hypertension, dyslipidemia, MASLD, gallstones, OSA, HFpEF/HFrEF, osteoarthritis, cancer, or depression)
- **Comprehensive obesity intake covers eight clinical domains**
    - **Weight trajectory** (childhood/adult weights, peak, lowest adult weight, pregnancy/menopause/med triggers, prior attempts)
    - **Diet and eating disorder screen** (meal timing, sugar-sweetened beverages, restaurant meals, loss of control, large volumes, night eating)
    - **Physical activity** and physical barriers
    - **Secondary endocrine and genetic causes** (hypothyroidism, Cushing syndrome, PCOS, male hypogonadism, GH deficiency, *MC4R* or leptin deficiency, Prader-Willi syndrome)
    - **Weight-promoting medications** (**insulin, sulfonylureas, thiazolidinediones**, corticosteroids, progestin contraceptives, antipsychotics, mirtazapine/paroxetine/TCAs/lithium, gabapentin/pregabalin/valproate/carbamazepine, first-generation antihistamines, alpha/beta-blockers)
    - **Comorbidities** and **family history** (explicitly ask about **medullary thyroid carcinoma** and MEN2 before prescribing GLP-1 therapies)
    - **Focused exam and baseline labs** (CBC, CMP, lipid profile, HbA1c, TSH)

![[Endo/Other/Media/E21 - Obesity Medicine/Preclinical vs Clinical Obesity Table - Diagram.webp|620]]

*Lecture Slides, E21 · Preclinical versus clinical obesity staging criteria*

![[Endo/Other/Media/E21 - Obesity Medicine/Waist Circumference Measurement - Diagram.webp|420]]

*Lecture Slides, E21 · Measuring waist circumference at the iliac crest at end-expiration*

### Energy arithmetic, adaptive thermogenesis, and weight-loss targets

$$\text{Daily energy deficit (kcal/day)} = \frac{\text{target weight loss per week (lb)} \times 3500}{7}$$

- **One pound of fat is about 3500 kcal**, so losing **1 lb per week needs a 500 kcal/day deficit** (about **25% of typical intake**)
- **Weight plateaus and regain are physiologic, not personal failure**
    - **Forced calorie restriction lowers total energy expenditure** beyond what lost mass predicts (**adaptive thermogenesis**), shrinking the deficit so weight loss plateaus
    - After weight loss, **leptin and insulin fall while ghrelin rises**, activating arcuate **NPY/AgRP** and suppressing **α-MSH and TRH**, driving hunger and conserving energy
- **Exercise alone is difficult to sustain for weight loss**, so **diet composition and exercise together are advised**
    - Because resting metabolic rate (~70%) and thermogenesis (~15%) are largely fixed and physical activity is ~15%, achieving a 500 kcal/day deficit by **exercise alone would require a 133% increase in activity**
    - **Carbohydrate restriction increases fat oxidation** (more effectively than dietary fat restriction), and **exercise lowers visceral fat in a dose-dependent manner**, with **long-term adherence** remaining the main clinical challenge

| Comorbidity | Weight loss target | Expected clinical benefit |
|---|---|---|
| **Prediabetes** | **3 to 10%** | Prevents progression to type 2 diabetes |
| **Type 2 diabetes and osteoarthritis** | **5 to 10% or more** | Lowers HbA1c, induces remission, improves joint pain and function |
| **Hypertension, dyslipidemia, PCOS** | **5 to 15% or more** | Lowers BP, triglycerides, LDL, and androgens<br>raises HDL and restores ovulation |
| **MASLD and obstructive sleep apnea** | **10% or more** | Reduces hepatic steatosis/fibrosis and OSA severity |

### Multimodal treatment, pharmacotherapy, and course case

> [!example] Course case · 45-year-old woman with Class II clinical obesity (BMI 39.3, waist 46 in)
> - Presents with **type 2 diabetes (A1c 10% initially, 8.7% on glargine 50 U BID and glipizide 10 mg BID, metformin GI intolerant)**, **depression, hypertension, hyperlipidemia, OSA**, and **active 1 pack/day smoking**
> - **Behavioral and nutrition plan** uses a food log, Healthy Plate, cutting 1–2 glasses daily juice and sweets, walking 10 min at lunch plus wall presses 3 days/week, and nutrition referral
> - **Medication and surgical plan** starts a **GLP-1 or GLP-1/GIP agonist** with an **SGLT2 inhibitor**, **lowers insulin and sulfonylurea doses** (removing weight-promoting, hypoglycemia-risk agents), retries slow extended-release metformin, considers **bupropion or Contrave** for depression and smoking cessation (monitoring BP), and evaluates **bariatric surgery**

| Intervention | Mechanism or modality | Mean placebo-subtracted loss | Key clinical cautions |
|---|---|---|---|
| **Orlistat** | Pancreatic lipase inhibitor | About 4% | Oily stool, fat-soluble vitamin depletion (supplement vitamins) |
| **Naltrexone / bupropion (Contrave)** | Sustains POMC α-MSH release | About 6.3% | **Contraindicated in uncontrolled HTN and chronic opioids**<br>useful for smoking/cravings |
| **Phentermine / topiramate (Qsymia)** | NE increase plus GABA/CA inhibition | About 9% | **Teratogenic (cleft lip and palate)**, nephrolithiasis, non-AG acidosis |
| **Liraglutide / semaglutide** | GLP-1 receptor agonists | About **6.1% / 13%** | GI upset during escalation<br>**CV, renal, and MASH benefit** with semaglutide<br>avoid in MTC or MEN2 |
| **Tirzepatide** | **Dual GIP / GLP-1 receptor agonist** | About **18%** | GI upset during escalation<br>**OSA benefit**<br>avoid in MTC or MEN2 |
| **Orforglipron** | Oral non-peptide GLP-1 agonist | About 9% | GI upset, no food/water timing restriction |
| **Bariatric surgery** | Metabolic/anatomic surgery | **25 to 35% total weight loss** | Highest durable weight loss and comorbidity remission |

- **Sympathomimetics** (phentermine) are Schedule IV for 3-month short-term use, **setmelanotide** treats rare genetic *POMC*/*PCSK1*/*LEPR* or Bardet-Biedl obesity, and **metformin is not an FDA-approved anti-obesity drug**

![[Endo/Other/Media/E21 - Obesity Medicine/Neurohormonal Changes with Diet-Induced Weight Loss - Diagram.webp|600]]

*Lecture Slides, E21 · Neurohormonal changes after weight loss that drive adaptive regain*

![[Endo/Other/Media/E21 - Obesity Medicine/Expected Weight Loss by Obesity Treatment Chart - Diagram.webp|580]]

*Lecture Slides, E21 · Expected 1-year total body weight loss from baseline across behavioral, drug, and surgical treatments*

*Further reading:* [[Endo/Other/Study Material/Concepts/Obesity Evaluation and Clinical Staging|Obesity Evaluation and Clinical Staging]] · [[Endo/Other/Study Material/Concepts/Energy Expenditure and Weight Loss Arithmetic|Energy Expenditure and Weight Loss Arithmetic]] · [[Endo/Other/Study Material/Concepts/Weight Regain and Neurohormonal Adaptation|Weight Regain and Neurohormonal Adaptation]] · [[Endo/Other/Study Material/Concepts/Anti-Obesity Medication Mechanisms and Efficacy|Anti-Obesity Medication Mechanisms and Efficacy]] · [[Endo/Study Material/Integration/Energy Homeostasis, Fuel Switching, and Anti-Obesity Therapy|Energy Homeostasis Integration]] · [[Endo/Study Material/Conditions/Comparator/Obesity and Metabolic Comorbidities|Obesity Comparator]] · [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes|Detailed E21 note]] · [[Endo/Lecture/E22 Body Weight Control - Detailed Notes|Detailed E22 note]]

## 5. Diabetes management, emergencies, and complication screening

*Obesity and insulin resistance lead directly into overt diabetes, where glycemic goals and comorbidity-matched therapies protect organs while rapid stabilization rescues DKA, HHS, and hypoglycemia.*

### Prevention, glycemic goals, and patient-centered challenges

<!-- exam-guidance:E31:emphasized:start -->
- **Explicitly emphasized** — **The goal of glucose control is mainly to prevent long-term complications** rather than only to relieve acute symptoms <!-- emphasis-id:E31-EMPH-01 -->
    - Source [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran p. 1, RLS p. 6
- **Explicitly emphasized** — **Lifestyle behavior change is the key to preventing type 2 diabetes in prediabetes** <!-- emphasis-id:E31-EMPH-04 -->
    - Source [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran p. 7, RLS pp. 36, 98
- **Explicitly emphasized** — **Nutrition is the cornerstone of diabetes management** <!-- emphasis-id:E31-EMPH-08 -->
    - Source [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran p. 16, RLS pp. 79, 98
- **Explicitly emphasized** — **A1c below 7% and time in range above 70% for most people**, with **tight control lowering microvascular disease** <!-- emphasis-id:E31-EMPH-13 -->
    - Source [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran p. 19, RLS p. 98
<!-- exam-guidance:E31:emphasized:end -->
<!-- exam-guidance:E32:emphasized:start -->
- **Explicitly emphasized** — **The short-term and long-term consequences of diabetes are the major feature to assess** <!-- emphasis-id:E32-EMPH-01 -->
    - Source [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes.md|E32 lecture note]] · Tran p. 1, RLS p. 2
- **Explicitly emphasized** — **Prevention is the key because tissue damage is not reversed** <!-- emphasis-id:E32-EMPH-08 -->
    - Source [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes.md|E32 lecture note]] · Tran p. 13
- **Explicitly emphasized** — **Managing diabetes is harder than managing other chronic illnesses** because silent vascular damage progresses without immediate physical warning while daily food, monitoring, and dosing demands fall on the patient <!-- emphasis-id:E32-EMPH-12 -->
    - Source [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes.md|E32 lecture note]] · Tran pp. 1 and 21, RLS p. 38
<!-- exam-guidance:E32:emphasized:end -->

- **Diagnose diabetes** with **fasting glucose >= 126 mg/dL**, **2-hour 75 g OGTT >= 200 mg/dL**, **HbA1c >= 6.5%** (confirmed by a second test or repeat day if asymptomatic), or **random glucose >= 200 mg/dL with classic symptoms** (polyuria, polydipsia, weight loss)
    - **Prediabetes** spans fasting 100–125 mg/dL, 2-hour OGTT 140–199 mg/dL, and HbA1c 5.7–6.4%
    - Screen asymptomatic adults from **age 35**, earlier with **BMI >= 25 (>= 23 if Asian)** plus a risk factor, and youth >= 85th percentile with a risk factor after age 10 or puberty
    - Prevent type 2 diabetes with **5–7% weight loss and 150 minutes/week of moderate aerobic activity** (metformin is a secondary option for age 25–59, BMI >= 35, fasting >= 110, A1c >= 6.0%, or prior gestational diabetes, but helps less than lifestyle change)
- **Standard glycemic targets for most nonpregnant adults**
    - **HbA1c below 7%**, **premeal glucose 80–130 mg/dL**, **peak postprandial glucose below 180 mg/dL**, and **CGM time in range (70–180 mg/dL) above 70%** (< 4% below 70, < 25% above 180)
    - **Individualize goals** with **looser targets for older, frail, or hypoglycemia-prone patients** (TIR > 50%, < 1% below 70) and **strict control before and during pregnancy**
    - Individualize **nutrition with a registered dietitian** (fiber, vegetables, sodium < 2,300 mg/day)
        - Counsel on delayed alcohol hypoglycemia and ketogenic-diet DKA risk on SGLT2 inhibitors

![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Acanthosis Nigricans Neck - Clinical Photo.webp|480]]

*Lecture Slides, E31 · Velvety acanthosis nigricans on the neck marking insulin resistance*

### Insulin therapy, nonprescription access, and hypoglycemia rescue

<!-- exam-guidance:E29:emphasized:start -->
- **Explicitly emphasized** — **Educate family members and caregivers to recognize and treat potentially fatal insulin overdose using intramuscular or intranasal glucagon when a patient is unconscious and IV access is unavailable**, and **simpler insulin regimens may yield better outcomes when intensive carbohydrate counting is overwhelming** <!-- emphasis-id:E29-EMPH-03 -->
    - Source [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · Transcript Part 1 pp. 7–9, RLS pp. 13, 17, Lecture Slides pp. 13, 17
<!-- exam-guidance:E29:emphasized:end -->
<!-- exam-guidance:E31:emphasized:start -->
- **Explicitly emphasized** — **Hypoglycemia is the major limit on glucose control** and needs awareness and management <!-- emphasis-id:E31-EMPH-11 -->
    - Source [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran p. 18, RLS pp. 95, 98
<!-- exam-guidance:E31:emphasized:end -->

$$\text{Mealtime insulin (units)} = \frac{\text{carbohydrate eaten (g)}}{\text{carbohydrate ratio (g/unit)}}$$

- **Basal-bolus therapy and insulin pump risks**
    - Combine once-daily peakless basal (**glargine or degludec**) with premeal rapid-acting analogs (**lispro, aspart, glulisine**), assessing **basal by fasting/premeal glucose** and **bolus by 1–2 hour postprandial glucose**
    - **Insulin pump interruption rapidly risks DKA** because pumps infuse only rapid-acting insulin with **no long-acting depot**
    - **Regular, NPH, and 70/30 NPH/regular insulins (plus Walmart insulin aspart) are available without a prescription in most US states**, preventing emergencies when traveling patients lose supplies
    - Rotate subcutaneous sites to prevent **lipohypertrophy**
    - **Teplizumab** (anti-CD3) delays progression from stage 2 to stage 3 type 1 diabetes
- **Hypoglycemia risk factors and emergency rescue**
    - **Insulin, sulfonylureas/glinides, kidney impairment, and older age** raise hypoglycemia risk (older patients and slow-acting agents present predominantly with **neurologic** rather than adrenergic symptoms)
    - **Conscious patient**
        - Check glucose, give **fast-acting oral sugar**, and **recheck in 15 minutes**
    - **Unconscious patient**
        - **Never give oral sugar**
        - Give **IV dextrose** in hospital or **IM or intranasal glucagon** outside hospital via trained family/caregivers, carry a **medical alert ID**, and use **octreotide** for severe sulfonylurea overdose

> [!example] Course case · Analog basal-bolus intensification in type 1 diabetes
> - A **25-year-old woman (64 kg)** with type 1 diabetes since childhood transitions from Walmart insulin to basal-bolus analogs using a **1 unit per 15 g carbohydrate ratio** (**4 units** before each **60 g** meal)
> - Equipped with **glucagon rescue**, **medical ID**, and **fingerstick logs** (premeal and 1–2 hours after meals)

![[Endo/Other/Media/E35 - General Management of Diabetes and Diabetic Ketoacidosis/Hypoglycemia Rescue Supplies and Medical ID - Diagram.webp|580]]

*Lecture Slides, E35 · Fast oral glucose supplies, medical alert bracelet, CGM, and IM/intranasal glucagon rescue kits*

### Comorbidity-guided type 2 diabetes therapy and safety warnings

<!-- exam-guidance:E29:emphasized:start -->
- **Explicitly emphasized** — **Identify antidiabetic agents that reduce cardiovascular morbidity and mortality in type 2 DM (metformin, GLP-1 analogs, SGLT2 inhibitors, and bromocriptine with clinical skepticism)**, and **SGLT2 inhibitors carry serious risks of ketoacidosis and Fournier's gangrene despite heart failure and cardiovascular benefits** <!-- emphasis-id:E29-EMPH-07 -->
    - Source [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · Transcript Part 1 p. 15, Transcript Part 2 pp. 4–6, RLS pp. 2, 25, 29, 38–40, 42, 44, 47, Lecture Slides pp. 29, 38, 42, 44, 47
<!-- exam-guidance:E29:emphasized:end -->

| Drug class | Primary clinical selection | Renal rule and critical safety traps |
|---|---|---|
| **Metformin** | Standard first-line oral drug<br>CV and MI reduction (UKPDS) | **Stop below eGFR 30**<br>lower dose / do not start at 30–44<br>lactic acidosis treated with **sodium bicarbonate** and **hemodialysis** |
| **GLP-1 and GIP/GLP-1 agonists (-tide)** | **Obesity, ASCVD, CV mortality, CKD, MASH, OSA** | GI upset, rare pancreatitis<br>**contraindicated in MTC and MEN2** |
| **SGLT2 inhibitors (-gliflozin)** | **Heart failure** (including **non-diabetic HF with dapagliflozin**) and **CKD** | Lowers glycosuria threshold (~180 to ~90 mg/dL)<br>**euglycemic DKA**, **Fournier's gangrene**, genital mycotic infections, amputation |
| **DPP-4 inhibitors (-gliptin)** | Oral add-on when weight-neutrality and low hypoglycemia desired | Less potent, URI risk<br>**linagliptin needs no renal dose reduction** |
| **Thiazolidinediones (pioglitazone)** | Insulin resistance, MASH | **Contraindicated in CHF** (fluid retention)<br>fractures, bladder cancer |
| **Sulfonylureas and glinides** | Rapid cost-effective add-on (no CV protection) | **Prolonged hypoglycemia** (especially elderly/CKD), weight gain |

- **Diabetes is a coronary artery disease equivalent**, so pair glucose control with a **statin**, strict BP control, an **ACE inhibitor or ARB** (switch to ARB if cough occurs) on top of SGLT2/GLP-1 protection, and an individualized **aspirin review**

> [!example] Course case · Multifactorial risk reduction in type 2 diabetes
> - A **62-year-old woman** with type 2 diabetes has **BMI 36.6**, **BP 144/95**, **A1c 10.1%**, **LDL 176, triglycerides 302, HDL 37**, and **urine albumin-to-creatinine ratio 158 mg/g**
> - Management pairs **heart- and kidney-protective glucose drugs** (GLP-1 RA and/or SGLT2 inhibitor, plus metformin if eGFR allows) with a **statin**, **ACE inhibitor or ARB**, **aspirin review**, and **yearly complication screening from diagnosis**

![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Type 2 Diabetes Glucose-Lowering Medications - Algorithm.webp|600]]

*Lecture Slides, E31 · Selecting type 2 diabetes medications by cardiovascular, heart failure, kidney, and weight goals*

![[Endo/Other/Media/E35 - General Management of Diabetes and Diabetic Ketoacidosis/Metformin Dosing by eGFR and Lactic Acidosis - Diagram.webp|600]]

*Lecture Slides, E35 · Metformin eGFR thresholds, lactic acidosis warning signs, and CKD usability chart*

### Hyperglycemic emergencies (DKA and HHS)

<!-- exam-guidance:E36:emphasized:start -->
- **Explicitly emphasized** — **Diabetes acute management, DKA fluids first, and vascular complications** <!-- emphasis-id:E36-EMPH-03 -->
    - Source [[Endo/Lecture/E36 Quiz 2 - Detailed Notes|E36 Quiz 2]], split PDF p. 35
<!-- exam-guidance:E36:emphasized:end -->
<!-- exam-guidance:E31:emphasized:start -->
- **Explicitly emphasized** — **Treat hyperglycemic emergencies with aggressive fluid replacement first and foremost** <!-- emphasis-id:E31-EMPH-05 -->
    - Source [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran p. 9, RLS p. 49
<!-- exam-guidance:E31:emphasized:end -->

$$\text{Anion gap (mEq/L)} = [\mathrm{Na}^+] - \bigl([\mathrm{Cl}^-] + [\mathrm{HCO}_3^-]\bigr)$$

- Worked check from the pediatric DKA case (`Na⁺ 132`, `Cl⁻ 96`, `HCO₃⁻ 9`) gives $132 - (96 + 9) = \mathbf{27\ \text{mEq/L}}$

| Feature | **DKA** | **HHS** |
|---|---|---|
| **Typical context and tempo** | Mostly type 1 (or SGLT2i/stress in type 2)<br>**evolves over about 1 day** | Mostly older type 2<br>**evolves over several days** |
| **Key labs** | **High anion gap acidosis**, **high urine/serum ketones** | **Extreme hyperglycemia and osmolality (> 300)**<br>**absent or minimal ketones** |
| **Bedside clues** | Nausea, vomiting, abdominal pain, Kussmaul breathing | Severe dehydration, **obtundation** |

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    D1["<b>1. Aggressive IV fluids first</b><br/>correct Na+ for glucose and seek precipitant"] --> D2["<b>2. Check K+ and phosphate</b><br/>before giving insulin"]
    D2 --> D3{"Is K+ severely low?"}
    D3 -- "Yes" --> D4["<b>Replace K+ BEFORE insulin</b><br/>prevent fatal arrhythmia"]
    D3 -- "No (replace alongside)" --> D5["<b>3. Continuous IV regular insulin</b><br/>at least 1 h after fluids, NO bolus in children"]
    D4 --> D5
    D5 --> D6{"Alert, pH above 7.3,<br/>HCO3- above 18, beta-OHB below 10?"}
    D6 -- "Not yet" --> D5
    D6 -- "Met" --> D7["<b>4. Transition to SC basal-bolus</b><br/>before stopping IV infusion"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class D1,D2,D5 proc
    class D3,D6 dec
    class D4 warn
    class D7 out
```

*Treatment pathway · fixed four-step DKA resuscitation and transition sequence*

- **Always give IV insulin rather than subcutaneous insulin during hypovolemic DKA**, because vasoconstriction prevents predictable subcutaneous absorption and restored perfusion can flood the depot later
- **Starting insulin before checking potassium is a classic lethal trap**, because normal initial serum potassium masks severe total-body depletion and insulin shifts potassium intracellularly

> [!example] Course case · Pediatric DKA presentation and transition
> - A **9-year-old boy** with weeks of polydipsia/polyuria and 1 day of abdominal pain and vomiting arrives with **glucose 415 mg/dL, Na⁺ 132, K⁺ 4.2, Cl⁻ 96, HCO₃⁻ 9 (AG 27), venous pH 7.2, β-hydroxybutyrate 5 mmol/L**, and BUN/Cr **25/1.2** (ratio ~21)
> - Managed with **IV fluids first**, **electrolyte/potassium replacement**, **IV regular insulin after at least 1 hour with no bolus**, then **subcutaneous basal-bolus insulin** once **alert with pH > 7.3, bicarbonate > 18 mEq/L, and β-hydroxybutyrate < 10 mg/dL**

### Chronic complications, screening schedule, and foot care

<!-- exam-guidance:E31:emphasized:start -->
- **Explicitly emphasized** — **Screen the feet for neuropathy and arterial disease and teach patients daily foot care** <!-- emphasis-id:E31-EMPH-06 -->
    - Source [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran pp. 11–12, RLS pp. 58–59
<!-- exam-guidance:E31:emphasized:end -->
<!-- exam-guidance:E32:emphasized:start -->
- **Explicitly emphasized** — **Acute blurred vision is a lens effect, unlike chronic vascular visual loss** <!-- emphasis-id:E32-EMPH-07 -->
    - Source [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes.md|E32 lecture note]] · Tran pp. 11–12, RLS pp. 22–23
- **Explicitly emphasized** — **History for complications and an exam of the eye grounds, feet, and nerves are very important** <!-- emphasis-id:E32-EMPH-11 -->
    - Source [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes.md|E32 lecture note]] · Tran p. 20, RLS p. 36
<!-- exam-guidance:E32:emphasized:end -->

- **Screen yearly for retinopathy, nephropathy, and neuropathy** starting **at diagnosis in type 2 diabetes** (insidious onset often hides preexisting damage) and **5 years after diagnosis in type 1 diabetes**
- **Targeted clinical history and exam**
    - Ask about **numbness, tingling, balance loss, chest pain, and breathlessness**
    - Examine **eye grounds (fundi), feet (between toes, deformities, ulcers, pulses), and sensation** (monofilament protective sensation, vibration, pinprick, light touch, position sense)
    - Obtain a **baseline EKG for silent MI** (autonomic neuropathy blunts angina), keep **immunizations current**, and watch for **hidden infections** (impaired leukocyte chemotaxis and opsonization)

| Complication | Screening tool | Threshold or key clue | Action to take |
|---|---|---|---|
| **Retinopathy** | **Dilated fundus exam** | **Acute blurred vision = osmotic lens swelling**<br>chronic visual loss = **neovascularization / vitreous hemorrhage** | Early control, **anti-VEGF or laser** for proliferative disease |
| **Nephropathy** | **Spot urine albumin-to-creatinine ratio** (dipstick misses microalbumin) | **30–299 mg/g moderate, ≥ 300 severe**<br>**confirm with 2 more tests over 3–6 months** | **ACEi or ARB**, **SGLT2i**, GLP-1 RA, finerenone, BP/glucose control |
| **Neuropathy and diabetic foot** | **Monofilament, vibration, pulses, skin inspection** | Stocking-glove loss plus ischemia drives **ulcers, osteomyelitis, and amputation** | **Daily foot checks**, proper shoes, straight nail trim, gabapentin for pain |

> [!example] Course case · Longitudinal progression from prediabetes at 40 to HHS at 58
> - **Age 40** screening finds **prediabetes** (fasting 112, 2-hour 165, A1c 6.2%), reversed by **40 lb weight loss** via diet and 150 min/week exercise
> - **Age 50** after weight regain and lapsed follow-up presents with symptomatic **diabetes** (random glucose 295, urine glucose 3+, A1c 9.8%)
> - **Ages 54–58** develop **neuropathy, proliferative retinopathy, rising albuminuria**, and a **foot infection precipitating HHS** (**glucose 842, osmolality 340, HCO₃⁻ 23, normal ketones**) complicated by **osteomyelitis**, treated with **IV fluids, IV insulin, antibiotics**, and infection control

| ![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Nonproliferative Diabetic Retinopathy Fundus with caption - Clinical Photo.webp\|220]] | ![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Proliferative Diabetic Retinopathy NVD Fundus with caption - Clinical Photo.webp\|220]] | ![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Diabetic Traction Retinal Detachment Fundus with caption - Clinical Photo.webp\|220]] |
|:--:|:--:|:--:|
| *Lecture Slides, E31 · Nonproliferative retinopathy* | *Lecture Slides, E31 · Proliferative new disc vessels* | *Lecture Slides, E31 · Traction retinal detachment* |

![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Diabetic Foot Care Tips - Diagram.webp|600]]

*Lecture Slides, E31 · Daily diabetic foot care and ulcer-prevention habits*

*Further reading:* [[Endo/Other/Study Material/Concepts/Diabetic Complications and Screening|Diabetic Complications and Screening]] · [[Endo/Other/Study Material/Concepts/Type 1 Versus Type 2 Diabetes Mellitus|Type 1 Versus Type 2 Diabetes Mellitus]] · [[Endo/Other/Study Material/Concepts/Oral Antihyperglycemic Drug Mechanisms|Oral Antihyperglycemic Drug Mechanisms]] · [[Endo/Study Material/Conditions/Comparator/Diabetes Mellitus|Diabetes Mellitus Condition Comparator]] · [[Endo/Other/Study Material/Drugs/Endo Drug Index|Drug Index]] · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|Detailed E29 note]] · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|Detailed E31 note]] · [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes|Detailed E32 teaching]] · [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|Detailed E35 teaching]] · [[Endo/Lecture/E36 Quiz 2 - Detailed Notes|Detailed E36 note]]

## 6. Cross-axis clinical reasoning

*Tie the gland-specific sections together using the cross-axis diagnostic habits, critical stabilization sequences, tumor syndromes, and drug interferences that cut across every endocrine clinic.*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    X1["<b>1. History first</b><br/>meds, supplements,<br/>family syndromes"] --> X2["<b>2. Concurrent axis pair</b><br/>read tropic hormone<br/>against end hormone"]
    X2 --> X3{"Suspected excess<br/>or deficiency?"}
    X3 -- "Suspected excess" --> X4["<b>Suppression test</b><br/>1 mg/8 mg dex, OGTT,<br/>salt or captopril"]
    X3 -- "Suspected deficiency" --> X5["<b>Stimulation test</b><br/>cosyntropin, GH stim,<br/>aqueous vasopressin"]
    X4 --> X6["<b>Safety sequence</b><br/>alpha before beta in pheo<br/>rule out FHH before surgery"]
    X5 --> X7["<b>Safety sequence</b><br/>glucocorticoid before T4<br/>fluids and K+ before insulin"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    class X1,X2 proc
    class X3 dec
    class X4,X5 out
    class X6,X7 warn
```

*Decision pathway · universal cross-axis testing sequence and critical stabilization guardrails*

- **Follow the universal clinical order** of **history first, then concurrent axis labs, then dynamic testing and treatment response**
    - **Test suspected excess with suppression** (overnight dexamethasone in Cushing, 75 g OGTT in acromegaly, salt/captopril in primary aldosteronism) and **suspected deficiency with stimulation** (cosyntropin in adrenal insufficiency/CAH, aqueous vasopressin in DI)
- **Apply critical cross-axis safety sequences before intervening**
    - **Replace glucocorticoids before levothyroxine** in hypopituitarism to prevent adrenal crisis
    - **Exclude pheochromocytoma before thyroid surgery in MEN2**, and always start **alpha-blockade before beta-blockade**
    - **Restore IV fluids and check/replace potassium before IV insulin** in DKA and HHS
    - **Exclude pregnancy, D2-blocking drugs, and primary hypothyroidism (high TRH)** before diagnosing prolactinoma, and do not send physiologic pituitary enlargement of pregnancy or severe hypothyroidism to neurosurgery
    - **Rule out FHH with 24-hour urine calcium before parathyroidectomy**, and measure **PTH before PTHrP**
- **Recognize cross-axis drug, assay, and tumor clues**
    - **Biotin** interferes with streptavidin-biotin thyroid assays, so **stop biotin 2–3 days and retest** before treating
    - **Chronic exogenous steroids** suppress ACTH, so **taper gradually** and give **stress-dose steroids** for illness or surgery
    - **Lithium** can simultaneously cause hypothyroidism, nephrogenic DI, and mild hypercalcemia
    - **High insulin plus high C-peptide** separates **insulinoma** (or sulfonylurea) from exogenous insulin (**low C-peptide**)

| Syndrome | Gene and inheritance | Multi-organ clinical cluster | Key clinical rule |
|---|---|---|---|
| **MEN1** | *MEN1* (menin), AD | **Parathyroid (90%)**, **enteropancreatic NETs (30–40%, gastrinoma)**, **pituitary adenoma (30–40%, prolactinoma)** | Suspect with familial prolactinoma or young multigland PHPT with recurrent stones |
| **MEN2A** | *RET*, AD | **Medullary thyroid carcinoma**, **pheochromocytoma**, **parathyroid hyperplasia** | **Germline *RET* testing in all MTC** |
| **MEN2B** | *RET* (often M918T), AD | **Early MTC**, **pheochromocytoma**, **mucosal neuromas**, **marfanoid habitus** | **Exclude pheochromocytoma before thyroid surgery** |

*Further reading:* [[Endo/Other/Study Material/Concepts/Endocrine Case Reasoning Patterns|Endocrine Case Reasoning Patterns]] · [[Endo/Other/Study Material/Concepts/Primary Secondary and Tertiary Endocrine Disorders|Primary Secondary and Tertiary Endocrine Disorders]] · [[Endo/Other/Study Material/Concepts/MEN Syndromes and Neuroendocrine Tumors Compared|MEN Syndromes and Neuroendocrine Tumors Compared]] · [[Endo/Other/Study Material/Concepts/Drug Effects on Endocrine Axes and Tests|Drug Effects on Endocrine Axes and Tests]] · [[Endo/Study Material/Conditions/Comparator/MEN Syndromes and Neuroendocrine Tumors|MEN and NET Comparator]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes|Detailed E9 note]] · [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes|Detailed E17 note]] · [[Endo/Lecture/E36 Quiz 2 - Detailed Notes|Detailed E36 note]]

## 7. Scope boundaries

*Items explicitly marked outside exam testing in the running Clinical topic.*

<!-- exam-guidance:E29:not-required:start -->
- **Not tested** — **The exact frequency with which patients with type 2 DM eventually require insulin therapy** will not be tested <!-- emphasis-id:E29-EMPH-09 -->
    - Source [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · Transcript Part 1 p. 11, RLS p. 21, Lecture Slides p. 21
<!-- exam-guidance:E29:not-required:end -->

*Further reading:* [[Endo/Other/Study Material/Topics/Endo - Clinical|running Clinical Topic]] · [[Endo/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]] · [[Endo/Other/Study Material/Concepts/Endo Concept Index|Concept Index]] · [[Endo/Other/Study Material/Drugs/Endo Drug Index|Drug Index]] · [[Endo/Other/Study Material/Topics/Endo Topics Index|Topics Index]] · [[Endo/Endo Hub|Endo Hub]]
