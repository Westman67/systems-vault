---
title: Pharmacology
type: completed-topic
system: Endo
bucket: Pharmacology
status: complete
source: Endo/Other/Study Material/Topics/Endo - Pharmacology.md
cssclasses:
  - study-guide
aliases:
  - "Endo - Pharmacology - Completed"
---

# Pharmacology

> [!abstract] How to use this review
> - Follow endocrine therapeutics by physiological axis and clinical goal, focusing on drug class, receptor or enzyme target, clinical selection, signature adverse effects, contraindications, and axis interference
> - **Bold** marks high-yield exam priorities, primary mechanisms, first-line choices, key thresholds, toxicities, and classic traps
> - Individual drug details stay concise here with direct links to each Drug note, the [[Endo/Other/Study Material/Drugs/Endo Drug Index|Drug Index]], the [[Endo/Study Material/Drugs/Drug Comparator|Drug Comparator]], and the [[Endo/Study Material/Drugs/Hormone Comparator|Hormone Comparator]]
> - Cross-domain physiology, pathology, and integrated workups live in the [[Endo/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]] and [[Endo/Endo Hub|Endo Hub]], while the [[Endo/Other/Study Material/Topics/Endo - Pharmacology|running Pharmacology Topic]] remains the immutable lecture-ordered audit trail

## 1. Receptor pharmacology and peptide hormone therapeutics

*Endocrine therapies act through shared receptor classes and peptide scaffolds, so signaling level, half-life engineering, and linear pharmacokinetics govern every hormone drug that follows*

### Cross-system exam priorities

<!-- exam-guidance:E0:emphasized:start -->
- **Explicitly emphasized** — **A good percentage of the final exam focuses on the adrenal, the pancreas, and the topics covered after December 4** <!-- emphasis-id:E0-EMPH-03 -->
    - Source · [[Endo/Lecture/E0 Introduction to the Endocrinology Module - Detailed Notes.md|E0 lecture note]] · Roadmap transcript p. 5, Roadmap RLS p. 12
<!-- exam-guidance:E0:emphasized:end -->
<!-- exam-guidance:E36:emphasized:start -->
- **Explicitly emphasized** — **Diabetes, obesity and osteoporosis drugs, and corticosteroid actions, adverse effects, adrenal suppression and stress dosing** <!-- emphasis-id:E36-EMPH-05 -->
    - Source · [[Endo/Lecture/E36 Quiz 2 - Detailed Notes|E36 Quiz 2]], split PDF p. 36
<!-- exam-guidance:E36:emphasized:end -->

