---
title: Hormone Comparator
type: hormone-comparator
system: Endo
status: active
cssclasses:
  - study-guide
aliases:
  - "Endo - Hormone Comparator"
---

# Hormone Comparator

[[Endo/Endo Hub|Endo Hub]] · [[Endo/Other/Study Material/Drugs/Endo Drug Index|Drug Index]] · [[Endo/Lecture/Lecture Index|Lecture Index]]

> [!info] How to use this note
> - It compares every hormone the Endo lectures name with its source, control, actions, and the drugs taught against it
> - **Solid boxes and arrows were taught in the lectures**, and a dashed arrow or a label containing *not taught* is textbook backfill
> - Each row and diagram cites the detailed lecture notes that taught it

**Bold** marks high-yield points carried over from the detailed notes

## 1. Hypothalamic-pituitary axes and feedback

```mermaid
---
config:
  flowchart:
    nodeSpacing: 26
    rankSpacing: 34
    padding: 6
---
flowchart LR
    C1["CRH"] --> C2["ACTH"] --> C3["Cortisol"]
    C3 -.->|"feedback"| C2
    G1["GnRH"] --> G2["LH and FSH"] --> G3["Sex steroids<br/>and inhibin"]
    G3 -.->|"feedback"| G2
    T1["TRH"] --> T2["TSH"] --> T3["T3 and T4"]
    T3 -.->|"feedback"| T2
    H1["GHRH"] --> H2["GH"] --> H3["IGF-1"]
    H3 -.->|"feedback"| H2
    classDef hyp fill:#e0f2fe,stroke:#0369a1,color:#111827,stroke-width:2px
    classDef pit fill:#fef3c7,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef tgt fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class C1,G1,T1,H1 hyp
    class C2,G2,T2,H2 pit
    class C3,G3,T3,H3 tgt
```

*Study map, the four stimulatory axes with feedback on the pituitary hormone. The lectures also teach feedback on the hypothalamic hormone, which the axis table below records*

| Axis | Hypothalamic | Pituitary | Target product | Feedback as taught |
|---|---|---|---|---|
| **Adrenal** | CRH | ACTH | Cortisol, aldosterone | Cortisol suppresses CRH and ACTH |
| **Gonadal** | GnRH | LH and FSH | Estradiol, progesterone, testosterone, inhibin | Suppress GnRH and LH and FSH |
| **Thyroid** | TRH | TSH | T3 and T4 | Suppress TRH and TSH |
| **Growth** | GHRH | GH | IGF-1 from the liver | GH and IGF-1 suppress GHRH and GH |
| **Prolactin** | Dopamine inhibits, no specific releaser identified | Prolactin | Lactation | Decreased dopamine raises prolactin, [[Endo/Lecture/E4 Physiology of the Hypothalamus and Pituitary - Detailed Notes\|E4]], [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes\|E5]] |

- Somatostatin inhibits GH, TSH, and prolactin
- GH is the pituitary hormone under dual hypothalamic control

*Taught in [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes|E2]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes|EX.4]], [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes|EX.3]], and [[EX.6 All About the Thyroid - Detailed Notes|EX.6]]*

## 2. Thyroid hormone synthesis

```mermaid
---
config:
  flowchart:
    nodeSpacing: 20
    rankSpacing: 26
    padding: 6
---
flowchart TD
    S1["Iodide trapping<br/>basal sodium-iodide symporter,<br/>then apical pendrin"] --> S2["Thyroglobulin made<br/>and secreted to colloid"]
    S2 --> S3["Thyroid peroxidase<br/>oxidizes iodide to iodine"]
    S3 --> S4["Organification<br/>MIT and DIT"]
    S4 --> S5["Coupling<br/>DIT plus DIT is T4<br/>DIT plus MIT is T3"]
    S5 --> S6["Endocytosis of<br/>thyroglobulin"]
    S6 --> S7["Proteolysis, release<br/>by MCT8 transporter"]
    S7 --> P["T4 to T3 or reverse T3<br/>by deiodinases in tissues,<br/>type 2 makes active T3"]
    I["Excess iodine<br/>Wolff-Chaikoff"] -.->|"turns off TPO"| S3
    classDef step fill:#e0f2fe,stroke:#0369a1,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class S1,S2,S3,S4,S5,S6,S7,P step
    class I warn
```

*Study map, thyroid hormone synthesis*

*Taught in [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes|E1]], [[EX.6 All About the Thyroid - Detailed Notes|EX.6]], [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes|E10]], [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes|E15]], and [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes|E12]], where E15 says iodination and coupling are the steps to remember and PTU and methimazole inhibit both, and E12 adds that NIS concentrates iodide 20 to 40 times the plasma level, perchlorate and thiocyanate block trapping, the Wolff-Chaikoff effect blocks synthesis in an acute iodine load, and Lugol iodine, potassium iodide, and the Jod-Basedow effect follow from it*

## 3. POMC derivatives and the melanocortin pathway

```mermaid
---
config:
  flowchart:
    nodeSpacing: 22
    rankSpacing: 28
    padding: 6
---
flowchart TD
    P["POMC precursor"] --> A["ACTH"]
    P --> M["MSH"]
    P --> B["Beta-endorphin"]
    A --> AD["Adrenal cortisol"]
    M --> ME["Melanocortin receptors<br/>pigmentation"]
    A -->|"excess, as in<br/>Addison disease"| ME
    L["Leptin"] --> N["Hypothalamic POMC neurons<br/>alpha-MSH"]
    N --> R["MC4R<br/>less appetite, more energy use"]
    classDef pre fill:#fef3c7,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class P,L,N pre
    class A,M,B,AD,ME,R out
```

*Study map, POMC and MC4R*

*Taught in [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes|E1]] and [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes|EX.4]]*


**Weight loss response and anti-obesity drug targets**

```mermaid
---
config:
  flowchart:
    nodeSpacing: 22
    rankSpacing: 28
    padding: 6
---
flowchart LR
    W["Diet-induced<br/>weight loss"] --> H["Leptin down<br/>insulin down<br/>ghrelin up"] --> A["Arcuate nucleus<br/>NPY and AgRP up<br/>alpha-MSH down"] --> O["PVN TRH and MC4R down<br/>LHA MCH up<br/>less energy use, more intake"]
    BU["Bupropion"] -->|"activates"| PO["POMC neuron<br/>alpha-MSH"]
    NA["Naltrexone"] -->|"blocks mu opioid<br/>beta-endorphin brake"| PO
    PO --> MC["MC4R<br/>less appetite"]
    SY["Phentermine<br/>sympathomimetics"] -->|"norepinephrine up"| AP["Appetite down"]
    GL["GLP-1 agonists<br/>and tirzepatide"] -->|"hypothalamic signal<br/>slow gastric emptying"| AP
    OR["Orlistat"] -->|"blocks pancreatic lipase"| FA["About 30% of fat<br/>not absorbed"]
    classDef pre fill:#fef3c7,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef drug fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    class W,H,A,PO pre
    class O,MC,AP,FA out
    class BU,NA,SY,GL,OR drug
```

*Study map, weight loss neurohormonal response and the anti-obesity drug targets*

*Taught in [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes|E21]]*


**Long-term and short-term appetite signals**

```mermaid
---
config:
  flowchart:
    nodeSpacing: 22
    rankSpacing: 28
    padding: 6
---
flowchart LR
    FAT["Fat mass"] -->|"proportional"| LEP["Leptin"]
    LEP --> HYP["Hypothalamus<br/>and NTS"]
    INS["Insulin"] --> HYP
    GUT["Gut hormones<br/>CCK, GLP-1, OXM,<br/>PYY, PP"] -->|"vagus"| HYP
    GHR["Ghrelin<br/>30 min before a meal"] --> HYP
    HYP --> NPY["NPY neurons"]
    LEP -->|"inhibits"| NPY
    INS -->|"inhibits"| NPY
    GHR -->|"stimulates"| NPY
    NPY --> APP["Appetite up"]
    classDef pre fill:#fef3c7,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class FAT,LEP,INS,GUT,GHR pre
    class HYP,NPY,APP out
```

*Study map, adiposity signals and gut hormones converging on the hypothalamus and NPY neurons*

*Taught in [[Endo/Lecture/E22 Body Weight Control - Detailed Notes|E22]]*

## 4. Vasopressin receptors

| Receptor | Site | Action | Lecture |
|---|---|---|---|
| **V1A** | Arteriolar smooth muscle, vascular endothelium | Vasoconstriction, von Willebrand factor release | [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes\|EX.5]], [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]] |
| **V1B** | Anterior pituitary | ACTH release | [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes\|EX.5]], [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]] |
| **V2** | Collecting duct principal cells | Aquaporin phosphorylation and luminal insertion | [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes\|EX.5]], [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]] |

