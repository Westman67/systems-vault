---
title: Pathology
type: completed-topic
system: Endo
bucket: Pathology
status: complete
source: Endo/Other/Study Material/Topics/Endo - Pathology.md
cssclasses:
  - study-guide
aliases:
  - "Endo - Pathology - Completed"
---

# Pathology

> [!abstract] How to use this review
> - Follow every endocrine lesion along one causal path from **cause** to **mechanism** to **structural change** to **physiologic consequence** to **clinical manifestation**
> - **Bold** marks high-yield findings including lecturer-emphasized targets, diagnostic thresholds, discriminating morphology, key mutations, and exam traps
> - Original lecture histology, gross specimens, clinical photos, and imaging retain their source captions
> - Use the [[Endo/Other/Study Material/Topics/Endo - Pathology|running Pathology Topic]] for lecture-order provenance, the [[Endo/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]] for cross-domain synthesis, and [[Endo/Endo Hub|Endo Hub]] for module navigation

## 1. Endocrine development, histology, and signaling defects

*Every endocrine disorder begins with abnormal gland formation, hormone synthesis or transport, closed-loop feedback failure, or target-receptor signaling defects, so these baseline mechanisms govern every organ that follows*

<!-- exam-guidance:E13:emphasized:start -->
- **Explicitly emphasized.** In any endocrine question **compare the pituitary hormone with the end organ hormone**, since a **primary defect raises the pituitary hormone** and a **central defect leaves it normal or high-normal** <!-- emphasis-id:E13-EMPH-07 -->
    - Source [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes.md|E13 lecture note]] · Transcript p. 8, RLS p. 23
<!-- exam-guidance:E13:emphasized:end -->

### Mechanisms of endocrine disease and axis localization

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["<b>Endocrine pathology</b>"] --> B["<b>Production defect</b><br/>synthesis or feedback failure"]
    A --> C["<b>Receptor or signaling defect</b><br/>loss or gain of function"]
    A --> D["<b>Transport or clearance</b><br/>binding protein or renal failure"]
    B --> E["<b>Primary</b> at target gland<br/><b>Secondary</b> at pituitary<br/><b>Tertiary</b> at hypothalamus"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class A,B,C,D proc
    class E out
```

*Schematic · core pathologic routes across endocrine axes*

- Endocrine disease arises from **insufficient secretion**, **excessive secretion**, **resistance to hormone action**, or **abnormal transport and metabolism**
    - **Production defects** sit in hormone synthesis pathways or feedback control at the target gland or at a releasing-factor step
    - A normally **closed negative feedback loop that becomes open** is a common route to endocrine pathology
- **Level localization** separates gland defects from upstream control
    - **Primary disease** originates at the target gland, leaving the pituitary tropic signal appropriately shifted in the opposite direction
    - **Secondary disease** reflects an inappropriate pituitary or outside signal, such as low calcium driving high PTH or an autonomous pituitary adenoma
    - **Tertiary disease** reflects an inappropriate hypothalamic signal, such as hypothalamic TRH driving TSH
- **Binding protein and clearance disorders** alter measured hormone without always altering active signaling
    - Changes in binding proteins shift total hormone availability while **only free hormone acts**
    - **X-linked TBG deficiency lowers total T4 while leaving TSH and free T4 normal**
    - **Renal failure prolongs the half-life of hormones cleared by the kidneys**
- **Growth versus thyroid hormone developmental contrast**
    - **Isolated growth hormone deficiency gives short stature with normal intellect**
    - **Severe thyroid hormone lack at birth gives short stature and permanent intellectual disability (cretinism)**, so **newborn thyroid testing is mandatory in New York**

### Embryologic anomalies and ectopic tissues

| Gland | Embryologic origin | Developmental lesion and clinical consequence |
|---|---|---|
| **Thyroid** | Endoderm descending from the **foramen cecum** | **Lingual ectopic thyroid** causing dysphagia and absent cervical gland<br>**Midline thyroglossal duct cyst** moving with swallowing or tongue protrusion |
| **Parathyroids and thymus** | **Third and fourth pharyngeal pouches** | **DiGeorge syndrome (22q11.2 deletion)** with thymic hypoplasia or aplasia (low T cells, intact B cells, recurrent infections) and parathyroid insufficiency (hypocalcemia, twitching) |
| **Pancreas** | Dorsal and ventral foregut buds | **Dorsal pancreatic bud agenesis** removing body, tail, and islets to cause **early-onset type 1 diabetes mellitus** |
| **Pituitary** | Oral ectoderm (**Rathke pouch**) and diencephalon | **Rathke cleft cyst**, **craniopharyngioma**, septo-optic dysplasia, holoprosencephaly, and stalk interruption |
| **Adrenal** | Mesodermal cortex and **neural crest medulla** | **Neuroblastoma** arising from neural crest adrenal medulla precursors |

- **Never remove a midline neck mass before checking that it is not an ectopic thyroid serving as the patient's only functioning thyroid tissue**
    - Arrested thyroid descent from the foramen cecum leaves functional tissue at the base of the tongue
    - Incomplete obliteration of the thyroglossal duct forms a **midline cyst** that elevates on swallowing or tongue protrusion

![[Endo/Other/Media/EX.1 - Development of the Endocrine System/Thyroglossal duct cyst.webp|580]]

*Brick, EX.1 · Midline thyroglossal duct cyst moving on swallowing or tongue protrusion*

![[Endo/Other/Media/EX.1 - Development of the Endocrine System/Ectopic thyroid tissue.webp|380]]

*Brick, EX.1 · Lingual ectopic thyroid tissue at the tongue base*

### Receptor signaling defects and hormone resistance

| Lesion or syndrome | Molecular or cellular defect | Hormone profile and phenotype |
|---|---|---|
| **Laron syndrome** | **GH receptor or JAK-STAT defect** | **High GH, low IGF-1**, and severe short stature unresponsive to exogenous GH |
| **Type 2 diabetes mellitus** | Impaired **insulin receptor tyrosine kinase and IRS phosphorylation**, plus rare receptor defects (**Donohue syndrome**) | Hyperinsulinemia early, **insulin resistance**, and progressive beta-cell failure |
| **Leptin resistance** | Chronic leptin excess causing receptor downregulation and desensitization | Typical human obesity with **hyperleptinemia** rather than congenital leptin deficiency |
| **FSHR and LHCGR loss-of-function** | Receptor misfolding, trafficking failure, poor ligand recognition, or failed signal transduction | Impaired reproductive function with elevated gonadotropins |
| **ERα Y537S mutation** | **Constitutively active** estrogen receptor with reduced SERM affinity | Drives endocrine-resistant cancer growth |
| **Refetoff, AHO, and AIS** | Receptor or post-receptor resistance in **THRB**, **GNAS (pseudohypoparathyroidism)**, or **androgen receptor** | Normal or elevated hormone with failed target response (scope boundaries in Section 8) |

- **Hormone resistance** presents with **normal or elevated hormone levels alongside failed target-tissue action** because receptor loss or uncoupling opens the feedback loop
- **JAK-STAT dysregulation** links directly to hematologic and solid tumors, and signaling errors broadly underlie **cancer, autoimmune disorders, and diabetes**

![[Endo/Other/Media/EX.3 - General Principles of Endocrinology, Receptors and Hormone Action/Laron syndrome and short stature.webp|600]]

*Brick, EX.3 · GH deficiency versus Laron syndrome GH receptor resistance*

![[Endo/Other/Media/E3 - Hormones, Receptors and Cell Signaling/Gain of function endocrine therapy resistance - Diagram.webp|560]]

*Lecture Slides, E3 · Constitutively active ERα Y537S mutation and endocrine therapy resistance*

*Further reading:* [[Endo/Other/Study Material/Concepts/Primary Secondary and Tertiary Endocrine Disorders|Primary, secondary, and tertiary disorders]] · [[Endo/Other/Study Material/Concepts/Embryologic Origins of Endocrine Tissues|Embryologic origins of endocrine tissues]] · [[Endo/Other/Study Material/Concepts/Receptor Signaling Dysregulation and Targeted Therapy|Receptor signaling dysregulation and targeted therapy]] · [[Endo/Other/Study Material/Concepts/Hormone Resistance Mechanisms|Hormone resistance mechanisms]] · [[Endo/Other/Study Material/Concepts/Endocrine Gland Histology Recognition|Endocrine gland histology recognition]] · [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes.md|E1 detailed notes]] · [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes|E2 detailed notes]] · [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes|E3 detailed notes]] · [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes.md|E13 detailed notes]] · [[Endo/Lecture/EX RXBricks/EX.1 Development of the Endocrine System - Detailed Notes|EX.1 detailed notes]] · [[Endo/Lecture/EX RXBricks/EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes|EX.3 detailed notes]]

## 2. Hypothalamic, pituitary, and water balance pathology

*Applying primary, secondary, and tertiary axis rules directly to the sella explains how mass effect, adenoma lineage, and hypothalamic stalk injury disrupt anterior and posterior pituitary function*

<!-- exam-guidance:E5:emphasized:start -->
- **Explicitly emphasized.** **Bilateral (bitemporal) hemianopia** is the visual defect of a pituitary mass to memorize <!-- emphasis-id:E5-EMPH-01 -->
    - Source [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes.md|E5 lecture note]] · Transcript p. 1
- **Explicitly emphasized.** A **sudden worst headache with visual defects** in a patient with pituitary disease should raise suspicion of **apoplexy**, a medical and surgical emergency <!-- emphasis-id:E5-EMPH-02 -->
    - Source [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes.md|E5 lecture note]] · Transcript p. 9, Lecture Slides p. 21
- **Explicitly emphasized.** Know **micro versus macro adenoma** for radiologic classification <!-- emphasis-id:E5-EMPH-03 -->
    - Source [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes.md|E5 lecture note]] · Transcript p. 11, Lecture Slides p. 27
- **Explicitly emphasized.** **Prolactin secretion is controlled by dopamine**, so hyperprolactinemia is not always from a pituitary tumor <!-- emphasis-id:E5-EMPH-04 -->
    - Source [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes.md|E5 lecture note]] · Transcript p. 2, Lecture Slides p. 4
- **Explicitly emphasized.** Distinguish **adamantinomatous and papillary craniopharyngiomas** by age, histology, genetics, and cyst formation <!-- emphasis-id:E5-EMPH-05 -->
    - Source [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes.md|E5 lecture note]] · Transcript p. 13, Lecture Slides p. 33
- **Explicitly emphasized.** **Prolactinoma is the most common functional PitNET** and **gonadotroph tumor is the most common nonfunctioning PitNET** <!-- emphasis-id:E5-EMPH-06 -->
    - Source [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes.md|E5 lecture note]] · Transcript p. 11, Lecture Slides p. 28
<!-- exam-guidance:E5:emphasized:end -->
<!-- exam-guidance:E9:emphasized:start -->
- **Explicitly emphasized.** If a **bitemporal field defect** shows up anywhere in the quiz, keep it in mind as the visual sign of a pituitary mass <!-- emphasis-id:E9-EMPH-01 -->
    - Source [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · Transcript p. 1, Lecture Slides p. 2, video transcript 00:06:04–00:06:15
<!-- exam-guidance:E9:emphasized:end -->
<!-- exam-guidance:E13:emphasized:start -->
- **Explicitly emphasized.** For a prolactinoma question look at the **prolactin level, with above 200 ng/mL making it likely**, the tumor size against **1 cm**, and any mass effect, because **no mass effect means a dopamine agonist first** <!-- emphasis-id:E13-EMPH-02 -->
    - Source [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes.md|E13 lecture note]] · Transcript p. 4, RLS p. 8
<!-- exam-guidance:E13:emphasized:end -->
<!-- exam-guidance:E34:emphasized:start -->
- **Explicitly emphasized.** **Non-functioning pituitary adenomas are almost always gonadotroph adenomas**, and **anterior pituitary compression loses gonadotrophs and somatotrophs earliest while TSH, ACTH, and posterior pituitary ADH hold out longest** <!-- emphasis-id:E34-EMPH-03 -->
    - Source [[Endo/Lecture/E34 Endocrine Mystery Illness Exercise - Detailed Notes.md|E34 lecture note]] · Tran pp. 3–4, RLS pp. 21–23
<!-- exam-guidance:E34:emphasized:end -->

### Sellar masses, mass effect, and hypopituitarism

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    M["<b>Expanding sellar mass</b>"] --> C["<b>Optic chiasm compression</b><br/>bitemporal hemianopia"]
    M --> S["<b>Pituitary stalk compression</b><br/>cuts tonic dopamine<br/>raises prolactin"]
    M --> A["<b>Anterior lobe compression >75%</b><br/>loses GH and FSH/LH first<br/>TSH and ACTH later<br/>prolactin and ADH hold out longest"]
    M --> H["<b>Sudden hemorrhage into adenoma</b><br/>pituitary apoplexy emergency"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    class M,C,S,A proc
    class H warn
```

*Schematic · mass-effect cascades from an expanding sellar lesion*

- Pituitary disease presents as **local mass effect**, **hypopituitarism**, **hormone excess**, or an **incidental finding**
- **Sellar mass differential**
    - **Pituitary adenoma (PitNET)** is most common, arising from the anterior gland
    - Non-adenomatous lesions include **craniopharyngioma, meningioma, hyperplasia, germ cell tumors, sarcoma, chordoma, metastases, cysts (Rathke cleft cyst), abscess, hypophysitis, and carotid fistula**
    - **Pituicytomas** arise from posterior pituitary glial cells
- **Visual and vascular mass effects**
    - Upward growth presses against the optic chiasm to produce **bitemporal hemianopia (hemianopsia)**
    - **Nonfunctioning chromophobe adenomas** lack clinical hormone excess yet still cause mass effect and hypopituitarism
- **Sequence of anterior pituitary hormone loss**
    - Loss of **more than 75% of the anterior gland** triggers hypopituitarism
    - **GH and gonadotrophs (FSH and LH) fail earliest**, followed by **TSH and ACTH**, with **prolactin last**
    - **Posterior pituitary ADH holds out longest** in intrasellar PitNET compression, so **central diabetes insipidus favors a suprasellar lesion such as craniopharyngioma** over an adenoma
- **Stalk effect versus intrinsic pituitary loss**
    - **Hypothalamic or stalk lesions sever tonic dopamine inhibition and raise prolactin** while lowering other anterior pituitary hormones
    - **Intrinsic pituitary destruction lowers prolactin** alongside other anterior hormones

![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Pituitary Mass Bitemporal Hemianopia Visual Pathway - Diagram.webp|520]]