### Targeting receptor signaling pathways

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    L1["<b>Extracellular</b><br/>ligand antibodies<br/>receptor antibodies"] --> L2["Neutralize cytokines or<br/>block receptor binding"]
    G1["<b>GPCRs</b><br/>~34% of approved drugs"] --> G2["Peptide agonists and<br/>small-molecule blockers"]
    R1["<b>Intracellular kinases</b><br/>and mutants"] --> R2["Capivasertib (AKT)<br/>Adagrasib (KRAS G12C)"]
    N1["<b>Nuclear ERα</b><br/>Y537S resistance"] --> N2["SERMs lose affinity<br/>Elacestrant (SERD) degrades ERα"]
    J1["<b>JAK-STAT</b><br/>gene expression"] --> J2["JAK/STAT inhibitors<br/>antisense, siRNA, decoy DNA"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class L1,G1,R1,N1,J1 proc
    class L2,G2,R2,N2,J2 out
```

*Schematic · signaling levels modified by targeted endocrine and oncology drugs*

- **Signaling pathways can be modified at the ligand, receptor, intracellular, and gene-expression levels**
- **About 34% of FDA-approved drugs target GPCRs**
- **SERMs and SERDs differ in endocrine resistance**
    - **SERMs** (such as **tamoxifen**, which antagonizes estrogen in breast and agonizes it in bone) competitively bind wild-type **ERα**
    - Constitutively active **ERα Y537S** has reduced SERM affinity, so **elacestrant** (a selective estrogen receptor degrader) provides an alternative
- **Intracellular kinase and GTPase inhibitors**
    - **Capivasertib** inhibits **AKT** in the insulin and PI3K pathway
    - **Adagrasib** switches off the constitutively active **KRAS G12C** mutant
    - **Tyrosine kinase inhibitors and JAK inhibitors** are cancer therapies that can disturb other endocrine glands
- **JAK-STAT therapeutic levels**
    - **Ligand antibodies** neutralize cytokines and **receptor antibodies** block activation
    - **JAK and STAT inhibitors** act inside the cell
    - **Antisense oligonucleotides and siRNA** cut STAT mRNA, while **decoy oligonucleotides** compete for STAT DNA sites

![[Endo/Other/Media/E3 - Hormones, Receptors and Cell Signaling/Drugs targeting receptor signaling table - Diagram.webp|620]]

*Lecture Slides, E3 · Examples of drugs targeting receptor signaling pathways, Su et al 2024, RLS p. 19*

![[Endo/Other/Media/E3 - Hormones, Receptors and Cell Signaling/Gain of function endocrine therapy resistance - Diagram.webp|560]]

*Lecture Slides, E3 · Gain-of-function ERα Y537S mutation causing SERM resistance, Huggins and Greene 2023, RLS p. 18*

### Peptide hormone engineering and linear dosing kinetics

- **Peptide hormones act through GPCRs with native half-lives under 7 minutes**
    - **D-amino acid substitutions and terminal modifications** lengthen action by resisting enzymatic degradation (used in desmopressin, octreotide, leuprolide, and incretin analogs)
- **Doubling a dose doubles the plasma level without changing the half-life**
    - Drugs reach **steady state after 4 to 5 half-lives** (several weeks for levothyroxine)

*Further reading:* [[Endo/Other/Study Material/Concepts/Receptor Signaling Dysregulation and Targeted Therapy|Receptor Signaling Dysregulation and Targeted Therapy]] · [[Endo/Other/Study Material/Concepts/Peptide and Protein Hormone Pharmacology|Peptide and Protein Hormone Pharmacology]] · [[Endo/Other/Study Material/Concepts/Endocrine Case Reasoning Patterns|Endocrine Case Reasoning Patterns]] · [[Endo/Study Material/Drugs/Hormone Comparator|Hormone Comparator]] · [[Endo/Study Material/Drugs/Drug Comparator|Drug Comparator]] · [[Endo/Other/Study Material/Drugs/Endo Drug Index|Drug Index]] · [[Endo/Lecture/E0 Introduction to the Endocrinology Module - Detailed Notes.md|E0 detailed note]] · [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes|E3 detailed note]] · [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes.md|E6 detailed note]] · [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes|E13 detailed note]] · [[Endo/Lecture/E36 Quiz 2 - Detailed Notes|E36 Quiz 2]]

## 2. Hypothalamic, anterior pituitary, and posterior pituitary agents

*With peptide modification and GPCR kinetics defined, match each pituitary agent to the axis it replaces, stimulates, or suppresses while guarding against prolactinoma surgery traps and hyponatremia*

### Pituitary exam checkpoints

<!-- exam-guidance:E6:emphasized:start -->
- **Explicitly emphasized** — **hCG has biological activity identical to LH** <!-- emphasis-id:E6-EMPH-01 -->
    - Source · [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes.md|E6 lecture note]] · Transcript Part 1 p. 5
- **Explicitly testable** — **Be able to identify which type of gonadotropin agent is used for a given indication** <!-- emphasis-id:E6-EMPH-04 -->
    - Source · [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes.md|E6 lecture note]] · Transcript Part 2 p. 6, Lecture Slides p. 18
<!-- exam-guidance:E6:emphasized:end -->
<!-- exam-guidance:E9:emphasized:start -->
- **Explicitly emphasized** — **For exams and in real life do not send a prolactinoma to a surgeon, since cabergoline or daily bromocriptine is the treatment and surgery is very rarely needed** <!-- emphasis-id:E9-EMPH-12 -->
    - Source · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · Transcript p. 1, Lecture Slides p. 2, video transcript 00:05:11–00:05:31
- **Explicitly emphasized** — **Replace steroids before thyroid hormone in hypopituitarism and check cortisol and thyroid hormone before discharge after pituitary surgery**, which the lecturer called very, very important for clinical practice <!-- emphasis-id:E9-EMPH-14 -->
    - Source · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · Transcript p. 5, Lecture Slides p. 4, video transcript 00:27:27–00:28:50
<!-- exam-guidance:E9:emphasized:end -->
<!-- exam-guidance:E34:emphasized:start -->
- **Explicitly emphasized** — **Don't forget metoclopramide (Reglan) alongside first-generation antipsychotics, risperidone/paliperidone, stalk compression, severe primary hypothyroidism, and renal insufficiency as causes of hyperprolactinemia** <!-- emphasis-id:E34-EMPH-01 -->
    - Source · [[Endo/Lecture/E34 Endocrine Mystery Illness Exercise - Detailed Notes.md|E34 lecture note]] · Tran pp. 1–2, RLS pp. 7–9
- **Explicitly emphasized** — **Dopamine agonists both lower prolactin and shrink prolactinomas, should be discontinued once pregnancy is confirmed, and pregnancy tumor growth is followed by compressive symptoms rather than serum prolactin** <!-- emphasis-id:E34-EMPH-04 -->
    - Source · [[Endo/Lecture/E34 Endocrine Mystery Illness Exercise - Detailed Notes.md|E34 lecture note]] · Tran pp. 4–5, RLS pp. 26–28
<!-- exam-guidance:E34:emphasized:end -->
<!-- exam-guidance:E7:emphasized:start -->
- **Explicitly emphasized** — **Once desmopressin is given the urine is maximally concentrated, so fluid must be restricted to avoid hyponatremia**, which is one very important thing to know <!-- emphasis-id:E7-EMPH-02 -->
    - Source · [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes.md|E7 lecture note]] · Transcript 50:24–50:52, Lecture Slides p. 33
<!-- exam-guidance:E7:emphasized:end -->

### Anterior pituitary and hypothalamic therapeutics

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    P["<b>Pituitary disorder</b>"] --> PR["<b>Prolactinoma</b><br/>Cabergoline or bromocriptine<br/>stop on pregnancy"]
    P --> AC["<b>Acromegaly</b><br/>Surgery first, then octreotide,<br/>lanreotide, pegvisomant, cabergoline"]
    P --> GN["<b>Gonadotropin axis</b><br/>Pulsatile GnRH stimulates<br/>Continuous GnRH desensitizes"]
    P --> HP["<b>Hypopituitarism</b><br/>Hydrocortisone BEFORE<br/>levothyroxine"]
    P --> DI["<b>Water balance</b><br/>DI uses desmopressin<br/>SIADH uses restriction or vaptans"]
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class P dec
    class PR,AC,GN,HP,DI out
```

*Schematic · pituitary axis drug selection and sequencing rules*

| Agent or class | Target and mechanism | Primary clinical use | Key cautions and traps |
|---|---|---|---|
| **Cabergoline** and **[[Endo/Other/Study Material/Drugs/Bromocriptine\|Bromocriptine]]** | D2 receptor agonists<br>cabergoline long-acting 1–2× weekly<br>bromocriptine daily<br>quinagolide alternative | **First-line prolactinoma therapy** (cabergoline shrinks ~85%)<br>adjunct in acromegaly | **Stop once pregnancy confirmed** unless macroprolactinoma invasive<br>monitor pregnancy by compressive symptoms, not serum prolactin<br>dose far below Parkinson disease doses |
| **Combination OCPs** | Sex steroid replacement | Microprolactinoma when pregnancy not desired | Alternative to dopamine agonists when fertility not sought |
| **Octreotide** and **lanreotide** | Long-acting somatostatin receptor ligands | **Acromegaly** (when surgery non-curative, favored if GH-positive)<br>TSH-secreting tumors<br>carcinoid and WDHA syndromes<br>sulfonylurea overdose | Native somatostatin is too short-lived for clinical use |
| **Pegvisomant** | GH receptor antagonist | Acromegaly refractory to surgery or somatostatin analogs | Blocks peripheral GH signaling directly |
| **Somatropin** (recombinant GH) | JAK2-STAT GH receptor agonist | Pediatric GH deficiency while **growth plates are open** (plus Turner syndrome and renal failure)<br>adult hypopituitarism body composition | **IGF-1 dependent growth** and **IGF-1 independent diabetogenic effects** |
| **Mecasermin** | Recombinant IGF-1 | **Laron syndrome** (GH receptor resistance) | Bypasses defective GH receptor |
| **Tesamorelin** | GHRH analog | HIV-associated lipodystrophy (reduces visceral fat) | Acts by raising endogenous GH and IGF-1 |
| **Pulsatile vs continuous GnRH** (**leuprolide**) | Pulsatile stimulates LH/FSH<br>continuous desensitizes GnRH receptors | **Pulsatile** for hypothalamic infertility<br>**Continuous** for precocious puberty, endometriosis, prostate cancer, IVF | Continuous superagonists cause an **initial hormone flare** before suppression |
| **GnRH antagonists** (`-relix`) | Direct GnRH receptor blockade (such as **degarelix**) | Prostate cancer and hormone suppression | **Avoid the initial flare** seen with agonists |
| **Abiraterone** | CYP17A1 synthesis inhibitor | **Castration-resistant prostate cancer** | Combined with androgen receptor antagonists |
| **hCG and FSH preparations** | **hCG identical to LH**<br>FSH stimulates follicles/spermatogenesis | Hypogonadotropic infertility, IVF, and cryptorchidism | **Ovarian hyperstimulation syndrome** and **multiple births** |
| **ACTH and cosyntropin** | Melanocortin MC2R stimulation | **Cosyntropin** is mainly diagnostic<br>ACTH rarely used (infantile spasms) | Oral corticosteroids replace ACTH therapeutically |

- **Prolactinoma and dopamine D2 blockers**
    - **Cabergoline** (first-line, once or twice weekly) or **[[Endo/Other/Study Material/Drugs/Bromocriptine|bromocriptine]]** (daily) shrinks macroadenomas (e.g., lowered prolactin from 7248 to 9.2 ng/mL over 12 months) and restores ovulation
    - **Drug-induced hyperprolactinemia** stems from dopamine D2 antagonists including **first-generation antipsychotics, risperidone, paliperidone, and metoclopramide (Reglan)**
- **Hypopituitarism and sellar surgery sequencing**
    - **Always replace glucocorticoids (hydrocortisone or prednisone dosed to avoid Cushing syndrome) BEFORE levothyroxine** (titrated to upper normal free T4) to prevent adrenal crisis
    - Check cortisol and thyroid hormone before discharge after pituitary surgery
    - Resect nonfunctioning adenomas compressing the optic chiasm transsphenoidally, and use transsphenoidal resection first for acromegaly (followed by somatostatin analogs, dopamine agonists, pegvisomant, or radiation)

![[Endo/Other/Media/E11 - Pituitary Diseases/Lactotroph Macroadenoma Shrinkage with Cabergoline - MRI.webp|480]]

*Lecture Slides, E11 · Macroadenoma shrinkage on cabergoline with prolactin falling from 7248 to 9.2 ng/mL, RLS p. 28*

![[Endo/Other/Media/E6 - Medical Treatment of Pituitary Disorders/Somatostatin Peptides and Octreotide full slide - Diagram.webp|560]]

*Lecture Slides, E6 · Somatostatin and octreotide peptide structures and clinical indications, RLS p. 13*

![[Endo/Other/Media/E6 - Medical Treatment of Pituitary Disorders/Degarelix vs Leuprolide Testosterone Response - Diagram.webp|540]]

*Lecture Slides, E6 · Testosterone suppression with degarelix versus initial flare with leuprolide over 28 days, RLS p. 23*

### Posterior pituitary hormones and water balance agents

| Agent | Receptor selectivity and kinetics | Primary clinical use | Safety rules and adverse effects |
|---|---|---|---|
| **Vasopressin (AVP)** | Equal **V1A** (arteriolar vasoconstriction) and **V2** (collecting duct AQP2 insertion)<br>~5 min duration, IV infusion | Vasopressor in septic shock<br>water balance | Fatal hyponatremia if over-replaced<br>vasoconstriction via V1A |
| **Desmopressin (DDAVP)** | Deaminated with D-arginine<br>**~12 hr half-life**, **V2 selective**, minimal vasoconstriction<br>oral, intranasal, or SC | **Central diabetes insipidus** (AVP deficiency) and enuresis<br>**Hemophilia A and vWD type 1** (higher doses raise factor VIII and vWF) | **Restrict fluid (~1 L/m² per day)** and let effect wear off ~1×/day to prevent **fatal hyponatremia**<br>avoid long-acting dosing in first **48–72 hr** after pituitary surgery |
| **Tolvaptan and conivaptan** | **V2 receptor antagonists** | **SIADH** refractory to fluid restriction | Correct serum Na⁺ slowly to avoid **osmotic demyelination syndrome** |
| **Oxytocin** | Oxytocin receptor agonist (IV infusion) | Labor induction and postpartum bleeding | **Uterine rupture, cervical laceration, and raised blood pressure** |

- **Special water-balance populations**
    - **Neonates** with central DI cannot restrict milk without calorie loss, so manage with a low-solute diet plus **chlorothiazide with or without amiloride**, or off-label low-dose intermittent subcutaneous, oral, or transmucosal desmopressin
    - **SIADH management** pairs **first-line fluid restriction**, **hypertonic saline** for severe symptomatic hyponatremia, and **tolvaptan** with slow sodium correction (note SIADH triggers include SSRIs, antipsychotics, carbamazepine, cyclophosphamide, vincristine, and NSAIDs)

![[Endo/Other/Media/E7 - Posterior Pituitary Hormones/Vasopressin and Desmopressin Structure - Diagram.webp|540]]

*Lecture Slides, E7 · Structural modifications of desmopressin yielding a 12-hour half-life and V2 selectivity, RLS p. 32*

![[Endo/Other/Media/E5 - Pathology of Hypothalamus and Pituitary/Vaptan Mechanism of Action Collecting Duct - Diagram.webp|460]]

*Lecture Slides, E5 · Vaptan V2 receptor antagonism preventing aquaporin-2 insertion in the collecting duct, RLS p. 17*

*Further reading:* [[Endo/Other/Study Material/Concepts/Peptide and Protein Hormone Pharmacology|Peptide hormone concept]] · [[Endo/Other/Study Material/Concepts/GnRH Analogs and Gonadotropin Therapy|GnRH analog concept]] · [[Endo/Other/Study Material/Concepts/POMC Derivatives and Melanocortin Signaling|POMC and MC4R concept]] · [[Endo/Other/Study Material/Concepts/Hypopituitarism Evaluation and Replacement|Hypopituitarism Evaluation and Replacement]] · [[Endo/Other/Study Material/Concepts/Acromegaly Diagnosis and Treatment|Acromegaly Diagnosis and Treatment]] · [[Endo/Other/Study Material/Concepts/Pituitary Neuroendocrine Tumors and Hypopituitarism|Pituitary Neuroendocrine Tumors and Hypopituitarism]] · [[Endo/Other/Study Material/Concepts/Vasopressin Actions and Water Balance Regulation|Vasopressin Actions and Water Balance Regulation]] · [[Endo/Other/Study Material/Concepts/Postoperative Triphasic AVP Response|Triphasic response concept]] · [[Endo/Other/Study Material/Drugs/Bromocriptine|Bromocriptine]] · [[Endo/Study Material/Drugs/Hormone Comparator|Hormone Comparator]] · [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes|Detailed EX.4 note]] · [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes|Detailed EX.5 note]] · [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes|Detailed E5 note]] · [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes.md|E6 lecture note]] · [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes.md|E7 lecture note]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · [[Endo/Lecture/E11 Pituitary Diseases - Detailed Notes|Detailed E11 note]] · [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes|Detailed E13 note]] · [[Endo/Lecture/E34 Endocrine Mystery Illness Exercise - Detailed Notes.md|E34 lecture note]]

## 3. Antithyroid drugs, thyroid hormone replacement, and thyroid cancer targeted agents

*Unlike pituitary peptides, thyroid pharmacology replaces hormone orally as a T4 depot or blocks iodide trapping, peroxidase-mediated synthesis, hormone release, or oncogenic kinases*

### Thyroid exam checkpoints

<!-- exam-guidance:E15:emphasized:start -->
- **Explicitly emphasized** — **Focus on the basic physiology and the pharmacology of the agents and what they are used for clinically** <!-- emphasis-id:E15-EMPH-01 -->
    - Source · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes.md|E15 lecture note]] · Transcript p. 6, Lecture Slides p. 9, RLS pp. 8–9