*Taught in [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes|EX.5]]*

## 5. Calcium and vitamin D pathway

```mermaid
---
config:
  flowchart:
    nodeSpacing: 22
    rankSpacing: 30
    padding: 6
---
flowchart LR
    L["Low blood calcium"] --> P["PTH"]
    P --> B["Bone<br/>osteoclast resorption"]
    P --> K["Kidney<br/>Ca reabsorption up<br/>phosphate loss"]
    P -->|"stimulates"| H["1-alpha-hydroxylase"]
    H --> C["Calcitriol"]
    C --> G["Gut<br/>Ca and phosphate absorption"]
    C --> B
    G --> N["Calcium up"]
    B --> N
    K --> N
    N -. "inhibits" .-> P
    HC["High blood calcium"] --> CT["Calcitonin"]
    CT -->|"inhibits osteoclasts"| D["Calcium down"]
    classDef a fill:#e0f2fe,stroke:#0369a1,color:#111827,stroke-width:2px
    classDef b fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class L,HC a
    class P,H,C,CT a
    class N,D,B,K,G b
```

*Study map, calcium regulation by PTH, calcitriol, and calcitonin*

*Taught in [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes|EX.7]], [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes|E14]], and [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes|E16]]*

## 6. Adrenal steroid pathway

E27 and E30 add source-specific teaching on cortisol feedback, adrenal replacement, ACTH classification, 21-hydroxylase deficiency, and drug inhibition, see [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes|E27]] and [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes|E30]]

```mermaid
---
config:
  flowchart:
    nodeSpacing: 22
    rankSpacing: 28
    padding: 6
---
flowchart TD
    CH["Cholesterol"] -->|"StAR, desmolase, ACTH"| PG["Pregnenolone"]
    PG -->|"3-beta-HSD"| PR["Progesterone"]
    PR -->|"21-OH"| DC["11-deoxycorticosterone"]
    DC -->|"11-beta-OH"| CO["Corticosterone"]
    CO -->|"aldosterone synthase"| AL["Aldosterone"]
    PG -->|"17-alpha-OH"| OP["17-OH pregnenolone"]
    PR -->|"17-alpha-OH"| OG["17-OH progesterone"]
    OG -->|"21-OH"| DS["11-deoxycortisol"]
    DS -->|"11-beta-OH"| CL["Cortisol"]
    OP -->|"17,20 lyase"| DH["DHEA"]
    OG -->|"17,20 lyase"| AN["Androstenedione"]
    DH -->|"3-beta-HSD"| AN
    AN -->|"17-beta-HSD"| TE["Testosterone"]
    TE -->|"aromatase"| ES["Estradiol"]
    classDef s fill:#fef3c7,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef e fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class CH,PG,PR,DC,CO,OP,OG,DS,DH,AN,TE s
    class AL,CL,ES e
```

*Study map, adrenal steroid synthesis with the enzymes whose deficiency causes CAH*

*Taught in [[EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes|EX.8]] and [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes|E24]]*

## 7. Hormone comparison

**Pancreatic islet cross-talk**

```mermaid
---
config:
  flowchart:
    nodeSpacing: 30
    rankSpacing: 36
    padding: 8
---
flowchart TD
    GLU["Plasma glucose up"] -->|"stimulates"| B["β cell<br/>insulin and C-peptide"]
    INC["GLP-1 and GIP<br/>from gut"] -->|"potentiate"| B
    B -->|"inhibits"| A["α cell<br/>glucagon"]
    A -->|"stimulates"| B
    D["δ cell<br/>somatostatin"] -->|"inhibits"| A
    D -->|"inhibits"| B
    A --> UP["Liver releases<br/>glucose"]
    B --> DOWN["Fuel storage,<br/>glucose down"]
    classDef sig fill:#fef3c7,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef cell fill:#e0f2fe,stroke:#0284c7,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class GLU,INC sig
    class A,B,D cell
    class UP,DOWN out
```

*Study map, paracrine and nutrient control within the islet, with GLP-1 also inhibiting the α cell*

*Taught in [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes|E28]]*