*Lecture Slides, E5 · Optic chiasm compression producing bitemporal hemianopia*

| ![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Pituitary Adenoma Gross Brain - Gross.webp\|330]] | ![[Endo/Other/Media/E11 - Pituitary Diseases/Large Sellar Mass Gadolinium MRI - MRI.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E5 · Large sellar pituitary adenoma at the skull base* | *Lecture Slides, E11 · Large sellar mass with chiasmal compression on MRI* |

### Congenital, inflammatory, vascular, and hypothalamic lesions

| Category | Entity | Key mechanism and clinical pathology |
|---|---|---|
| **Congenital midline** | **Septo-optic dysplasia and holoprosencephaly** | Midline brain and optic nerve defects with growth failure often first and congenital central DI |
| **Congenital migration** | **Kallmann syndrome** | Failed GnRH neuron migration causing **hypogonadotropic hypogonadism and anosmia** |
| **Congenital structural** | **Pituitary hypoplasia, stalk interruption, ectopic posterior pituitary, Rathke cleft cyst** | Interrupted portal vascular connection with early growth failure and variable stalk/posterior displacement |
| **Autoimmune** | **Lymphocytic hypophysitis** | Peripartum autoimmune lymphocytic infiltration mimicking a PitNET on MRI |
| **Ischemic** | **Sheehan syndrome** | Postpartum pituitary infarction after obstetric hemorrhage presenting with **failure to lactate** |
| **Hemorrhagic emergency** | **Pituitary apoplexy** | Acute hemorrhage into a pituitary tumor causing **thunderclap worst headache and acute visual loss** |
| **CSF herniation** | **Empty sella** | Subarachnoid CSF herniation flattening the gland, often incidental |
| **Infiltrative or trauma** | **Surgery, irradiation, hemochromatosis, trauma, tuberculosis** | Direct hypothalamic or pituitary parenchymal destruction |

- **Hypothalamic lesions follow the nucleus affected**
    - Supraoptic and paraventricular lesions cause **central diabetes insipidus**
    - **Ventromedial hypothalamic injury (e.g., stroke)** causes **insatiable appetite and hyperphagia**
    - **Lateral hypothalamic injury** causes **anorexia**

![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Pituitary Aplasia Hypoplasia Stalk Interruption Types - Diagram.webp|480]]

*Lecture Slides, E5 · Congenital pituitary hypoplasia, ectopic posterior pituitary, and stalk interruption*

| ![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Rathke Cleft Cyst MRI - Radiograph.webp\|330]] | ![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Rathke Cleft Cyst Histology - Histology.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E5 · Cystic sellar Rathke cleft cyst on sagittal MRI* | *Lecture Slides, E5 · Rathke cleft cyst ciliated epithelium* |

| ![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Lymphocytic Hypophysitis MRI - Radiograph.webp\|330]] | ![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Lymphocytic Hypophysitis Histology - Histology.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E5 · Lymphocytic hypophysitis mimicking PitNET on MRI* | *Lecture Slides, E5 · Lymphocytic infiltrate in hypophysitis* |

![[Endo/Other/Media/EX.12 - Energy Homeostasis, Endocrine Pancreas and Neurohormonal Regulation of Appetite/Hypothalamic lesion syndromes.webp|480]]

*Brick, EX.12 · Lateral versus ventromedial hypothalamic lesion syndromes*

### Pituitary neuroendocrine tumors and craniopharyngioma

- **Histologic separation of hyperplasia versus PitNET**
    - **Loss of reticulin network separates PitNET (neoplasia) from pituitary hyperplasia** (preserved acinar reticulin)
    - Tumors are classified by **pituitary lineage and hormone** and sized radiologically as **microadenomas (up to 1 cm)** or **macroadenomas (over 1 cm)**
- **Prolactinoma (lactotroph PitNET)**
    - **Most common functional PitNET**
    - Causes **amenorrhea, galactorrhea, and low bone density** in women and **low testosterone, gynecomastia, galactorrhea, and low bone density** in men
    - Differential of hyperprolactinemia includes **physiologic (pregnancy, lactation), idiopathic, stalk damage, pituitary tumors/infiltrations, systemic disease, and drugs (dopamine blockers)**
    - **Prolactin above 200 ng/mL strongly favors prolactinoma** over stalk effect
    - **First-line therapy is a dopamine agonist (cabergoline)** when there is no acute surgical mass-effect emergency, though a **large macroadenoma can still cause panhypopituitarism with prolactin elevated**
- **Somatotroph PitNET (acromegaly)**
    - Raises **GH and IGF-1** after epiphyseal plate closure, thickening **mandible, jaw, hands, feet, facial features, tongue, voice, and skin**
    - Causes **hypertension and type 2 diabetes mellitus from GH-induced insulin resistance** and should prompt consideration of **MEN1**
    - **Treated primarily with surgical resection**
- **Gonadotroph, corticotroph, and thyrotroph PitNETs**
    - **Gonadotroph adenoma is the most common nonfunctioning PitNET**, almost always without clinical hypergonadism
    - **Corticotroph adenoma** drives Cushing disease (Section 5), and **thyrotroph adenoma** is a rare cause of TSH-driven hyperthyroidism (Section 3)

![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Reticulin Stain Hyperplasia vs Neoplasia - Histology.webp|560]]

*Lecture Slides, E5 · Intact reticulin in hyperplasia versus disrupted reticulin in PitNET*

![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/PitNET Histology and IHC Panels by Subtype - Histology.webp|640]]

*Lecture Slides, E5 · PitNET histology and immunohistochemistry lineage panels*