- **Explicitly emphasized** — **Iodination and coupling are the synthesis steps to remember, because thyroid peroxidase mediates both and propylthiouracil and methimazole inhibit them, which delays their effect until stored iodinated thyroglobulin is used up** <!-- emphasis-id:E15-EMPH-02 -->
    - Source · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes.md|E15 lecture note]] · Transcript p. 3, Lecture Slides pp. 6, 17, RLS pp. 6, 17
- **Explicitly emphasized** — **Aluminum-containing antacids, carbamazepine, and amiodarone are the drug interactions with levothyroxine that the lecturer emphasizes, acting by impaired absorption, increased hepatic metabolism, and blocked T4 to T3 conversion** <!-- emphasis-id:E15-EMPH-03 -->
    - Source · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes.md|E15 lecture note]] · Transcript p. 8, Lecture Slides p. 10, RLS p. 10
- **Explicitly emphasized** — **Many patients take thyroid hormone without hypothyroidism, and the lecturer stresses that there is no real scientific evidence for uses such as weight reduction or low energy** <!-- emphasis-id:E15-EMPH-04 -->
    - Source · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes.md|E15 lecture note]] · Transcript p. 2, Lecture Slides p. 5, RLS p. 5
- **Explicitly emphasized** — **The lecturer stresses the considerable cost of teprotumumab as a limitation of therapy** <!-- emphasis-id:E15-EMPH-05 -->
    - Source · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes.md|E15 lecture note]] · Transcript p. 15, Lecture Slides p. 25, RLS p. 25
<!-- exam-guidance:E15:emphasized:end -->

### Thyroid synthesis blockade and hormone replacement

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    T1["<b>1 Iodide trapping</b><br/>Perchlorate, thiocyanate"] --> T2["<b>2 TPO iodination & coupling</b><br/>Methimazole, PTU<br/>(3–4 wk delay)"] --> T3["<b>3 Colloid release</b><br/>Lugol iodine, KI (1–7 d)<br/>1 hr after thioamide"] --> T4["<b>4 Peripheral T4 → T3</b><br/>PTU, propranolol,<br/>hydrocortisone, amiodarone"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class T1,T2,T3 proc
    class T4 out
```

*Schematic · four sequential pharmacologic checkpoints in thyroid hormone synthesis, release, and activation*

- **Levothyroxine (oral T4)** restores normal T3 in athyreotic patients via peripheral conversion
    - **Half-life is about 7 days**, requiring **4 to 5 half-lives** (several weeks) to reach steady state
    - **Start full replacement** in young or mild patients, and **start slowly** in older patients with possible heart disease
    - Titrate in **Hashimoto thyroiditis** because **excess replacement risks osteopenia**
    - **No real scientific evidence** supports thyroid hormone for weight loss or low energy in euthyroid patients
- **Emphasized levothyroxine and TBG interactions**
    - **Aluminum-containing antacids** impair oral absorption
    - **Carbamazepine** increases hepatic metabolism
    - **Amiodarone** blocks peripheral T4 to T3 conversion
    - **Estrogen, OCPs, and estrogen replacement raise TBG**, whereas **glucocorticoids and testosterone lower TBG**, leaving free hormone normal when the axis is intact

![[Endo/Other/Media/E15 - Treatment of Thyroid Disorders/Pharmacologic Properties of Levothyroxine and Liothyronine Table - Diagram.webp|520]]

*Lecture Slides, E15 · Pharmacologic and pharmacokinetic properties of levothyroxine and liothyronine, RLS p. 7*

![[Endo/Other/Media/E15 - Treatment of Thyroid Disorders/Factors Influencing Oral Levothyroxine Therapy Table - Diagram.webp|440]]

*Lecture Slides, E15 · Drug and physiologic factors influencing oral levothyroxine therapy, RLS p. 10*

### Antithyroid drugs, thyroid storm, thyroiditis, and orbitopathy

| Agent | Mechanism and timing | Clinical role | Key cautions and adverse effects |
|---|---|---|---|
| **Methimazole** | Inhibits **TPO iodination and coupling**<br>**3 to 4 wk onset** until stored thyroglobulin depletes | **Preferred first-line antithyroid drug** for Graves disease | **Agranulocytosis** (most serious)<br>avoid in first trimester |
| **Propylthiouracil (PTU)** | Inhibits **TPO** plus peripheral **T4 to T3 conversion**<br>3 to 4 wk onset | **First trimester of pregnancy** and **thyroid storm** | **Boxed warning for hepatotoxicity** and **agranulocytosis** |
| **Perchlorate and thiocyanate** | Block **iodide trapping** at NIS | Mechanistic trapping inhibitors | Cause goiter or hypothyroidism |
| **Lugol iodine and potassium iodide** | Stops **hormone release within 1 to 7 days** | **Thyroid storm** and preoperative preparation<br>**KI** protects gland in nuclear emergency | **Give 1 hr after thioamide** to prevent substrate surge<br>iodine load can trigger hyperthyroidism |
| **Radioactive iodine** | Destroyed follicular cells via NIS uptake | Definitive Graves disease (after/with methimazole) and selective differentiated cancer | **Contraindicated in pregnancy** |
| **Beta-adrenergic antagonists** | Block β-adrenergic symptoms<br>propranolol also lowers T4 to T3 | **All hyperthyroid states** (calms neuropsychiatric symptoms) and postpartum thyroiditis | Use until hormone levels are controlled |
| **Teprotumumab** | **IGF-1 receptor** monoclonal antibody | **Graves orbitopathy** | **Considerable cost** limits therapy |

- **Thyroid storm regimen** combines a **thioamide (PTU or methimazole)**, **iodide given 1 hour later**, **propranolol**, and **hydrocortisone**
- **Thyroiditis management**
    - **Postpartum thyroiditis** uses **beta-blockers** and **levothyroxine** if hypothyroid
    - **De Quervain thyroiditis** uses **NSAIDs or steroids**
    - **Riedel thyroiditis** uses **glucocorticoids, tamoxifen, and rituximab** in IgG4-related disease

![[Endo/Other/Media/E15 - Treatment of Thyroid Disorders/Methimazole and PTU Percent Euthyroid Over Time - Diagram.webp|420]]

*Lecture Slides, E15 · Faster achievement of euthyroidism with methimazole versus propylthiouracil*

![[Endo/Other/Media/E15 - Treatment of Thyroid Disorders/Thyroid Storm Drugs and Doses Table - Diagram.webp|560]]

*Lecture Slides, E15 · Thyroid storm pharmacotherapy and dosing from ATA guidelines, RLS p. 22*

![[Endo/Other/Media/E15 - Treatment of Thyroid Disorders/Orbital Fibroblast Pathway in Graves Orbitopathy - Diagram.webp|520]]

*Lecture Slides, E15 · Orbital fibroblast IGF-1R and TSHR cross-talk targeted by teprotumumab, RLS p. 24*

### Thyroid cancer targeted and risk-adapted therapies

| Thyroid cancer type | Primary surgical/ablative therapy | Targeted or endocrine therapy | Critical restriction |
|---|---|---|---|
| **Differentiated** (papillary, follicular) | Risk-adapted surveillance, lobectomy, or total thyroidectomy plus **selective radioactive iodine** | **Levothyroxine for TSH suppression** | **NTRK fusions** respond to **larotrectinib or entrectinib**<br>redifferentiation restores iodine uptake |
| **Medullary** (C-cell) | Surgery | **Selective RET inhibitors** | **Does not respond to radioactive iodine** |
| **Anaplastic** | Airway priority and multimodal care | **Dabrafenib plus trametinib** for **BRAF V600E** | **Does not respond to radioactive iodine** |

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Medullary and Anaplastic Cancer Treatment - Diagram.webp|560]]

*Lecture Slides, E18 · Medullary and anaplastic thyroid cancer treatment algorithms, RLS p. 28*

![[Endo/Other/Media/E18 - Thyroid Neoplasms - Histopath Molecular Genetics/Targeted Therapy Pathways RET RAS BRAF - Diagram.webp|440]]

*Lecture Slides, E18 · Targeted kinase pathways across RET, BRAF, and MEK in thyroid cancer, RLS p. 29*

*Further reading:* [[Endo/Other/Study Material/Concepts/Antithyroid Drugs and Thyroid Hormone Therapy|Antithyroid Drugs and Thyroid Hormone Therapy]] · [[Endo/Other/Study Material/Concepts/Thyroid Hormone Synthesis and Its Interference|Thyroid Hormone Synthesis and Its Interference]] · [[Endo/Other/Study Material/Concepts/Thyroid Hormone Transport and Action|Thyroid Hormone Transport and Action]] · [[Endo/Other/Study Material/Concepts/Thyroiditis and Goiter Pathology Compared|Thyroiditis and Goiter Pathology Compared]] · [[Endo/Other/Study Material/Concepts/Thyroid Cancer Types and Molecular Genetics|Thyroid Cancer Types and Molecular Genetics]] · [[Endo/Other/Study Material/Concepts/Thyroid Nodule Work-up and Thyroid Cancer Staging|Thyroid Nodule Work-up and Thyroid Cancer Staging]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes|Detailed E10 note]] · [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes|Detailed E12 note]] · [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes|Detailed E13 note]] · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes.md|E15 lecture note]] · [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes|Detailed E18 note]]

## 4. Metabolic bone disease and calcium pharmacology

*Bone and mineral drugs balance osteoclast inhibition against intermittent osteoblast stimulation, while renal function, dental healing, and acute calcium thresholds direct safe prescribing*

### Bone and calcium exam checkpoints

<!-- exam-guidance:E19:emphasized:start -->
- **Explicitly emphasized** — **Recognize the `-dronate` suffix as marking a bisphosphonate, and remember that bisphosphonates and not estrogens are the first-line drugs for osteoporosis** <!-- emphasis-id:E19-EMPH-01 -->
    - Source · [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes.md|E19 lecture note]] · Transcript p. 5, Lecture Slides p. 11, RLS p. 11
- **Explicitly emphasized** — **Allow adequate healing after dental extraction or surgery before starting antiresorptive therapy, with extractions done 3 to 6 months before starting a bisphosphonate** <!-- emphasis-id:E19-EMPH-03 -->
    - Source · [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes.md|E19 lecture note]] · Transcript pp. 7, 12, Lecture Slides p. 22, RLS p. 22
- **Explicitly emphasized** — **The emphasis is on pharmacologic mechanisms, and most of the drugs discussed target osteoclast activity** <!-- emphasis-id:E19-EMPH-04 -->
    - Source · [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes.md|E19 lecture note]] · Transcript pp. 2–3, Lecture Slides pp. 6, 9, RLS pp. 6, 9
<!-- exam-guidance:E19:emphasized:end -->
<!-- exam-guidance:E14:emphasized:start -->
- **Explicitly emphasized** — **Weigh the skeletal benefit of hormone replacement against its cardiovascular and thromboembolic risk, and separate relative risk from absolute risk** <!-- emphasis-id:E14-EMPH-05 -->
    - Source · [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes.md|E14 lecture note]] · Transcript p. 12, Lecture Slides p. 31, RLS pp. 51–52
- **Explicitly emphasized** — **Calcium supplements should come with adequate vitamin D, because vitamin D raises the fraction of calcium absorbed** <!-- emphasis-id:E14-EMPH-06 -->
    - Source · [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes.md|E14 lecture note]] · Transcript p. 5, RLS p. 19
<!-- exam-guidance:E14:emphasized:end -->
<!-- exam-guidance:E16:emphasized:start -->
- **Explicitly emphasized** — **Treat acute symptomatic hypocalcemia, QT prolongation, or an acute fall in corrected calcium to 7.5 mg/dL or less with IV calcium** <!-- emphasis-id:E16-EMPH-02 -->
    - Source · [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes.md|E16 lecture note]] · RLS p. 15, Transcript p. 5, Lecture Slides p. 13
- **Explicitly emphasized** — **Avoid excess dietary calcium without eliminating it completely, because too much restriction can raise PTH** <!-- emphasis-id:E16-EMPH-11 -->
    - Source · [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes.md|E16 lecture note]] · Transcript p. 9, Lecture Slides p. 23
<!-- exam-guidance:E16:emphasized:end -->

### Osteoporosis and Paget disease pharmacology

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    O["<b>Osteoporosis therapy</b>"] --> A["<b>Antiresorptive first-line</b><br/>Bisphosphonates (-dronate)<br/>inhibit FPPS"]
    A --> G{"GFR below 30<br/>or GERD?"}
    G -- "yes" --> D["<b>Denosumab</b> (anti-RANKL)<br/>or IV zoledronate"]
    O --> N["<b>Anabolic bone formation</b><br/>Teriparatide / abaloparatide (≤2 yr)<br/>Romosozumab (anti-sclerostin, 12 mo)"]
    N --> C["<b>Mandatory switch</b><br/>Follow with antiresorptive"]
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class G dec
    class O,A,N proc
    class D,C out
```

*Schematic · antiresorptive selection by renal function and mandatory consolidation after anabolic bone therapy*

| Class and representative agents | Mechanism and target | Clinical use and timing | Key cautions and traps |
|---|---|---|---|
| **Nitrogen bisphosphonates** (`-dronate`, alendronate, zoledronate) | Inhibit **farnesyl pyrophosphate synthase** in osteoclasts after bone uptake | **First-line for osteoporosis**<br>also treat **Paget disease**, bone metastases, and hypercalcemia of malignancy | **Empty-stomach oral dosing** (esophageal irritation) or slow IV zoledronate<br>extract teeth **3 to 6 months before** starting to reduce **jaw osteonecrosis** and atypical fractures<br>**avoid below GFR 30** |
| **Denosumab** | **Anti-RANKL** monoclonal antibody blocking osteoclast differentiation | **Replaces bisphosphonates when GFR is below 30** | **Does NOT treat Paget disease** |
| **Estrogen and raloxifene** | Inhibit osteoclastic resorption (raloxifene is a **SERM** agonizing bone) | **Second-line** osteoporosis therapy | Weigh skeletal benefit against **cardiovascular and thromboembolic risk**, separating relative from absolute risk |
| **Calcitonin** | Inhibits osteoclast activity | Weak antiresorptive<br>acute severe hypercalcemia | **Tachyphylaxis** limits bone role |
| **Teriparatide and abaloparatide** | **Intermittent PTH / PTHrP** stimulation builds bone (whereas sustained PTH resorbs bone) | **Anabolic therapy** limited to **up to 2 years** | **Must follow with an antiresorptive**<br>new bone formation is harder than blocking resorption |
| **Romosozumab** | **Anti-sclerostin** monoclonal antibody | **Anabolic therapy** limited to **12 months** | **Must follow with an antiresorptive** |

![[Endo/Other/Media/E19 - Medical Treatment of Metabolic Bone Disease/Bisphosphonate Inhibition of Farnesyl Pyrophosphate Synthase - Diagram.webp|420]]

*Lecture Slides, E19 · Mevalonate pathway blockade of farnesyl pyrophosphate synthase by nitrogen bisphosphonates, RLS p. 13*

![[Endo/Other/Media/E23 - Mineral Metabolism Disorders - Clinical Case Study/Osteoporosis Pharmacology - Table.webp|620]]

*Lecture Slides, E23 · Osteoporosis antiresorptive and anabolic drug comparison, RLS p. 25*

![[Endo/Other/Media/E19 - Medical Treatment of Metabolic Bone Disease/Antiresorptive Preparations in the United States Table - Diagram.webp|560]]

*Lecture Slides, E19 · Antiresorptive preparations used in the United States with route and dosing, RLS p. 22*

![[Endo/Other/Media/E14 - Physiology of the Parathyroid Glands, Calcium, Vit. D/PTH Once Daily Versus Continuous Exposure - Diagram.webp|440]]

*Lecture Slides, E14 · Once-daily intermittent PTH building bone versus continuous exposure causing resorption*

![[Endo/Other/Media/E19 - Medical Treatment of Metabolic Bone Disease/Bone Mineral Density Change With Osteoporosis Therapies - Diagram.webp|440]]

*Lecture Slides, E19 · Bone mineral density changes over time with PTH versus antiresorptive therapies, RLS p. 21*

![[Endo/Other/Media/E14 - Physiology of the Parathyroid Glands, Calcium, Vit. D/WHI Hormone Replacement Outcomes Table - Diagram.webp|560]]

*Lecture Slides, E14 · Women's Health Initiative hormone replacement outcomes balancing fracture benefit against vascular risks*

### Acute and chronic calcium pharmacotherapy

| Disorder | First-line therapy | Adjuncts and pitfalls |
|---|---|---|
| **Acute symptomatic hypocalcemia** | **IV calcium** for spasm, seizures, prolonged QT, or corrected Ca²⁺ **7.5 mg/dL or less** | **Replace magnesium** concurrently so PTH secretion and calcium normalize |
| **Chronic hypocalcemia and hypoparathyroidism** | **High-dose oral calcium** plus **adequate vitamin D**<br>add **calcitriol** in hypoparathyroidism or kidney disease | Vitamin D raises fractional calcium absorption<br>excess vitamin D causes hypercalcemia |
| **Mild or moderate hypercalcemia** | Stop **thiazides and lithium**, ensure hydration, mobilize | Avoid high-dose vitamin D and high calcium intake **without eliminating dietary calcium completely** (over-restriction raises PTH)<br>**no treatment for FHH** |
| **Severe hypercalcemia** | **IV isotonic saline** + **SC calcitonin (24 to 48 hr)** + **IV zoledronic acid (works in 3 to 4 days)** | **Prednisone 20 to 40 mg/day** for granulomatous disease<br>**low-calcium dialysis** as last resort |

*Further reading:* [[Endo/Other/Study Material/Concepts/Osteoporosis and Paget Disease Drug Therapy|Osteoporosis and Paget Disease Drug Therapy]] · [[Endo/Other/Study Material/Concepts/Bone Remodeling and PTH Timing|Bone Remodeling and PTH Timing]] · [[Endo/Other/Study Material/Concepts/Vitamin D Synthesis and Activation|Vitamin D Synthesis and Activation]] · [[Endo/Other/Study Material/Concepts/PTH Calcitriol and Calcitonin Actions|PTH Calcitriol and Calcitonin Actions]] · [[Endo/Other/Study Material/Concepts/Hypocalcemia Causes and Management|Hypocalcemia Causes and Management]] · [[Endo/Other/Study Material/Concepts/Hypercalcemia Mechanisms|Hypercalcemia Mechanisms]] · [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes.md|E14 lecture note]] · [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes.md|E16 lecture note]] · [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes.md|E19 lecture note]] · [[Endo/Lecture/E23 Mineral Metabolism Disorders - Clinical Case Study - Detailed Notes|E23 detailed note]]