| Hormone | Class and source | Controlled by | Main actions | Drugs and targets | Lectures |
|---|---|---|---|---|---|
| **CRH** | Hypothalamic releasing hormone | Cortisol feedback, and E24 adds stress, circadian timing, and feedback through the hippocampus | Stimulates ACTH, indirectly MSH and beta-endorphin | Long-term glucocorticoids suppress it | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]], [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]], [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes\|E27]], [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes\|E30]] |
| **ACTH** | Anterior pituitary basophil, POMC derived | CRH, cortisol feedback, V1B | Cortisol and aldosterone secretion, adrenal cortex growth, and E24 adds MC2R, cAMP, PKA, and StAR signaling, about 10 pulses a day with a peak near waking, and aldosterone stimulation that is only minor and acute | Suppressed by chronic glucocorticoids | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.1 Development of the Endocrine System - Detailed Notes\|EX.1]], [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes\|EX.5]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]], [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes\|E27]], [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes\|E30]] |
| **GnRH** | Hypothalamic releasing hormone | Sex steroids, inhibin | Stimulates LH and FSH | Leuprolide and other superagonists desensitize the receptor for chemical castration, antagonists such as degarelix block it, pulsatile gonadorelin dosing is rarely used | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **LH and FSH** | Anterior pituitary basophil | GnRH, sex steroid and inhibin feedback | Gonadal steroids, ovulation, placental and uterine growth, FSH synergy with estrogen | None named | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **hCG** | Placental glycoprotein with the shared alpha subunit and a beta subunit, half-life about 8 hours | Placenta | Biological activity identical to LH, supports placental sex hormones and ovulation trigger in IVF | hCG preparations for hypogonadotropic infertility, IVF trigger, and cryptorchidism | [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **TRH** | Hypothalamic releasing hormone | T3 and T4 feedback | Stimulates TSH, nonspecifically prolactin, signals through IP3, E10 describes it as a tripeptide that binds anterior pituitary thyrotrophs | None named | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[EX.6 All About the Thyroid - Detailed Notes\|EX.6]], [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes\|E8]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes\|E10]] |
| **TSH** | Anterior pituitary basophil | TRH, T3 and T4 feedback | Thyroid hormone synthesis through a GPCR, E10 adds a glycoprotein with alpha and beta chains whose alpha chain matches LH, FSH, and hCG, and it raises iodine trapping with a follicular to serum iodine ratio of about 30 to 1 | TSH-receptor antibodies mimic or block it | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[EX.6 All About the Thyroid - Detailed Notes\|EX.6]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes\|E10]] |
| **GHRH** | Hypothalamic releasing hormone | GH and IGF-1 feedback | Stimulates GH | Tesamorelin is a GHRH analog | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[Endo/Lecture/E4 Physiology of the Hypothalamus and Pituitary - Detailed Notes\|E4]], [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes\|E8]] |
| **GH** | Anterior pituitary acidophil, somatotrope | GHRH, somatostatin, feedback | Liver IGF-1, bone growth, muscle mass, JAK-STAT signaling, lean mass and lipolysis, half-life about 6 to 10 minutes with pulsatile release, excess antagonizes insulin, and E20 says it is lipolytic, lowers peripheral insulin sensitivity for glucose sparing, drives renal glutamine breakdown to ammonia and glucose in long fasting, and builds lean mass through IGF-1 when calories are in excess, while a deficiency matters little for fuel because glucagon and epinephrine compensate, and E28 gives it a smaller role mainly in stress, lowering peripheral insulin sensitivity while being anabolic for muscle protein | Octreotide and lanreotide inhibit, pegvisomant blocks the receptor | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[Endo/Lecture/E4 Physiology of the Hypothalamus and Pituitary - Detailed Notes\|E4]], [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes\|E5]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes\|E8]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E20 Physiology of Energy Homeostasis - Integration of Metabolism - Detailed Notes\|E20]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]], [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes\|E32]] |
| **IGF-1** | Liver, made under GH | GH | Growth, feeds back on GHRH and GH | Followed to monitor acromegaly, mecasermin is recombinant IGF-1 for Laron syndrome | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[Endo/Lecture/E4 Physiology of the Hypothalamus and Pituitary - Detailed Notes\|E4]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes\|E8]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes\|E13]] |
| **Prolactin** | Anterior pituitary acidophil, lactotroph | Dopamine inhibits, nipple stimulation, TRH | Lactation | Dopamine agonists for prolactinoma | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[EX.10 Unintended Effects of Medications and Supplements on Endocrine System Function and Laboratory Results - Detailed Notes\|EX.10]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes\|E8]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes\|E13]] |
| **Dopamine** | Hypothalamus | Continuous release | Inhibits prolactin from lactotrophs, the one negative releasing factor in the E1 table | Dopamine agonists | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[Endo/Lecture/E4 Physiology of the Hypothalamus and Pituitary - Detailed Notes\|E4]], [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes\|E5]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes\|E8]] |
| **Somatostatin** | Hypothalamus, pancreatic delta cells (about 10% of islet cells in E1), stomach cells | Not taught | Inhibits GH, TSH, prolactin, reduces gastric acidity, and E29 notes pancreatic inhibition of insulin release via octreotide in severe sulfonylurea overdose, and E28 says it is a 14 amino acid inhibitor of insulin, glucagon, and pancreatic polypeptide with the α cell most sensitive, mainly inhibits exocrine pancreas and gut function, acts by lowering cAMP, and has a half-life of about 5 minutes | Octreotide and lanreotide are analogs | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[Endo/Lecture/E4 Physiology of the Hypothalamus and Pituitary - Detailed Notes\|E4]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes\|E8]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]] |
| **ADH (vasopressin)** | Magnocellular neurons of SON and PVN, stored in posterior pituitary | High osmolality, low effective volume, angiotensin II, opposed by cortisol and ANP | Vasoconstriction, ACTH release, collecting duct water reabsorption | DDAVP, tolvaptan, vasopressin infusion | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes\|EX.5]], [[Endo/Lecture/E4 Physiology of the Hypothalamus and Pituitary - Detailed Notes\|E4]], [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes\|E5]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]], [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes\|E13]] |
| **Oxytocin** | Mostly PVN, stored in posterior pituitary | Neural signals | Uterine contraction, milk ejection | None named | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes\|EX.5]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes\|E8]], [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes\|E13]] |
| **hCS (human chorionic somatomammotropin, hPL) and hGHv** | Placental GH-like and prolactin-like hormones | Placenta | Help mature the breast in pregnancy without starting lactation | None named | [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes\|E8]] |
| **Cortisol** | Zona fasciculata | ACTH | Blood pressure, metabolism, glucose, inhibits ADH release, and E20 says it is permissive, essential for life with death in about 24 hours without it, drives hepatic gluconeogenesis and protein catabolism, and synergizes with glucagon and epinephrine on blood glucose, and E22 says glucocorticoids are important in obesity and adrenalectomy reverses or prevents many forms of obesity in animal models, and E24 adds a diurnal peak near 8 am, three-point negative feedback, about 90% bound to CBG, GR transcription effects, upregulated α1 receptors, bone loss, and epinephrine support through PNMT, and E28 calls it permissive, with the three-hormone combination raising glucose far more than the sum | Glucocorticoids, hydrocortisone replacement | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes\|EX.5]], [[EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes\|EX.8]], [[EX.10 Unintended Effects of Medications and Supplements on Endocrine System Function and Laboratory Results - Detailed Notes\|EX.10]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E20 Physiology of Energy Homeostasis - Integration of Metabolism - Detailed Notes\|E20]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]], [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]], [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes\|E27]], [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes\|E30]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]], [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes\|E32]] |
| **Renin and angiotensin II** | Renin from juxtaglomerular cells, angiotensin II formed by ACE | Low renal perfusion, volume contraction, sympathetic stimulation | Main drive for aldosterone through AT1, vasoconstriction | ACE inhibitors and angiotensin II receptor blockers | [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]] |
| **Aldosterone** | Zona glomerulosa | ACTH and angiotensin II as taught, and E24 names angiotensin II through AT1 and Gq as the main drive, potassium as an independent drive, and ACTH as minor and acute | Blood pressure, sodium and volume, and E24 adds ENaC, ROMK, NCC and Na/K ATPase effects, potassium and acid excretion, about a 20-minute half-life, and cardiac fibrosis with chronic excess | Fludrocortisone replaces it, spironolactone and eplerenone block it, ACE inhibitors and ARBs lower the drive | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes\|EX.5]], [[EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes\|EX.8]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]], [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes\|E27]], [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes\|E30]] |
| **DHEA and androgens** | Zona reticularis, fetal zone | E24 says ACTH is the primary regulator with no selective releasing hormone | Reproductive development and function, and E24 adds adrenarche at about 6 to 8 years, DHEA-S as the storage form, and adrenal precursors as a main estrogen source after menopause | None named | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes\|EX.8]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]], [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes\|E27]], [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes\|E30]] |
| **Epinephrine and norepinephrine** | Chromaffin cells, amines | Preganglionic sympathetic acetylcholine, and E24 adds nicotinic receptors on chromaffin cells and cortisol induction of PNMT | Fight-or-flight, beta-1 Gs cAMP in the heart, and E20 says epinephrine acts on muscle and adipose tissue for glycogenolysis and lipolysis, raises cardiac output to deliver fuel, and adds to glucagon on blood glucose, and E24 says 80% of chromaffin cells contain PNMT, all circulating epinephrine and about 30% of norepinephrine come from the medulla, and α1, β1, and β2 are the receptors to know, and E28 adds that norepinephrine from nerves is likely the main signal lowering insulin in exercise and stress | Norepinephrine infusion | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.1 Development of the Endocrine System - Detailed Notes\|EX.1]], [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes\|EX.8]], [[Endo/Lecture/E20 Physiology of Energy Homeostasis - Integration of Metabolism - Detailed Notes\|E20]], [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]], [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes\|E32]] |
| **T4 and T3** | Thyroid follicular cells, amines | TSH | Metabolism, permissive effect on beta-adrenergic receptors, neurological development, T4 half-life about 7 days, E10 adds that the gland releases about 90% T4, 10% T3, and under 1% reverse T3, T4 half-life is 8 days and T3 about 1 day, over 99% is protein bound, and T3 acts through TR with RXR, E12 adds that up to 80% of T4 is converted to T3 in peripheral organs, T3 has about 10 times the affinity and activity in tissues, and conversion rises when thyroid output falls, and E15 adds that T4 is about 10% as potent as T3 and acts as a depot that D1 and D2 convert while D3 makes reverse T3, T4 is above 99.96% and T3 above 99.6% bound, levothyroxine has potency 1, bioavailability 80%, and half-life 7 days against potency 4, 95%, and 1 day for liothyronine, and TR alpha and TR beta both pair with RXR, and E22 names thyroid hormone as the endocrine determinant of resting metabolic rate, with hyperthyroidism giving weight loss and heat intolerance and hypothyroidism weight gain and cold intolerance, and E28 calls it permissive and the main factor setting basal metabolic rate | Levothyroxine, antithyroid drugs, propylthiouracil | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[EX.6 All About the Thyroid - Detailed Notes\|EX.6]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes\|E10]], [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes\|E12]], [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]] |
| **Calcitonin** | Parafollicular C cells, endodermal as taught in E1 | Elevated calcium, outside the hypothalamic-pituitary-thyroid axis | Named as the C cell product, inhibits osteoclast bone resorption (EX.7 Q4), medullary carcinoma marker (EX.9 Q6), limited role in humans, E10 adds a major role inhibiting osteoclasts and a minor role lowering renal calcium reabsorption, E12 says it is made by C cells and lowers blood calcium, with slide wording of skeletal calcium absorption and Lecture Slides notes of osteoclast inhibition, and serum calcitonin marks medullary carcinoma from C cells | None named | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[EX.6 All About the Thyroid - Detailed Notes\|EX.6]], [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes\|EX.7]], [[EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes\|EX.9]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes\|E10]], [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes\|E12]] |
| **PTH** | Parathyroid chief cells | Low blood calcium | Releases bone calcium, raises bone turnover, Gs receptor | None named | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.1 Development of the Endocrine System - Detailed Notes\|EX.1]], [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes\|EX.7]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes\|E16]] |
| **Insulin** | Pancreatic beta cells (about 60% of islet cells in E1), peptide stored in zinc granules (E29) | Blood glucose via GLUT2/glucokinase/ATP/KATP closure/Ca2+ influx, incretins, vagal stimulation (E29) | Receptor tyrosine kinase signaling via IRS adaptors for GLUT4 translocation and gene transcription, opposes glucagon, secreted 1:1 with C-peptide, short plasma half-life of a few minutes degraded in liver and kidney, drives K+ intracellularly (E29), dominant anabolic hormone (E20), falls with weight loss (E21), reports excess calories to hypothalamus (E22), and E28 adds GLUT2-sensed biphasic secretion (threshold about 50, half-maximal 150, maximal 300 mg/dL), first-pass hepatic extraction of 40 to 50%, half-life about 10 minutes, α2 inhibition and M3 stimulation, and GLUT4-independent uptake by contracting muscle, and E31 ties too little insulin or poor insulin action to diabetes, with always insulin in type 1 | [[Endo/Other/Study Material/Drugs/Insulin\|Insulin]] analogs (rapid, short regular, intermediate NPH/NPL/NPA, basal glargine/degludec/detemir), [[Endo/Other/Study Material/Drugs/Metformin\|metformin]], TZDs, SUs, glinides, GLP-1 analogs, DPP-4i, SGLT2i | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[EX.12 Energy Homeostasis, Endocrine Pancreas and Neurohormonal Regulation of Appetite - Detailed Notes\|EX.12]], [[EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes\|EX.11]], [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes\|E8]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E20 Physiology of Energy Homeostasis - Integration of Metabolism - Detailed Notes\|E20]], [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]], [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]], [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes\|E31]], [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes\|E32]], [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes\|E35]] |
| **Glucagon** | Pancreatic alpha cells (about 30% of islet cells in E1) | Locally inhibited by insulin, amylin/pramlintide, and GLP-1 (E29), and E28 adds that low glucose is the main stimulus (maximal below 50 and inhibition above 200 mg/dL), with amino acids, GIP, CCK, secretin, and autonomic input stimulating and insulin, somatostatin, GLP-1, and fatty acids inhibiting | Opposes insulin on blood sugar, acts almost exclusively on liver for glycogenolysis and gluconeogenesis (E20, E29), rapid hypoglycemia counter-regulator, adds to epinephrine, and E31 adds that losing alpha cells in pancreatic diabetes raises hypoglycemia risk, with injected or nasal glucagon prescribed to people at risk | IM emergency kit (1 mg) and intranasal powder (Baqsimi 3 mg) for unconscious hypoglycemia without IV (E29); pipeline glucagon co-agonists retatrutide, survodutide, mazdutide, pemvidutide (E21) | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.1 Development of the Endocrine System - Detailed Notes\|EX.1]], [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[EX.12 Energy Homeostasis, Endocrine Pancreas and Neurohormonal Regulation of Appetite - Detailed Notes\|EX.12]], [[EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes\|EX.11]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E20 Physiology of Energy Homeostasis - Integration of Metabolism - Detailed Notes\|E20]], [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]], [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]], [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes\|E31]], [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes\|E32]], [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes\|E35]] |
| **Amylin and pancreatic polypeptide** | Beta cells (cosecreted with insulin, E29) and PP cells | Cosecreted with insulin by beta cells (E29) | Islet amyloid polypeptide, slows gastric emptying, inhibits glucagon release, increases hypothalamic satiety without directly stimulating insulin secretion (E29); E21 lists pipeline amylin agonists; E22 lists PP among gut hormones, and E28 says pancreatic polypeptide inhibits exocrine enzymes, gallbladder contraction, and appetite, rises with a protein meal, and was set aside by the lecturer as poorly understood | [[Endo/Other/Study Material/Drugs/Pramlintide\|Pramlintide]] (150 min s.c. before meals, E29); pipeline petrelintide, eloralintide, CagriSema, ternovatide (E21) | [[EX.2 Histology of the Endocrine System - Detailed Notes\|EX.2]], [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]], [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]] |
| **Ghrelin** | Stomach and intestine (E21, E22) | Fasting / pre-meal; rises after weight loss (EX.12 Q1, E21) | Main hunger stimulus, elevated in Prader-Willi syndrome and after weight loss (EX.12 Q1), rises about 30 minutes before a meal, stimulates hypothalamic NPY neurons, was discovered as a growth hormone secretagogue, and is lower after successful gastric bypass (E21, E22) | None named | [[EX.12 Energy Homeostasis, Endocrine Pancreas and Neurohormonal Regulation of Appetite - Detailed Notes\|EX.12]], [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes\|E8]], [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]] |
| **GLP-1 and GIP** | Intestinal L cells and enteroendocrine cells, GI incretin hormones | Eating, inactivated by circulating DPP-4 (E29) | Increase glucose-dependent insulin release, decrease glucagon, delay gastric emptying (insulin-sparing), act on hypothalamus to decrease appetite and induce weight loss (E21, E22, E29), and E28 adds Gs, cAMP, and PKA signaling in the β cell, a rise after oral but not intravenous glucose, and inactivation by DPP-4 within minutes, and E31 adds cardiovascular, kidney, MASH, weight, and sleep apnea uses for specific agonists | [[Endo/Other/Study Material/Drugs/Exenatide\|Exenatide]], liraglutide, dulaglutide, albiglutide, lixisenatide, [[Endo/Other/Study Material/Drugs/Semaglutide\|semaglutide]], dual GLP-1/GIP [[Endo/Other/Study Material/Drugs/Tirzepatide\|tirzepatide]], and DPP-4 inhibitors ([[Endo/Other/Study Material/Drugs/Sitagliptin\|sitagliptin]], saxagliptin, linagliptin, alogliptin, vildagliptin) (E29) | [[EX.1 Development of the Endocrine System - Detailed Notes\|EX.1]], [[EX.12 Energy Homeostasis, Endocrine Pancreas and Neurohormonal Regulation of Appetite - Detailed Notes\|EX.12]], [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]], [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]], [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes\|E31]] |
| **MSH and beta-endorphin** | POMC derived | CRH indirectly | MSH raises pigmentation and acts through MC4R on appetite, and E21 shows beta-endorphin autoinhibiting POMC neurons through the mu opioid receptor, and E22 lists MSH among appetite stimulators on one slide and α-MSH among suppressors on the next | Setmelanotide is an MC4R agonist, and E21 teaches naltrexone blocking the beta-endorphin autoinhibition and bupropion activating POMC neurons | [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]] |
| **Leptin** | Adipose tissue | Not taught | Stimulates POMC neurons, resistance contributes to obesity, and E21 shows leptin falling with fat mass after weight loss, and E22 says it is made in proportion to fat mass and tells the hypothalamus how much storage is on board, lowers appetite and raises sympathetic activity and expenditure, inhibits NPY neurons, and also acts on the pituitary, ovary, adrenals, bone marrow, and immune system, with most human obesity having elevated leptin and resistance | Setmelanotide is named for LEPR deficiency and other genetic obesity (E21) | [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[EX.12 Energy Homeostasis, Endocrine Pancreas and Neurohormonal Regulation of Appetite - Detailed Notes\|EX.12]], [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]] |
| **Serotonin** | Enterochromaffin / carcinoid tumors | Not taught | Secreted by carcinoid tumors (5-HT → urinary 5-HIAA), causing flushing, diarrhea, wheezing, and tricuspid murmur (EX.9 Q3) | None named | [[EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes\|EX.9]] |
| **PTH** | Parathyroid chief cells, peptide | Low blood calcium sensed by CaSR, inhibited by rising calcium | Bone resorption through osteoblasts and osteoclasts, renal Ca reabsorption, phosphaturia, raises calcitriol, lowers serum phosphate and E16 says the phosphate offset gives hypercalcemia with low or low-normal phosphate, and E14 says the kidney is the most important PTH site because it separates calcium from phosphate, receptors are on osteoblasts and not osteoclasts or gut, and brief exposure builds bone while sustained exposure resorbs it | Cinacalcet sensitizes CaSR, thiazides unmask excess (E16) | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes\|EX.7]], [[EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes\|EX.9]], [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes\|E16]], [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes\|E17]], [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes\|E14]] |
| **Calcitriol (1,25(OH)2D)** | Kidney from 25(OH)D, vitamin D derivative | PTH, low Ca, low phosphate stimulate 1-alpha-hydroxylase | Gut, renal, and bone Ca and phosphate handling, inhibits PTH, and E16 adds negative feedback on 1-alpha hydroxylase, raised FGF23, and action through the nuclear VDR, and E14 adds that skin makes D3, liver 25-hydroxylates, PTH and low phosphate switch on 1-alpha hydroxylase, the gut is the major target, and calcium supplements need vitamin D | None named | [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes\|EX.7]], [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes\|E16]], [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes\|E14]] |
| **Calcitonin** | C cells | Rising calcium, E14 curve | Inhibits osteoclasts and lowers calcium, medullary carcinoma marker, and E14 says it is not essential under normal conditions, and E19 says it binds osteoclast receptors, is a weak and rarely used osteoporosis drug that may relieve bone pain, and E18 says C cells make it so calcitonin with CEA is the marker for diagnosing and following medullary thyroid carcinoma | Used in osteoporosis and Paget disease, and E16 gives subcutaneous calcitonin for 24 to 48 hours in severe hypercalcemia | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes\|EX.7]], [[EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes\|EX.9]], [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes\|E16]], [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes\|E14]], [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes\|E18]], [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes\|E19]] |
| **FGF23 and PTHrP** | Bone-derived FGF23 and tumor PTHrP | E16 says high phosphate or high calcitriol drives FGF23 | FGF23 acts with alpha-Klotho to lower renal phosphate reabsorption and 1-alpha-hydroxylase (hereditary hypophosphatemic rickets in E16/E9, elevated in CKD in E14), and PTHrP mimics PTH to activate PTH receptors (EX.7 Q11) and causes about 80% of malignancy hypercalcemia (E16) | None named | [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes\|EX.7]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes\|E16]], [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes\|E14]] |
| **Adiponectin** | Adipose tissue | Not taught | Lowers hepatic gluconeogenesis, raises fatty acid oxidation and insulin sensitivity, low in obesity, and E22 says it is an adipose hormone linked to increased insulin sensitivity, drawn as 1/adiponectin in the leptin loop, which the lecturer skipped as probably more important in rats than in humans | None named | [[EX.12 Energy Homeostasis, Endocrine Pancreas and Neurohormonal Regulation of Appetite - Detailed Notes\|EX.12]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]] |
| **CCK, peptide YY, oxyntomodulin** | Intestinal cells | Meals | Satiety (CCK and PYY in EX.12 Q1; PYY inhibits ghrelin and lowers appetite), and E22 lists CCK, GLP-1, OXM, PYY, and pancreatic polypeptide as gut hormones reaching the hypothalamus and the NTS through the vagus | GLP-1 agonists mimic GLP-1 | [[EX.12 Energy Homeostasis, Endocrine Pancreas and Neurohormonal Regulation of Appetite - Detailed Notes\|EX.12]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]] |
| **Metyrapone and cortisol precursors** | 11-deoxycortisol | Blocked 11-beta-hydroxylase | Accumulates when cortisol synthesis is blocked (E25, E27) | Metyrapone | [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes\|E25]], [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes\|E27]] |
| **Melatonin** | Pineal gland | Light and dark through the suprachiasmatic nucleus | Released at night and coordinates circadian endocrine, metabolic, and behavioral rhythms | None named | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]] |
| **Estrogen and testosterone** | Ovary and testis, steroids, present in both sexes | Gonadal axis | Reproduction, estrogen from testosterone by aromatase, estrogen raises liver carrier proteins, and E22 says loss of ovarian function lowers resting metabolic rate and muscle mass and raises fat mass and abdominal fat, and a fall in testosterone lowers muscle mass and raises fat mass | None named | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes\|E8]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]] |
| **Carrier proteins (transcortin, TBG)** | Liver, raised by estrogen | Estrogen | Bind steroids and thyroid hormone, so total hormone can rise while free hormone stays normal, E10 lists estrogen, pregnancy, acute hepatitis, and an X-linked trait as raising TBG and steroids, nephrotic syndrome, and chronic hepatitis as lowering it, with free hormone unchanged, and E15 adds that an intact axis compensates but patients on levothyroxine may need higher doses in pregnancy | Oral contraceptives and pregnancy raise them | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes\|E10]], [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]] |
| **Copeptin** | Glycosylated portion of the vasopressin precursor | Released with vasopressin | Equimolar with vasopressin, so a surrogate marker of ADH secretion, more stable for assay, baseline over 21.4 pmol/L diagnosed nephrogenic DI in E7 | None named | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]] |
| **Neurophysin I and II** | Precursor partners of oxytocin (I) and vasopressin (II) | Not applicable | Aid folding and packaging in secretory granules | None named | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[Endo/Lecture/E4 Physiology of the Hypothalamus and Pituitary - Detailed Notes\|E4]], [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]] |
| **C-peptide** | Connecting peptide of proinsulin, beta cells | Released with insulin | Secreted 1:1 with insulin, so a surrogate marker of insulin production, and E28 adds a longer half-life than insulin and little hepatic extraction, so one sample reflects secretion | None named | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]] |