| ![[Endo/Other/Media/E11 - Pituitary Diseases/Facial Features of Acromegaly - Clinical Photo.webp\|330]] | ![[Endo/Other/Media/E11 - Pituitary Diseases/Lactotroph Macroadenoma Shrinkage with Cabergoline - MRI.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E11 · Coarsened facial and jaw features of acromegaly* | *Lecture Slides, E11 · Lactotroph macroadenoma shrinkage on cabergoline* |

- **Craniopharyngioma** arises suprasellarly from **Rathke pouch remnants** and separates into two distinct clinicopathologic subtypes

| Feature | Adamantinomatous craniopharyngioma | Papillary craniopharyngioma |
|---|---|---|
| **Age** | **Children** (bimodal peak) | **Adults** |
| **Histology** | Palisading basaloid epithelium with **wet keratin** | **Squamous papillary** epithelium without wet keratin |
| **Genetics** | **CTNNB1** (beta-catenin) mutation | **BRAF V600E** mutation |
| **Cysts and imaging** | **Calcified cysts with cholesterol-rich machinery-oil fluid** | Typically **solid or non-calcified** |

| ![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Adamantinomatous Craniopharyngioma Histology - Histology.webp\|330]] | ![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Papillary Craniopharyngioma Histology - Histology.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E5 · Adamantinomatous craniopharyngioma with wet keratin* | *Lecture Slides, E5 · Papillary craniopharyngioma squamous papillae* |

![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Craniopharyngioma MRI and CT - Radiograph.webp|560]]

*Lecture Slides, E5 · Calcified childhood adamantinomatous versus non-calcified adult papillary craniopharyngioma*

### Posterior pituitary water balance pathology and the triphasic response

| Disorder | Mechanism and common causes | Urine and serum findings |
|---|---|---|
| **AVP deficiency (central DI)** | Defective ADH synthesis or release<br>**Congenital** septo-optic dysplasia, holoprosencephaly, **AD preprovasopressin misfolding (onset 2 to 5 years)**, **Wolfram syndrome**<br>**Acquired** **surgery most often**, **stalk transection (most vulnerable site)**, **craniopharyngioma, germinoma**, **Langerhans cell histiocytosis, sarcoidosis, lymphocytic hypophysitis** | **Dilute polyuria**, **hypernatremia**, **responds to desmopressin (DDAVP)** |
| **AVP resistance (nephrogenic DI)** | Renal collecting duct insensitivity to ADH<br>**X-linked V2 receptor defect**, **aquaporin-2 defects**, **hypercalcemia, hypokalemia, renal disease, lithium**, and other drugs | **Dilute polyuria**, **hypernatremia**, **minimal or no response to desmopressin** |
| **SIADH (SIAD)** | Inappropriate ADH activating collecting duct **V2 receptors**<br>**CNS** stroke, trauma, infection<br>**Lung** pneumonia, TB, **ectopic ADH from small cell lung carcinoma**<br>**Drugs** SSRIs, antipsychotics, carbamazepine, cyclophosphamide, vincristine, NSAIDs | **Dilutional hyponatremia** (confusion, seizures, coma), **concentrated urine**, **high urinary sodium (natriuresis)**, **NO significant peripheral edema** |

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    S["<b>Hypothalamic or<br/>pituitary surgery</b>"] --> P1["<b>Phase 1 · 0.5 to 2 days</b><br/>Transient DI<br/>axonal shock"] --> P2["<b>Phase 2 · 1 to 10 days</b><br/>SIADH<br/>ADH leak from dying neurons"] --> P3["<b>Phase 3 · Permanent</b><br/>Permanent DI<br/>80 to 90% neuron loss"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class S,P1 proc
    class P2 warn
    class P3 out
```

*Schematic · postoperative triphasic AVP response after neurosurgery*

- **Postoperative triphasic AVP response**
    - **Phase 1 (0.5 to 2 days)** brings transient DI, **Phase 2 (1 to 10 days)** brings SIADH from degenerating axons, and **Phase 3** brings **permanent DI once 80 to 90% of neurons are lost**
    - **A patient discharged during phase 2 can decompensate at home if the triphasic response is not suspected** (peer-shared caution)
- **Slow correction of hypernatremia**
    - Hypernatremia from free-water loss must be **corrected slowly** because brain cells accumulate **idiogenic osmoles** and **swell into cerebral edema** if serum sodium falls too rapidly

*Further reading:* [[Endo/Other/Study Material/Concepts/Pituitary Neuroendocrine Tumors and Hypopituitarism|Pituitary neuroendocrine tumors and hypopituitarism]] · [[Endo/Other/Study Material/Concepts/Hypopituitarism Evaluation and Replacement|Hypopituitarism evaluation and replacement]] · [[Endo/Other/Study Material/Concepts/Hypothalamic Nuclei and Lesion Syndromes|Hypothalamic nuclei and lesion syndromes]] · [[Endo/Other/Study Material/Concepts/Acromegaly Diagnosis and Treatment|Acromegaly diagnosis and treatment]] · [[Endo/Other/Study Material/Concepts/AVP Deficiency Versus SIADH|AVP deficiency versus SIADH]] · [[Endo/Other/Study Material/Concepts/Postoperative Triphasic AVP Response|Postoperative triphasic AVP response]] · [[Endo/Other/Study Material/Concepts/Hypernatremia Evaluation and Correction|Hypernatremia evaluation and correction]] · [[Endo/Other/Study Material/Concepts/Endocrine Case Reasoning Patterns|Endocrine case reasoning patterns]] · [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes.md|E1 detailed notes]] · [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes.md|E5 detailed notes]] · [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes|E7 detailed notes]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 detailed notes]] · [[Endo/Lecture/E11 Pituitary Diseases - Detailed Notes|E11 detailed notes]] · [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes.md|E13 detailed notes]] · [[Endo/Lecture/E34 Endocrine Mystery Illness Exercise - Detailed Notes.md|E34 detailed notes]] · [[Endo/Lecture/EX RXBricks/EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes|EX.5 detailed notes]]

## 3. Thyroiditis, goiter, and thyroid neoplasms

*Like the pituitary, thyroid disease divides into autoimmune stimulation or destruction, TSH-driven hyperplastic goiters, and distinct neoplasms whose cell of origin predicts nuclear morphology, spread, and tumor markers*

### Autoimmune and inflammatory thyroid disease

<!-- exam-guidance:E10:emphasized:start -->
- **Explicitly emphasized.** The lecturer says **Hashimoto thyroiditis** is a condition to be very familiar with <!-- emphasis-id:E10-EMPH-02 -->
    - Source [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes.md|E10 lecture note]] · Transcript p. 7, Lecture Slides p. 33
- **Explicitly emphasized.** The lecturer says **Graves disease** is a condition to be very familiar with <!-- emphasis-id:E10-EMPH-03 -->
    - Source [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes.md|E10 lecture note]] · Transcript p. 7, Lecture Slides p. 34
- **Explicitly emphasized.** Be aware of the **major clinical manifestations of hypothyroidism and hyperthyroidism** covered in the lecture <!-- emphasis-id:E10-EMPH-05 -->
    - Source [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes.md|E10 lecture note]] · Transcript p. 8, Lecture Slides p. 41
<!-- exam-guidance:E10:emphasized:end -->
<!-- exam-guidance:E12:emphasized:start -->
- **Explicitly emphasized.** Focus on the **common causes of hyperthyroidism**, **Graves disease as the most common**, **toxic multinodular goiter**, and **toxic adenoma** <!-- emphasis-id:E12-EMPH-02 -->
    - Source [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes.md|E12 lecture note]] · Transcript p. 4, RLS p. 17
- **Explicitly emphasized.** **Riedel thyroiditis** is very rare but very important to understand, because the **dense fibrosis goes outside the capsule while the fibrosis of Hashimoto thyroiditis does not** <!-- emphasis-id:E12-EMPH-03 -->
    - Source [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes.md|E12 lecture note]] · Transcript p. 9, Lecture Slides pp. 30, 38–40, RLS pp. 45–47
- **Explicitly emphasized.** The thyroid autoantibodies are **non-monoclonal mixtures that wax and wane**, so **Hashimoto thyroiditis and Graves disease can coexist or convert** and patients need frequent follow-up with hormone doses titrated <!-- emphasis-id:E12-EMPH-04 -->
    - Source [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes.md|E12 lecture note]] · Transcript pp. 6–7, RLS pp. 24–25, 27
- **Explicitly emphasized.** The lecturer emphasizes **TPO antibodies and TSH-receptor antibodies** as the more useful biomarkers for separating autoimmune thyroid diseases <!-- emphasis-id:E12-EMPH-09 -->
    - Source [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes.md|E12 lecture note]] · Lecture Slides p. 22, RLS pp. 26–27
- **Explicitly emphasized.** Of the uncommon causes of hyperthyroidism the lecturer specifically emphasizes **exogenous thyroid hormone intake**, and a patient on replacement needs periodic dose titration to avoid iatrogenic thyrotoxicosis <!-- emphasis-id:E12-EMPH-10 -->
    - Source [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes.md|E12 lecture note]] · Lecture Slides p. 14, Transcript p. 4, RLS p. 17
- **Explicitly emphasized.** The lecturer particularly emphasizes that **Hashimoto thyroiditis can coexist with or follow Graves disease**, so consider it when thyroid function changes during long-term follow-up <!-- emphasis-id:E12-EMPH-11 -->
    - Source [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes.md|E12 lecture note]] · Lecture Slides p. 27, RLS p. 31
- **Explicitly emphasized.** The lecturer emphasizes that **nuclear enlargement, spindle-shaped morphology, and atypia in Hashimoto thyroiditis may be reactive and should not automatically be read as malignancy on fine needle aspiration** <!-- emphasis-id:E12-EMPH-12 -->
    - Source [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes.md|E12 lecture note]] · Lecture Slides p. 32, RLS p. 38
<!-- exam-guidance:E12:emphasized:end -->

- **Autoimmune mirror-image spectrum**
    - **Hashimoto thyroiditis and Graves disease** share autoimmune overlap via **non-monoclonal antibody mixtures that wax and wane**, allowing the diseases to **coexist or convert** over time
    - **TPO antibodies** and **TSH-receptor antibodies (TRAb)** are the highest-yield diagnostic biomarkers
- **Graves disease**
    - **Most common cause of hyperthyroidism**, typically affecting **women aged 20 to 40**
    - **Stimulating TSH-receptor antibodies** drive autonomous hormone output (**high T3 and T4, low TSH, diffuse high RAIU**)
    - **Exophthalmos (infiltrative orbitopathy)** and **pretibial myxedema** are Graves-specific findings, and **orbital fibroblast stimulation by TRAb can worsen after radioactive iodine and persist after thyroid hormone levels normalize**
    - Grossly **diffusely enlarged, beefy-red gland** with **tall columnar cells, papillary infoldings, and scalloped colloid** lacking papillary carcinoma nuclear features
- **Hashimoto thyroiditis**
    - **Most common cause of hypothyroidism in the United States and iodine-sufficient populations**, peaking in **women aged 45 to 60** and associating with **pernicious anemia, myasthenia gravis, Addison disease, type 1 diabetes, and ovarian failure**
    - Presents with a **painless nontender goiter** (sometimes transient early **hashitoxicosis** with **low RAIU** and normal ESR), progressing to **high TSH, low T3/T4, >90% TPO antibodies** (plus Tg or blocking antibodies), **low RAIU** (infiltrate rather than hyperplasia), and occasional pretibial myxedema
    - Grossly **firm, pale "fish-flesh" gland** with **lymphoplasmacytic infiltrate, germinal centers, follicular atrophy, Hürthle (oncocytic) cell metaplasia**, and **fibrosis confined inside the capsule**
    - **Reactive nuclear enlargement, spindle morphology, and atypia on FNA** mimic malignancy, while true malignant risk is **primary thyroid B-cell lymphoma**
- **Other thyroiditis and exogenous thyrotoxicosis**
    - **Postpartum thyroiditis** is **painless and triphasic**, showing **low RAIU** in the hyperthyroid phase and lymphocytic infiltrate **without germinal centers**
    - **De Quervain (subacute granulomatous) thyroiditis** follows a viral illness with a **painful, tender gland**, **triphasic course**, **high ESR**, **low RAIU**, and **granulomas with giant cells**
    - **Riedel thyroiditis** produces a **rock-hard gland with IgG4-related fibrosis extending OUTSIDE the capsule** (and potentially into the **parathyroids**), contrasting sharply with intracapsular Hashimoto fibrosis
    - **Exogenous (or hamburger) thyrotoxicosis** causes **atrophic gland, low RAIU, high T3/T4, and low TSH**, while **chronic overtreatment causes subclinical hyperthyroidism and bone loss**
- **Systemic thyroid syndromes**
    - **Hypothyroidism** features **carpal tunnel syndrome**, cold intolerance, bradycardia, weight gain, and myxedema, culminating in **myxedema coma** (coma, hypothermia, hypoventilation, possible adrenal insufficiency)
    - **Hyperthyroidism** features **atrial fibrillation, lid lag, osteopenia, and tremor**, culminating in **thyroid storm** (hospitalized emergency)
    - **Euthyroid sick syndrome** produces a transient **low T3 with low-to-normal T4 and TSH** in critical illness

| Disorder | Clinical and lab hallmark | RAIU | Gross and microscopic pathology |
|---|---|---|---|
| **Graves disease** | Women 20 to 40, **TRAb positive**, **exophthalmos and pretibial myxedema** | **Diffuse high** | **Beefy-red gland**, **papillary infoldings, scalloped colloid** |
| **Hashimoto thyroiditis** | Women 45 to 60, painless goiter, **TPO >90%**, early hashitoxicosis then hypo | **Low** | **Fish-flesh pale gland**, **germinal centers, Hürthle cells**, **intracapsular fibrosis** |
| **Postpartum thyroiditis** | Painless **triphasic** course after delivery | **Low** in hyper phase | Lymphocytes **without germinal centers** |
| **De Quervain thyroiditis** | Post-viral **painful tender goiter**, **high ESR**, triphasic | **Low** in hyper phase | **Granulomas with giant cells** |
| **Riedel thyroiditis** | Rock-hard fixed neck mass, **IgG4-related**, may compress parathyroids | Low or variable | **Dense fibrosis extending OUTSIDE capsule** |
| **Exogenous thyrotoxicosis** | Surreptitious or over-replaced thyroid hormone, low thyroglobulin | **Low / absent** | **Atrophic gland** |

![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Thyroid Autoantibody Summary - Diagram.webp|600]]

*Lecture Slides, E12 · Thyroid autoantibody targets and clinical disease links*

| ![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Graves Disease Gross - Gross.webp\|330]] | ![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Graves Disease Microscopic Panel 1 - Histology.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E12 · Beefy-red Graves thyroid gland* | *Lecture Slides, E12 · Tall columnar cells, papillary infoldings, and scalloped colloid* |

| ![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Hashimoto Thyroiditis Gross - Gross.webp\|330]] | ![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Hashimoto Thyroiditis Microscopic 2 - Histology.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E12 · Pale fish-flesh Hashimoto thyroid* | *Lecture Slides, E12 · Lymphoid follicles with germinal centers* |

| ![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Hashimoto Thyroiditis Microscopic 3 - Histology.webp\|330]] | ![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/De Quervain Thyroiditis Microscopic - Histology.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E12 · Hürthle cell metaplasia with lymphocytes* | *Lecture Slides, E12 · Granulomas with giant cells in de Quervain thyroiditis* |

| ![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Riedel Thyroiditis Gross - Gross.webp\|330]] | ![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Riedel Thyroiditis Microscopic High Power - Histology.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E12 · Firm extracapsular fibrotic mass in Riedel thyroiditis* | *Lecture Slides, E12 · Dense hyalinized fibrosis without Hürthle cells* |

![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Graves Disease Ophthalmopathy Patient 1 - Clinical Photo.webp|380]]

*Lecture Slides, E12 · Infiltrative ophthalmopathy (exophthalmos) in Graves disease*

### Goiter, iodine deficiency, and congenital hypothyroidism

<!-- exam-guidance:E12:emphasized:start -->
- **Explicitly emphasized.** **Iodine deficiency in a woman with a colloid goiter can cause congenital hypothyroidism in her baby**, and **cretinism is the most preventable cause of intellectual disability worldwide**, which the lecturer calls the most important thing to remember <!-- emphasis-id:E12-EMPH-01 -->
    - Source [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes.md|E12 lecture note]] · Transcript p. 10, RLS pp. 49–50
- **Explicitly emphasized.** The lecturer emphasizes that **exclusive use of non-iodized salt such as Himalayan salt** can cause iodine deficiency even in otherwise iodine-sufficient regions <!-- emphasis-id:E12-EMPH-13 -->
    - Source [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes.md|E12 lecture note]] · Lecture Slides p. 41, Transcript p. 10, RLS p. 49
<!-- exam-guidance:E12:emphasized:end -->

- **Goiter prerequisites and drivers**
    - Goiter requires **TSH-responsive thyroid tissue**, so it is **absent after thyroidectomy and in central hypothyroidism**
    - Forms with **iodine deficiency**, **excess TSH from a pituitary adenoma**, or **goitrogens** (**lithium, potassium perchlorate, phenobarbital**), occurring in both hypothyroidism and hyperthyroidism
- **Diffuse colloid goiter and congenital hypothyroidism**
    - **Iodine deficiency** (including modern **non-iodized Himalayan salt**, restrictive vegan/gluten-free diets, or prolonged parenteral nutrition) lowers thyroid hormone synthesis, raising TSH and creating a **diffuse colloid goiter** without pretibial myxedema
    - Maternal iodine deficiency risks **congenital hypothyroidism (cretinism)** with **short stature and permanent intellectual disability**, making **early recognition of congenital hypothyroidism and dyshormonogenesis** critical
- **Multinodular goiter**
    - **Chronic TSH stimulation** drives uneven follicular proliferation and involution
    - Expanding nodules compress neighbors to cause **ischemia, hemorrhage, fibrosis, and calcification**
    - Autonomous nodules cause **toxic multinodular goiter (Plummer disease)**, and **coexisting cancer must be excluded** in asymmetric or dominant nodules

| ![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Colloid Goiter Iodine Deficiency - Clinical Photo.webp\|330]] | ![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Diffuse Colloid Goiter - Histology.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E12 · Diffuse colloid goiter from iodine deficiency* | *Lecture Slides, E12 · Dilated colloid-filled follicles with flattened epithelium* |

| ![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Multinodular Goiter Gross Specimen - Gross.webp\|330]] | ![[Endo/Other/Media/E10 - Physiology of the Thyroid Gland/Cretinism Children - Clinical Photo.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E12 · Multinodular goiter gross cut surface* | *Lecture Slides, E10 · Untreated congenital hypothyroidism (cretinism)* |

![[Endo/Other/Media/E12 - Autoimmune Thyroid Disorders, Multinodular Goiter/Multinodular Goiter Microscopic Labeled - Histology.webp|480]]

*Lecture Slides, E12 · Multinodular goiter showing variable follicle sizes, fibrosis, and cystic change*

### Thyroid neoplasms and molecular genetics

<!-- exam-guidance:E1:emphasized:start -->
- **Explicitly emphasized.** Understand the thyroid cancer terminology, with **papillary and follicular cancer from follicular cells** and **medullary cancer from parafollicular cells** <!-- emphasis-id:E1-EMPH-07 -->
    - Source [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes.md|E1 lecture note]] · Transcript p. 8, RLS p. 27
<!-- exam-guidance:E1:emphasized:end -->
<!-- exam-guidance:E18:emphasized:start -->
- **Explicitly emphasized.** Focus on **four questions for every tumor**, where it comes from, what it looks like, how it spreads, and what that means for diagnosis and treatment <!-- emphasis-id:E18-EMPH-01 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript p. 1, Lecture Slides p. 1, RLS pp. 1–2
- **Explicitly emphasized.** **Radiation exposure, especially in childhood to the head and neck**, is one of the most important risk factors for **papillary carcinoma** <!-- emphasis-id:E18-EMPH-02 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript p. 2, Lecture Slides p. 3, RLS p. 6
- **Explicitly emphasized.** Recognize the **characteristic gene associations**, **BRAF and RET or NTRK fusions in papillary**, **RAS and PAX8::PPARG in follicular**, **RET in medullary**, and **TP53 and TERT in anaplastic carcinoma** <!-- emphasis-id:E18-EMPH-03 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript p. 3, Lecture Slides p. 5, RLS p. 8
- **Explicitly emphasized.** For **papillary carcinoma** the exam emphasis is the **characteristic nuclear morphology** and the **lymphatic route of metastasis** <!-- emphasis-id:E18-EMPH-04 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript p. 3, Lecture Slides p. 6, RLS p. 9
- **Explicitly emphasized.** The comparison to remember is that **papillary carcinoma is recognized by its nuclei while follicular carcinoma requires evidence of invasion** <!-- emphasis-id:E18-EMPH-05 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript pp. 3–4, Lecture Slides p. 7, RLS pp. 9–10
- **Explicitly emphasized.** For **oncocytic carcinoma** remember the **cell appearance**, the **follicular origin**, and the **need to show invasion**, as in follicular carcinoma <!-- emphasis-id:E18-EMPH-06 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript p. 4, Lecture Slides p. 8, RLS p. 11
- **Explicitly emphasized.** For **anaplastic carcinoma** recognize that **loss of differentiation goes with rapid growth, difficult treatment, and poor prognosis**, and recognize the **emergency with the airway assessed first** <!-- emphasis-id:E18-EMPH-07 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript pp. 4–5, Lecture Slides pp. 8–9, RLS pp. 12–13
- **Explicitly emphasized.** For **medullary carcinoma** the main points are **C cells, calcitonin, amyloid, and RET mutation, with germline RET testing in every patient** <!-- emphasis-id:E18-EMPH-08 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript p. 5, Lecture Slides p. 10, RLS p. 14
- **Explicitly emphasized.** **TSH is the first test in a nodule**, **calcitonin and CEA** help in medullary carcinoma, **RET testing** is recommended in all medullary patients, and **thyroglobulin is a follow-up marker and not a test for a new nodule** <!-- emphasis-id:E18-EMPH-09 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript pp. 7–8, Lecture Slides pp. 16–17, RLS pp. 22–23
- **Explicitly emphasized.** The faculty emphasized linking **punctate microcalcifications on ultrasound with psammoma bodies in papillary carcinoma** <!-- emphasis-id:E18-EMPH-10 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript p. 11, Lecture Slides p. 28, RLS pp. 20, 24
- **Explicitly emphasized.** **AJCC staging predicts mortality** while **ATA recurrence risk predicts persistent or recurrent disease**, and both are needed <!-- emphasis-id:E18-EMPH-11 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript p. 8, Lecture Slides p. 19, RLS p. 26
- **Explicitly emphasized.** The lecturer emphasized **integrating cellular origin, histology, metastatic pattern, and molecular alterations** to establish the diagnosis and guide treatment <!-- emphasis-id:E18-EMPH-12 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript p. 10, Lecture Slides p. 24, RLS p. 32
<!-- exam-guidance:E18:emphasized:end -->

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    T["<b>Thyroid neoplasm</b>"] --> F["<b>Follicular cell</b>"]
    T --> C["<b>Parafollicular C cell</b>"]
    T --> L["<b>Lymphoid cell</b>"]
    F --> P["<b>Papillary (~80%)</b><br/>Orphan Annie nuclei<br/>lymphatic spread"]
    F --> FO["<b>Follicular and oncocytic</b><br/>capsular or vascular invasion<br/>hematogenous spread"]
    F --> A["<b>Anaplastic (~2%)</b><br/>undifferentiated<br/>airway emergency"]
    C --> M["<b>Medullary</b><br/>amyloid, calcitonin, CEA<br/>germline RET testing"]
    L --> LY["<b>Primary thyroid lymphoma (~3%)</b><br/>B-cell after Hashimoto"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class T,F,C,L proc
    class A warn
    class P,FO,M,LY out
```

*Schematic · classification of thyroid neoplasms by cell of origin and diagnostic discriminator*

| Neoplasm | Cell of origin | Diagnostic morphology | Spread | Molecular driver and clinical keys |
|---|---|---|---|---|
| **Papillary carcinoma (~80%)** | Follicular | **Optically clear Orphan Annie nuclei**, **nuclear grooves**, **intranuclear pseudoinclusions**, **psammoma bodies** (US punctate microcalcifications) | **Lymphatics** to cervical nodes | **BRAF V600E**, **RET** and **NTRK** fusions<br>Risk **childhood head and neck radiation** |
| **Follicular carcinoma** | Follicular | Indistinguishable from adenoma on FNA<br>**Requires capsular or vascular invasion** | **Hematogenous** to **lung and bone** | **RAS** mutations and **PAX8::PPARG** |
| **Oncocytic carcinoma** | Follicular | Large **granular pink mitochondria-rich (Hürthle)** cells<br>**Requires capsular or vascular invasion** | Hematogenous | Reduced radioiodine uptake |
| **Anaplastic carcinoma (~2%)** | Follicular (dedifferentiated) | Undifferentiated pleomorphic giant and spindle cells | Rapid local neck invasion | **TP53** and **TERT** (plus BRAF V600E)<br>**Airway emergency in older adults** |
| **Medullary carcinoma** | **Parafollicular C cell** | Nests with **stromal amyloid** | Nodes and local invasion | **RET** (~25% hereditary **MEN2A/2B**)<br>**Calcitonin** and **CEA**, **normal RAIU** |
| **Primary thyroid lymphoma (~3%)** | B lymphocyte | Dense lymphoid infiltrate | Local tracheal compression | Follows **Hashimoto thyroiditis**<br>Core biopsy and lymphoma therapy |

- **Nodule evaluation and staging distinctions**
    - **TSH is the first test** in a thyroid nodule, **calcitonin and CEA** evaluate medullary carcinoma, **germline RET testing** is performed in every medullary patient, and **thyroglobulin is a post-treatment surveillance marker rather than a new-nodule diagnostic test**
    - **AJCC staging predicts mortality**, whereas **ATA recurrence risk predicts persistent or recurrent disease**, and both guide management

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Classification of Thyroid Tumors by Cellular Origin - Diagram.webp|560]]