## 5. Corticosteroids and medical therapy of hypercortisolism

*Choosing a steroid balances glucocorticoid against mineralocorticoid activity, while hypercortisolism and adrenal tumor drugs target steroidogenic enzymes, hormone receptors, or adrenergic tone*

### Adrenal exam checkpoints

<!-- exam-guidance:E24:emphasized:start -->
- **Explicitly emphasized** — **Be familiar with the synthetic corticosteroids and their relative activities** <!-- emphasis-id:E24-EMPH-11 -->
    - Source · [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes.md|E24 lecture note]] · Tran 1 p. 13, RLS p. 38
<!-- exam-guidance:E24:emphasized:end -->
<!-- exam-guidance:E27:emphasized:start -->
- **Explicitly emphasized** — **Cortisol and prednisone can have mineralocorticoid activity, so steroid choice must consider both receptor effects** <!-- emphasis-id:E27-EMPH-01 -->
    - Source · [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes.md|E27 lecture note]] · transcript pp. 1–2
- **Explicitly emphasized** — **In 21-hydroxylase deficiency, glucocorticoid treatment must suppress ACTH to limit androgen shunting as well as replace cortisol** <!-- emphasis-id:E27-EMPH-02 -->
    - Source · [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes.md|E27 lecture note]] · transcript p. 7
- **Explicitly emphasized** — **Cortisol-lowering surgery and drugs can precipitate adrenal insufficiency, motivating corticosteroid add-back or block-and-replace therapy** <!-- emphasis-id:E27-EMPH-03 -->
    - Source · [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes.md|E27 lecture note]] · transcript p. 9, RLS pp. 21, 27
<!-- exam-guidance:E27:emphasized:end -->

### Synthetic corticosteroids and adrenal replacement