## 8. Enzymes and signaling enzymes

| Enzyme | Reaction | Where it acts | When missing or blocked | Drugs | Lectures |
|---|---|---|---|---|---|
| **Thyroid peroxidase** | Oxidizes iodide, iodinates thyroglobulin, couples MIT and DIT | Follicular cells, in the colloid at the apical surface | Wolff-Chaikoff shuts it off with excess iodine, E10 adds that dual oxidases supply the hydrogen peroxide it needs, E12 adds that it oxidizes iodide, makes MIT and DIT, and couples them, and TPO antibodies in over 90% of Hashimoto thyroiditis mark it as an autoantigen, and E15 says iodination and coupling are the steps to remember and PTU and methimazole inhibit both with a 3 to 4 week delay | Not named for this step | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.6 All About the Thyroid - Detailed Notes\|EX.6]], [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes\|E10]], [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes\|E12]], [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]] |
| **Deiodinases** | T4 to T3 or reverse T3, remove iodine from MIT and DIT, type 2 makes the active T3 | Peripheral tissues | Conversion blocked, E10 names D1 in liver and kidney and D2 in heart, skeletal muscle, fat, pituitary, and brain for T3, and D3 for reverse T3, and E15 adds that D1 also slowly converts T3 to T2 and PTU blocks D1 and amiodarone blocks conversion | Glucocorticoids, beta-blockers, propylthiouracil | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.6 All About the Thyroid - Detailed Notes\|EX.6]], [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes\|E10]], [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]] |
| **Adenylyl cyclase** | ATP to cAMP, stimulated by Gαs and inhibited by Gαi | Gs and Gi signaling cells | Blocked by Gi | None named | [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes\|E3]], [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]] |
| **Phospholipase C** | PIP2 to DAG and IP3 | Gq signaling cells | A blocking drug affects TRH | Hypothetical blocker in a question | [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes\|E3]] |
| **JAK2** | Phosphorylates the GH receptor and STATs | GH target cells | Laron syndrome or pathway defects | JAK inhibitors | [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes\|E3]] |
| **25-hydroxylase** | Vitamin D to 25(OH)D | Liver | Vitamin D status marker is 25(OH)D | None named | [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes\|EX.7]] |
| **1-alpha-hydroxylase** | 25(OH)D to calcitriol | Kidney proximal tubule, sarcoid macrophages | Failed renal activation in CKD or excess macrophage activation in sarcoidosis (EX.7 Q5, Q8, Q10; E16) | None named | [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes\|EX.7]], [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes\|E14]], [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes\|E16]] |
| **24-hydroxylase** | Inactivates vitamin D forms | Kidney | Ends vitamin D activity | None named | [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes\|EX.7]] |
| **21-hydroxylase** | Progesterone and 17-OH progesterone to deoxy steroids | Adrenal cortex | CAH, 90% to 95%, high 17-OH progesterone, E24 95% with salt wasting and virilization | Glucocorticoid and mineralocorticoid replacement | [[EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes\|EX.8]], [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]] |
| **11-beta-hydroxylase** | 11-deoxycortisol to cortisol | Adrenal cortex | CAH with hypertension, E24 DOC accumulation with hypokalemia and virilization | Metyrapone inhibits | [[EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes\|EX.8]], [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]] |
| **17-alpha-hydroxylase** | Pregnenolone and progesterone hydroxylation | Adrenal and gonad | CAH with hypertension and amenorrhea, E24 low sex steroids with high DOC and corticosterone | Replacement | [[EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes\|EX.8]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]] |
| **Aromatase** | Testosterone to estradiol, androstenedione to estrone, in male adipose tissue it raises estrogen and can add to gynecomastia | Ovary, testis, fat, placenta | Low gives high androgens | Aromatase inhibitors in breast cancer | [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes\|E2]], [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes\|EX.7]], [[EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes\|EX.8]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Tyrosine hydroxylase and PNMT** | Tyrosine to L-DOPA, norepinephrine to epinephrine | Adrenal medulla, sympathetic neurons | Catecholamine synthesis (EX.7 Q10 tyrosine hydroxylase distraction); cortisol induces PNMT (E24) | Phenoxybenzamine, propranolol for effects (E25) | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes\|EX.7]], [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]], [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes\|E25]] |
| **StAR and cholesterol desmolase (CYP11A1)** | Cholesterol into mitochondria, then to pregnenolone | Adrenal cortex | Lipoid CAH with every steroid low | None named | [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]] |
| **3-beta-HSD** | Early steroid conversions to progesterone and androstenedione | Adrenal and gonad | Salt-wasting hypotension | None named | [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]] |
| **11-beta-HSD2** | Cortisol to inactive cortisone | Kidney | Cortisol acts on MR with hypertension and hypokalemia | Licorice blocks it | [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]], [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes\|E27]] |
| **Aldosterone synthase (CYP11B2)** | Final steps to aldosterone | Zona glomerulosa | Aldosterone is lost and corticosterone backs up | None named | [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]] |
| **Prohormone endopeptidases** | Clip prohormones in secretory granules, such as vasopressin precursor and proinsulin | Secretory vesicles | One precursor gives different products depending on the convertases expressed, as POMC shows | None named | [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes\|E1]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]] |
| **Phosphodiesterase (PDE)** | Breaks down cAMP to 5'-AMP | Cytosol of GPCR signaling cells | cAMP stays high and PKA activation is prolonged | None named | [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes\|E3]] |
| **Protein kinase A (PKA)** | Phosphorylates target proteins after cAMP frees its catalytic subunits, acting on CREB and metabolic enzymes | Cytosol and nucleus | Gene expression and lipolysis and glycogen breakdown are not driven | None named | [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes\|E3]], [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]] |
| **Ras GTPase, GNRP (SOS), and GAP** | SOS loads GTP on Ras and GAP speeds GTP hydrolysis | RTK signaling cells | KRAS G12C is constitutively active | Adagrasib switches off KRAS G12C | [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes\|E3]] |
| **Glucokinase** | Metabolizes beta-cell glucose to generate ATP | Pancreatic beta cells | Drives ATP rise that closes KATP channels for insulin exocytosis | Bypassed directly by sulfonylureas and glinides | [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]] |
| **Dipeptidyl peptidase 4 (DPP-4)** | Inactivates circulating GLP-1 and GIP incretin peptides | Circulation | Inhibition prolongs endogenous incretins (weight neutral) | [[Endo/Other/Study Material/Drugs/Sitagliptin\|Sitagliptin]], saxagliptin, linagliptin, alogliptin, vildagliptin | [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]], [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes\|E28]] |
| **Intestinal α-glucosidase** | Breaks complex starches, oligosaccharides, and disaccharides to monosaccharides | Small intestine | Delays glucose absorption (insulin-sparing) with GI fermentation | [[Endo/Other/Study Material/Drugs/Acarbose\|Acarbose]], miglitol | [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]] |
| **CYP2C8** | Hepatic metabolism of thiazolidinediones | Liver | Inhibited by gemfibrozil (reduce TZD dose) and induced by rifampin (increase TZD dose) | [[Endo/Other/Study Material/Drugs/Pioglitazone\|Pioglitazone]], rosiglitazone | [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]] |