*Lecture Slides, E18 · Classification of thyroid tumors by cellular origin*

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Papillary Thyroid Carcinoma Histology Panels - Histology.webp|460]]

*Lecture Slides, E18 · Papillary thyroid carcinoma showing Orphan Annie nuclei, grooves, pseudoinclusions, and psammoma bodies*

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Follicular Thyroid Carcinoma Vascular Invasion - Histology.webp|560]]

*Lecture Slides, E18 · Follicular thyroid carcinoma proven by vascular invasion within the capsule*

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Oncocytic Thyroid Carcinoma - Histology.webp|560]]

*Lecture Slides, E18 · Oncocytic (Hürthle cell) thyroid carcinoma morphology*

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Medullary Thyroid Carcinoma - Histology.webp|560]]

*Lecture Slides, E18 · Medullary thyroid carcinoma nests with extracellular amyloid and stippled chromatin*

| ![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Anaplastic Thyroid Carcinoma Giant Cell - Histology.webp\|330]] | ![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Anaplastic Thyroid Carcinoma Neck Swelling - Clinical Photo.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E18 · Pleomorphic giant-cell anaplastic carcinoma* | *Lecture Slides, E18 · Rapidly enlarging hard neck mass in anaplastic carcinoma* |

| ![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Primary Thyroid Lymphoma Tracheal Compression - CT.webp\|330]] | ![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Primary Thyroid Lymphoma Lymphocytic Infiltration - Histology.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E18 · Tracheal compression on CT in primary thyroid lymphoma* | *Lecture Slides, E18 · Dense B-cell lymphocytic infiltration in thyroid lymphoma* |

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Diagnostic Approach to a Thyroid Nodule - Algorithm.webp|560]]

*Lecture Slides, E18 · Diagnostic work-up of a thyroid nodule*

*Further reading:* [[Endo/Other/Study Material/Concepts/Thyroiditis and Goiter Pathology Compared|Thyroiditis and goiter pathology compared]] · [[Endo/Other/Study Material/Concepts/Thyroid Function Test and Uptake Patterns|Thyroid function test and uptake patterns]] · [[Endo/Other/Study Material/Concepts/Thyroid Hormone Effects and Development|Thyroid hormone effects and development]] · [[Endo/Other/Study Material/Concepts/Thyroid Cancer Types and Molecular Genetics|Thyroid cancer types and molecular genetics]] · [[Endo/Other/Study Material/Concepts/Thyroid Nodule Work-up and Thyroid Cancer Staging|Thyroid nodule work-up and thyroid cancer staging]] · [[Endo/Other/Study Material/Concepts/Antithyroid Drugs and Thyroid Hormone Therapy|Antithyroid drugs and thyroid hormone therapy]] · [[Endo/Study Material/Conditions/Comparator/Thyroid Disorders|Thyroid Disorders]] · [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes.md|E1 detailed notes]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 detailed notes]] · [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes.md|E10 detailed notes]] · [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes.md|E12 detailed notes]] · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes|E15 detailed notes]] · [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 detailed notes]] · [[Endo/Lecture/EX RXBricks/EX.6 All About the Thyroid - Detailed Notes|EX.6 detailed notes]]

## 4. Parathyroid tumors, calcium disorders, and metabolic bone pathology

*Moving behind the thyroid gland reaches the parathyroids, where chief-cell proliferation, CaSR defects, and PTH or vitamin D imbalance dictate serum calcium, QT intervals, and bone remodeling*

### Hypocalcemia pathology and metabolic causes

<!-- exam-guidance:E14:emphasized:start -->
- **Explicitly emphasized.** After thyroidectomy the **parathyroid glands may be stunned for several weeks**, so plasma calcium has to be monitored carefully and supplemented as needed <!-- emphasis-id:E14-EMPH-07 -->
    - Source [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes.md|E14 lecture note]] · Transcript p. 6, Lecture Slides p. 14, RLS p. 23
<!-- exam-guidance:E14:emphasized:end -->
<!-- exam-guidance:E16:emphasized:start -->
- **Explicitly emphasized.** **Measure PTH early in hypocalcemia**, because it is the **first laboratory test** and separates PTH-mediated from non-PTH-mediated disease <!-- emphasis-id:E16-EMPH-03 -->
    - Source [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes.md|E16 lecture note]] · Transcript pp. 5–6, Lecture Slides p. 13
- **Explicitly emphasized.** **Always check magnesium in hypocalcemia and correct hypomagnesemia**, because severe deficiency makes calcium hard to correct <!-- emphasis-id:E16-EMPH-04 -->
    - Source [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes.md|E16 lecture note]] · Transcript pp. 3, 5, Lecture Slides p. 13
- **Explicitly emphasized.** **Obtain an ECG in hypocalcemia**, with **about 440 ms as the general upper reference for the QT interval**, and remember that **hypocalcemia prolongs the QT interval while hypercalcemia shortens it** <!-- emphasis-id:E16-EMPH-05 -->
    - Source [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes.md|E16 lecture note]] · Transcript p. 5, Lecture Slides p. 10
- **Explicitly emphasized.** Remember the **HAM mnemonic for autoimmune polyendocrine syndrome type 1**, which is **hypoparathyroidism, adrenal insufficiency, and mucocutaneous candidiasis** <!-- emphasis-id:E16-EMPH-06 -->
    - Source [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes.md|E16 lecture note]] · Transcript p. 4, Lecture Slides p. 14
<!-- exam-guidance:E16:emphasized:end -->

$$\text{Corrected calcium (mg/dL)} = \text{measured calcium} + 0.8 \times (4.0 - \text{serum albumin})$$

- **Albumin correction and ionized calcium** — order serum albumin with every total calcium, and measure **ionized calcium directly when albumin or pH is abnormal**
- **PTH-mediated hypocalcemia**
    - **Post-surgical hypoparathyroidism** after thyroidectomy or parathyroidectomy is most common, including **transient parathyroid stunning for several weeks**
    - **APS-1 (HAM triad)** combines hypoparathyroidism, adrenal insufficiency, and mucocutaneous candidiasis
    - **DiGeorge syndrome (22q11.2 deletion)**, **low or high magnesium** (both suppress PTH), activating CaSR variants, and PTH resistance
- **Non-PTH-mediated hypocalcemia**
    - **Vitamin D deficiency or activation defects**
    - **Hungry bone syndrome** after parathyroidectomy or rickets correction, **pancreatitis**, **sepsis**, **hyperphosphatemia**, and **tumor lysis syndrome**
    - **Citrate blood-product preservation chelates free calcium**, causing **acute symptomatic hypocalcemia despite normal total calcium**
- **Manifestations and cardiac risk**
    - **Tetany, Trousseau sign, Chvostek sign, seizures**, and a **prolonged QT interval (>440 ms reference)**
    - **Chronic hypocalcemia** produces **basal ganglia calcification and cataracts**

| ![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Hypocalcemia Arm with Blood Pressure Cuff - Diagram.webp\|260]] | ![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Hypocalcemia Facial Tap Illustration - Diagram.webp\|260]] |
|:--|:--:|
| *Lecture Slides, E16 · Trousseau carpal spasm on cuff inflation* | *Lecture Slides, E16 · Chvostek facial nerve twitch* |

![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Hypocalcemia ECG - EKG.webp|520]]

*Lecture Slides, E16 · Prolonged QT interval in hypocalcemia*

### Hypercalcemia mechanisms and FHH versus primary hyperparathyroidism

<!-- exam-guidance:E16:emphasized:start -->
- **Explicitly emphasized.** **PTH is the first test to order in hypercalcemia**, and PTH must be **interpreted relative to the concurrent calcium**, so a **normal PTH with high calcium is inappropriately normal** <!-- emphasis-id:E16-EMPH-07 -->
    - Source [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes.md|E16 lecture note]] · Transcript pp. 6, 9, Lecture Slides p. 16
- **Explicitly emphasized.** **Hypercalcemia can mimic myocardial infarction on ECG through ST-T abnormalities**, so assess the QT interval, the distribution of changes, and cardiac biomarkers <!-- emphasis-id:E16-EMPH-08 -->
    - Source [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes.md|E16 lecture note]] · Transcript p. 8, Lecture Slides p. 19
- **Explicitly emphasized.** **Distinguish familial hypocalciuric hypercalcemia from primary hyperparathyroidism**, with a **24-hour urine calcium and the calcium-to-creatinine clearance ratio**, and **rule it out before sending a patient to surgery** <!-- emphasis-id:E16-EMPH-09 -->
    - Source [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes.md|E16 lecture note]] · Transcript pp. 7, 9, Lecture Slides pp. 20–21, 24
- **Explicitly emphasized.** **Measure PTH before ordering PTHrP**, because PTHrP testing makes sense only when endogenous PTH is suppressed and malignancy is suspected <!-- emphasis-id:E16-EMPH-10 -->
    - Source [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes.md|E16 lecture note]] · Transcript p. 8, Lecture Slides p. 22
<!-- exam-guidance:E16:emphasized:end -->

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    CA["<b>Confirmed hypercalcemia</b><br/>corrected or ionized"] --> PTH{"<b>Measure PTH first</b>"}
    PTH -- "elevated or<br/>inappropriately normal" --> UC{"<b>24-h urine calcium and<br/>Ca/Cr clearance ratio</b>"}
    UC -- "high or normal" --> PHPT["<b>Primary or tertiary HPT</b>"]
    UC -- "low" --> FHH["<b>FHH (AD CaSR variant)</b><br/>no surgery"]
    PTH -- "suppressed" --> NP["<b>Non-PTH-mediated</b>"]
    NP --> MAL["<b>Malignancy</b><br/>PTHrP (SCC lung, RCC)<br/>or osteolysis"]
    NP --> CAL["<b>Calcitriol excess</b><br/>sarcoidosis or lymphoma"]
    NP --> OTH["<b>Vitamin D toxicity, milk-alkali,<br/>thiazides, lithium</b>"]
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class PTH,UC dec
    class CA,NP proc
    class PHPT,FHH,MAL,CAL,OTH out