| Steroid | Relative glucocorticoid activity | Relative mineralocorticoid activity | Primary clinical niche |
|---|---|---|---|
| **Hydrocortisone** | 1 | 1 | **Primary adrenal insufficiency** (with fludrocortisone) and **children with CAH** |
| **Prednisone** (and **prednisolone**) | 4 (E24) / ~4× (EX.8) | <0.1 (E24) / moderate (EX.8) | Anti-inflammatory therapy and **adults with CAH** (prednisolone) |
| **Methylprednisolone** | 5 | <0.1 | Anti-inflammatory pulse or maintenance therapy |
| **Dexamethasone** | **30** (E24) / **~25×** (EX.8) | <0.1 (negligible) | High-potency anti-inflammatory without fluid retention and **Cushing suppression testing** |
| **Fludrocortisone** | 10 | **500** (E24) | **Mineralocorticoid replacement** in primary adrenal insufficiency and salt-wasting CAH |

- **Replacement and CAH strategy**
    - **Primary adrenal insufficiency** requires **hydrocortisone plus fludrocortisone** (and **stress-dose steroids** after adrenal surgery or during illness)
    - **CAH** uses **hydrocortisone in children** and **prednisolone in adults** (with fludrocortisone and DHEA as needed, plus spironolactone for androgen blockade) to **replace cortisol and suppress ACTH**, restoring feedback and curbing androgen shunting
- **Chronic steroid effects and withdrawal**
    - Cause **neutrophil demargination** (raising circulating WBCs), **fasciculata and reticularis atrophy**, and **iatrogenic Cushing syndrome** (treated by lowering the dose)
    - **Abrupt cessation** suppresses CRH/ACTH and precipitates **secondary adrenal insufficiency with aldosterone preserved**

![[Endo/Other/Media/E24 - Physiology of the Adrenal Glands/Synthetic Corticosteroid Relative Potency Table full slide - Diagram.webp|640]]

*Lecture Slides, E24 · Relative glucocorticoid and mineralocorticoid potencies of synthetic corticosteroids, RLS p. 38*

### Hypercortisolism, mineralocorticoid, and adrenal tumor drugs

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    CH["Cholesterol"] --> P["17α-OH step<br/><b>Ketoconazole</b> blocks"] --> D["11-deoxycortisol"] --> C["11β-OH step<br/><b>Metyrapone</b> / <b>IV Etomidate</b>"] --> CO["Cortisol"] --> GR["Glucocorticoid receptor<br/><b>Mifepristone</b> blocks"]
    AN["Angiotensin II<br/><b>ACEi / ARB</b> lower"] --> AL["Aldosterone"] --> MR["Mineralocorticoid receptor<br/><b>Spironolactone / Eplerenone</b>"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef drug fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    class CH,D,CO,AL proc
    class P,C,GR,AN,MR drug
```

*Schematic · enzyme, receptor, and RAAS blockade points across adrenal steroid pharmacology*

| Drug | Target and mechanism | Primary clinical role | Distinctive caveats and adverse effects |
|---|---|---|---|
| **[[Endo/Other/Study Material/Drugs/Ketoconazole\|Ketoconazole]]** | Inhibits **CYP17α hydroxylase and C17–20 lyase** (plus other P450 steps at high dose) | Medical cortisol lowering in Cushing syndrome (and rare palliative option) | Slow onset over weeks<br>relatively spares aldosterone<br>causes **hepatotoxicity** and antiandrogenic **gynecomastia** |
| **[[Endo/Other/Study Material/Drugs/Metyrapone\|Metyrapone]]** | Selective **11β-hydroxylase** inhibitor | Rapid cortisol lowering in Cushing syndrome and **HPA-axis testing** | Rapid onset<br>causes **androgen shunting** and **hypertension** (mineralocorticoid precursors)<br>usable in pregnancy |
| **[[Endo/Other/Study Material/Drugs/Etomidate\|Etomidate]]** | IV **11β-hydroxylase** inhibitor at subhypnotic dose | **Emergency IV cortisol suppression** | Off-label, short-term only<br>can cause **drug-induced adrenal insufficiency** |
| **[[Endo/Other/Study Material/Drugs/Endo - Mifepristone\|Mifepristone]]** | Competitive **glucocorticoid receptor antagonist** | **Cushing-related hyperglycemia** (especially inoperable disease) | **Cortisol stays high** (loss of negative feedback)<br>progesterone-receptor antagonism requires **excluding pregnancy** |
| **Mitotane** | **Adrenolytic** DDT derivative | **Adrenocortical carcinoma** | Destroys adrenocortical cells |
| **Spironolactone and eplerenone** | Competitive **aldosterone receptor antagonists** (K⁺-sparing diuretics) | **Hyperplastic primary aldosteronism** and **CHF**<br>spironolactone also blocks androgens | Cause **hyperkalemia and metabolic acidosis** (unlike ACEi/ARBs)<br>leave eosinophilic **spironolactone bodies** in adenomas |
| **ACE inhibitors and ARBs** | Inhibit ACE or block AT1 receptor | Reduce **angiotensin II drive** on aldosterone | Complement MR antagonists upstream |
| **Phenoxybenzamine** | Non-competitive **α-adrenergic blocker** | Preoperative **pheochromocytoma** | **MUST precede a β-blocker** to avoid unopposed α vasoconstriction |
| **Aromatase inhibitors** (exemestane, anastrozole, letrozole) | Block peripheral **androgen-to-estrogen** conversion | Postmenopausal **HR+ breast cancer** | Block conversion from adrenal androgen precursors |

- **Block-and-replace therapy** pairs full steroidogenesis blockade with titrated glucocorticoid add-back to prevent adrenal insufficiency after surgery or cortisol-lowering drugs
- **Pheochromocytoma adjuncts** also include **clonidine** (for the suppression test) and **cyclophosphamide plus vincristine** (for unresectable disease)

*Further reading:* [[Endo/Other/Study Material/Concepts/Adrenal Steroidogenesis and CAH Patterns|Adrenal Steroidogenesis and CAH Patterns]] · [[Endo/Other/Study Material/Concepts/Adrenal Excess and Insufficiency Patterns|Adrenal Excess and Insufficiency Patterns]] · [[Endo/Other/Study Material/Drugs/Ketoconazole|Ketoconazole]] · [[Endo/Other/Study Material/Drugs/Metyrapone|Metyrapone]] · [[Endo/Other/Study Material/Drugs/Etomidate|Etomidate]] · [[Endo/Other/Study Material/Drugs/Endo - Mifepristone|Endo - Mifepristone]] · [[Endo/Study Material/Drugs/Drug Comparator|Drug Comparator]] · [[Endo/Study Material/Drugs/Hormone Comparator|Hormone Comparator]] · [[EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes|Detailed EX.8 note]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes.md|E24 lecture note]] · [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes|Detailed E25 note]] · [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes.md|E27 lecture note]]

## 6. Anti-obesity pharmacotherapy

*Central hypothalamic appetite circuits, gut lipase, and engineered incretin analogs converge here to overcome metabolic adaptation and produce sustained weight reduction*

### Obesity exam checkpoint

<!-- exam-guidance:E22:emphasized:start -->
- **Explicitly emphasized** — **The GLP-1 drugs, shown in red on the FDA-approved list, are the class to notice, because GLP-1 was first used for diabetes and its 2-minute half-life had to be lengthened** <!-- emphasis-id:E22-EMPH-01 -->
    - Source · [[Endo/Lecture/E22 Body Weight Control - Detailed Notes.md|E22 lecture note]] · RLS p. 6, Lecture Slides p. 4, Tran pp. 2–3
<!-- exam-guidance:E22:emphasized:end -->

### Mechanisms, efficacy, and contraindications

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    OR["<b>Orlistat</b><br/>pancreatic lipase"] --> OR2["Blocks fat digestion<br/>oily stool, low ADEK"]
    NB["<b>Naltrexone / bupropion</b><br/>sustains POMC α-MSH"] --> NB2["Avoid in uncontrolled HTN<br/>and chronic opioid use"]
    PT["<b>Phentermine / topiramate</b><br/>NE, GABA, carbonic anhydrase"] --> PT2["Cleft lip and palate risk<br/>sympathomimetics 3-mo limit"]
    IN["<b>GLP-1 and GIP/GLP-1</b><br/>Liraglutide, Semaglutide, Tirzepatide"] --> IN2["Slows gastric emptying, satiety<br/>6.1% to 18% placebo-subtracted loss"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class OR,NB,PT,IN proc
    class OR2,NB2,PT2,IN2 out
```

*Schematic · peripheral and central mechanisms across anti-obesity drug classes*

| Agent | Mechanism and class | Placebo-subtracted weight loss | Key cautions and status |
|---|---|---|---|
| **Sympathomimetics** (e.g., phentermine alone) | Raise norepinephrine | Short-term appetite suppression | Approved for **3 months** only |
| **Orlistat** | **Pancreatic lipase inhibitor** | ~4% (E21) | Steatorrhea and **fat-soluble vitamin loss** |
| **Naltrexone / bupropion** | Sustains **α-MSH release** from POMC neurons (blocks μ-opioid brake) | ~6.3% (E21) | Avoid in **uncontrolled hypertension** and **chronic opioid use** |
| **Phentermine / topiramate** | Norepinephrine + **GABA and carbonic anhydrase** effects | ~9% (E21) | **Cleft lip and palate** teratogenicity risk |
| **Liraglutide** | **GLP-1 receptor agonist** | **~6.1%** | GI upset, pancreatitis, thyroid C-cell warning |
| **[[Endo/Other/Study Material/Drugs/Semaglutide\|Semaglutide]]** | **GLP-1 receptor agonist** (lengthened from 2-min native half-life for weekly SC or daily oral) | **~13%** | GI upset, pancreatitis, thyroid C-cell warning<br>also improves CV outcomes and MASH |
| **[[Endo/Other/Study Material/Drugs/Tirzepatide\|Tirzepatide]]** | **Dual GIP and GLP-1 receptor agonist** | **~18%** | Enhanced hypothalamic appetite suppression<br>GI upset on escalation, sleep apnea indication |
| **Setmelanotide** | **MC4R agonist** | Monogenic genetic obesity | Main side effect is **hyperpigmentation** via α-MSH/melanocyte activation (see Section 9 for E9 exam scope) |
| **Orforglipron and retatrutide** | **Orforglipron** oral nonpeptide GLP-1 agonist<br>**retatrutide** pipeline triple agonist | Pipeline / emerging agents | Extend oral and multi-receptor incretin options |

- **Native GLP-1 has a 2-minute half-life**, so chemical extension enables weekly injection or daily oral dosing and much stronger adherence while **reducing appetite, slowing gastric emptying, raising glucose-dependent insulin, and suppressing glucagon**

![[Endo/Other/Media/E21 - Obesity Medicine/Orlistat Pancreatic Lipase Inhibition - Diagram.webp|520]]

*Lecture Slides, E21 · Orlistat inhibiting pancreatic lipase to block triglyceride absorption, RLS p. 37*

![[Endo/Other/Media/E21 - Obesity Medicine/Naltrexone Bupropion Action on POMC Neurons - Diagram.webp|480]]

*Lecture Slides, E21 · Naltrexone and bupropion sustaining POMC neuron α-MSH signaling, RLS p. 38*

![[Endo/Other/Media/E22 - Body Weight Control/GLP-1 Receptor Signaling Brain and Periphery - Diagram.webp|480]]

*Lecture Slides, E22 · Central and peripheral GLP-1 receptor signaling regulating weight and glucose, RLS p. 47*

![[Endo/Other/Media/E21 - Obesity Medicine/Expected Weight Loss by Obesity Treatment Chart - Diagram.webp|620]]

*Lecture Slides, E21 · Expected total weight loss across lifestyle, pharmacologic, and bariatric obesity therapies, RLS p. 48*

*Further reading:* [[Endo/Other/Study Material/Concepts/Anti-Obesity Medication Mechanisms and Efficacy|Anti-Obesity Medication Mechanisms and Efficacy]] · [[Endo/Other/Study Material/Concepts/POMC Derivatives and Melanocortin Signaling|POMC and MC4R concept]] · [[Endo/Other/Study Material/Drugs/Semaglutide|Semaglutide]] · [[Endo/Other/Study Material/Drugs/Tirzepatide|Tirzepatide]] · [[Endo/Study Material/Drugs/Hormone Comparator|Hormone Comparator]] · [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes|Detailed EX.4 note]] · [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes|Detailed E21 note]] · [[Endo/Lecture/E22 Body Weight Control - Detailed Notes.md|E22 lecture note]]