## 9. Drug-target map

- No Drug notes exist yet for Endo, so these drugs, which the Bricks name only in clinical correlations and questions, have no individual notes to link
- The pharmacology lectures will give the Drug Index its entries

| Drug | Target and direction as taught | Lecture |
|---|---|---|
| **Octreotide, lanreotide** | Somatostatin analogs that inhibit GH | [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes\|E5]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]] |
| **Glargine, detemir** | Long-acting 24-hour basal insulins, absent from an insulin pump that gives only short-acting insulin | [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]] |
| **Pegvisomant** | GH receptor antagonist | [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes\|E5]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Cabergoline and dopamine agonists** | Dopamine agonist, treats prolactinoma and is less effective in acromegaly | [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes\|E5]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes\|E13]] |
| **Leuprolide** | GnRH analog, stimulates when pulsatile and suppresses when continuous | [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Tesamorelin** | GHRH analog | [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]] |
| **Setmelanotide** | MC4R agonist | [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes\|EX.4]] |
| **Vasopressin** | V1A vasoconstrictor in ICU use | [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes\|EX.5]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]], [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes\|E13]] |
| **DDAVP (desmopressin)** | Synthetic vasopressin without vasoconstrictor effect | [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes\|EX.5]], [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes\|E5]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]] |
| **Aquaporin-2** | Water channel of collecting duct principal cells, a homotetramer inserted into the apical membrane by V2 receptor signaling through cAMP and protein kinase A | [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]] |
| **Aqueous vasopressin (IV infusion)** | About 1 to 3 mU/kg/h in the ICU, and 1 U/m² subcutaneous in the water deprivation test, natural vasopressin acts about 5 minutes | [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]] |
| **Chlorothiazide with or without amiloride** | Thiazide and potassium-sparing diuretic option for neonates with AVP deficiency who cannot restrict fluid | [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes\|E7]] |
| **Tolvaptan** | Vasopressin receptor antagonist | [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes\|EX.5]], [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes\|E5]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Levothyroxine** | Replacement for hypothyroidism, and E15 says it is dosed by TSH, started slowly in older patients, taken on an empty stomach, and disturbed by aluminum antacids, carbamazepine, and amiodarone | [[EX.6 All About the Thyroid - Detailed Notes\|EX.6]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]] |
| **Liothyronine and liotrix** | T3, and a T4 and T3 mix, with potency 4 times T4 and a half-life of 1 day, dosed 1 to 3 times daily | [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]] |
| **Methimazole** | Thioamide that inhibits thyroid peroxidase, preferred, once daily, 3 to 4 weeks to act, rare birth defect questioned, used after the first trimester | [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]] |
| **Propylthiouracil, glucocorticoids, beta-blockers** | Block peripheral T4 to T3 conversion, and E15 adds that PTU inhibits D1 and thyroid peroxidase, carries a boxed warning for hepatotoxicity, and is preferred in the first trimester, and high-dose propranolol and hydrocortisone also block conversion in thyroid storm | [[EX.6 All About the Thyroid - Detailed Notes\|EX.6]], [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]] |
| **Potassium iodide** | High doses inhibit organification and proteolysis, so release stops in 1 to 7 days with escape after 2 to 8 weeks, given at least 1 hour after the thioamide, and tablets block radioactive iodine uptake in a nuclear accident | [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]] |
| **Radioactive iodine (I-131)** | Beta emitter with an 8-day half-life taken up by NIS, the most common Graves treatment in the United States, hypothyroid in 2 to 6 months, contraindicated in pregnancy, and may worsen active orbitopathy | [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]] |
| **Propranolol, metoprolol, diltiazem, verapamil** | Beta-blockers treat adrenergic symptoms in all hyperthyroid states, high-dose propranolol blocks T4 to T3 conversion, and the calcium channel blockers serve patients who cannot take beta-blockers | [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]] |
| **Selpercatinib and pralsetinib** | Selective RET inhibitors for advanced, metastatic, or RET-mutant medullary thyroid carcinoma and RET-fusion cancer | [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes\|E18]] |
| **Dabrafenib and trametinib** | BRAF inhibitor plus downstream MEK inhibitor for BRAF V600E advanced anaplastic thyroid carcinoma | [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes\|E18]] |
| **Larotrectinib and entrectinib** | NTRK inhibitors for NTRK-fusion cancers if eligible | [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes\|E18]] |
| **Alendronate, risedronate, ibandronate, zoledronate** | Nitrogen bisphosphonates that inhibit farnesyl pyrophosphate synthase in osteoclasts, first-line for osteoporosis, also used for hypercalcemia of malignancy, bone metastases, and Paget disease, with esophageal irritation, rare ONJ and atypical fractures, and no use below GFR 30 | [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes\|E19]] |
| **Denosumab** | Anti-RANKL antibody that mimics OPG, every 6 months for osteoporosis and higher dose for bone metastases, the choice when GFR is below 30, and not used for Paget disease | [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes\|E19]] |
| **Teriparatide and abaloparatide** | Intermittent PTH analogs that build bone by daily injection for up to 2 years, raising RANKL but also lowering sclerostin, with osteosarcoma in rats | [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes\|E19]] |
| **Romosozumab** | Anti-sclerostin antibody given for 1 year that builds bone and suppresses osteoclasts initially | [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes\|E19]] |
| **Raloxifene and tamoxifen** | SERMs that act as bone agonists, with raloxifene lowering spinal fractures only, preventing breast cancer, and raising VTE and hot flashes | [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes\|E19]] |
| **Estrogens for osteoporosis** | Raise OPG and lower resorption but carry VTE, stroke, and breast cancer risk, so they are not first-line | [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes\|E19]] |
| **Strontium** | A nonradioactive heavy metal analog used in Europe that incorporates into bone and inhibits remodeling | [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes\|E19]] |
| **Resemitron** | Oral selective TR beta agonist, spelled this way on the E15 slides, approved for MASH without the cardiac effects of TR alpha agonists | [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]] |
| **Teprotumumab** | Monoclonal antibody against the IGF-1 receptor for Graves orbitopathy, 8 infusions every 3 weeks, at very high cost | [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]] |
| **Tamoxifen** | SERM, estrogen antagonist in breast and agonist in bone, and in E3 SERMs bind wild-type ERα competitively | [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes\|E3]] |
| **Elacestrant** | Selective estrogen receptor degrader of ERα, an option for endocrine therapy-resistant ERα | [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes\|E3]] |
| **Capivasertib** | AKT inhibitor in the InR, PI3K, and mTOR pathway | [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes\|E3]] |
| **Adagrasib** | Switches off the constitutively active KRAS G12C mutant | [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes\|E3]] |
| **Talazoparib, niraparib** | PARP inhibitors named in the E3 drug table | [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes\|E3]] |
| **Repotrectinib, fruquintinib, mirvetuximab soravtansine** | ROS1 and TRK, VEGFR, and folate receptor alpha targets named in the E3 drug table | [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes\|E3]] |
| **Ruxolitinib, tofacitinib** | JAK inhibitors | [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes\|EX.3]], [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes\|E3]] |
| **Ketoconazole** | Inhibits several P450 steroid synthesis enzymes | [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes\|E5]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes\|E25]], [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes\|E27]] |
| **Metyrapone** | Inhibits 11-beta-hydroxylase | [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes\|E25]], [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes\|E27]] |
| **Mitotane** | Destroys adrenocortical cells | [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes\|E25]] |
| **Hydrocortisone, fludrocortisone, dexamethasone, prednisone** | Replacement or anti-inflammatory steroids, dexamethasone about 25 times hydrocortisone, and E24 gives glucocorticoid potency of 1 for hydrocortisone, 4 for prednisone, 5 for methylprednisolone, 30 for dexamethasone, and 10 for 9α-fludrocortisone with mineralocorticoid potency 500 | [[EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes\|EX.8]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]] |
| **Spironolactone, eplerenone** | Aldosterone receptor antagonists (spironolactone in EX.8 Q4, E24, E25; eplerenone in E24, E25, E27, E30) | [[EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes\|EX.8]], [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]], [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes\|E25]], [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes\|E27]], [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes\|E30]] |
| **ACE inhibitors and angiotensin II receptor blockers** | Lower the angiotensin II drive on aldosterone, used for hypertension and also helpful in cardiovascular disease, heart failure, and kidney failure | [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]] |
| **Methylprednisolone** | Synthetic glucocorticoid with about 5 times cortisol potency | [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]] |
| **Oral contraceptives and antiandrogens** | Control androgen excess in adrenal disease | [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes\|E24]] |
| **Phenoxybenzamine, propranolol** | Alpha blockade and beta blockade in pheochromocytoma | [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes\|E25]], [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes\|E30]] |
| **Cinacalcet** | Sensitizes the calcium-sensing receptor to lower PTH | [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes\|E16]] |
| **IV calcium, oral calcium, and calcitriol** | IV calcium for spasm, seizures, long QT, or corrected calcium of 7.5 mg/dL or less, oral calcium otherwise, and calcitriol with calcium in hypoparathyroidism or kidney disease | [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes\|E16]] |
| **Zoledronic acid and subcutaneous calcitonin** | Severe hypercalcemia with saline, calcitonin for 24 to 48 hours until the bisphosphonate acts in 3 to 4 days | [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes\|E16]] |
| **Prednisone 20 to 40 mg/day** | Lowers calcium in granulomatous or lymphoma hypercalcemia by suppressing extrarenal calcitriol | [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes\|E16]] |
| **Lithium, amiodarone, checkpoint inhibitors** | Thyroid disruption: lithium impairs iodine uptake/organification/thyroglobulin processing (EX.10 Q2) and TSH signaling (E15); amiodarone causes cellular/inflammatory thyroiditis (EX.10 Q7) and blocks T4-to-T3 conversion (E15); checkpoint inhibitors trigger hypophysitis/thyroiditis (E5, E15) | [[EX.10 Unintended Effects of Medications and Supplements on Endocrine System Function and Laboratory Results - Detailed Notes\|EX.10]], [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes\|E5]], [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes\|E15]] |
| **GLP-1 receptor agonists** | Delay gastric emptying, raise insulin, lower appetite, weight loss, CV morbidity/mortality reduction, pancreatitis and thyroid C-cell tumor boxed warning ([[Endo/Other/Study Material/Drugs/Exenatide\|exenatide]], liraglutide, dulaglutide, albiglutide, lixisenatide, [[Endo/Other/Study Material/Drugs/Semaglutide\|semaglutide]]) | [[EX.12 Energy Homeostasis, Endocrine Pancreas and Neurohormonal Regulation of Appetite - Detailed Notes\|EX.12]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]] |
| **Insulin** | Always used in type 1 diabetes and often in advanced type 2, grouped into rapid (lispro, aspart, glulisine), short (regular IV for DKA/hyperkalemia), intermediate (NPH/NPL/NPA), and basal (glargine, degludec, detemir) ([[Endo/Other/Study Material/Drugs/Insulin\|Insulin]]) | [[EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes\|EX.11]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]] |
| **Biguanides (metformin)** | First-line oral T2DM, euglycemic, lowers hepatic glucose output, weight neutral/loss, UKPDS CV reduction, lactic acidosis if eGFR <30 ([[Endo/Other/Study Material/Drugs/Metformin\|Metformin]]) | [[EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes\|EX.11]], [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]] |
| **Sulfonylureas and glinides** | Close beta-cell KATP channel (SUR subunit) for insulin release — 2nd-gen SUs ([[Endo/Other/Study Material/Drugs/Glyburide\|glyburide]], glipizide, glimepiride; octreotide for severe overdose) and shorter mealtime glinides (repaglinide, nateglinide) | [[EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes\|EX.11]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]], [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes\|E9]], [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]] |
| **Thiazolidinediones** | Bind nuclear PPAR-gamma with slow onset (weeks–months), shift visceral to subcutaneous fat, CHF/fracture/CYP2C8 risks, pioglitazone bladder cancer, rosiglitazone MI/stroke ([[Endo/Other/Study Material/Drugs/Pioglitazone\|Pioglitazone]]) | [[EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes\|EX.11]], [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]] |
| **Gliptins (DPP-4 inhibitors)** | Orally inhibit DPP-4, weight neutral, less efficacy than peptides, linagliptin needs no renal adjustment ([[Endo/Other/Study Material/Drugs/Sitagliptin\|sitagliptin]], saxagliptin, linagliptin, alogliptin, vildagliptin) | [[EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes\|EX.11]], [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]] |
| **SGLT-2 inhibitors** | Block proximal tubule SGLT2 (glycosuria threshold ~180 to ~90 mg/dL), CV/HF/renal benefits ([[Endo/Other/Study Material/Drugs/Empagliflozin\|empagliflozin]], [[Endo/Other/Study Material/Drugs/Dapagliflozin\|dapagliflozin]] HF without DM, [[Endo/Other/Study Material/Drugs/Canagliflozin\|canagliflozin]], ertugliflozin, bexagliflozin), Fournier's gangrene and euglycemic DKA | [[EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes\|EX.11]], [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]] |
| **Teplizumab (Tzield)** | Anti-CD3 monoclonal antibody slowing beta-cell destruction to delay Stage 3 T1D onset ([[Endo/Other/Study Material/Drugs/Teplizumab\|Teplizumab]]) | [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]] |
| **Pramlintide** | Amylin analog before meals slowing gastric emptying, lowering glucagon, increasing satiety ([[Endo/Other/Study Material/Drugs/Pramlintide\|Pramlintide]]) | [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]] |
| **Acarbose, miglitol, colesevelam, bromocriptine** | Delay starch digestion ([[Endo/Other/Study Material/Drugs/Acarbose\|acarbose]]/miglitol), bile-acid sequestrant (colesevelam), and rapid-release D2 agonist CYCLOSET ([[Endo/Other/Study Material/Drugs/Bromocriptine\|bromocriptine]], 55% MACE drop with skepticism) | [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes\|E29]] |
| **Semaglutide** | GLP-1 analogue giving about 11% weight loss with cardiovascular and kidney benefit in type 2 diabetes | [[EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes\|EX.11]] |
| **Phentermine, diethylpropion, phendimetrazine** | Sympathomimetics that raise norepinephrine to cut appetite, Schedule IV, approved for 3 months, 2 to 10 kg over placebo | [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]] |
| **Orlistat** | Pancreatic lipase inhibitor, about 30% of fat not absorbed, about 4% placebo-subtracted loss, lowers fat-soluble vitamins, and E22 lists it as reducing fat absorption in the gut | [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]] |
| **Naltrexone/bupropion** | Bupropion activates POMC neurons and naltrexone blocks beta-endorphin autoinhibition at the mu opioid receptor, about 6.3% placebo-subtracted loss, avoid uncontrolled HTN and chronic opioid use, and E22 lists it as targeting brain pathways to reduce hunger and cravings | [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]] |
| **Phentermine/topiramate** | Norepinephrine plus GABA and glutamate modulation and carbonic anhydrase inhibition, about 9% placebo-subtracted loss, cleft lip and palate, and E22 lists it as suppressing appetite and promoting weight loss | [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]] |
| **Liraglutide, semaglutide, orforglipron** | GLP-1 receptor agonists, about 6.1%, 13%, and 9% placebo-subtracted loss, orforglipron is an oral nonpeptide agonist, and E22 lists liraglutide and semaglutide as GLP-1 agonists that mimic a hormone regulating appetite | [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]] |
| **Tirzepatide** | GIP and GLP-1 receptor agonist, about 18% placebo-subtracted loss, GI events during dose escalation, and E22 lists it as a newer weight management option and a GLP-1 agonist | [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]] |
| **Setmelanotide** | Approved for obesity from POMC, PCSK1, or LEPR deficiency or Bardet-Biedl syndrome, and E22 lists it for certain genetic obesity disorders | [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]], [[Endo/Lecture/E22 Body Weight Control - Detailed Notes\|E22]] |
| **Retatrutide, survodutide, mazdutide, pemvidutide, CagriSema, ternovatide, petrelintide, eloralintide, danuglipron, OC-418** | Pipeline GLP-1, GIP, glucagon, and amylin agents, not approved | [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes\|E21]] |
| **Bromocriptine, quinagolide** | Dopamine agonists for prolactinoma, stopped in pregnancy unless macroprolactinoma is invasive | [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes\|E5]], [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Somatropin, somatrem** | Recombinant GH, growth effects IGF-1 dependent and diabetogenic effects IGF-1 independent, used while growth plates are open | [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Mecasermin** | Recombinant IGF-1 with IGF-BP3 on the slide, for Laron syndrome and other low IGF-1 states unresponsive to GH | [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Cosyntropin and ACTH** | ACTH 1 to 24 and 1 to 39, diagnostic testing, infantile spasms, rarely used because corticosteroids work orally | [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Conivaptan** | V1 and V2 antagonist, intravenous, for hyponatremia and severe heart failure | [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Oxytocin** | Uterine contraction for labor and postpartum bleeding, milk ejection, uterine rupture and cervical laceration risk | [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Felypressin** | Vasopressin analog with mostly pressor activity, little clinical use | [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **hMG, urofollitropin, follitropin alfa and beta, lutropin beta, choriogonadotropin alfa** | Gonadotropin preparations, match the type to the indication | [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Nafarelin, goserelin, histrelin, triptorelin** | GnRH superagonists like leuprolide | [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Ganirelix, cetrorelix, abarelix, degarelix** | GnRH antagonists with no initial flare | [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Abiraterone** | CYP17A1 inhibitor of adrenal androgen and cortisol precursors, needs glucocorticoid replacement | [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Bicalutamide, nilutamide, enzalutamide** | Androgen receptor antagonists for residual androgens | [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Progesterone in IVF** | Primes the endometrium before embryo transfer | [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes\|E6]] |
| **Transsphenoidal surgery with glucocorticoid cover** | Treats pituitary apoplexy and somatotroph tumors, with hydrocortisone for adrenal insufficiency | [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes\|E5]] |

## 10. Where the lectures differ

- **Insulin and glucagon**
    - E2 and EX.11 question 9 describe insulin inhibiting glucagon within the pancreas
    - EX.11 question 9 adds a direct action on alpha cell insulin receptors through PI3K and Akt, plus an indirect effect of lower glucose and free fatty acids
    - Both are kept as taught
- **Moving potassium into cells**
    - E29 teaches regular insulin as the IV form for hyperkalemia and DKA
    - The E28 lecturer gave his understanding that a glucose bolus is used so the patient's own insulin moves potassium
    - Both are recorded, and E29 is the drug lecture
- **Urine glucose threshold**
    - E29 gives a normal renal glucose reabsorption threshold of ~180 mg/dL (lowered to ~90 mg/dL on SGLT2 inhibitors)
    - EX.11 questions 1 and 3 say glucose appears in urine above 240 mg/dL
    - Both are kept as taught
- **Ovulation trigger and LH role**
    - E6 slides and later teaching say LH induces ovulation and FSH drives follicle development
    - One E6 transcript passage says FSH is most notable for ovulation
    - Both are recorded in the E6 note
- **G-protein coupling of AVP receptors**
    - E7 transcript says V1, V2, and V3 all act through Gs alpha and protein kinase A
    - An E7 Lecture Slides annotation says V2 couples to Gs and V1 and V3 to Gq
    - Both are kept as taught
- **GH and IGF-1 half-lives**
    - E4 gives GH 6 to 20 minutes with 6 to 10 minutes in the transcript and IGF-1 about 20 hours
    - E8 gives GH 20 to 30 minutes and IGF-1 12 to 15 hours
    - Both are kept as taught
- **Growth hormone in fuel metabolism**
    - The E20 slides list growth hormone as a catabolic counter-regulatory hormone with an exception for protein anabolism through IGF-1
    - E8 teaches its actions in growth and metabolism
    - Both are kept as taught
- **Calcitonin and renal calcium excretion**
    - E19 says calcitonin raises renal excretion of calcium and phosphate
    - E10 and E14 give a lowered renal calcium reabsorption or an osteoclast-only action
    - All are kept as taught
- **Origin of the C cells**
    - E1 teaches the parafollicular C cells as endodermal
    - E18 says thyroid tumors arise from both endodermal and neural crest origin
    - Both are kept as taught
- **Graves disease first treatment**
    - E12 gives methimazole first, then radioactive iodine, then surgery
    - E15 calls radioactive iodine the most common approach in the United States and limits thioamides to young patients with mild disease
    - Both are kept as taught
- **T4 half-life**
    - E9 gives levothyroxine and T4 a half-life of about 7 days
    - E15 gives levothyroxine a half-life of 7 days and liothyronine 1 day
    - E10 gives T4 a half-life of 8 days and T3 of one day
    - Both are kept as taught
- **Thyroid hormone output**
    - E1 gives about 80% of thyroid output as T4
    - E10 gives about 90% T4, 10% T3, and under 1% reverse T3
    - Both are kept as taught
- **Peripheral conversion of T4 to T3**
    - E12 says up to 80% of T4 is converted to T3 in peripheral organs such as the liver, kidneys, and spleen
    - E10 gives the gland output as about 90% T4 and 10% T3
    - Both are kept as taught
- **Calcitonin action**
    - The E12 slide text and spoken lecture say calcitonin promotes calcium absorption by the skeleton and lowers blood calcium
    - The E12 Lecture Slides notes, E10, and E14 say it lowers calcium mainly by inhibiting osteoclast-mediated bone resorption, and E10 adds a lowered renal calcium reabsorption
    - All are kept as taught
- **Islet cell shares**
    - E1 gives alpha 30%, beta 60%, and delta 10%
    - Preserved as taught in E1

- **Fractions of serum calcium**
    - The kept EX.7 question 6 figure ("Calcium fractions in blood.png") shows 50% ionized, 45% protein bound, and 5% anion complexed
    - The E16 slide gives 50%, 41%, and 9%, and the spoken E16 lecture gives about 40 to 45% bound, 15% complexed, and 40 to 45% ionized
    - The E14 slides and Notes give 50% ionized, 10% ultrafiltrable but bound, and 40% bound to macromolecules
    - All are kept as taught

- **Semaglutide weight loss**
    - EX.11 gives about 11% weight loss in type 2 diabetes
    - E21 gives about 13% placebo-subtracted weight loss for Wegovy and a 14.9% mean at about 1 year for semaglutide 2.4 mg
    - Both are kept as taught, because they report different populations and measures

- **Tirzepatide class**
    - The E22 FDA-approved list labels tirzepatide a GLP-1 agonist
    - E21 teaches tirzepatide as a dual GIP and GLP-1 receptor agonist
    - Both are kept as taught

- **Melanocyte-stimulating hormone and appetite**
    - Slide 45 of E22 lists melanocyte-stimulating hormone among appetite stimulators
    - Slide 46 of E22 lists α-melanocyte-stimulating hormone among appetite suppressors, and E21 teaches α-MSH from POMC neurons as lowering appetite
    - All are kept as taught

- **Annual bone turnover**
    - The E14 slides give about 15% a year, and the E14 Notes later say about 10% with some bones at 25%
    - Both are kept as taught

- **Dexamethasone potency**
    - EX.8 gives about 25 times hydrocortisone
    - The E24 table gives 30 times cortisol
    - Both are kept as taught

- **Insulin antagonists**
    - [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes|E32]] names glucagon, catecholamines, growth hormone, and cortisol
    - The E32 lecturer tentatively adds estrogen as a possible one in pregnancy
    - Both are kept as taught

## Related

[[Endo/Other/Study Material/Drugs/Endo Drug Index|Drug Index]] · [[Endo/Other/Study Material/Concepts/Hypothalamic-Pituitary Axis Releasing and Inhibiting Hormones|Axis concept]] · [[Endo/Other/Study Material/Concepts/Hormone Classes and Receptor Signaling Pathways|Hormone signaling concept]] · [[Endo/Other/Study Material/Concepts/Thyroid Hormone Synthesis and Its Interference|Thyroid synthesis concept]] · [[Endo/Other/Study Material/Topics/Endo - Physiology|Physiology Topic]] · [[Endo/Endo Hub|Endo Hub]]