```

*Decision pathway · sorting hypercalcemia by concurrent PTH and urinary calcium*

| Disorder | PTH and phosphate | Mechanism and hallmark clues |
|---|---|---|
| **Primary hyperparathyroidism** | **High or inappropriately normal PTH**, **low phosphate** | Kidney continues wasting phosphate while retaining calcium and driving calcitriol<br>Sustained PTH excess resorbs bone most in **ribs, clavicles, pelvic girdle, and mandible** |
| **Secondary hyperparathyroidism** | **High PTH** (appropriate response), low/normal calcium | **Chronic kidney disease** via **phosphate retention, high FGF23, low calcitriol, and low calcium**, or vitamin D deficiency |
| **Tertiary hyperparathyroidism** | Autonomous **high PTH** with hypercalcemia | Prolonged secondary stimulation causes autonomous gland hyperfunction |
| **Familial hypocalciuric hypercalcemia (FHH)** | Inappropriately normal or mildly high PTH | **Autosomal dominant inactivating CaSR variant**<br>**Mild hypercalcemia (<12 mg/dL)**, **hypocalciuria**, **no significant bone resorption**, **NO treatment or surgery** |
| **Humoral hypercalcemia of malignancy** | **Suppressed PTH**, low phosphate | **PTHrP** (**squamous cell lung carcinoma, renal cell carcinoma**) mimicking PTH and feeding a **TGF-beta loop in bone**, or osteolytic bone metastases |
| **Granulomatous disease and lymphoma** | **Suppressed PTH** | **Macrophage 1-alpha-hydroxylase calcitriol excess** (e.g., sarcoidosis) |
| **Toxic and drug causes** | **Suppressed PTH** (except lithium) | **Vitamin D supplement excess, milk-alkali syndrome, thiazides, lithium** |

- **ECG caution** — **hypercalcemia shortens the QT interval** and can **mimic myocardial infarction** through ST-T changes

![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/PTH versus Serum Calcium Quadrants - Diagram.webp|480]]

*Lecture Slides, E16 · Diagnostic quadrants of PTH versus serum calcium*

| ![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Hypercalcemia of Malignancy Mechanisms - Diagram.webp\|420]] | ![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Hypercalcemia ECG Changes - EKG.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E16 · Humoral PTHrP versus osteolytic hypercalcemia of malignancy* | *Lecture Slides, E16 · Shortened QT and ST-T changes mimicking infarction* |

### Parathyroid hyperplasia, adenoma, and carcinoma

<!-- exam-guidance:E17:emphasized:start -->
- **Explicitly emphasized.** A **definitive diagnosis of parathyroid carcinoma requires unequivocal identification of invasion and/or metastasis**, which the lecturer calls a really important point in parathyroid tumor diagnosis <!-- emphasis-id:E17-EMPH-01 -->
    - Source [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes.md|E17 lecture note]] · Transcript pp. 4–5, 7, RLS pp. 11, 18, 22
- **Explicitly emphasized.** Be able to **define the key words from the lecture**, or say a couple of sentences about each, because that prepares you for any type of exam question <!-- emphasis-id:E17-EMPH-02 -->
    - Source [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes.md|E17 lecture note]] · Transcript p. 1, LO p. 1
<!-- exam-guidance:E17:emphasized:end -->

- All primary parathyroid lesions feature **increased parathyroid cell proliferation** and **calcium-insensitive PTH secretion**
- **About 10% of primary hyperparathyroidism is hereditary and autosomal dominant**, involving **MEN1 (menin)**, **MEN2A (activating RET)**, **MEN4 (CDKN1B p27)**, or **HPT-JT (CDC73 parafibromin, carrying 10 to 15% carcinoma risk)** (Section 6)

| Lesion | Share of PHPT | Morphology and genetics | Clinical course |
|---|---|---|---|
| **Single or multiple adenoma** | **80 to 85%** single<br>**~5%** multiple | **Well-circumscribed encapsulated nodule** (mostly **chief cells**) with **compressed rim of normal gland**<br>**MEN1** (30 to 40%), **cyclin D1** (~40%) | Peaks in **women around age 60**, **cured by surgical removal** |
| **Parathyroid hyperplasia** | **10 to 15%** | **Multiglandular, often asymmetric, nodular more than diffuse**, **increased cellularity, decreased stromal fat**, altered cords, **negligible compression** | Requires multigland management |
| **Parathyroid carcinoma** | **Under 1%** | **Unequivocal vascular, lymphatic, perineural, or adjacent-structure invasion or metastasis** required<br>**CDC73** (70 to 100%), **CCND1** (~90%) | Peaks at **40 to 50 years**, **markedly high PTH and calcium**, **recurs after 2 to 4 years** (~25% metastasize), **lifelong follow-up** |

![[Endo/Other/Media/E17 - Parathyroid Pathology and MEN 1 Syndrome/Primary Hyperparathyroidism Causes Overview - Diagram.webp|640]]

*Lecture Slides, E17 · Frequency and features of primary hyperparathyroidism causes*

| ![[Endo/Other/Media/E17 - Parathyroid Pathology and MEN 1 Syndrome/Nodular Focal Hyperplasia - Histology.webp\|330]] | ![[Endo/Other/Media/E17 - Parathyroid Pathology and MEN 1 Syndrome/Parathyroid Adenoma Pathology 1 - Histology.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E17 · Nodular parathyroid hyperplasia lacking peripheral compression* | *Lecture Slides, E17 · Parathyroid adenoma with capsule and compressed normal rim* |

| ![[Endo/Other/Media/E17 - Parathyroid Pathology and MEN 1 Syndrome/Parathyroid Carcinoma Specimen - Gross.webp\|330]] | ![[Endo/Other/Media/E17 - Parathyroid Pathology and MEN 1 Syndrome/Parathyroid Carcinoma Invasion into Thyroid Gland - Histology.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E17 · Parathyroid carcinoma gross specimen* | *Lecture Slides, E17 · Parathyroid carcinoma invading thyroid parenchyma* |

| ![[Endo/Other/Media/E17 - Parathyroid Pathology and MEN 1 Syndrome/Parathyroid Carcinoma Vessel Invasion - Histology.webp\|330]] | ![[Endo/Other/Media/E17 - Parathyroid Pathology and MEN 1 Syndrome/HPT-JT Skull Reconstruction - CT.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E17 · Vascular invasion diagnostic of parathyroid carcinoma* | *Lecture Slides, E17 · Jaw ossifying fibroma and brown tumor pattern in HPT-JT* |

### Metabolic bone pathology

<!-- exam-guidance:E19:emphasized:start -->
- **Explicitly emphasized.** Tell **Paget disease apart from osteoporosis** and recognize **bisphosphonates as an effective treatment** for it <!-- emphasis-id:E19-EMPH-02 -->
    - Source [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes.md|E19 lecture note]] · Transcript p. 12, Lecture Slides p. 23, RLS p. 23
<!-- exam-guidance:E19:emphasized:end -->

- **Rickets (children) and osteomalacia (adults)**
    - Defective osteoid mineralization from **vitamin D deficiency**, **VDR resistance (vitamin D-dependent rickets type II)**, or **FGF23 excess (hereditary hypophosphatemic rickets)**
    - Early vitamin D deficiency can show **normal calcium due to secondary hyperparathyroidism** before hypocalcemia, hypophosphatemia, high PTH, and high ALP emerge
    - Characteristic skeletal lesions include **Looser zones (pseudofractures)**, **widened growth plates with cupping, fraying, and splaying**, **bowed legs**, and a **rachitic rosary**
- **Osteoporosis**
    - **Low bone mass with microarchitectural disruption and fracture risk** caused by **resorption outrunning formation**, selectively thinning **trabecular bone**
    - **Estrogen or gonadal hormone loss** causes **deeper resorption cavities and more frequent remodeling**, making postmenopausal estrogen loss a central driver
    - **Spinal compression fractures and hip fractures** predominate, and **hip fracture 3-month mortality rises 5.75-fold in women and 7.95-fold in men**
- **Paget disease of bone**
    - **Focal excessive, disorganized bone remodeling** with **elevated alkaline phosphatase**, onset **over age 60**, and **male predominance**
    - **Distinguish from osteoporosis** and treat with **bisphosphonates**
- **Osteonecrosis of the jaw (ONJ)**
    - Rare complication of **antiresorptive drugs**, particularly at **high cancer doses** and **after dental extraction**

| ![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Vit D Deficiency Shoulder Radiograph - Radiograph.webp\|220]] | ![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Rickets Knee Radiograph - Radiograph.webp\|220]] | ![[Endo/Other/Media/E16 - Calcium, Calcium Sensing Receptors and Correction for Albumin FHH/Rickets Bowed Legs - Clinical Photo.webp\|220]] |
|:--|:--:|:--:|
| *Lecture Slides, E16 · Looser zone pseudofracture* | *Lecture Slides, E16 · Cupping, fraying, and splaying in rickets* | *Lecture Slides, E16 · Bowed legs in rickets* |

| ![[Endo/Other/Media/E19 - Medical Treatment of Metabolic Bone Disease/Osteoporosis Normal Bone vs Osteoporotic Bone - Diagram.webp\|440]] | ![[Endo/Other/Media/E19 - Medical Treatment of Metabolic Bone Disease/Osteonecrosis of the Jaw - Clinical Photo.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E19 · Trabecular thinning in osteoporotic versus normal bone* | *Lecture Slides, E19 · Exposed necrotic bone in osteonecrosis of the jaw* |

*Further reading:* [[Endo/Other/Study Material/Concepts/Parathyroid Tumors and Familial Hyperparathyroidism|Parathyroid tumors and familial hyperparathyroidism]] · [[Endo/Other/Study Material/Concepts/Hypocalcemia Causes and Management|Hypocalcemia causes and management]] · [[Endo/Other/Study Material/Concepts/Hypercalcemia Mechanisms|Hypercalcemia mechanisms]] · [[Endo/Other/Study Material/Concepts/Familial Hypocalciuric Hypercalcemia Versus Primary Hyperparathyroidism|FHH versus primary hyperparathyroidism]] · [[Endo/Other/Study Material/Concepts/Bone Remodeling and PTH Timing|Bone remodeling and PTH timing]] · [[Endo/Other/Study Material/Concepts/Osteoporosis and Paget Disease Drug Therapy|Osteoporosis and Paget disease drug therapy]] · [[Endo/Study Material/Conditions/Comparator/Calcium and Bone Disorders|Calcium and Bone Disorders]] · [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes.md|E1 detailed notes]] · [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes.md|E14 detailed notes]] · [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes.md|E16 detailed notes]] · [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes.md|E17 detailed notes]] · [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes.md|E19 detailed notes]] · [[Endo/Lecture/E23 Mineral Metabolism Disorders - Clinical Case Study - Detailed Notes|E23 detailed notes]] · [[Endo/Lecture/EX RXBricks/EX.1 Development of the Endocrine System - Detailed Notes|EX.1 detailed notes]] · [[Endo/Lecture/EX RXBricks/EX.7 Calcium and Phosphate Metabolism - Detailed Notes|EX.7 detailed notes]]

## 5. Adrenal cortex, medulla, and neuroblastic pathology

*Adrenal lesions divide sharply along embryologic and zonal lines, pairing mesodermal cortical steroid blocks and trophic atrophy or hyperplasia against neural crest chromaffin and neuroblastic neoplasms*

<!-- exam-guidance:E0:emphasized:start -->
- **Explicitly emphasized.** A good percentage of the final exam focuses on the **adrenal, the pancreas, and the topics covered after December 4** <!-- emphasis-id:E0-EMPH-03 -->
    - Source [[Endo/Lecture/E0 Introduction to the Endocrinology Module - Detailed Notes.md|E0 lecture note]] · Roadmap transcript p. 5, Roadmap RLS p. 12
<!-- exam-guidance:E0:emphasized:end -->
<!-- exam-guidance:E36:emphasized:start -->
- **Explicitly emphasized.** **Addison disease, Cushing syndrome, 21- versus 11-hydroxylase deficiency, and MEN recognition** <!-- emphasis-id:E36-EMPH-04 -->
    - Source [[Endo/Lecture/E36 Quiz 2 - Detailed Notes|E36 Quiz 2]], split PDF p. 36
<!-- exam-guidance:E36:emphasized:end -->
<!-- exam-guidance:E13:emphasized:start -->
- **Explicitly emphasized.** Pay attention to the difference between **Cushing disease, from a pituitary adenoma**, and **Cushing syndrome, from any source** <!-- emphasis-id:E13-EMPH-03 -->
    - Source [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes.md|E13 lecture note]] · Transcript p. 4, RLS p. 10
<!-- exam-guidance:E13:emphasized:end -->
<!-- exam-guidance:E24:emphasized:start -->
- **Explicitly emphasized.** Remember **StAR, the cholesterol transporter**, because diseases are associated with it <!-- emphasis-id:E24-EMPH-04 -->
    - Source [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes.md|E24 lecture note]] · Tran 1 p. 5, RLS p. 18
- **Explicitly emphasized.** Know the **enzymes involved in congenital adrenal hyperplasia and the intermediates that accumulate** <!-- emphasis-id:E24-EMPH-05 -->
    - Source [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes.md|E24 lecture note]] · Tran 1 p. 7, RLS p. 21
- **Explicitly emphasized.** **Cortisol negative feedback on ACTH** is critically important for understanding the diseases <!-- emphasis-id:E24-EMPH-09 -->
    - Source [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes.md|E24 lecture note]] · Tran 1 p. 11
- **Explicitly emphasized.** **Cortisol is reduced in every congenital adrenal hyperplasia shown**, which is a big hallmark <!-- emphasis-id:E24-EMPH-14 -->
    - Source [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes.md|E24 lecture note]] · Tran 2 p. 3, RLS p. 61
- **Explicitly testable.** **21-hydroxylase, 11-beta-hydroxylase, and 17-alpha-hydroxylase deficiencies** and where those enzymes sit can be asked on the exam and boards <!-- emphasis-id:E24-EMPH-15 -->
    - Source [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes.md|E24 lecture note]] · Tran 2 pp. 5–6, RLS pp. 63–66
- **Explicitly testable.** **Explaining Addison disease versus Cushing syndrome findings** is probably on the exam and is board material <!-- emphasis-id:E24-EMPH-16 -->
    - Source [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes.md|E24 lecture note]] · Tran 2 p. 12, RLS pp. 76–81
<!-- exam-guidance:E24:emphasized:end -->
<!-- exam-guidance:E25:emphasized:start -->
- **Explicitly emphasized.** **Virilization or feminization in a patient with an adrenal mass is a red flag for adrenocortical carcinoma**, because sex hormone-producing adenomas are particularly rare <!-- emphasis-id:E25-EMPH-03 -->
    - Source [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes.md|E25 lecture note]] · Lecture Slides p. 29, RLS pp. 40, 45
- **Explicitly emphasized.** **Local invasion and distant metastasis are the definitive evidence of adrenocortical malignancy** <!-- emphasis-id:E25-EMPH-05 -->
    - Source [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes.md|E25 lecture note]] · Lecture Slides p. 36, RLS p. 48
- **Explicitly emphasized.** About **30–40% of pheochromocytomas are associated with genetic abnormalities**, and **RET was the first susceptibility gene identified**, despite the traditional rule of 10 <!-- emphasis-id:E25-EMPH-06 -->
    - Source [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes.md|E25 lecture note]] · Lecture Slides p. 38, RLS p. 51
<!-- exam-guidance:E25:emphasized:end -->

### Cortical hyperfunction: primary aldosteronism and Cushing syndrome

- **Hyperaldosteronism**
    - **Primary hyperaldosteronism** causes **high aldosterone with low renin**, arising from **idiopathic bilateral hyperplasia (~60%)** or an **aldosterone-producing adenoma (Conn syndrome)** with **lipid-rich yellow cells and no surrounding cortical atrophy** (spironolactone leaves eosinophilic spironolactone bodies)
    - **Secondary hyperaldosteronism** causes high aldosterone with **high renin** secondary to **low renal perfusion**
- **Cushing syndrome versus Cushing disease**
    - **Cushing disease** is specifically an **ACTH-secreting pituitary adenoma**, whereas **Cushing syndrome** is glucocorticoid excess from **any source**
    - **Cortisol negative feedback on ACTH** predicts whether the adrenal cortex undergoes **hyperplasia or atrophy**

| Cortisol excess etiology | Plasma ACTH | Adrenal morphology and pituitary clue |
|---|---|---|
| **Exogenous glucocorticoid** (most common overall) | **Low** | **Bilateral cortical atrophy** with **zona glomerulosa spared** |
| **Pituitary adenoma (Cushing disease)** or **ectopic ACTH** | **High** | **Bilateral diffuse cortical hyperplasia** (yellow lipid-rich cortex) |
| **Cortisol-producing adrenal adenoma or carcinoma** | **Low** | Tumor with **atrophy of adjacent and contralateral cortex** |

- **Crooke hyaline change** in pituitary corticotrophs marks high circulating glucocorticoid feedback

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Hyperaldosteronism Morphology Comparison - Diagram.webp\|640]] |
|:--:|
| *Lecture Slides, E25 · Primary aldosteronism adenoma, bilateral hyperplasia, and spironolactone bodies* |

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Cushing Syndrome Morphology Comparison - Diagram.webp\|640]] |
|:--:|
| *Lecture Slides, E25 · Cushing syndrome adrenal atrophy versus hyperplasia and Crooke hyaline change* |

![[Endo/Other/Media/E24 - Physiology of the Adrenal Glands/Cushing Syndrome Purple Striae - Clinical Photo.webp|330]]

*Lecture Slides, E24 · Wide purple abdominal striae in Cushing syndrome*

### Congenital adrenal hyperplasia and steroidogenic enzyme blocks

- **Core CAH pathology**
    - **Autosomal recessive** enzyme blocks lower **cortisol in every taught CAH**, removing negative feedback to drive **high ACTH**, **pituitary corticotroph hyperplasia**, and **bilateral cerebriform, tan-brown (lipid-depleted) adrenal hyperplasia**
    - **Lipoid CAH (StAR or cholesterol desmolase deficiency)** impairs mitochondrial cholesterol transport/cleavage, leaving **all three steroid classes low** with **lipid-engorged, destroyed cortical cells**

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    C["<b>CAH (low cortisol, high ACTH,<br/>cerebriform adrenal hyperplasia)</b>"] --> BP{"Blood pressure and salt?"}
    BP -- "low BP, hyponatremia,<br/>hyperkalemia" --> E21["<b>21-hydroxylase (90 to 95%)</b><br/>high 17-hydroxyprogesterone<br/>female virilization"]
    BP -- "high BP (DOC excess),<br/>hypokalemia" --> AND{"Androgens?"}
    AND -- "high, virilized" --> E11["<b>11β-hydroxylase (~5%)</b><br/>high DOC and 11-deoxycortisol"]
    AND -- "absent sex steroids" --> E17["<b>17α-hydroxylase (<1%)</b><br/>high DOC and corticosterone<br/>primary amenorrhea, scant hair"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class C proc
    class BP,AND dec
    class E21,E11,E17 out
```