## 7. Insulin, oral and injectable antihyperglycemics, and immune modulation

*Incretin biology carries directly into diabetes care, where type 1 disease relies on immune delay and insulin replacement while type 2 care prioritizes cardiovascular, heart failure, kidney, and weight outcomes*

### Diabetes exam checkpoints

<!-- exam-guidance:E29:emphasized:start -->
- **Explicitly emphasized** — **Be aware of teplizumab (Tzield), the anti-CD3 monoclonal antibody that slows T-cell-mediated pancreatic beta-cell destruction and delays progression to Stage 3 type 1 diabetes mellitus** <!-- emphasis-id:E29-EMPH-01 -->
    - Source · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · Transcript Part 1 p. 2, RLS p. 5, Lecture Slides p. 5
- **Explicitly testable** — **Identify for testing purposes which insulins belong to each duration-of-action category, particularly rapid-acting analogs (lispro, aspart, glulisine), short-acting regular insulin, and long-acting basal insulins (especially glargine and degludec)** <!-- emphasis-id:E29-EMPH-02 -->
    - Source · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · Transcript Part 1 p. 5, RLS p. 11, Lecture Slides p. 11
- **Explicitly emphasized** — **Recognize metformin as the standard first-line oral drug for type 2 DM because it is euglycemic, is weight neutral or promotes weight loss, and reduces cardiovascular and diabetic vascular risk including a nearly 40% reduction in myocardial infarction in UKPDS** <!-- emphasis-id:E29-EMPH-04 -->
    - Source · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · Transcript Part 1 pp. 11–13, RLS pp. 23–25, Lecture Slides pp. 23–25
- **Explicitly emphasized** — **Recognize drug class naming stems and key representative agents, specifically `-tide` for incretin peptide analogs (especially exenatide, semaglutide, and tirzepatide), `-gliptin` for oral DPP-4 inhibitors, `gl-` for second-generation sulfonylureas (glyburide, glipizide, glimepiride), `-glinide` for non-sulfonylurea secretagogues (repaglinide, nateglinide), and `-gliflozin` for SGLT2 inhibitors** <!-- emphasis-id:E29-EMPH-05 -->
    - Source · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · Transcript Part 1 pp. 14–16, Transcript Part 2 pp. 1, 3, RLS pp. 28–32, 37, Lecture Slides pp. 28–32, 37
- **Explicitly emphasized** — **Distinguish incretin peptide agonists (which produce weight loss and cardiovascular benefit) from oral DPP-4 inhibitors (which are weight neutral with less efficacy)** <!-- emphasis-id:E29-EMPH-06 -->
    - Source · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · Transcript Part 1 p. 16, RLS p. 30, Lecture Slides p. 30
- **Explicitly emphasized** — **Identify antidiabetic agents that reduce cardiovascular morbidity and mortality in type 2 DM (metformin, GLP-1 analogs, SGLT2 inhibitors, and bromocriptine with clinical skepticism), and recognize that SGLT2 inhibitors carry serious risks of ketoacidosis and Fournier's gangrene despite heart failure and cardiovascular benefits** <!-- emphasis-id:E29-EMPH-07 -->
    - Source · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · Transcript Part 1 p. 15, Transcript Part 2 pp. 4–6, RLS pp. 2, 25, 29, 38–40, 42, 44, 47, Lecture Slides pp. 29, 38, 42, 44, 47
<!-- exam-guidance:E29:emphasized:end -->
<!-- exam-guidance:E9:emphasized:start -->
- **Explicitly emphasized** — **Know the long-acting 24-hour insulins glargine (Lantus) and detemir** <!-- emphasis-id:E9-EMPH-05 -->
    - Source · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · Transcript p. 9, Lecture Slides p. 7, video transcript 00:54:04–00:54:22
- **Explicitly emphasized** — **Go through the pharmacology of the incretins before exams, since GLP-1 and GIP modify the glucose response of the beta cell** <!-- emphasis-id:E9-EMPH-16 -->
    - Source · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · Transcript p. 8, Lecture Slides p. 6, video transcript 00:47:25–00:48:40
<!-- exam-guidance:E9:emphasized:end -->
<!-- exam-guidance:E31:emphasized:start -->
- **Explicitly emphasized** — **Incretin agonists and SGLT2 inhibitors have important benefits beyond lowering glucose** <!-- emphasis-id:E31-EMPH-09 -->
    - Source · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran pp. 16–17, RLS pp. 86–87
- **Explicitly emphasized** — **Choose type 2 therapy first by heart, kidney, and weight goals rather than metformin for everyone** <!-- emphasis-id:E31-EMPH-10 -->
    - Source · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran p. 17, RLS pp. 88, 98
- **Explicitly emphasized** — **Prescribe glucagon to people at risk of hypoglycemia and train their family and friends to give it** <!-- emphasis-id:E31-EMPH-12 -->
    - Source · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran p. 19, RLS p. 97
<!-- exam-guidance:E31:emphasized:end -->
<!-- exam-guidance:E32:emphasized:start -->
- **Explicitly emphasized** — **Statins and cholesterol control are critical because diabetes accelerates atherogenesis** <!-- emphasis-id:E32-EMPH-09 -->
    - Source · [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes.md|E32 lecture note]] · Tran p. 15, RLS p. 26
<!-- exam-guidance:E32:emphasized:end -->

### Type 1 disease modification, insulin categories, and amylin

- **[[Endo/Other/Study Material/Drugs/Teplizumab|Teplizumab]]** (anti-CD3 mAb, age 8 and older with Stage 2 T1D, 14 daily infusions) slows autoimmune beta-cell destruction and **delayed Stage 3 progression from 24 to 48 months**
- **[[Endo/Other/Study Material/Drugs/Insulin|Insulin]]** activates **tyrosine kinase insulin receptors** and **PI3K/Akt** signaling to drive GLUT4 uptake, inhibit α-cell glucagon, stimulate δ-cell somatostatin, and shift K⁺ intracellularly
    - **Hypoglycemia** is rescued with oral/IV glucose or **IM/intranasal glucagon** (prescribe glucagon and train family and friends)
    - **Rotate injection sites** to prevent **lipohypertrophy**
    - **Pumps** infuse only rapid/short-acting insulin (no basal depot)
- **[[Endo/Other/Study Material/Drugs/Pramlintide|Pramlintide]]** (amylin analog) is injected subcutaneously before meals to slow gastric emptying, suppress glucagon, and induce satiety (adds hypoglycemia risk with insulin)

| Insulin category | Specific agents | Clinical role and kinetics |
|---|---|---|
| **Rapid-acting analogs** | **Lispro, aspart, glulisine** | Mealtime bolus right before eating (5–15 min onset, 1 hr peak, 3–5 hr duration) |
| **Short-acting** | **Regular insulin** | **IV infusion for DKA**, hypovolemic crises, and **severe hyperkalemia (with glucose)** (30 min onset, 2–3 hr peak, 5–10 hr duration) |
| **Intermediate-acting** | NPH, NPL, NPA | Protamine-complexed intermediate coverage (less emphasis than rapid or basal analogs) |
| **Long-acting peakless basal** | **Glargine (Lantus), degludec, detemir** | Once-daily peakless basal coverage (glargine and degludec >24 hr<br>paired with lispro at discharge after DKA) |

![[Endo/Other/Media/E29 - Medical Treatment of Diabetes/Teplizumab Delay of Stage 3 T1D - Diagram.webp|600]]

*Lecture Slides, E29 · Teplizumab Kaplan-Meier delay of Stage 3 type 1 diabetes onset, RLS p. 5*

![[Endo/Other/Media/E35 - General Management of Diabetes and Diabetic Ketoacidosis/Insulin Preparation Time-Action Curves - Diagram.webp|640]]

*Lecture Slides, E35 · Time-action curves separating rapid, regular, intermediate, and peakless basal insulins, RLS p. 9*

![[Endo/Other/Media/E29 - Medical Treatment of Diabetes/Insulin Regimens Basal Bolus and Pump - Diagram.webp|640]]

*Lecture Slides, E29 · Basal-bolus, twice-daily mixed, and programmable insulin pump regimens, RLS p. 14*

### Non-insulin antihyperglycemic classes compared

| Class (stem) and linked agents | Mechanism of action | Weight and CV/renal effects | Signature cautions and traps |
|---|---|---|---|
| **Biguanide**<br>[[Endo/Other/Study Material/Drugs/Metformin\|Metformin]] | Increases insulin sensitivity and decreases hepatic glucose production | **Euglycemic**, weight neutral/loss<br>**UKPDS 39% MI reduction**<br>also for selected high-risk prediabetes | **Contraindicated below eGFR 30** for **lactic acidosis** (stop/avoid new starts at 30–44)<br>GI upset |
| **GLP-1 and dual GIP/GLP-1 agonists** (`-tide`)<br>[[Endo/Other/Study Material/Drugs/Exenatide\|Exenatide]], [[Endo/Other/Study Material/Drugs/Semaglutide\|Semaglutide]], [[Endo/Other/Study Material/Drugs/Tirzepatide\|Tirzepatide]] | Glucose-dependent insulin release, glucagon suppression, slow gastric emptying, satiety<br>require functional beta cells (unhelpful in T1D) | **Weight loss** (~11% semaglutide)<br>**CV and kidney benefit**<br>semaglutide MASH<br>tirzepatide sleep apnea | **Pancreatitis** and **thyroid C-cell tumor boxed warning** (avoid in MTC/MEN2)<br>GI upset |
| **DPP-4 inhibitors** (`-gliptin`)<br>[[Endo/Other/Study Material/Drugs/Sitagliptin\|Sitagliptin]], saxagliptin, linagliptin, alogliptin | Inhibit DPP-4 to prolong endogenous incretins | **Weight neutral** with **lower efficacy** than peptide agonists | **Linagliptin needs no renal dose adjustment** |
| **SGLT2 inhibitors** (`-gliflozin`)<br>[[Endo/Other/Study Material/Drugs/Canagliflozin\|Canagliflozin]], [[Endo/Other/Study Material/Drugs/Dapagliflozin\|Dapagliflozin]], [[Endo/Other/Study Material/Drugs/Empagliflozin\|Empagliflozin]] | Block proximal tubule/collecting-tubule SGLT2 reabsorption<br>drop **glycosuria threshold from ~180 to ~90 mg/dL** | **CV, heart failure, and renal protection**<br>**[[Endo/Other/Study Material/Drugs/Dapagliflozin\|Dapagliflozin]]** approved for **non-diabetic HF** | Genital fungal infections, **Fournier's gangrene**, **euglycemic DKA / ketoacidosis**, amputation |
| **2nd-gen sulfonylureas** (`gl-`) and **glinides** (`-glinide`)<br>[[Endo/Other/Study Material/Drugs/Glyburide\|Glyburide]], glipizide, glimepiride, repaglinide, nateglinide | Close **KATP channels** -> Ca²⁺ influx -> insulin release (need stored beta-cell insulin, unhelpful in T1D) | Weight gain (SUs)<br>no CV protection | **Severe prolonged hypoglycemia** (masked by **propranolol**)<br>**octreotide** treats severe SU overdose<br>not preferred in E35 |
| **Thiazolidinediones**<br>[[Endo/Other/Study Material/Drugs/Pioglitazone\|Pioglitazone]], rosiglitazone | Nuclear **PPARγ** agonists (**slow onset over weeks to months**) | Shift **visceral to subcutaneous fat**<br>MASH option | **Heart failure**, **fractures**, **bladder cancer (pioglitazone)**<br>**CYP2C8** interactions (**gemfibrozil** raises, **rifampin** lowers)<br>not preferred in E35 |
| **α-Glucosidase inhibitors**<br>[[Endo/Other/Study Material/Drugs/Acarbose\|Acarbose]], miglitol | Delay intestinal starch breakdown | Lower postprandial glucose | **Flatulence and diarrhea** |
| **Bile acid binder and D2 agonist**<br>Colesevelam, [[Endo/Other/Study Material/Drugs/Bromocriptine\|Bromocriptine]] | Bile acid sequestrant<br>morning rapid-release D2 agonist (CYCLOSET) | Colesevelam mildly lowers glucose and LDL<br>bromocriptine reported **55% MACE drop** | Bromocriptine carries **clinical skepticism** despite MACE claim |

![[Endo/Other/Media/E35 - General Management of Diabetes and Diabetic Ketoacidosis/Metformin Dosing by eGFR and Lactic Acidosis - Diagram.webp|640]]

*Lecture Slides, E35 · Metformin renal dosing thresholds by eGFR and lactic acidosis warning, RLS p. 16*

![[Endo/Other/Media/E29 - Medical Treatment of Diabetes/Metformin UKPDS Cardiovascular Risk Reduction - Diagram.webp|540]]

*Lecture Slides, E29 · UKPDS cardiovascular and 39% myocardial infarction risk reduction with metformin, RLS p. 25*

![[Endo/Other/Media/E29 - Medical Treatment of Diabetes/Incretin Actions and DPP-4 Inhibition - Diagram.webp|600]]

*Lecture Slides, E29 · Incretin receptor actions versus oral DPP-4 enzyme inhibition, RLS p. 28*

![[Endo/Other/Media/E29 - Medical Treatment of Diabetes/SGLT2 Inhibitors Mechanism in the Nephron - Diagram.webp|560]]

*Lecture Slides, E29 · SGLT2 blockade lowering the renal threshold for glycosuria in the proximal tubule, RLS p. 37*

![[Endo/Other/Media/E29 - Medical Treatment of Diabetes/Empagliflozin Cardiovascular Outcomes Kaplan-Meier - Diagram.webp|600]]

*Lecture Slides, E29 · EMPA-REG OUTCOME cardiovascular and heart failure mortality curves for empagliflozin, RLS p. 39*

![[Endo/Other/Media/E29 - Medical Treatment of Diabetes/Canagliflozin CANVAS Hazard Ratios - Diagram.webp|600]]

*Lecture Slides, E29 · Integrated CANVAS Program cardiovascular and renal hazard ratios for canagliflozin, RLS p. 40*

![[Endo/Other/Media/E29 - Medical Treatment of Diabetes/Pioglitazone PPAR Mechanism - Diagram.webp|480]]

*Lecture Slides, E29 · Pioglitazone activation of nuclear PPARγ and RXR-α heterodimers, RLS p. 35*

![[Endo/Other/Media/E29 - Medical Treatment of Diabetes/Effect of Thiazolidinediones on Fat Topography - CT.webp|540]]

*Lecture Slides, E29 · Visceral-to-subcutaneous fat redistribution after 16 weeks of pioglitazone, Medscape, RLS p. 36*

![[Endo/Other/Media/E29 - Medical Treatment of Diabetes/Bromocriptine full slide - Diagram.webp|600]]

*Lecture Slides, E29 · Rapid-release bromocriptine MACE trial and clinical skepticism, RLS p. 42*

### Goal-first selection and cardiorenal adjuncts

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    G{"<b>Primary T2DM goal?</b>"}
    G -- "ASCVD or CV risk" --> CV["<b>GLP-1 agonist or SGLT2i</b><br/>plus metformin, statin, aspirin review"]
    G -- "Heart failure" --> HF["<b>SGLT2 inhibitor</b><br/>avoid pioglitazone"]
    G -- "Chronic kidney disease" --> CK["<b>SGLT2i or GLP-1 agonist</b><br/>on ACEi (or ARB if cough) + finerenone"]
    G -- "Weight reduction" --> WT["<b>Semaglutide or tirzepatide</b>"]
    G -- "MASH" --> MA["<b>GLP-1 / dual agonist</b><br/>or pioglitazone"]
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class G dec
    class CV,HF,CK,WT,MA out
```

*Schematic · goal-first antihyperglycemic and cardiorenal risk selection in type 2 diabetes*

- **Mild type 2 diabetes** starts with low-fat diet, aerobic exercise, weight loss, and **statins** for LDL/CV risk before metformin or later insulin
- **Vascular, renal, and symptomatic co-therapies**
    - **Ramipril (ACE inhibitor)** switched to **losartan (ARB)** when cough occurs preserves renal protection
    - **Finerenone** further slows albuminuria and kidney progression alongside SGLT2 inhibitors and GLP-1 agonists
    - **Aspirin** addresses platelet atherogenic risk and **gabapentin** relieves neuropathic symptoms without repairing nerve injury

![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Type 2 Diabetes Glucose-Lowering Medications - Algorithm.webp|640]]

*Lecture Slides, E31 · Goal-based glucose-lowering medication selection in type 2 diabetes, RLS p. 88*

![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/Incretin Agonist Non-Glycemic Indications Table - Diagram.webp|560]]

*Lecture Slides, E31 · FDA-approved non-glycemic indications of incretin agonists, RLS p. 86*

![[Endo/Other/Media/E31 - Diabetes from a Clinician's Perspective/SGLT2 Inhibitor Non-Glycemic Indications Table - Diagram.webp|560]]

*Lecture Slides, E31 · FDA-approved non-glycemic indications of SGLT2 inhibitors, RLS p. 87*

*Further reading:* [[Endo/Other/Study Material/Concepts/Oral Antihyperglycemic Drug Mechanisms|Oral Antihyperglycemic Drug Mechanisms]] · [[Endo/Study Material/Conditions/Comparator/Diabetes Mellitus|Diabetes Mellitus Condition Comparator]] · [[Endo/Other/Study Material/Drugs/Teplizumab|Teplizumab]] · [[Endo/Other/Study Material/Drugs/Insulin|Insulin]] · [[Endo/Other/Study Material/Drugs/Pramlintide|Pramlintide]] · [[Endo/Other/Study Material/Drugs/Metformin|Metformin]] · [[Endo/Other/Study Material/Drugs/Exenatide|Exenatide]] · [[Endo/Other/Study Material/Drugs/Semaglutide|Semaglutide]] · [[Endo/Other/Study Material/Drugs/Tirzepatide|Tirzepatide]] · [[Endo/Other/Study Material/Drugs/Sitagliptin|Sitagliptin]] · [[Endo/Other/Study Material/Drugs/Canagliflozin|Canagliflozin]] · [[Endo/Other/Study Material/Drugs/Dapagliflozin|Dapagliflozin]] · [[Endo/Other/Study Material/Drugs/Empagliflozin|Empagliflozin]] · [[Endo/Other/Study Material/Drugs/Glyburide|Glyburide]] · [[Endo/Other/Study Material/Drugs/Pioglitazone|Pioglitazone]] · [[Endo/Other/Study Material/Drugs/Acarbose|Acarbose]] · [[Endo/Other/Study Material/Drugs/Bromocriptine|Bromocriptine]] · [[Endo/Study Material/Drugs/Drug Comparator|Drug Comparator]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes.md|E32 lecture note]] · [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|Detailed E35 teaching]] · [[Endo/Lecture/EX RXBricks/EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes|Detailed EX.11 note]]

## 8. Drug and supplement interference on endocrine axes and tests

*Beyond intended endocrine therapies, everyday medications and supplements distort hormone synthesis, transport proteins, receptor signaling, feedback loops, and immunoassays*

### Mechanisms and diagnostic rules

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    D1["<b>1 Direct gland injury</b><br/>Lithium, amiodarone"] --> X["<b>Misleading labs or</b><br/><b>iatrogenic axis disease</b>"]
    D2["<b>2 Receptor interactions</b><br/>D2 blockers, propranolol"] --> X
    D3["<b>3 Transport shifts</b><br/>Estrogen vs steroids on TBG"] --> X
    D4["<b>4 Feedback suppression</b><br/>Chronic corticosteroids on HPA"] --> X
    D5["<b>5 Assay artifact</b><br/>High-dose biotin"] --> X
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef warn fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    class D1,D2,D3,D4,D5 proc
    class X warn
```