*Decision pathway · separating the three classic congenital adrenal hyperplasias by blood pressure and sex steroids*

| Enzyme defect | Frequency and location | Accumulating intermediates | Mineralocorticoid and androgen pattern |
|---|---|---|---|
| **21-hydroxylase (CYP21A2)** | **90 to 95%** (smooth ER) | **17-hydroxyprogesterone** | **Neonatal salt-wasting hypotension, low sodium, high potassium**, **female virilization** |
| **11β-hydroxylase (CYP11B1)** | **~5%** (mitochondria) | **DOC and 11-deoxycortisol** | **DOC-driven hypertension without salt wasting**, **female virilization** |
| **17α-hydroxylase (CYP17A1)** | **<1%** (smooth ER) | **DOC and corticosterone** | **DOC-driven hypertension and hypokalemia**, **primary amenorrhea, scant hair**, absent sex steroids |
| **StAR or CYP11A1 (lipoid)** | Rare (mitochondria) | Cholesterol | **All steroids low**, lipid-destroyed cortical cells |

- Contrast CAH enzyme blocks with **3β-HSD deficiency**, **aromatase deficiency**, **androgen insensitivity**, and **5α-reductase deficiency**

![[Endo/Other/Media/EX.8 - Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders/CAH pathway and enzyme deficiency table.webp|640]]

*Brick, EX.8 · Adrenal steroidogenesis blocks and CAH enzyme table*

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Congenital Adrenal Hyperplasia - CT.webp\|330]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Adrenal Hyperplasia Gross Patterns Labeled - Diagram.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E25 · Bilateral cerebriform adrenal enlargement in CAH* | *Lecture Slides, E25 · Diffuse, macronodular, and pigmented micronodular hyperplasia* |

### Adrenal insufficiency and acute hemorrhagic crisis

| Feature | Primary adrenal insufficiency (Addison) | Secondary / exogenous withdrawal | Cushing syndrome comparator |
|---|---|---|---|
| **Cortisol** | **Low** (morning <3 µg/dL) | **Low** | **High** |
| **ACTH and skin** | **High ACTH** with **POMC-MSH hyperpigmentation** of creases, scars, and mucosa | **Low CRH and ACTH**, **no hyperpigmentation** | **Low** (adrenal/iatrogenic) or **high** (pituitary/ectopic) |
| **Renin and aldosterone** | **High renin, low aldosterone**, salt craving, hypotension, **hyperkalemia** | **Aldosterone largely preserved** | Normal/suppressed aldosterone (hypokalemia if cortisol overwhelms 11β-HSD2) |
| **Adrenal morphology** | **Autoimmune cortical shrinkage** (60 to 70%), **TB caseating granulomas**, or **bilateral metastases** | **Adrenal cortical atrophy** after abrupt steroid withdrawal | Depends on ACTH status |

- **Primary adrenal insufficiency (Addison disease)**
    - **Autoimmune cortical destruction** accounts for **60 to 70%** of cases, shrinking the cortex until clinical failure appears (~90% loss)
    - **Polyglandular syndrome type 1** pairs Addison disease with **hypoparathyroidism and mucocutaneous candidiasis**, **type 2** pairs it with **autoimmune thyroid disease or type 1 diabetes**, and an **antibody-negative male requires very long chain fatty acids for adrenoleukodystrophy**
    - **Tuberculosis causes caseating granulomas** and **metastases enlarge the gland** (most commonly from lung and breast)
- **Waterhouse-Friderichsen syndrome** — **bilateral adrenal hemorrhage in meningococcemia** causing fulminant adrenal crisis, shock, DIC, and petechial rash

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Addison Disease Hand Hyperpigmentation - Clinical Photo.webp\|330]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Adrenal Glands Cut Section in Addison Disease - Gross.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E25 · Palmar crease hyperpigmentation in Addison disease* | *Lecture Slides, E25 · Atrophic adrenals in autoimmune Addison disease* |

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Caseating Granuloma of Adrenal - Gross.webp\|330]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Waterhouse-Friderichsen Adrenal Hemorrhage - Gross.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E25 · Caseating granuloma destroying the adrenal gland* | *Lecture Slides, E25 · Bilateral hemorrhagic adrenal necrosis in Waterhouse-Friderichsen* |

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Waterhouse-Friderichsen Syndrome Adrenal - Histology.webp\|330]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Meningococcemia Petechial Rash - Clinical Photo.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E25 · Diffuse adrenal parenchymal hemorrhage on histology* | *Lecture Slides, E25 · Petechial purpura in meningococcemia* |

### Adrenocortical tumors, pheochromocytoma, and neuroblastoma

| Tumor | Gross and imaging | Microscopic pathology | Definitive malignancy rule and clinical clues |
|---|---|---|---|
| **Adrenocortical adenoma** | **Small (<4 cm), circumscribed, yellow** | Lipid-rich cortical cells, **pseudoencapsulated**, intact reticulin | Benign<br>**Sex-hormone adenomas are rare** |
| **Adrenocortical carcinoma** | **Large, hemorrhagic, necrotic** | Pleomorphism, mitoses, disrupted reticulin | **PROVEN ONLY by local invasion or distant metastasis**<br>**Virilization or feminization is a red flag** |
| **Pheochromocytoma** | Vascular brown-red medullary mass, bright T2/MRI | **Zellballen cell nests** with **sustentacular cells** and dense-core **neurosecretory granules** on EM | **Proven malignant ONLY by metastasis to non-chromaffin sites**<br>**30 to 40% genetic (RET first identified)**, paroxysmal hypertension |
| **Neuroblastoma** | **Lobulated cut surface**, **midline-crossing abdominal mass** on CT | **Small round blue cells with Homer-Wright pseudorosettes** | Children <5, **raccoon eyes**, opsoclonus-myoclonus<br>**MYCN amplification unfavorable**, **↑ urinary VMA and HVA** |

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Adrenal Adenoma - CT.webp\|220]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Adrenocortical Adenoma - Gross.webp\|220]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Adrenocortical Adenoma - Histology.webp\|220]] |
|:--|:--:|:--:|
| *Lecture Slides, E25 · Homogeneous small adrenal adenoma on CT* | *Lecture Slides, E25 · Circumscribed yellow adrenocortical adenoma* | *Lecture Slides, E25 · Pseudoencapsulated lipid-rich adenoma* |

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Adrenocortical Carcinoma - CT.webp\|220]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Adrenocortical Carcinoma Cut Surface - Gross.webp\|220]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Adrenocortical Carcinoma High Power - Histology.webp\|220]] |
|:--|:--:|:--:|
| *Lecture Slides, E25 · Large heterogeneous adrenocortical carcinoma on CT* | *Lecture Slides, E25 · Hemorrhagic necrotic carcinoma cut surface* | *Lecture Slides, E25 · Pleomorphic mitotic carcinoma cells* |

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Pheochromocytoma T1 MRI - Radiograph.webp\|220]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Pheochromocytoma Cut Surface - Gross.webp\|220]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Pheochromocytoma Neurosecretory Granules - EM.webp\|220]] |
|:--|:--:|:--:|
| *Lecture Slides, E25 · Pheochromocytoma on MRI* | *Lecture Slides, E25 · Pheochromocytoma cut surface* | *Lecture Slides, E25 · Dense-core neurosecretory granules on EM* |

![[Endo/Other/Media/E25 - Adrenal Pathology/Pheochromocytoma Cell Nests Labeled - Histology.webp|480]]

*Lecture Slides, E25 · Zellballen nests surrounded by sustentacular cells in pheochromocytoma*

| ![[Endo/Other/Media/E25 - Adrenal Pathology/Neuroblastoma Abdomen - CT.webp\|220]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Neuroblastoma Cut Surface - Gross.webp\|220]] | ![[Endo/Other/Media/E25 - Adrenal Pathology/Neuroblastoma Homer-Wright Pseudorosettes - Histology.webp\|220]] |
|:--|:--:|:--:|
| *Lecture Slides, E25 · Neuroblastoma crossing the abdominal midline* | *Lecture Slides, E25 · Lobulated hemorrhagic neuroblastoma* | *Lecture Slides, E25 · Small round blue cells and Homer-Wright pseudorosettes* |

*Further reading:* [[Endo/Other/Study Material/Concepts/Adrenal Steroidogenesis and CAH Patterns|Adrenal steroidogenesis and CAH patterns]] · [[Endo/Other/Study Material/Concepts/Adrenal Excess and Insufficiency Patterns|Adrenal excess and insufficiency patterns]] · [[Endo/Other/Study Material/Concepts/Adrenal Trophic Stimulation and Gland Morphology|Adrenal trophic stimulation and gland morphology]] · [[Endo/Other/Study Material/Concepts/Adrenal Tumor Malignancy Criteria and Neuroblastic Tumors|Adrenal tumor malignancy criteria and neuroblastic tumors]] · [[Endo/Other/Study Material/Concepts/POMC Derivatives and Melanocortin Signaling|POMC derivatives and melanocortin signaling]] · [[Endo/Other/Study Material/Concepts/Endocrine Case Reasoning Patterns|Endocrine case reasoning patterns]] · [[Endo/Study Material/Conditions/Comparator/Adrenal Disorders|Adrenal Disorders]] · [[Endo/Lecture/E0 Introduction to the Endocrinology Module - Detailed Notes.md|E0 detailed notes]] · [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes.md|E1 detailed notes]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 detailed notes]] · [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes.md|E13 detailed notes]] · [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes.md|E24 detailed notes]] · [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes.md|E25 detailed notes]] · [[Endo/Lecture/E36 Quiz 2 - Detailed Notes|E36 Quiz 2]] · [[Endo/Lecture/EX RXBricks/EX.1 Development of the Endocrine System - Detailed Notes|EX.1 detailed notes]] · [[Endo/Lecture/EX RXBricks/EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes|EX.8 detailed notes]] · [[Endo/Lecture/EX RXBricks/EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes|EX.9 detailed notes]]

## 6. Multiple endocrine neoplasia and neuroendocrine tumors

*Single-gland tumors across the pituitary, thyroid, parathyroid, pancreas, and adrenal medulla converge into autosomal dominant syndromes when germline tumor suppressors or receptor kinases tie them together*

<!-- exam-guidance:E25:emphasized:start -->
- **Explicitly emphasized.** Know the **hereditary syndromes associated with pheochromocytoma and the relative timing and frequency of their manifestations** <!-- emphasis-id:E25-EMPH-07 -->
    - Source [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes.md|E25 lecture note]] · Lecture Slides p. 49, RLS p. 65
<!-- exam-guidance:E25:emphasized:end -->

### Multiple endocrine neoplasia and familial parathyroid syndromes

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    G{"<b>Multigland endocrine tumor</b>"} --> M1["<b>MEN 1 (MEN1 menin, 11q13)</b><br/>parathyroid ~90%, PNETs 30 to 40%,<br/>pituitary 30 to 40%, angiofibromas"]
    G --> M2A["<b>MEN 2A (RET RTK, 10q11.2)</b><br/>MTC, pheochromocytoma,<br/>hyperparathyroidism 20 to 30%"]
    G --> M2B["<b>MEN 2B (RET M918T)</b><br/>early MTC, pheochromocytoma,<br/>mucosal neuromas, marfanoid,<br/>normal calcium"]
    G --> M4["<b>MEN 4 (CDKN1B p27, 12p13)</b><br/>later milder MEN1 mimic (~75% HPT)"]
    G --> HPT["<b>HPT-JT (CDC73 parafibromin)</b><br/>10 to 15% parathyroid carcinoma<br/>plus jaw lesions"]
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class G dec
    class M1,M2A,M2B,M4,HPT out