*Schematic · five pathways by which non-endocrine medications and supplements confound endocrine assessment*

- **Always combine medication history, timing, dose relationships, and hormone patterns** rather than interpreting labs or symptoms alone

### Summary of interfering drugs and supplements

| Medication or supplement | Endocrine disturbance or artifact | Mechanism and clinical action |
|---|---|---|
| **High-dose biotin** | False abnormal thyroid assays | Interferes with **streptavidin-biotin immunoassays**<br>**stop and retest in 2 to 3 days** |
| **Lithium** | **Hypothyroidism and goiter** (plus hypercalcemia and AVP resistance) | Impairs **iodine uptake, iodine organification, and thyroglobulin processing**<br>also raises CaSR threshold |
| **Amiodarone** | **Thyrotoxicosis** (or hypothyroidism) and altered T4 dosing | Cellular toxicity and **inflammatory thyroiditis**<br>also **blocks T4 to T3 conversion** |
| **Chronic corticosteroids** (e.g., for RA) | **Secondary HPA suppression** (low ACTH, low morning cortisol) | Negative feedback on CRH/ACTH<br>**give stress-dose coverage** for illness/procedures and **taper gradually** |
| **Dopamine D2 antagonists** | **Hyperprolactinemia** | **Metoclopramide (Reglan), first-generation antipsychotics, risperidone, paliperidone** remove tonic D2 inhibition |
| **Estrogens, OCPs, glucocorticoids, testosterone** | Altered total T4 with **normal free T4** (if axis intact) | Estrogens **raise TBG**, while glucocorticoids and testosterone **lower TBG**<br>adjust levothyroxine if hypothyroid |
| **Aluminum antacids and carbamazepine** | Reduced oral **levothyroxine** efficacy | Aluminum impairs gut absorption<br>carbamazepine speeds hepatic clearance |
| **Potassium perchlorate, phenobarbital, interferon** | **Goiter or hypothyroidism** | Inhibit iodide trapping or increase hormone clearance/autoimmunity |
| **SSRIs, antipsychotics, carbamazepine, cyclophosphamide, vincristine, NSAIDs** | **SIADH** (hyponatremia) | Promote non-osmotic AVP secretion or action |
| **Propranolol** (non-selective β-blocker) | **Masks hypoglycemia** on sulfonylureas | Blunts adrenergic tachycardia and tremor warnings<br>also causes hyperkalemia/unopposed α vasoconstriction if given before α-blockade in pheochromocytoma |
| **Thiazides** | **Hypercalcemia** | Increase renal calcium reabsorption (stop in mild/moderate hypercalcemia) |

![[Endo/Other/Media/E11 - Pituitary Diseases/Medications That Cause Hyperprolactinemia - Diagram.webp|460]]

*Lecture Slides, E11 · Medication classes causing hyperprolactinemia by mechanism and elevation frequency, RLS p. 26*

![[Endo/Other/Media/E15 - Treatment of Thyroid Disorders/Factors That Alter Binding of Thyroxine to TBG Table - Diagram.webp|480]]

*Lecture Slides, E15 · Drugs increasing or decreasing thyroxine-binding globulin*

*Further reading:* [[Endo/Other/Study Material/Concepts/Drug Effects on Endocrine Axes and Tests|Drug effects concept]] · [[EX.10 Unintended Effects of Medications and Supplements on Endocrine System Function and Laboratory Results - Detailed Notes|Detailed EX.10 note]] · [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes|Detailed EX.5 note]] · [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes|Detailed E10 note]] · [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes|Detailed E12 note]] · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes.md|E15 lecture note]] · [[Endo/Lecture/E34 Endocrine Mystery Illness Exercise - Detailed Notes.md|E34 lecture note]]

## 9. Scope boundaries

*Items the lecturers excluded from memorization, deferred as background context, or narrowed across review sessions are organized here by endocrine domain*

### Hypothalamic and pituitary boundaries

<!-- exam-guidance:E6:not-required:start -->
- **Not tested** — The cost of a vial of ACTH gelatin suspension is not tested <!-- emphasis-id:E6-EMPH-02 -->
    - Source · [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes.md|E6 lecture note]] · Transcript Part 2 p. 4
- **Not tested** — Which gonadotropin preparations are recombinant versus naturally derived, and their historical urinary sources, are not tested <!-- emphasis-id:E6-EMPH-03 -->
    - Source · [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes.md|E6 lecture note]] · Transcript Part 2 p. 6, Lecture Slides p. 18
- **Background only** — Detailed IVF protocols are not required and only the available pharmacological options need to be known <!-- emphasis-id:E6-EMPH-05 -->
    - Source · [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes.md|E6 lecture note]] · Transcript Part 2 p. 12, Lecture Slides p. 33
<!-- exam-guidance:E6:not-required:end -->

### Thyroid boundaries

<!-- exam-guidance:E9:not-required:start -->
- **Not tested** — T3 use for depression and in cardiac surgery does not need to be known <!-- emphasis-id:E9-EMPH-10 -->
    - Source · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · Transcript p. 14, video transcript 01:26:08–01:26:19
<!-- exam-guidance:E9:not-required:end -->
<!-- exam-guidance:E15:not-required:start -->
- **Do not memorize** — The TSH reference range of 0.5 to 2.5 mU/L is not to be memorized for a test, because assays and units vary between hospitals, and the aim is a physiologic TSH <!-- emphasis-id:E15-EMPH-08 -->
    - Source · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes.md|E15 lecture note]] · Transcript p. 10, Lecture Slides p. 13, RLS p. 13
- **Do not memorize** — The detailed pharmacokinetic values in the antithyroid drug table do not need to be memorized <!-- emphasis-id:E15-EMPH-09 -->
    - Source · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes.md|E15 lecture note]] · Transcript p. 12, Lecture Slides p. 17, RLS p. 17
<!-- exam-guidance:E15:not-required:end -->

### Metabolic bone boundaries

<!-- exam-guidance:E19:not-required:start -->
- **Do not memorize** — DEXA scoring thresholds such as T-scores do not need to be memorized for this examination <!-- emphasis-id:E19-EMPH-07 -->
    - Source · [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes.md|E19 lecture note]] · Transcript p. 12, Lecture Slides p. 24, RLS p. 24
<!-- exam-guidance:E19:not-required:end -->

### Obesity boundaries

<!-- exam-guidance:E9:not-required:start -->
- **Not tested** — The MC4R mutation and setmelanotide do not need to be known <!-- emphasis-id:E9-EMPH-11 -->
    - Source · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes.md|E9 lecture note]] · Transcript p. 16, video transcript 01:43:28–01:43:46
<!-- exam-guidance:E9:not-required:end -->

### Diabetes pharmacology boundaries

<!-- exam-guidance:E29:not-required:start -->
- **Not tested** — Specific insulin formulation variables including crystal size, zinc content, protamine content, and buffer composition will not be tested <!-- emphasis-id:E29-EMPH-08 -->
    - Source · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · Transcript Part 1 p. 4, RLS p. 10, Lecture Slides p. 10
- **Not tested** — The detailed molecular mechanism of metformin (indirect AMPK activation, mitochondrial complex I inhibition, guanidine interference with NAD+/FAD+ cofactors, and GI tract actions) will not be tested <!-- emphasis-id:E29-EMPH-10 -->
    - Source · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · Transcript Part 1 p. 11, RLS p. 22, Lecture Slides p. 22
- **Background/context only** — First-generation sulfonylureas such as tolbutamide are obsolete and not emphasized, and intermediate-acting insulins (NPH, NPL, NPA) receive less clinical emphasis than rapid-acting, short-acting regular, and long-acting basal insulins <!-- emphasis-id:E29-EMPH-11 -->
    - Source · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · Transcript Part 1 pp. 5, 16, RLS pp. 11, 31, Lecture Slides pp. 11, 31
- **Not tested** — The detailed 2015 American Diabetes Association combination therapy algorithm (specific dual, triple, and combination injectable grids) will not be memorized or tested <!-- emphasis-id:E29-EMPH-12 -->
    - Source · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes.md|E29 lecture note]] · Transcript Part 2 pp. 5–6, RLS p. 43, Lecture Slides p. 43
<!-- exam-guidance:E29:not-required:end -->
<!-- exam-guidance:E31:not-required:start -->
- **Understand, not memorize** — The details of the ADA drug-choice algorithm are not to be worried about <!-- emphasis-id:E31-EMPH-15 -->
    - Source · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes.md|E31 lecture note]] · Tran p. 17, RLS p. 88
<!-- exam-guidance:E31:not-required:end -->
<!-- exam-guidance:E32:not-required:start -->
- **Background/context only** — Drug mechanisms, advantages, and risks are not developed in this lecture and are left to Dr. Powers <!-- emphasis-id:E32-EMPH-13 -->
    - Source · [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes.md|E32 lecture note]] · Tran pp. 13, 15, and 16
<!-- exam-guidance:E32:not-required:end -->

*Further reading:* [[Endo/Other/Study Material/Topics/Endo - Pharmacology|running Pharmacology Topic]] · [[Endo/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]] · [[Endo/Other/Study Material/Drugs/Endo Drug Index|Drug Index]] · [[Endo/Study Material/Drugs/Drug Comparator|Drug Comparator]] · [[Endo/Study Material/Drugs/Hormone Comparator|Hormone Comparator]] · [[Endo/Endo Hub|Endo Hub]]