```

*Schematic · autosomal dominant MEN and familial hyperparathyroidism syndromes*

| Syndrome | Gene and protein | Classic tumor triad and frequency | Distinctive non-endocrine or clinical clues |
|---|---|---|---|
| **MEN 1 (Wermer)** | **MEN1** (menin, **11q13**) loss | **Parathyroid (90%, multigland/stones)**, **enteropancreatic NETs (30 to 40%, gastrinoma/ZE, insulinoma)**, **pituitary (30 to 40%, familial prolactinoma, somatotroph)** | **Cutaneous angiofibromas (85%), collagenomas (70%), lipomas (30%)**, adrenal adenomas (40%), carcinoids (<10%)<br>No genotype-phenotype correlation |
| **MEN 2A (Sipple)** | **RET** RTK (**10q11.2**) gain-of-function | **Medullary thyroid carcinoma** (↑ calcitonin, hypocalcemia), **pheochromocytoma**, **hyperparathyroidism (20 to 30%)** | Strong RET genotype-phenotype correlation<br>Exclude pheochromocytoma before thyroid surgery |
| **MEN 2B** | **RET** (**10q11.2**, often M918T) gain-of-function | **Early aggressive MTC**, **pheochromocytoma**, **NO parathyroid disease (normal calcium)** | **Mucosal neuromas**, **marfanoid habitus**, ~50% de novo |
| **MEN 4** | **CDKN1B** (p27, **12p13**) loss | **Parathyroid (~75%)**, pituitary, pancreas | Later and milder MEN1 phenocopy |
| **HPT-JT** | **CDC73** (parafibromin) loss | Parathyroid tumors with **10 to 15% parathyroid carcinoma** | **Jaw tumors** and renal/uterine lesions |

- **FMTC** carries an activating **RET** mutation presenting with familial medullary thyroid carcinoma alone

![[Endo/Other/Media/E17 - Parathyroid Pathology and MEN 1 Syndrome/MEN Types 1 2A and 2B Summary - Diagram.webp|640]]

*Lecture Slides, E17 · Classic endocrine and mucosal features of MEN 1, MEN 2A, and MEN 2B*

| ![[Endo/Other/Media/E17 - Parathyroid Pathology and MEN 1 Syndrome/MEN1 Parathyroid Lesions - Histology.webp\|330]] | ![[Endo/Other/Media/E17 - Parathyroid Pathology and MEN 1 Syndrome/MEN4 Parathyroid Lesion - Histology.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E17 · Multiglandular nodular parathyroid lesion in MEN1* | *Lecture Slides, E17 · Parathyroid tumor in MEN4* |

### Hereditary pheochromocytoma and cortical cancer syndromes

| Syndrome | Gene or locus | Adrenal or chromaffin tumor | Other signature features |
|---|---|---|---|
| **von Hippel-Lindau (VHL)** | **VHL / HIF-1α** | **Pheochromocytoma** | Retinal and CNS hemangioblastomas, **clear cell RCC**, pancreatic NETs |
| **Neurofibromatosis type 1** | **NF1** | Pheochromocytoma (1 to 3%) | Café-au-lait macules, neurofibromas, Lisch nodules |
| **Familial paraganglioma** | **SDHB, SDHC, SDHD** | **Pheochromocytoma and sympathetic chain paragangliomas** | Head, neck, chest, and abdominal paragangliomas |
| **MEN 2A and 2B** | **RET** | **Pheochromocytoma** | Medullary thyroid carcinoma |
| **Li-Fraumeni** | **TP53** | **Adrenocortical carcinoma** | Sarcomas, breast, brain, leukemia |
| **Lynch** | **Mismatch repair genes** | **Adrenocortical carcinoma** | Colorectal and endometrial cancer |
| **Beckwith-Wiedemann** | **11p15.5 imprinting** | **Adrenocortical tumors and neuroblastoma** | Macroglossia, exomphalos, hemihypertrophy, Wilms tumor |
| **MEN 1** | **MEN1** | Cortical adenoma or carcinoma | Parathyroid, pituitary, pancreas |

- Contrast hereditary endocrine drivers (**MEN1, RET, VHL, SDHx, CDKN1B, CDC73, TP53**) against **BRAF** and **BRCA1/2** as comparators in sporadic thyroid and hereditary breast/ovarian oncology

### Extra-adrenal and pancreatic neuroendocrine tumors

| Neuroendocrine tumor | Typical site | Hormone or metabolite | Hallmark pathology and clinical clue |
|---|---|---|---|
| **Carcinoid tumor** | **Ileum, appendix, bronchus** | **Serotonin / urinary 5-HIAA** | **Flushing, diarrhea, wheezing, right-sided tricuspid valve fibrosis/murmur** |
| **Paraganglioma** | **Sympathetic chain** chromaffin | **Catecholamines / metanephrines** | Extra-adrenal chromaffin tumor linked to **SDHx** mutations |
| **Insulinoma** | Pancreatic islet beta cell | **High insulin and high C-peptide** | Fasting hypoglycemia (contrasts with **exogenous insulin: high insulin, low C-peptide**; sulfonylurea mimics endogenous pattern) |
| **Gastrinoma** | Pancreas or duodenum | **Gastrin** | **Zollinger-Ellison syndrome** with refractory peptic ulcers, classic MEN1 PNET |
| **Glucagonoma** | Pancreatic alpha cell | **Glucagon** | **Necrolytic migratory erythema** plus diabetes |
| **VIPoma** | Pancreatic islet | **VIP** | **WDHA syndrome** (watery diarrhea, hypokalemia, achlorhydria) |
| **Somatostatinoma** | Pancreatic delta cell | **Somatostatin** | **Steatorrhea, gallstones, diabetes** |

*Further reading:* [[Endo/Other/Study Material/Concepts/MEN Syndromes and Neuroendocrine Tumors Compared|MEN syndromes and neuroendocrine tumors compared]] · [[Endo/Other/Study Material/Concepts/Parathyroid Tumors and Familial Hyperparathyroidism|Parathyroid tumors and familial hyperparathyroidism]] · [[Endo/Other/Study Material/Concepts/Thyroid Cancer Types and Molecular Genetics|Thyroid cancer types and molecular genetics]] · [[Endo/Other/Study Material/Concepts/Adrenal Tumor Malignancy Criteria and Neuroblastic Tumors|Adrenal tumor malignancy criteria and neuroblastic tumors]] · [[Endo/Study Material/Conditions/Comparator/MEN Syndromes and Neuroendocrine Tumors|MEN Syndromes and Neuroendocrine Tumors]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 detailed notes]] · [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes.md|E17 detailed notes]] · [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 detailed notes]] · [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes.md|E25 detailed notes]] · [[Endo/Lecture/E34 Endocrine Mystery Illness Exercise - Detailed Notes.md|E34 detailed notes]] · [[Endo/Lecture/E36 Quiz 2 - Detailed Notes|E36 Quiz 2]] · [[Endo/Lecture/EX RXBricks/EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes|EX.9 detailed notes]]

## 7. Obesity, endocrine pancreas, diabetes, and diabetic complications

*Moving from localized neoplasms to systemic metabolic failure links visceral adiposity and leptin resistance to autoimmune or resistance-driven islet failure, acute ketoacidosis or hyperosmolar crisis, and chronic vascular glycation*

### Obesity pathology, body composition, and genetic or secondary causes

<!-- exam-guidance:E21:emphasized:start -->
- **Explicitly emphasized.** **Obesity is a chronic, multifactorial disease** in which biology, genetics, environment, psychology, social factors, and medications interact <!-- emphasis-id:E21-EMPH-01 -->
    - Source [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes.md|E21 lecture note]] · RLS p. 57
<!-- exam-guidance:E21:emphasized:end -->
<!-- exam-guidance:E22:emphasized:start -->
- **Explicitly emphasized.** **Sarcopenic obesity**, with muscle replaced by fat and unchanged weight, is something students should really be aware of <!-- emphasis-id:E22-EMPH-04 -->
    - Source [[Endo/Lecture/E22 Body Weight Control - Detailed Notes.md|E22 lecture note]] · RLS p. 25, Lecture Slides p. 14, Tran p. 8
- **Explicitly emphasized.** **Nutrition and the nutritional composition of the diet** are a major contributor to weight gain <!-- emphasis-id:E22-EMPH-05 -->
    - Source [[Endo/Lecture/E22 Body Weight Control - Detailed Notes.md|E22 lecture note]] · RLS p. 30, Lecture Slides p. 18, Tran p. 10
- **Explicitly emphasized.** Overweight and obesity bring **risk in as much as 1 in 6 US deaths** and make almost any disease worse, and **this is risk and not causation** <!-- emphasis-id:E22-EMPH-09 -->
    - Source [[Endo/Lecture/E22 Body Weight Control - Detailed Notes.md|E22 lecture note]] · RLS p. 20, Lecture Slides p. 11, Tran p. 7
<!-- exam-guidance:E22:emphasized:end -->

- **Epidemiology and BMI classification**
    - **Overweight** is BMI **25.0 to 29.9**, and **Obesity Class I, II, and III** are **30.0 to 34.9**, **35.0 to 39.9**, and **40.0 or higher**
    - **34.9% of US adults** are obese, and excess adiposity carries **risk (not proven causation) in up to 1 in 6 US deaths**
    - **Hypermuscular individuals** and **sarcopenic obesity (muscle replaced by fat with unchanged weight)** demonstrate why BMI misleads without adiposity confirmation
- **Preclinical versus clinical obesity**
    - **Preclinical obesity** exhibits altered cells, tissue, and organ structure **with preserved organ function**
    - **Clinical obesity** adds **altered organ function, end-organ damage, signs and symptoms, and daily activity limits** across **airways, heart, liver, kidney, reproductive system, joints, and lymphatics**
- **Fat topography and adipokine pathology**
    - **Android obesity and visceral abdominal fat** carry greater metabolic risk than subcutaneous fat
    - **Loss of ovarian function or testosterone** shifts fat distribution toward the abdomen
    - Typical obesity features **hyperleptinemia with leptin resistance** (versus rare congenital leptin deficiency) and **low adiponectin** (also low in T2DM, insulin resistance, metabolic syndrome, and CVD)
- **Genetic and secondary causes of obesity**
    - **Prader-Willi syndrome (paternal chromosome 15 deletion)** causes **elevated ghrelin, childhood hyperphagia, and obesity** (contrasted with chr 3 VHL/RCC, chr 7 Williams/CF, chr 13 trisomy 13/retinoblastoma, chr 21 Down syndrome)
    - Other secondary causes include **MC4R and leptin deficiency**, **Cushing syndrome**, **hypothyroidism**, **male hypogonadism**, **estrogen deficiency**, **PCOS**, **growth hormone deficiency**, and **weight-promoting drugs**

![[Endo/Other/Media/E21 - Obesity Medicine/Preclinical vs Clinical Obesity Table - Diagram.webp|640]]

*Lecture Slides, E21 · Preclinical versus clinical obesity diagnostic criteria*

| ![[Endo/Other/Media/E22 - Body Weight Control/Abdominal Fat MRI Obese Woman vs Man - Radiograph.webp\|420]] | ![[Endo/Other/Media/E21 - Obesity Medicine/Acanthosis Nigricans of the Neck - Clinical Photo.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E22 · Visceral versus subcutaneous fat distribution on abdominal MRI* | *Lecture Slides, E21 · Acanthosis nigricans marking insulin resistance* |

### Diabetes mellitus pathogenesis and classification

<!-- exam-guidance:E31:emphasized:start -->
- **Explicitly emphasized.** Do not miss the **other causes of diabetes beyond type 1 and type 2** <!-- emphasis-id:E31-EMPH-02 -->
    - Source [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran p. 3, RLS pp. 8, 98
<!-- exam-guidance:E31:emphasized:end -->

- **Type 1 diabetes mellitus**
    - **Autoimmune beta-cell destruction** linked to **HLA-DR3 and HLA-DR4** (contrasted with HLA-A3 hemochromatosis, B27 seronegative arthropathies, DR2 MS/SLE/hay fever/Goodpasture, DR5 pernicious anemia/Hashimoto)
    - Progresses through **Stage 1 (autoantibodies with normal glucose tolerance)** to **Stage 2 (abnormal tolerance)** to **Stage 3 (clinical diabetes)**, with **low C-peptide** in a thin child confirming absent endogenous insulin
- **Type 2 diabetes mellitus**
    - Driven by **insulin resistance** (impaired **insulin receptor tyrosine kinase and IRS phosphorylation**, receptor downregulation, rare receptor mutations like **Donohue syndrome**) paired with **relative beta-cell deficiency** (high insulin early, falling later)
- **Islet paracrine control**
    - Insulin acts via **PI3K/Akt on alpha-cell receptors to inhibit glucagon** (plus indirectly via lower glucose and FFAs) and on **delta-cell receptors to stimulate somatostatin**
- **Other essential causes of diabetes**
    - **Monogenic diabetes** (young, lean, dominant family history, antibody-negative)
    - **Pancreatic disease or surgery** (**alpha cells also lost**, causing **brittle glucose with severe hypoglycemia**; e.g., dorsal pancreatic bud agenesis, chronic pancreatitis, hemochromatosis)
    - **Counter-regulatory hormone excess** (Cushing syndrome, acromegaly, pheochromocytoma, glucagonoma, somatostatinoma), **drug-induced**, and **gestational diabetes**

| ![[Endo/Other/Media/E28 - Physiology of the Endocrine Pancreas/Pancreatic Islet Panels - Histology.webp\|330]] | ![[Endo/Other/Media/E28 - Physiology of the Endocrine Pancreas/Human Pancreatic Islet - Immunofluorescence.webp\|330]] |
|:--|:--:|
| *Lecture Slides, E28 · Normal pancreatic islet among exocrine acini* | *Lecture Slides, E28 · Interspersed beta (insulin) and alpha (glucagon) cells* |

![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Type 1 Diabetes Progression Stages - Diagram.webp|600]]

*Lecture Slides, E31 · Stages 1 through 3 in autoimmune type 1 diabetes*

### Acute metabolic crisis and chronic diabetic complications

<!-- exam-guidance:E9:emphasized:start -->
- **Explicitly emphasized.** Pay attention to **osmolality**, because exams quiz it, and a **very high osmolality over 300 with high glucose in a type 2 picture points to the hyperosmolar hyperglycemic state** <!-- emphasis-id:E9-EMPH-13 -->
    - Source [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · Transcript p. 9, Lecture Slides p. 7, video transcript 00:52:12–00:52:51
<!-- exam-guidance:E9:emphasized:end -->
<!-- exam-guidance:E32:emphasized:start -->
- **Explicitly emphasized.** **Loss of glucose use shifts metabolism to fatty acids and produces ketoacidosis** <!-- emphasis-id:E32-EMPH-06 -->
    - Source [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes.md|E32 lecture note]] · Tran p. 11
<!-- exam-guidance:E32:emphasized:end -->

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    I["<b>Severe insulin deficiency or resistance</b>"] --> G["<b>Hyperglycemia and glucosuria (>240 mg/dL)</b><br/>osmotic diuresis and high serum osmolality"]
    I --> K{"<b>Sufficient residual insulin<br/>to suppress lipolysis?</b>"}
    K -- "no (type 1 picture)" --> DKA["<b>DKA</b><br/>fatty acid oxidation to ketones<br/>high urine ketones and<br/>high-anion-gap metabolic acidosis"]
    K -- "yes (type 2 picture)" --> HHS["<b>HHS</b><br/>serum osmolality >300<br/>absent or minimal ketosis"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class I,G proc
    class K dec
    class DKA warn
    class HHS out
```

*Schematic · metabolic divergence of DKA versus HHS*

| Feature | Diabetic ketoacidosis (DKA) | Hyperosmolar hyperglycemic state (HHS) |
|---|---|---|
| **Insulin status** | Severe insulin deficiency | **Retained endogenous insulin prevents lipolysis and ketosis** |
| **Glucose and urine** | High serum and urine glucose (>240 mg/dL) | **Extreme hyperglycemia**, high urine glucose, **serum osmolality >300** |
| **Ketones and acid-base** | **High urine ketones** and **high-anion-gap metabolic acidosis** | **Absent or mild ketones**, **no ketoacidosis** |

![[Endo/Other/Media/EX.11 - Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications/Table 1 Diabetic ketoacidosis (DKA) vs hyperosmolar hyperglycemic state (HHS).webp|600]]

*Brick, EX.11 · Comparison of DKA and HHS*

- **Chronic vascular, renal, retinal, and neuropathic injury**
    - Severity scales with **disease duration and glycemic control**
    - Driven by **non-enzymatic glycation of structural proteins**, **dyslipidemia**, **hypertension**, **sticky platelets**, and **smoking**, while **hyperglycemia impairs leukocyte chemotaxis and opsonization**
    - **Retinopathy** — **nonproliferative** versus **proliferative (neovascularization)**, with **macular edema possible at any stage**
    - **Diabetic kidney disease** — **mesangial expansion, thickened basement membrane, podocyte injury, and nodular Kimmelstiel-Wilson lesions**
    - **Neuropathy** — **distal symmetric stocking-glove sensory loss** and **autonomic neuropathy**
    - **Macrovascular disease** — accelerated atherosclerosis making **diabetes a coronary artery disease equivalent**

| ![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Nonproliferative Diabetic Retinopathy Fundus with caption - Clinical Photo.webp\|220]] | ![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Proliferative Diabetic Retinopathy NVD Fundus with caption - Clinical Photo.webp\|220]] | ![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Diabetic Traction Retinal Detachment Fundus with caption - Clinical Photo.webp\|220]] |
|:--|:--:|:--:|
| *Lecture Slides, E31 · Nonproliferative diabetic retinopathy* | *Lecture Slides, E31 · Proliferative neovascularization at the disc* | *Lecture Slides, E31 · Traction retinal detachment* |

*Further reading:* [[Endo/Other/Study Material/Concepts/Obesity Evaluation and Clinical Staging|Obesity evaluation and clinical staging]] · [[Endo/Other/Study Material/Concepts/BMI Limits and Body Composition|BMI limits and body composition]] · [[Endo/Other/Study Material/Concepts/Appetite Hormones and Hypothalamic Nuclei|Appetite hormones and hypothalamic nuclei]] · [[Endo/Other/Study Material/Concepts/Type 1 Versus Type 2 Diabetes Mellitus|Type 1 versus type 2 diabetes mellitus]] · [[Endo/Other/Study Material/Concepts/Diabetic Complications and Screening|Diabetic complications and screening]] · [[Endo/Study Material/Conditions/Comparator/Diabetes Mellitus|Diabetes Mellitus Condition Comparator]] · [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes|E2 detailed notes]] · [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes|E3 detailed notes]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 detailed notes]] · [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes.md|E21 detailed notes]] · [[Endo/Lecture/E22 Body Weight Control - Detailed Notes.md|E22 detailed notes]] · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 detailed notes]] · [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes.md|E32 detailed notes]] · [[Endo/Lecture/EX RXBricks/EX.1 Development of the Endocrine System - Detailed Notes|EX.1 detailed notes]] · [[Endo/Lecture/EX RXBricks/EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes|EX.3 detailed notes]] · [[Endo/Lecture/EX RXBricks/EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes|EX.11 detailed notes]] · [[Endo/Lecture/EX RXBricks/EX.12 Energy Homeostasis, Endocrine Pancreas and Neurohormonal Regulation of Appetite - Detailed Notes|EX.12 detailed notes]]

## 8. Scope boundaries

*All exclusions, low-priority background items, and non-memorization instructions from the source topic are grouped here by subject*

### General pathology and receptor resistance

<!-- exam-guidance:E9:not-required:start -->
- **Not tested.** The **endocrine disease grid** does not need to be learned and is just for information <!-- emphasis-id:E9-EMPH-06 -->
    - Source [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · Transcript p. 12, Lecture Slides p. 11, video transcript 01:13:44–01:13:52
<!-- exam-guidance:E9:not-required:end -->
<!-- exam-guidance:E13:not-required:start -->
- **Not tested.** The **receptor-level hormone resistance syndromes**, thyroid hormone resistance, pseudohypoparathyroidism, and androgen insensitivity, will mostly not be tested and may not appear on the USMLE either <!-- emphasis-id:E13-EMPH-09 -->
    - Source [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes.md|E13 lecture note]] · Transcript p. 5, RLS p. 10
<!-- exam-guidance:E13:not-required:end -->

### Hypothalamus and pituitary

<!-- exam-guidance:E5:not-required:start -->
- **Not tested.** The **genes of the congenital pituitary anomalies** need not be memorized <!-- emphasis-id:E5-EMPH-07 -->
    - Source [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes.md|E5 lecture note]] · Transcript p. 7
- **Not tested.** The **GNAS and USP8 mutation associations of PitNETs** need not be memorized <!-- emphasis-id:E5-EMPH-08 -->
    - Source [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes.md|E5 lecture note]] · Transcript p. 10, Lecture Slides p. 23
- **Not tested.** The **densely and sparsely granulated PitNET subtypes** need not be memorized <!-- emphasis-id:E5-EMPH-09 -->
    - Source [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes.md|E5 lecture note]] · Transcript p. 10, Lecture Slides p. 25
- **Not tested.** The **giant adenoma category and detailed patterns of tumor extension** need not be memorized <!-- emphasis-id:E5-EMPH-10 -->
    - Source [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes.md|E5 lecture note]] · Transcript p. 11, Lecture Slides p. 27
<!-- exam-guidance:E5:not-required:end -->
<!-- exam-guidance:E9:not-required:start -->
- **Background only.** **Carney complex** and other syndromes that present like acromegaly will probably not show up on the exam, though students should know they exist <!-- emphasis-id:E9-EMPH-09 -->
    - Source [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · Transcript p. 4, Lecture Slides p. 4, video transcript 00:21:03–00:22:29
<!-- exam-guidance:E9:not-required:end -->

### Thyroid

<!-- exam-guidance:E0:not-required:start -->
- **Not tested.** The **details of thyroid cancer** are not quizzed, but the basics are tested <!-- emphasis-id:E0-EMPH-06 -->
    - Source [[Endo/Lecture/E0 Introduction to the Endocrinology Module - Detailed Notes.md|E0 lecture note]] · Roadmap RLS p. 5, Roadmap transcript p. 3
<!-- exam-guidance:E0:not-required:end -->
<!-- exam-guidance:E10:not-required:start -->
- **Do not memorize.** The **full table of clinical manifestations** of thyroid hormone deficiency and excess does not have to be memorized <!-- emphasis-id:E10-EMPH-06 -->
    - Source [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes.md|E10 lecture note]] · Transcript p. 8, Lecture Slides p. 41
<!-- exam-guidance:E10:not-required:end -->
<!-- exam-guidance:E12:not-required:start -->
- **Background only.** **Thyroglobulin antibodies** are not tested in autoimmune disease, and their main role is post-cancer surveillance <!-- emphasis-id:E12-EMPH-06 -->
    - Source [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes.md|E12 lecture note]] · Transcript p. 7, Lecture Slides pp. 22, 25, RLS pp. 28–29
- **Background only.** Of the uncommon causes of hyperthyroidism the lecturer mentions only **iatrogenic or exogenous thyroid hormone intake** <!-- emphasis-id:E12-EMPH-08 -->
    - Source [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes.md|E12 lecture note]] · Transcript p. 4, RLS p. 17
<!-- exam-guidance:E12:not-required:end -->
<!-- exam-guidance:E18:not-required:start -->
- **Do not memorize.** The complicated signaling pathways and every arrow of the **RAS, BRAF, MEK, ERK, PI3K, AKT, and mTOR diagrams** do not need to be memorized, and only persistent growth signaling and its inhibition need to be understood <!-- emphasis-id:E18-EMPH-13 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript pp. 3, 9, Lecture Slides pp. 5, 22, RLS pp. 8, 29
- **Understand not memorize.** Every **microscopic pattern of anaplastic carcinoma** does not need to be memorized, only the link between dedifferentiation and aggressive behavior <!-- emphasis-id:E18-EMPH-14 -->
    - Source [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes.md|E18 lecture note]] · Transcript p. 4, Lecture Slides pp. 8–9, RLS p. 12
<!-- exam-guidance:E18:not-required:end -->

### Parathyroid and metabolic bone

<!-- exam-guidance:E9:not-required:start -->
- **Background only.** The **rickets in the endocrine disease grid** were not covered in this module, so do not worry about them, though **FGF23 is increased in one of them** <!-- emphasis-id:E9-EMPH-07 -->
    - Source [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · Transcript p. 12, Lecture Slides p. 11, video transcript 01:13:26–01:13:52
<!-- exam-guidance:E9:not-required:end -->
<!-- exam-guidance:E17:not-required:start -->
- **Understand not memorize.** The **cell cycle regulation diagram** does not have to be memorized, and the lecturer says to focus only on **cyclin D1 overexpression or upregulation** <!-- emphasis-id:E17-EMPH-03 -->
    - Source [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes.md|E17 lecture note]] · Transcript p. 6, RLS p. 15
- **Do not memorize.** The **flowchart of features that suggest carcinoma and its numbers** are not to be memorized and are only a thinking aid <!-- emphasis-id:E17-EMPH-04 -->
    - Source [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes.md|E17 lecture note]] · Transcript p. 9, RLS p. 22
- **Do not memorize.** The **example functions of menin and parafibromin and any one MEN1 mutation** do not have to be memorized <!-- emphasis-id:E17-EMPH-05 -->
    - Source [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes.md|E17 lecture note]] · Transcript pp. 11, 14, RLS pp. 27, 36
- **Not tested.** The **gene testing algorithm and the closing summary charts** are optional, and items on them that were not covered, such as **CASR, AP2S1, and GNA11**, will not be asked <!-- emphasis-id:E17-EMPH-06 -->
    - Source [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes.md|E17 lecture note]] · Transcript pp. 15–16, RLS pp. 39–41
- **Background only.** **Ectopic parathyroid tumors** are beyond the scope of the lecture, and **MEN2B is not covered because it does not affect the parathyroid** <!-- emphasis-id:E17-EMPH-07 -->
    - Source [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes.md|E17 lecture note]] · Transcript pp. 1, 12, RLS p. 3
<!-- exam-guidance:E17:not-required:end -->
<!-- exam-guidance:E19:not-required:start -->
- **Background only.** The **detailed interpretation of plasma alkaline phosphatase in Paget disease** is not emphasized <!-- emphasis-id:E19-EMPH-08 -->
    - Source [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes.md|E19 lecture note]] · Transcript p. 12, Lecture Slides p. 23, RLS p. 23
<!-- exam-guidance:E19:not-required:end -->

### MEN, neuroblastic tumors, and diabetes

<!-- exam-guidance:EX.9:not-required:start -->
- **Not tested.** The explanations of **Wilms tumor, rhabdomyosarcoma, and retinoblastoma** in the neuroblastoma question are of clinical relevance but are not for the endocrine module exam <!-- emphasis-id:EX.9-EMPH-01 -->
    - Source [[Endo/Lecture/EX RXBricks/EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes|EX.9 lecture note]] · EX.9 Brick, review question 5 explanation
<!-- exam-guidance:EX.9:not-required:end -->
<!-- exam-guidance:EX.11:not-required:start -->
- **Not tested.** The **flowchart for investigation of suspected type 1 diabetes in newly diagnosed adults** is just for information and not for exams <!-- emphasis-id:EX.11-EMPH-01 -->
    - Source [[Endo/Lecture/EX RXBricks/EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes|EX.11 lecture note]] · EX.11 Brick, flowchart caption
<!-- exam-guidance:EX.11:not-required:end -->

*Further reading:* [[Endo/Endo Hub|Endo Hub]] · [[Endo/Other/Study Material/Topics/Endo Topics Index|Endo Topics Index]] · [[Endo/Other/Study Material/Topics/Endo - Pathology|Running Pathology Topic]] · [[Endo/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]] · [[Endo/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]] · [[Endo/Other/Study Material/Conditions/Endo - Conditions Index|Endo - Conditions Index]] · [[Endo/Other/Study Material/Concepts/Endo Concept Index|Concept Index]] · [[Endo/Lecture/E0 Introduction to the Endocrinology Module - Detailed Notes.md|E0 detailed notes]]
