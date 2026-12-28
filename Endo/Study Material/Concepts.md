---
title: Concepts
type: completed-concept
system: Endo
layer: Concepts
status: complete
source: Endo/Study Material/Concepts/
cssclasses:
  - study-guide
aliases:
  - "Endo Concepts - Completed"
---

# Concepts

*Each Concept answers one reusable question. The questions are grouped into eight domains that follow the logic of the module, and every individual Concept note stays linked as the source layer*

**Bold** marks high-yield points. Each concept keeps its question, rapid answer, comparison, equations, figures, and retrieval prompts, and its alias names stay searchable under its heading

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["<b>1. Principles</b><br/>receptors, feedback, levels"] --> B["<b>2. Pituitary</b><br/>hypothalamic control, GH, prolactin"]
    B --> C["<b>3. Water balance</b><br/>vasopressin"]
    C --> D["<b>4. Thyroid</b>"]
    D --> E["<b>5. Calcium and bone</b>"]
    E --> F["<b>6. Adrenal</b>"]
    F --> G["<b>7. Energy balance</b>"]
    G --> H["<b>8. Diabetes</b>"]
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class A,B,C,D,E,F,G,H a
```

*Schematic · the eight concept domains*


## 1. Hormone principles, receptors, feedback, and recognition

*Every later domain uses the same vocabulary of hormone class, receptor, feedback, and level of dysfunction, so the review starts with the shared principles*

```mermaid
flowchart LR
    N0["<b>Development and recognition</b><br/>2 concepts"]
    N1["<b>Hormone classes and receptors</b><br/>5 concepts"]
    N2["<b>Feedback and levels of dysfunction</b><br/>3 concepts"]
    N3["<b>Pharmacology, interference, and case reasoning</b><br/>3 concepts"]
    N0 --> N1
    N1 --> N2
    N2 --> N3
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class N0,N1,N2,N3 a
```

*Schematic · how the concepts in this domain build on one another*

| Concept | Question it answers |
|---|---|
| **Embryologic Origins of Endocrine Tissues** | Which germ layer or embryonic structure forms each endocrine tissue, and which developmental anomaly follows from each origin? |
| **Endocrine Gland Histology Recognition** | How can each endocrine gland and its cell type be identified on a histology field, and which hormone does each cell make? |
| **Hormone Classes and Receptor Signaling Pathways** | Given a hormone, which receptor does it use, how does it signal, and how fast and how long is the response? |
| **Receptor Signaling Integration Amplification and Feedback** | How does a cell turn opposing receptor inputs into one response, why does one activated receptor give a large response, and what ends the signal? |
| **Receptor Affinity Sensitivity and Spare Receptors** | When a target tissue responds less to a hormone, is the cause lower affinity, fewer receptors, or a defect downstream of the receptor, and what does each do to Kd, EC50, and the maximum response? |
| **Receptor Signaling Dysregulation and Targeted Therapy** | How do receptor mutations switch signaling off or on, and where in a pathway can a drug, antibody, or RNA tool intervene? |
| **Hormone Resistance Mechanisms** | When hormone levels are normal or high but the tissue does not respond, what receptor or signaling defect explains it? |
| **Feedback Loops and Hormone Secretion Patterns** | How is hormone output controlled and timed, and what does it mean when a loop opens or a pattern is lost? |
| **Primary Secondary and Tertiary Endocrine Disorders** | Where along the control chain does an endocrine disorder sit, and how does the gland's response compare with the signal it receives? |
| **Prohormone Processing and Surrogate Markers** | How does cleaving a prohormone inside secretory granules give a circulating fragment that reports on hormone secretion, and what does each fragment help separate? |
| **Peptide and Protein Hormone Pharmacology** | How do peptide, polypeptide, and glycoprotein hormones differ in receptor, half-life, and drug design, and which analog treats what? |
| **Drug Effects on Endocrine Axes and Tests** | How can medications and supplements unintentionally alter endocrine function or laboratory test interpretation, and how should clinicians evaluate suspected drug effects? |
| **Endocrine Case Reasoning Patterns** | How do history, hormone levels, and the response of the gland itself separate primary, secondary, and exogenous endocrine causes? |

### Embryologic Origins of Endocrine Tissues

*Which germ layer or embryonic structure forms each endocrine tissue, and which developmental anomaly follows from each origin?*

*Also searched as* Endocrine Embryology Origins · Germ Layer Origin of Endocrine Glands

#### Rapid answer

- **Anterior pituitary is oral ectoderm (Rathke's pouch) and posterior pituitary is diencephalic neuroectoderm**
- **Thyroid follicular cells and parathyroids are pharyngeal pouch endoderm, and the endocrine pancreas is distal foregut endoderm**
- **Adrenal cortex is mesoderm and adrenal medulla is neural crest**

#### Origin and anomaly map

| Tissue | Origin | Anomaly that follows |
|---|---|---|
| **Anterior pituitary** | Rathke's pouch | Rathke cleft cyst, adamantinomatous craniopharyngioma |
| **Posterior pituitary** | Diencephalic neuroectoderm | Stays neural tissue and stores hypothalamic hormones |
| **Thyroid** | Endoderm, foramen cecum descent | Thyroglossal duct cyst, ectopic thyroid |
| **Parathyroids** | Third (inferior) and fourth (superior) pouches | DiGeorge syndrome |
| **Dorsal pancreatic bud** | Foregut endoderm | Agenesis causes early-onset diabetes |
| **Adrenal medulla** | Neural crest | Neuroblastoma as the course correlation |

- Pituitary tumors and cysts follow the dual origin
    - Craniopharyngiomas arise from Rathke's pouch remnants, which explains their suprasellar site
- Failure of dorsal and ventral pancreatic bud fusion causes pancreatic divisum and bud rotation errors cause annular pancreas
- The course states the neural crest versus endoderm origin of thyroid C cells is not tested
    - E1 teaches that C cells are now thought to be endodermal, and its lecturer says to use that updated view for exams because older textbooks may say neural crest
    - The two lectures are kept side by side without reconciling them
- E1 repeats the dual pituitary origin and links Rathke's pouch remnants to Rathke cleft cysts, and gives the adrenal cortex as intermediate mesoderm of the urogenital ridge
- E1 gives the parathyroids as superior from the fourth pouch and inferior from the third, with the inferior glands migrating farther down with the thymus

- E5 repeats the dual pituitary origin and links Rathke pouch defects to hypoplasia, ectopic posterior pituitary, Rathke cleft cyst, and craniopharyngioma

- **E13 reviews that the anterior pituitary comes from oral ectoderm and the posterior pituitary from diencephalic neuroectoderm, so the anterior pituitary is the nonendodermal answer in a tracheoesophageal fistula question, and that the dorsal pancreatic bud holds most islets so its agenesis causes early-onset diabetes**

#### Retrieval prompts

- Why does a lingual thyroid sit at the base of the tongue
- Which pouch failure explains low calcium with low T cells
- Why is the adrenal medulla a neuroendocrine organ

### Endocrine Gland Histology Recognition

*How can each endocrine gland and its cell type be identified on a histology field, and which hormone does each cell make?*

*Also searched as* Endocrine Histology Recognition · Endocrine Cell Identification

#### Rapid answer

- **Anterior pituitary has pink acidophils (GH, prolactin), bluish basophils (FSH, LH, ACTH, TSH), and pale chromophobes**
- **Posterior pituitary is axons with pink Herring bodies and pituicyte nuclei**
- **Thyroid is follicles with pink colloid, parathyroid is chief and oxyphil cells, pancreas is islets, and adrenal is a layered cortex over a medulla**

#### Recognition table

| Field | Look for | Cell and product |
|---|---|---|
| **Anterior pituitary** | Clusters of pink, blue, and pale cells | Acidophil, basophil, chromophobe |
| **Posterior pituitary** | String-like axons, large pink Herring bodies | Stored oxytocin and ADH |
| **Thyroid** | Round follicles with pink colloid | Follicular cells make thyroid hormone, C cells make calcitonin |
| **Parathyroid** | Sheets of compact cells with large eosinophilic cells and fat | Chief cells make PTH, oxyphil function unknown |
| **Pancreatic islet** | Small round clusters inside exocrine tissue | Beta 70% to 75% make insulin and amylin |
| **Adrenal cortex** | Three layers outside to inside | Glomerulosa aldosterone, fasciculata cortisol, reticularis DHEA |
| **Adrenal medulla** | Clusters of chromaffin cells | Epinephrine and norepinephrine |

- B-FLAT recalls the basophil hormones as FSH, LH, ACTH, and TSH
- Islet cell types cannot be told apart on light microscopy
- Fasciculata cells are lipid filled with a clear cytoplasm, and glomerulosa cells sit in small round groups
- E1 adds that about 50% of anterior pituitary cells are chromophobes, about 40% acidophilic and 10% basophilic, and that lactotrophs, somatotrophs, gonadotrophs, corticotropes, and thyrotropes are the names to know
- E1 teaches that nuclei seen in a posterior pituitary section are pituicyte nuclei, since hormone cell bodies are in the hypothalamus, and Herring bodies are the dilated terminals
- E1 teaches thyroid follicles with an apical surface on the colloid and a basal surface on the vasculature, more active follicles holding less colloid, and C cells as sparse cells that are hard to see on H&E
- E1 teaches adrenal cortex steroid-secreting cells as granule-free, foamy with lipid droplets and smooth ER, and medulla chromaffin cells as granule-filled modified sympathetic neurons
- Islet cells differ between lectures, with EX.2 giving beta 70% to 75% and E1 giving alpha 30%, beta 60%, and delta 10%, and human alpha and beta cells are intermixed

#### Retrieval prompts

- Which pituitary cell makes TSH, and how does it stain
- What stores oxytocin and ADH in the posterior lobe
- Which adrenal layer makes the hormones needed for pubertal development

### Hormone Classes and Receptor Signaling Pathways

*Given a hormone, which receptor does it use, how does it signal, and how fast and how long is the response?*

*Also searched as* Peptide Versus Steroid Hormone Action · Hormone Receptor Signaling

#### Rapid answer

- **Hydrophilic hormones (peptides, catecholamines) use membrane receptors and second messengers for a rapid response**
- **Lipophilic hormones (steroids, thyroid hormone) use intracellular receptors and change gene transcription for a slow sustained response**
- **Only free hormone is active, so lipophilic hormones travel on carrier proteins**

#### Pathway map

| Pathway | Hormones as taught | Key steps |
|---|---|---|
| **Gs, cAMP** | Catecholamines (beta), ADH at V2, FSH, LH, ACTH, TSH | Adenylyl cyclase, cAMP, PKA |
| **Gi** | Taught as blocking adenylyl cyclase | Lower cAMP |
| **Gq, IP3 and DAG** | TRH, ADH at V1, angiotensin II | PLC splits PIP2, DAG activates PKC, IP3 releases Ca2+ |
| **Receptor tyrosine kinase** | Insulin | Dimerization and autophosphorylation of tyrosine |
| **JAK-STAT** | Growth hormone | JAK2 phosphorylates STATs, IGF-1 made in liver |
| **Intracellular receptor** | Cortisol, estrogen, testosterone, thyroid hormone | Complex binds hormone response elements |

- Thyroid hormone is lipophilic but enters cells through plasma membrane transporters
- Carrier proteins include thyroxine-binding globulin, transcortin, and albumin for aldosterone
- Receptor number changes with hormone level, with downregulation in excess and upregulation in deficiency
- E3 adds the four receptor classes by speed and mechanism
    - Ligand-gated ion channels act in milliseconds, GPCRs in seconds, and kinase-linked and nuclear receptors in hours
    - Gαs and Gαi act through adenylate cyclase and Gαq through PLCβ, while RTKs use Ras and MAPK or PI3K and AKT, cytokine receptors use JAK and STAT, and TGF-β receptors use Smads
    - Intracellular receptors such as the glucocorticoid receptor are held inactive by HSP90 until hormone binds
- E2 sets the peptide versus steroid contrast
    - Peptides are water soluble, stored in granules, free in blood, short acting, fast, and use membrane receptors with spare receptors and second messengers
    - Steroids are lipid soluble, not stored, carried on binding proteins, long acting, slow, and use intracellular receptors without spare receptors to change transcription
    - Thyroid hormone is made from amino acids but behaves like a steroid
    - Steroid synthesis rate equals secretion rate, and large lipid pools buffer steroid levels
    - Estrogen raises liver carrier proteins such as transcortin, so total hormone can rise while free hormone stays normal, as in pregnancy

- **E13 contrasts peptide hormones, which are made as prohormones cleaved in the Golgi, stored in granules, water soluble, and rapid through surface receptors, with steroid hormones, made on demand from cholesterol, not stored, carried on proteins, and slow through intracellular receptors that release heat shock proteins on binding**
- E13 says insulin acts through a tyrosine kinase receptor with PI3K/Akt and MAP kinase signaling, and second messengers amplify the signal

#### Retrieval prompts

- Which second messenger does a drug blocking phospholipase C affect
- Why can total thyroid hormone be low with normal free T4
- Which pathway does GH use and what is made in the liver

### Receptor Signaling Integration Amplification and Feedback

*How does a cell turn opposing receptor inputs into one response, why does one activated receptor give a large response, and what ends the signal?*

*Also searched as* GPCR Signaling Features · G Protein Signal Termination

#### Rapid answer

- **Integration is the net of opposing inputs, such as Gαs raising and Gαi lowering cAMP, which sets PKA activity**
- **Amplification is one active enzyme acting on many substrates, such as PLCβ giving both IP3 and DAG or PKA phosphorylating several enzymes**
- **Feedback is built in, since Gα hydrolyzes its own GTP and Ras is turned off by GAP, so signaling is transient and reversible**

#### Pathway map

| G protein or kinase | Effector | Second messenger | Outcome as taught |
|---|---|---|---|
| **Gαs** | Adenylate cyclase | cAMP up | PKA active |
| **Gαi** | Adenylate cyclase | cAMP down | PKA less active |
| **Gαq** | PLCβ | IP3 and DAG | ER Ca²⁺ release and PKC |
| **RTK and Ras** | Raf, MEK, ERK | None | MAPK growth and differentiation |

- cAMP is broken down by phosphodiesterases, which ends PKA activation apart from lower synthesis
- PKA promotes lipolysis and glycogen breakdown and inhibits glycogen synthase, so phosphorylation does not always activate its target
- GNRP such as SOS turns Ras on and GAP turns it off, and together they set the strength and duration of RTK signaling
- Faster Gα GTP hydrolysis shortens signaling and slower hydrolysis prolongs it

#### Retrieval prompts

- What sets net PKA activity when Gαs and Gαi are both active
- Why is receptor signaling transient and not constitutive
- Which two second messengers does Gαq produce and what do they converge on

### Receptor Affinity Sensitivity and Spare Receptors

*When a target tissue responds less to a hormone, is the cause lower affinity, fewer receptors, or a defect downstream of the receptor, and what does each do to Kd, EC50, and the maximum response?*

*Also searched as* Kd Versus EC50 · Spare Receptors and Downregulation

#### Rapid answer

- **Affinity is chemistry measured by Kd, the free hormone concentration at which 50% of receptors are occupied, and a lower Kd means higher affinity**
- **Sensitivity is the hormone needed for a fixed fraction of the response, usually EC50, and it reflects the whole signaling pathway and not only the receptor**
- **Hormone concentration relative to Kd sets the fraction of receptors bound, so fewer receptors need a larger fraction occupied for the same response**

#### Downregulation compared

| Feature | No spare receptors | With spare receptors |
|---|---|---|
| **Maximum response** | **Falls** | Unchanged until the reserve is used up |
| **Kd (affinity)** | No change | No change |
| **EC50 (sensitivity)** | No change | **Rises, so sensitivity falls** |
| **EC50 versus Kd** | Equal | EC50 is at or below Kd |
| **Example as taught** | Steroid hormones | Insulin in some peripheral tissues, 10 to 15% occupied for a maximum |

- A lower absolute response does not by itself mean lower sensitivity, since EC50 is read against each curve's own maximum
- A downstream defect, such as too little protein kinase, can lower sensitivity with no change in affinity
- Signal amplification, where one receptor event gives many second messengers, is why spare receptors are possible

#### Worked fraction-bound example

| Regulation | Total receptors | Bound | Free | Hormone concentration |
|---|---|---|---|---|
| **Normal** | 1000 | 500 | 500 | 1 × Kd |
| **Up** | 2500 | 500 | 2000 | 1/4 × Kd |
| **Down** | 600 | 500 | 100 | 5 × Kd |

- Upregulation lets a lower hormone level give the same response, so sensitivity rises
- Downregulation needs a higher hormone level for the same response, so sensitivity falls

- **E13 says potency is judged by the EC50, so the dose-response curve furthest to the right is the least potent, and receptor up-regulation raises sensitivity**

#### Retrieval prompts

- What happens to EC50 and the maximum when receptors are downregulated and none are spare
- Why does a drop in maximum response not prove a drop in sensitivity
- Which change raises sensitivity without altering Kd

### Receptor Signaling Dysregulation and Targeted Therapy

*How do receptor mutations switch signaling off or on, and where in a pathway can a drug, antibody, or RNA tool intervene?*

*Also searched as* Loss and Gain of Function Receptor Mutations · Targeting Signaling Pathways

#### Rapid answer

- **Loss of function can come from misfolding or trafficking, poor ligand recognition, or failed downstream transduction, as in FSHR and LHCGR**
- **Gain of function keeps a pathway on, as ERα Y537S is constitutively active with reduced SERM affinity and so resists endocrine therapy**
- **The therapeutic target can be the receptor or a downstream intermediate such as AKT, ERα, or KRAS**

#### Intervention map

| Level | Strategy as taught | Example |
|---|---|---|
| **Ligand** | Antibody or recombinant cytokine | Cytokine antibody |
| **Receptor** | Receptor antibody, SERM, SERD | Elacestrant degrades ERα |
| **Intracellular kinase** | Small molecule inhibitor | JAK inhibitor, AKT inhibitor capivasertib |
| **Constitutive mutant** | Switch the mutant off | Adagrasib for KRAS G12C |
| **Transcription factor** | Peptide or small molecule inhibitor, decoy oligonucleotide | STAT inhibitors |
| **mRNA** | Antisense oligonucleotide or siRNA | Reduce STAT protein |

- SERMs bind wild-type ERα competitively, still allow dimerization and chromatin binding, and block co-activator recruitment
- The JAK-STAT diagram shows potential strategies and not that each is approved

#### Retrieval prompts

- Why is ERα Y537S resistant to SERMs
- Name three ways a loss-of-function GPCR mutation can fail
- Which strategies act on mRNA and which on DNA binding

### Hormone Resistance Mechanisms

*When hormone levels are normal or high but the tissue does not respond, what receptor or signaling defect explains it?*

*Also searched as* Receptor Defects and End-Organ Resistance · Hormone Resistance Syndromes

#### Rapid answer

- **Resistance disorders have normal or high hormone and a failed response, so replacing the hormone does not fix them**
- **The defect lies in the receptor or post-receptor signaling and can be loss-of-function or gain-of-function**

#### Resistance map

| Disorder | Defect | Clue as taught |
|---|---|---|
| **Androgen insensitivity syndrome** | Androgen receptor mutation | XY with female external genitalia |
| **Thyroid hormone resistance (Refetoff)** | Thyroid hormone receptor beta, THRB | High thyroid hormone, goiter, tachycardia, lost TSH feedback |
| **Pseudohypoparathyroidism** | GNAS, Gs alpha subunit | High PTH with hypocalcemia and hyperphosphatemia |
| **Laron syndrome** | Growth hormone receptor | High GH, low IGF-1, short stature |
| **Nephrogenic diabetes insipidus** | Kidney unresponsive to ADH | Polyuria and hypernatremia |
| **Leptin resistance** | Receptor desensitization | Obesity with high leptin |
| **Type 2 diabetes, insulin resistance** | Receptor downregulation and defective tyrosine kinase signaling | High glucose despite high insulin |

- Type 1 diabetes is a deficiency, not resistance
- E2 names the two resistance mechanisms as loss of receptors in target tissues and loss of receptor coupling to the effector system
    - A lot of diabetes is lost target sensitivity and not failed hormone production, although insulin production can decline later
- Treatment of resistance targets the receptor or pathway defect

#### Retrieval prompts

- Why does Refetoff syndrome keep TSH high
- Which labs separate Laron syndrome from GH deficiency
- Why is type 1 diabetes not a resistance disorder

### Feedback Loops and Hormone Secretion Patterns

*How is hormone output controlled and timed, and what does it mean when a loop opens or a pattern is lost?*

*Also searched as* Negative and Positive Feedback in Endocrinology · Hormone Rhythms

#### Rapid answer

- **Negative feedback gives constancy and is typical of endocrine control, and positive feedback gives episodic events**
- **A closed loop lets the response change the stimulus, and an open loop does not and is often a sign of pathology**
- **Peptides are rarely secreted continuously, since release is pulsatile and follows ultradian, circadian, infradian, and developmental rhythms**

#### Loop comparison

| Loop | Rule | Example as taught |
|---|---|---|
| **Negative** | Response opposes the stimulus | Glucose raises insulin, which lowers glucose |
| **Positive** | Output accelerates the control action | Estrogen drives the LH surge, suckling drives oxytocin and milk ejection |
| **Closed** | Output changes the stimulus | Most endocrine axes |
| **Open** | Output does not change the stimulus | Prolactin does not stop suckling |
| **Long loop** | Peripheral hormone feeds back across hypothalamus, pituitary, and gland | Tropic hormone axes |

#### Rhythm comparison

| Rhythm | Period | Example as taught |
|---|---|---|
| **Pulsatile** | Minutes to hours | Growth hormone pulses |
| **Ultradian** | Several times a day | Appetite, stress |
| **Circadian** | About 24 hours | GH rises in sleep, cortisol peaks in the early morning |
| **Infradian** | Longer than a day | Seasonal changes, the roughly 4-week menstrual cycle |
| **Developmental** | Once in life | Puberty |

- Light and sleep-wake information reach the suprachiasmatic nucleus, and the pineal gland releases melatonin at night
- Hormones mostly follow negative feedback, and positive feedback is mostly reproductive
- A normally closed loop that becomes functionally open can cause pathology

- Peer-shared answer (Sharing Answers item 1) applies pulsatility to treatment, where continuous GnRH or somatostatin analogues suppress their axes instead of stimulating them

- E8 adds IGF-1 as the primary GH feedback acting on the hypothalamus, and prolactin as an open loop whose suckling stimulus lowers dopamine

- **E13 says most endocrine control is closed loop negative feedback, where the final hormone or effect feeds back, as in GH with IGF-1, and the pubertal growth spurt is an open loop example driven by sex steroids**
- E13 says secretion is pulsatile or circadian, as with cortisol and the sleep-wake cycle, and in any endocrine question the pituitary hormone is compared with the end organ hormone

#### Retrieval prompts

- Why is a negative sign only a statement about direction of effect
- Why is suckling-induced prolactin open loop
- Which hormone peaks in the early morning and which rises during sleep

### Primary Secondary and Tertiary Endocrine Disorders

*Where along the control chain does an endocrine disorder sit, and how does the gland's response compare with the signal it receives?*

*Also searched as* Primary Versus Secondary Versus Tertiary Endocrine Disease · Locating an Endocrine Defect

#### Rapid answer

- **Primary disease is at the gland itself, which does not respond appropriately to feedback**
- **Secondary disease is a problem in the signal from outside the gland, so the gland responds appropriately to an inappropriate signal**
- **Tertiary disease is a problem where the signal comes from another hormone, such as hypothalamic TRH driving pituitary TSH**
- **The key to diagnosis is whether the gland's hormonal response fits the signals that control it**

![[Endo/Other/Media/Concept Diagrams/Levels of Endocrine Dysfunction.excalidraw.svg|800]]

*Editable source: [[Endo/Other/Media/Concept Diagrams/Levels of Endocrine Dysfunction.excalidraw.md|open in Excalidraw]]. Diagram based on this concept note and its linked lecture sources.*

#### Pathology map

| Source of the problem | Mechanism as taught | Example as taught |
|---|---|---|
| **Hormone production** | Synthesis pathway or feedback regulation fails, at the gland or at a releasing factor step | Primary, secondary, or tertiary control defects |
| **Resistance** | Loss of receptors or loss of receptor coupling | A lot of type 2 diabetes is lost target sensitivity |
| **Transport and metabolism** | Changed half-life or duration of response | Binding protein changes, renal failure prolonging half-life |

| Level | Example as taught |
|---|---|
| **Primary** | The gland secretes inappropriately despite feedback |
| **Secondary** | Low calcium from diet or GI malfunction is sensed appropriately and gives more PTH |
| **Tertiary** | Inappropriate TRH signaling to TSH gives tertiary hypo- or hyperthyroidism |

- E9 applies the logic to nine cases, asking whether the gland responds normally to its stimulus

#### Retrieval prompts

- Which level of disease is a gland responding normally to a wrong signal
- Why does low dietary calcium raise PTH appropriately
- How does renal failure change a hormone's effect

### Prohormone Processing and Surrogate Markers

*How does cleaving a prohormone inside secretory granules give a circulating fragment that reports on hormone secretion, and what does each fragment help separate?*

*Also searched as* Copeptin and C-peptide · Surrogate Markers of Hormone Secretion

#### Rapid answer

- **Many peptide hormones are made as preprohormones or prohormones and the final cleavage happens inside secretory granules**
- **Copeptin is released in equimolar amounts with vasopressin and C-peptide is released 1:1 with insulin, so each is a surrogate marker of secretion**
- **One precursor can give different hormones depending on which endopeptidases a cell expresses, as POMC shows**

#### Marker table

| Precursor | Active hormone | Marker fragment | Question it answers |
|---|---|---|---|
| **Preprovasopressin** | Vasopressin | **Copeptin** with neurophysin II | Central diabetes insipidus (low ADH made) versus nephrogenic (kidney does not respond) |
| **Preproinsulin** | Insulin | **C-peptide** | Low in deficient insulin production, preserved or high when target tissues are resistant |
| **POMC** | ACTH in the pituitary, endorphins in hypothalamic neurons | Not a marker, tissue-specific cleavage | Why one precursor gives different products |

- Oxytocin and vasopressin are nine amino acids each and differ at two positions
    - Neurophysin I partners oxytocin and neurophysin II partners vasopressin, and they aid folding and packaging in granules
- Vasopressin processing runs signal peptide removal in the ER, glycosylation, Golgi, then endopeptidases in the secretory vesicle
- Proinsulin carries the A and B chains joined by C-peptide, and cleaving C-peptide leaves mature insulin with disulfide bonds
- A hormone stored in granules suggests a peptide, although catecholamines are also stored in granules
- E2 states the principle, that peptides form as pre-prohormones in the ER and are processed in the Golgi and granules, and that active hormone and inactive cleavage products are released together
    - Examples are insulin with C-peptide and ADH with copeptin, and one prohormone can yield many peptides
- EX.9 uses the same logic to separate insulinoma (high C-peptide) from exogenous insulin (low C-peptide)

- E7 gives copeptin as an equimolar, more stable surrogate for AVP with baseline over 21.4 pmol/L diagnosing nephrogenic DI

#### Retrieval prompts

- Why does measuring copeptin say something about vasopressin secretion
- What does a preserved C-peptide with hyperglycemia suggest
- Why can one POMC gene give ACTH in one cell and endorphins in another

### Peptide and Protein Hormone Pharmacology

*How do peptide, polypeptide, and glycoprotein hormones differ in receptor, half-life, and drug design, and which analog treats what?*

*Also searched as* Peptide Hormone Drugs · Hormone Analog Design

#### Rapid answer

- **Peptides (ACTH, vasopressin, oxytocin, releasing factors) use GPCRs and last under 7 minutes because peptidases degrade them**
- **D-amino acids, amidated C-termini, and pyroglutamate slow degradation and give long action at low doses**
- **GH and prolactin use JAK2-STAT cytokine receptors, and the glycoproteins (LH, FSH, TSH, hCG) share one alpha subunit while the beta subunit gives specificity**

#### Comparison

| Class | Receptor | Half-life | Drug design clue |
|---|---|---|---|
| **Peptides** | GPCR | Under 7 minutes | D-amino acids, amidation, pyroglutamate |
| **Polypeptides (GH, prolactin)** | Cytokine receptor, JAK2-STAT | About 30 minutes | Slow subcutaneous release gives once daily dosing |
| **Glycoproteins** | Large GPCR raising cAMP and calcium | Over 1 hour, hCG 8 hours | Glycosylation slows proteolysis |

| Drug | Hormone it acts on | Direction | Main use |
|---|---|---|---|
| **Desmopressin** | Vasopressin | V2 selective agonist | Diabetes insipidus, enuresis |
| **Tolvaptan** | Vasopressin | V2 antagonist | Hyponatremia |
| **Oxytocin** | Oxytocin | Native hormone infusion | Labor, postpartum bleeding |
| **Somatropin** | GH | Replacement | Growth, short bowel |
| **Mecasermin** | IGF-1 | Replacement | Laron syndrome |
| **Pegvisomant** | GH receptor | Antagonist | Acromegaly |
| **Octreotide** | Somatostatin | Agonist | Acromegaly, carcinoid, WDHA |
| **Cosyntropin** | ACTH | Diagnostic agonist | Adrenal testing |
| **Leuprolide** | GnRH | Superagonist then desensitizer | Chemical castration |
| **Degarelix** | GnRH | Antagonist | Chemical castration without flare |
| **Cabergoline** | Dopamine | D2 agonist | Prolactinoma |

- Desmopressin and vasopressin cause hyponatremia through free water retention and not sodium loss
- GH growth effects need IGF-1 while diabetogenic effects do not

- Peer-shared answer (Sharing Answers item 1) adds that continuous somatostatin analogues can suppress GH in acromegaly and possibly TSH in TSH-secreting tumors

#### Retrieval prompts

- Why are D-amino acids common in peptide analogs
- Which GH effects are IGF-1 independent
- Which drug blocks the GH receptor and when is it used

### Drug Effects on Endocrine Axes and Tests

*How can medications and supplements unintentionally alter endocrine function or laboratory test interpretation, and how should clinicians evaluate suspected drug effects?*

*Also searched as* Medication Endocrine Effects · Assay Interference

#### Rapid answer

- **Medications unintentionally disturb endocrine function through four tested pathways — direct gland effects, receptor interactions, transport protein interference, and feedback loop disruption** [EX.10 Brick, Q1]
- **Non-endocrine medications commonly alter hormone levels and cause laboratory assay interference, so differentiate drug effects from primary endocrine disease using medication history, temporal relationships, dose-response relationships, and hormone patterns** [EX.10 Brick, Q3, Q5]
- **High-dose biotin falsely disturbs streptavidin-biotin immunoassays (discontinue and retest after 2 to 3 days), lithium inhibits thyroid hormone synthesis/release, chronic prednisone suppresses the HPA axis, and amiodarone causes inflammatory thyroiditis** [EX.10 Brick, Q2, Q4, Q6, Q7]

#### Tested agents and mechanisms

| Agent / supplement | Tested effect or artifact | Mechanism and clinical action |
|---|---|---|
| **Lithium** | **Hypothyroidism** | Inhibits thyroid hormone synthesis and release by interfering with **iodine organification and thyroglobulin processing** (impairs iodine uptake, and raised TSH is compensatory) [EX.10 Brick, Q2] |
| **High-dose biotin** | **Falsely abnormal thyroid tests** | Interferes with **streptavidin-biotin immunoassays** — **discontinue biotin and retest after 2 to 3 days** rather than treating empirically or ordering rT3 or ultrasound [EX.10 Brick, Q4] |
| **Chronic prednisone** *(e.g., 10 mg/day × 8 mo)* | **Secondary adrenal suppression** | Negative feedback suppresses **CRH/ACTH**, giving **low morning cortisol (2 µg/dL)** and **blunted ACTH stimulation response** — provide **stress-dose corticosteroids** for illness/procedures, **taper gradually**, and monitor for **adrenal crisis** [EX.10 Brick, Q6] |
| **Amiodarone** | **Thyrotoxicosis** (**↑ T4, ↓ TSH**) | Direct cellular toxicity and **inflammatory thyroiditis** destroying thyroid tissue and releasing hormone [EX.10 Brick, Q7] |

- Do **not** rely solely on symptoms or hormone levels in isolation, and avoid abrupt unconsidered drug discontinuation before reviewing timing and dose patterns [EX.10 Brick, Q5, Q6]

#### Retrieval prompts

- What are the four tested mechanisms by which medications unintentionally alter endocrine function, and how do non-endocrine drugs confound lab results [EX.10 Brick, Q1, Q3]
- What is the next step for abnormal thyroid function tests in a patient taking high-dose biotin, and how long should retesting wait [EX.10 Brick, Q4]
- Why does chronic prednisone therapy produce a low morning cortisol with a blunted ACTH stimulation response, and what three management precautions apply [EX.10 Brick, Q6]

### Endocrine Case Reasoning Patterns

*How do history, hormone levels, and the response of the gland itself separate primary, secondary, and exogenous endocrine causes?*

*Also searched as* Endocrine Mini-Cases · Lab Pattern Recognition

#### Rapid answer

- **Take the history first, let it choose the labs, and ask whether the gland is responding appropriately to its stimulus**
- **High end hormone lowers the stimulating hormone, so high cortisol with low ACTH is exogenous or adrenal, and high TSH with low T4 is primary hypothyroidism**
- **Autonomous tumors make hormone in proportion to mass, so excess is tested by suppression and deficiency by stimulation**

#### Comparison

| Case | Key labs | Diagnosis | Treatment point |
|---|---|---|---|
| **Low libido, galactorrhea** | Prolactin 300, testosterone low, macroadenoma | Prolactinoma | Cabergoline, not surgery |
| **Nose, ear, finger enlargement** | IGF-1 high | Acromegaly | Somatostatin analogs, check MEN1 |
| **Thin child, polyuria** | Glucosuria, low C-peptide | Type 1 diabetes | Insulin, basal plus short-acting |
| **Morning hypoglycemia** | Insulin and C-peptide high | Insulinoma | Exogenous insulin has low C-peptide |
| **Fracture** | Ca 14.2, PTH 220, phosphate low | Primary hyperparathyroidism | Gland not suppressed by calcium |
| **Fatigue, cold** | TSH 18.8, T4 low, antibodies positive | Hashimoto thyroiditis | Levothyroxine, recheck at a month |
| **Moon face** | Cortisol high, ACTH low | Exogenous glucocorticoid or adrenal tumor | Lower dose, stress dose after adrenal surgery |
| **Dark skin, salt craving** | Cortisol and aldosterone low | Primary adrenal insufficiency | Hydrocortisone plus fludrocortisone |
| **Amenorrhea, galactorrhea** | Prolactin high, TSH normal | Prolactin-secreting adenoma | Exclude pregnancy, drugs, TRH |

- Replace steroids before thyroid hormone in hypopituitarism to avoid adrenal crisis
- A big pituitary is normal in pregnancy and in severe primary hypothyroidism, so do not send them to neurosurgery
- Primary hyperparathyroidism has high PTH despite hypercalcemia, while secondary has a normally responding gland
- **Work up hyperprolactinemia by repeating the prolactin, checking TSH, then using MRI or CT, and a macroadenoma is managed medically or surgically**
- **Work up Addison disease with the short synacthen test and plasma ACTH, then adrenal antibodies**
    - Polyglandular syndrome type 1 adds hypoparathyroidism and mucosal candidiasis, and type 2 adds autoimmune thyroid disease or type 1 diabetes
    - A male with negative antibodies needs plasma very long chain fatty acids for adrenoleukodystrophy, and a female or negative result needs adrenal imaging
- Three factors raise renal 1-alpha-hydroxylase, high PTH, low calcium, and low phosphate (with low FGF23)
- **Know insulin's anabolic effects and that GLUT1 to 3 are insulin-independent while GLUT4 in muscle and fat is insulin-dependent**

#### Retrieval prompts

- Which labs separate insulinoma from exogenous insulin
- Why is ACTH low in this Cushing case
- Why do thyroid antibodies not cause Hashimoto thyroiditis
- What are the steps of the hyperprolactinemia workup
- Which test comes first in suspected Addison disease and which branch points to adrenoleukodystrophy

*Further reading:* [[Endo/Other/Study Material/Concepts/Embryologic Origins of Endocrine Tissues|Embryologic Origins of Endocrine Tissues]] · [[Endo/Other/Study Material/Concepts/Endocrine Gland Histology Recognition|Endocrine Gland Histology Recognition]] · [[Endo/Other/Study Material/Concepts/Hormone Classes and Receptor Signaling Pathways|Hormone Classes and Receptor Signaling Pathways]] · [[Endo/Other/Study Material/Concepts/Receptor Signaling Integration Amplification and Feedback|Receptor Signaling Integration Amplification and Feedback]] · [[Endo/Other/Study Material/Concepts/Receptor Affinity Sensitivity and Spare Receptors|Receptor Affinity Sensitivity and Spare Receptors]] · [[Endo/Other/Study Material/Concepts/Receptor Signaling Dysregulation and Targeted Therapy|Receptor Signaling Dysregulation and Targeted Therapy]] · [[Endo/Other/Study Material/Concepts/Hormone Resistance Mechanisms|Hormone Resistance Mechanisms]] · [[Endo/Other/Study Material/Concepts/Feedback Loops and Hormone Secretion Patterns|Feedback Loops and Hormone Secretion Patterns]] · [[Endo/Other/Study Material/Concepts/Primary Secondary and Tertiary Endocrine Disorders|Primary Secondary and Tertiary Endocrine Disorders]] · [[Endo/Other/Study Material/Concepts/Prohormone Processing and Surrogate Markers|Prohormone Processing and Surrogate Markers]] · [[Endo/Other/Study Material/Concepts/Peptide and Protein Hormone Pharmacology|Peptide and Protein Hormone Pharmacology]] · [[Endo/Other/Study Material/Concepts/Drug Effects on Endocrine Axes and Tests|Drug Effects on Endocrine Axes and Tests]] · [[Endo/Other/Study Material/Concepts/Endocrine Case Reasoning Patterns|Endocrine Case Reasoning Patterns]] · [[Endo/Other/Study Material/Topics/Endo - Physiology|Physiology Topic]] · [[Endo/Other/Study Material/Topics/Endo - Pathology|Pathology Topic]] · [[Endo/Other/Study Material/Topics/Endo - Pharmacology|Pharmacology Topic]] · [[Endo/Other/Study Material/Concepts/Hypothalamic-Pituitary Axis Releasing and Inhibiting Hormones|Hypothalamic-Pituitary Axis Releasing and Inhibiting Hormones]] · [[Endo/Other/Study Material/Concepts/POMC Derivatives and Melanocortin Signaling|POMC Derivatives and Melanocortin Signaling]] · [[Endo/Other/Study Material/Concepts/AVP Deficiency Versus SIADH|AVP Deficiency Versus SIADH]] · [[Endo/Other/Study Material/Topics/Endo - Diagnostics|Diagnostics Topic]] · [[Endo/Other/Study Material/Concepts/GnRH Analogs and Gonadotropin Therapy|GnRH Analogs and Gonadotropin Therapy]] · [[Endo/Other/Study Material/Concepts/Growth Hormone and Prolactin Physiology|Growth Hormone and Prolactin Physiology]] · [[Endo/Other/Study Material/Concepts/GH IGF-1 Growth and Metabolic Actions|GH IGF-1 Growth and Metabolic Actions]] · [[Endo/Other/Study Material/Concepts/Type 1 Versus Type 2 Diabetes Mellitus|Type 1 Versus Type 2 Diabetes Mellitus]] · [[EX.1 Development of the Endocrine System - Detailed Notes|EX.1 detailed note]] · [[Endo/Lecture/E1 Endocrine Histology - Detailed Notes|E1 detailed note]] · [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes|E5 detailed note]] · [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes|E13 detailed note]] · [[EX.2 Histology of the Endocrine System - Detailed Notes|EX.2 detailed note]] · [[EX.3 General Principles of Endocrinology, Receptors and Hormone Action - Detailed Notes|EX.3 detailed note]] · [[Endo/Lecture/E3 Hormones, Receptors and Cell Signaling - Detailed Notes|E3 detailed note]] · [[Endo/Lecture/E2 Introduction to Endocrine Physiology - Detailed Notes|E2 detailed note]] · [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes|E8 detailed note]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes|E9 detailed note]] · [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes|E7 detailed note]] · [[EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes|EX.9 detailed note]] · [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes|E6 detailed note]] · [[EX.10 Unintended Effects of Medications and Supplements on Endocrine System Function and Laboratory Results - Detailed Notes|EX.10 detailed note]] · [[Endo/Lecture/E0 Scholar Rx Bricks Scope|E0 Scholar Rx Bricks Scope]]


## 2. Hypothalamus and anterior pituitary

*With the shared rules in place, the first axis to apply them to is the hypothalamus and the anterior pituitary*

```mermaid
flowchart LR
    N0["<b>Hypothalamic control</b><br/>4 concepts"]
    N1["<b>Growth hormone and prolactin</b><br/>3 concepts"]
    N2["<b>Pituitary disease and treatment</b><br/>4 concepts"]
    N0 --> N1
    N1 --> N2
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class N0,N1,N2 a
```

*Schematic · how the concepts in this domain build on one another*

| Concept | Question it answers |
|---|---|
| **Hypothalamic-Pituitary Axis Releasing and Inhibiting Hormones** | For each anterior pituitary hormone, which hypothalamic hormone controls it, what does it act on, and what feeds back to shut it off? |
| **Pituitary Control by Hypothalamic Factors and Feedback** | How does the hypothalamus control each pituitary hormone, how does feedback limit it, and how do primary, secondary, and tertiary disease differ? |
| **Hypothalamic Nuclei and Lesion Syndromes** | Which function is lost when a given hypothalamic nucleus is damaged? |
| **POMC Derivatives and Melanocortin Signaling** | Why do ACTH, MSH, and beta-endorphin rise together, and why do both Addison disease and MC4R agonist therapy darken the skin? |
| **Growth Hormone and Prolactin Physiology** | How are GH and prolactin regulated, what do they do, and why is prolactin the exception to hypothalamic stimulation? |
| **GH IGF-1 Growth and Metabolic Actions** | How do GH and IGF-1 share growth and metabolic roles, and why do GH and IGF-1 diverge in fasting? |
| **Lactation Hormonal Control and Milk Ejection** | Why is there no milk in pregnancy, what starts lactation after delivery, and how do prolactin and oxytocin divide the work? |
| **Acromegaly Diagnosis and Treatment** | How is acromegaly screened, confirmed, and treated, and what does a failed GH suppression mean? |
| **Pituitary Neuroendocrine Tumors and Hypopituitarism** | Which pituitary lesion explains a given mix of mass effect, hormone excess, and hormone deficiency? |
| **Hypopituitarism Evaluation and Replacement** | How is each lost pituitary axis confirmed, and how is each end hormone replaced in the right order? |
| **GnRH Analogs and Gonadotropin Therapy** | How do GnRH superagonists, GnRH antagonists, and gonadotropin preparations act, and where does each fit in IVF and prostate cancer treatment? |

### Hypothalamic-Pituitary Axis Releasing and Inhibiting Hormones

*For each anterior pituitary hormone, which hypothalamic hormone controls it, what does it act on, and what feeds back to shut it off?*

*Also searched as* HPA Axis Hormone Map · Hypothalamic Releasing Hormones

#### Rapid answer

- **CRH, GnRH, TRH, and GHRH stimulate ACTH, LH and FSH, TSH, and GH, while dopamine inhibits prolactin and somatostatin inhibits GH, TSH, and prolactin**
- **The end hormone (cortisol, sex steroids, T3 and T4, GH and IGF-1) feeds back to suppress both hypothalamus and pituitary**

#### Axis map

| Hypothalamic hormone | Pituitary hormone | Target and product | Feedback |
|---|---|---|---|
| **CRH** | ACTH | Adrenal cortex, cortisol and aldosterone | Cortisol suppresses CRH and ACTH |
| **GnRH** | LH and FSH | Ovaries and testes, steroids and inhibin | Sex steroids and inhibin |
| **TRH** | TSH | Thyroid, T3 and T4 | T3 and T4 suppress TRH and TSH |
| **GHRH** | GH | Liver IGF-1, bone and muscle | GH and IGF-1 suppress GHRH and GH |
| **Dopamine (inhibits)** | Prolactin | Breast, lactation | Decreased dopamine raises prolactin |
| **Somatostatin (inhibits)** | GH, TSH, prolactin | Several | Not a feedback loop |

- GH has dual control by GHRH and somatostatin
- TRH also nonspecifically stimulates prolactin
- A TSH-secreting tumor raises T3 and T4 and lowers TRH
- Continuous GnRH analog dosing desensitizes receptors and lowers LH and FSH, while pulsatile dosing stimulates

- E4 adds that dopamine is the only tonically inhibitory factor, that severing the stalk raises only prolactin, and that continuous GnRH desensitizes the pituitary

#### Retrieval prompts

- What happens to TRH when a pituitary tumor secretes TSH
- Which drug class lowers GH in acromegaly
- Why does long-term glucocorticoid use need a taper

### Pituitary Control by Hypothalamic Factors and Feedback

*How does the hypothalamus control each pituitary hormone, how does feedback limit it, and how do primary, secondary, and tertiary disease differ?*

*Also searched as* Anterior Pituitary Regulation · Master Gland Control

#### Rapid answer

- **The hypothalamus reaches the posterior lobe by neurons and the anterior lobe by a portal circulation that is low volume and single pass, which keeps hormone pulses intact**
- **Each anterior hormone has a specific hypothalamic factor, and all are tonically stimulated except prolactin, which dopamine tonically inhibits**
- **Peripheral hormones feed back negatively by long loops on the hypothalamus and pituitary, and prolactin is the relatively open-loop exception**

#### Control map

| Hypothalamic factor | Pituitary hormone | Action |
|---|---|---|
| **GnRH** | FSH and LH | Stimulates, continuous exposure desensitizes |
| **TRH** | TSH and prolactin | Stimulates, prolactin effect used as a clinical test |
| **CRH** | ACTH, β-LPH, β-endorphin | Stimulates |
| **GHRH and somatostatin** | GH | GHRH stimulates, somatostatin inhibits |
| **Dopamine** | Prolactin | Tonically inhibits |

- Severing the stalk lowers all anterior hormones except prolactin, which rises, the stalk effect
- Glycoprotein hormones FSH, LH, TSH, and hCG share one alpha chain, and the beta chain gives specificity and limits production
- Primary disease is the target gland, secondary the pituitary, and tertiary the hypothalamus
- Hypothalamic pulses carry information by amplitude and frequency, and constant exposure desensitizes
- The hypothalamus sets set points and takes part in feed-forward regulation

- E8 repeats that stalk disruption lowers all anterior hormones except prolactin, which the lecturer could not overemphasize

#### Retrieval prompts

- Why does a severed stalk raise only prolactin
- Why is the portal system low volume and single pass
- What do high thyroid hormone with high TSH suggest

### Hypothalamic Nuclei and Lesion Syndromes

*Which function is lost when a given hypothalamic nucleus is damaged?*

*Also searched as* Hypothalamic Lesions

#### Rapid answer

- **Lesion manifestations follow the nucleus affected**
- **Paraventricular and supraoptic lesions give DI and impaired lactation, arcuate lesions give hyperprolactinemia, and ventromedial lesions give hyperphagia**

#### Nucleus map

| Nucleus | Function | Lesion |
|---|---|---|
| **Preoptic** | GnRH, non-REM sleep, thermoregulation | Hypogonadism, sleep and temperature problems |
| **Paraventricular and supraoptic** | AVP, oxytocin, CRH, TRH | DI, impaired lactation |
| **Suprachiasmatic** | Circadian rhythm | Sleep and circadian disorders |
| **Anterior** | Cooling | Hyperthermia |
| **Arcuate** | GHRH, dopamine, appetite | Hyperprolactinemia, appetite change |
| **Ventromedial** | Satiety | Hyperphagia, weight gain |
| **Dorsomedial** | Emotion | Docility |
| **Mammillary bodies** | Memory | Memory impairment |
| **Posterior** | Heat conservation | Poikilothermia |

- Fröhlich syndrome is obesity, poor growth and genital development, and delayed puberty from a hypothalamic tumor, more often in boys
- Primary hypothalamic tumors are rare, gliomas are common in children, and metastases are common in adults

### POMC Derivatives and Melanocortin Signaling

*Why do ACTH, MSH, and beta-endorphin rise together, and why do both Addison disease and MC4R agonist therapy darken the skin?*

*Also searched as* POMC ACTH MSH · MC4R Pathway

#### Rapid answer

- **ACTH, MSH, and beta-endorphin all derive from the precursor POMC**
- **MSH and excess ACTH act on melanocortin receptors on melanocytes, so pigmentation rises**
- **Hypothalamic POMC neurons make alpha-MSH, which activates MC4R to cut appetite and raise energy expenditure**

#### Pathway

| Step | Detail as taught |
|---|---|
| **Leptin** | Stimulates hypothalamic POMC neurons |
| **Alpha-MSH** | Binds MC4R in the paraventricular nucleus |
| **MC4R activation** | Reduces appetite and raises energy expenditure |
| **MC4R or POMC pathway mutation** | Hyperphagia and obesity |
| **Setmelanotide** | MC4R agonist for POMC or LEPR deficiency, side effect hyperpigmentation |

- Elevated ACTH in Addison disease causes hyperpigmentation by the same receptors
- CRH indirectly stimulates MSH and beta-endorphin production through the shared precursor

- E4 adds that all POMC derivatives arise from one prohormone, that only ACTH has a clearly defined role, and that excess ACTH or POMC can cause MSH-like pigmentation
- E24 attributes Addison pigmentation to high POMC-derived ACTH with MSH, prominent in creases and mucosa, while pituitary Cushing disease has minimal pigment and very high ectopic ACTH can darken the skin

#### Retrieval prompts

- Why does setmelanotide cause skin darkening
- Which hormone family explains Addison hyperpigmentation

### Growth Hormone and Prolactin Physiology

*How are GH and prolactin regulated, what do they do, and why is prolactin the exception to hypothalamic stimulation?*

*Also searched as* GH and IGF-1 Actions · Prolactin and Lactation

#### Rapid answer

- **GH needs GHRH and thyroid hormone, is inhibited by somatostatin and IGF-1, acts directly and through liver IGF-1, and is diabetogenic over hours**
- **Prolactin is inhibited tonically by dopamine, stimulated by TRH and suckling, and has no product feedback**
- **Prolactin makes milk for the next feeding, oxytocin ejects milk in the current feeding, and high prolactin inhibits GnRH**

#### Comparison

| Feature | GH | Prolactin |
|---|---|---|
| **Main control** | GHRH up, somatostatin down, ghrelin up | Dopamine down, TRH and suckling up |
| **Feedback** | IGF-1 negative feedback | Open loop |
| **Targets** | Bone, liver, muscle, fat | Mammary gland, hypothalamus |
| **Excess** | Gigantism before and acromegaly after epiphyseal closure | Galactorrhea, hypogonadism, infertility |
| **Half-life** | About 6 to 20 minutes, pulsatile | About 20 to 30 minutes |

- IGF-1 has a half-life of about 20 hours, so it indexes GH activity
- In the fed state GH with high insulin gives IGF-1 and growth, and in fasting low IGF-1 gives a catabolic state
- Pregnancy estrogen raises prolactin but blocks its milk-making action
- Prolactin delays menstrual cycling in breastfeeding by slowing the GnRH pulse generator

- E6 treatment links are recombinant GH while growth plates are open, mecasermin for Laron syndrome, pegvisomant, octreotide, and cabergoline for prolactinoma

- Peer-shared answer (Sharing Answers item 3) says stress raises GH but chronic illness, restrictive eating, or chronic stress still stunt growth because lost pulsatility, receptor desensitization, and GH resistance make high GH not bioactive
- Peer-shared answer (Sharing Answers item 4) says children with congenital hypopituitarism are normal in length and weight at birth because maternal calories and insulin, and not GH, drive intrauterine growth

- E8 repeats the GH and prolactin physiology and adds IGF-1 half-life of 12 to 15 hours, the dual effector theory, fed versus fasting actions, and the lactation phases

#### Retrieval prompts

- Which marker best reflects GH secretion over time
- Why does lactation need both prolactin and oxytocin
- Why does a stalk lesion raise prolactin

### GH IGF-1 Growth and Metabolic Actions

*How do GH and IGF-1 share growth and metabolic roles, and why do GH and IGF-1 diverge in fasting?*

*Also searched as* Dual Effector Theory · Survival Over Growth

#### Rapid answer

- **GH and IGF-1 are a dual effector system at the growth plate, GH recruits chondrocytes and local or liver IGF-1 stimulates them, and neither fully replaces the other**
- **GH explains about plus or minus 30% of genetic growth potential, and nutrition and other hormones are also required**
- **Fed, GH raises liver IGF-1 for anabolic growth, and fasting, GH rises while IGF-1 falls, with lipolysis and glucose sparing, so survival comes over growth**

#### Comparison

| Feature | Fed state | Fasting state |
|---|---|---|
| **Insulin and nutrients** | High | Low |
| **GH and IGF-1** | GH acts on liver for IGF-1 | GH up, IGF-1 down |
| **Effect** | Protein synthesis and growth | Hormone-sensitive lipase, fatty acids, glucose spared for the CNS and red cells |

| Condition | GH | IGF-1 | Growth |
|---|---|---|---|
| **GH deficiency** | Low | Low | Proportionate short stature |
| **Laron syndrome** | High | Low | Short stature, IGF-1 partly helps |
| **Cretinism** | Reduced synthesis | Low | Short stature plus abnormal proportions and intellectual disability |
| **Gigantism or acromegaly** | High | High | Before or after plate closure |

- Growth hormone is diabetogenic, since it lowers insulin sensitivity and glucose uptake in muscle
- IGF-1 half-life is 12 to 15 hours against 20 to 30 minutes for GH, so it integrates GH pulses

- E9 repeats that GH is released by early sleep, hypoglycemia, exercise, and puberty, that IGF-1 is the integrated index, and that GH causes lipolysis and insulin resistance, with a stimulation test for deficiency and suppression test for excess

- **E20 says growth hormone is lipolytic, lowers peripheral insulin sensitivity for a glucose sparing action, drives renal glutamine breakdown to ammonia and glucose in long fasting, and raises lean mass through IGF-1 when calories are in excess**
- E20 says a growth hormone deficiency matters little for fuel regulation because glucagon and epinephrine make up the deficit

#### Retrieval prompts

- Why can GH be high while IGF-1 is low
- Which cells does GH act on directly at the growth plate
- How does Laron syndrome differ from GH deficiency

### Lactation Hormonal Control and Milk Ejection

*Why is there no milk in pregnancy, what starts lactation after delivery, and how do prolactin and oxytocin divide the work?*

*Also searched as* Prolactin and Oxytocin in Lactation · Initiation of Lactation

#### Rapid answer

- **Estrogen directs ducts and progesterone directs alveoli, and prolactin with hCS and sex steroids matures the breast while estrogen and progesterone block milk synthesis in pregnancy**
- **Lactation starts when placental delivery removes sex steroids and immediate nursing keeps basal prolactin high, and it is maintained by pulsatile suckling surges**
- **Prolactin makes milk for the next feeding and oxytocin contracts myoepithelial cells to eject it**

#### Comparison

| Hormone | Target | Action |
|---|---|---|
| **Estrogen** | Ducts | Proliferation, raises prolactin, blocks its milk effect |
| **Progesterone** | Alveoli | Lobulo-alveolar proliferation |
| **Prolactin** | Secretory epithelial cells | Milk synthesis and secretion |
| **Oxytocin** | Myoepithelial cells | Contraction and milk ejection |
| **Dopamine** | Lactotropes | Tonic inhibition of prolactin |

- Suckling lowers dopamine through a spinal cord and hypothalamic pathway, so prolactin rises in an open loop that ends when nursing stops
- High prolactin inhibits GnRH, delaying cycles in breastfeeding and causing amenorrhea, anovulation, or erectile dysfunction in prolactinoma
- A stalk lesion raises prolactin because dopamine inhibition is lost, while other pituitary hormones fall

#### Retrieval prompts

- Why does pregnancy not produce milk
- What must happen at delivery to start lactation
- Which cell type does oxytocin act on

### Acromegaly Diagnosis and Treatment

*How is acromegaly screened, confirmed, and treated, and what does a failed GH suppression mean?*

*Also searched as* Acromegaly Workup · GH Suppression Test

#### Rapid answer

- **Screen with IGF-1 at any time of day, because a random GH is not diagnostic and a normal IGF-1 essentially excludes acromegaly**
- **Confirm with a 75 g oral glucose tolerance test, where a GH nadir under 1.0 ng/mL is normal and over 2.0 ng/mL occurs in 85% of acromegaly**
- **Transsphenoidal resection is first line, with somatostatin analogs, dopamine agonists, a GH receptor antagonist, or radiation as adjuncts**

#### Comparison

| Surgical cure | Rate |
|---|---|
| **Microadenoma with low GH and IGF-1 excess** | Over 85% |
| **Macroadenoma** | 40 to 50% |
| **Macroadenoma with GH over 30 ng/mL or cavernous sinus invasion** | 20% |

- IGF-1 falls with age and is lower in women, so use an age- and sex-specific range
- Features are macrognathia, prognathism, coarse face, macroglossia, deep voice, acral enlargement, and thick skin with skin tags
- Acral enlargement occurs in 86% and maxillofacial changes in 74% of presentations
- A suspected autonomous hormone-making tumor is screened with a suppression test, and an unsuppressed hormone is a positive test

#### Retrieval prompts

- Why is IGF-1 the screen and glucose suppression the confirmation
- Why do cure rates fall with tumor size and GH level

### Pituitary Neuroendocrine Tumors and Hypopituitarism

*Which pituitary lesion explains a given mix of mass effect, hormone excess, and hormone deficiency?*

*Also searched as* PitNETs · Pituitary Adenomas · Hypopituitarism Causes

#### Rapid answer

- **PitNETs (formerly adenomas) are classified by lineage and hormone, with prolactinoma the most common functioning and gonadotroph the most common nonfunctioning tumor**
- **Mass effect gives bitemporal hemianopia and hypopituitarism, and loss of over 75% of the anterior gland loses GH first and prolactin last**
- **Prolactin above 200 ng/mL favors a prolactinoma, and a dopamine agonist is the first treatment**

#### Lesion map

| Lesion | Clue as taught |
|---|---|
| **Prolactinoma** | Galactorrhea and amenorrhea in women, larger tumors in men, dopamine agonists |
| **Somatotroph tumor** | Acromegaly or gigantism, IGF-1, failure of GH to suppress on a glucose test, surgery |
| **Corticotroph tumor** | Cushing disease, Crooke cell tumors are aggressive |
| **Lymphocytic hypophysitis** | Autoimmune, peripartum, mimics a PitNET, antibodies to thyroid |
| **Sheehan syndrome** | Postpartum hemorrhage and failure to lactate, posterior pituitary spared |
| **Pituitary apoplexy** | Worst headache of life with visual defects, emergency |
| **Empty sella** | CSF-filled sella, often asymptomatic |
| **Craniopharyngioma** | Rathke pouch remnant, adamantinomatous in children, papillary in adults |
| **Rathke cleft cyst** | Benign cyst, usually incidental |

- Loss of the reticulin framework separates neoplasia from hyperplasia
- Micro is under 1 cm and macro is over 1 cm, and nonfunctioning does not mean asymptomatic
- Congenital causes are septo-optic dysplasia, holoprosencephaly, Kallmann syndrome, hypoplasia, and stalk interruption, and growth failure comes first

- E6 treats prolactinoma with cabergoline in about 85% of cases, and acromegaly with octreotide or pegvisomant, with dopamine agonists helping only if prolactin is co-secreted

- E9 gives prolactinoma first, acromegaly second, and Cushing disease third among functional tumors, and replace steroids before thyroid hormone before and after pituitary surgery

- **E11 classes adenomas as microadenomas up to 1 cm and macroadenomas over 1 cm, and says nonfunctioning adenomas usually arise from gonadotropin-secreting cells**
- **E11 says pituitary apoplexy is sudden hemorrhage into an adenoma with acute severe headache, vision impairment, and cranial nerve deficits, and a prolactinoma is treated with a dopamine agonist and not surgery**

#### Retrieval prompts

- Which hormone is lost first in compression of the anterior pituitary
- How does Sheehan syndrome differ from lymphocytic hypophysitis
- Which craniopharyngioma type has BRAF V600E

### Hypopituitarism Evaluation and Replacement

*How is each lost pituitary axis confirmed, and how is each end hormone replaced in the right order?*

*Also searched as* Hypopituitarism Workup · Central Hormone Deficiency Replacement

#### Rapid answer

- **Hypopituitarism is loss of some or all anterior pituitary hormones, with GH and gonadotropins lost first and ACTH and TSH later**
- **Confirm each axis by measuring the pituitary hormone with its target organ hormone, since a low end hormone with a low or inappropriately normal pituitary hormone means central disease**
- **Start glucocorticoid replacement before levothyroxine**

#### Comparison

| Axis | Confirming findings | Replacement |
|---|---|---|
| **Adrenal** | Morning cortisol 3 mcg/dL or less, or under 18 after cosyntropin, with low or inappropriately normal ACTH | Hydrocortisone or prednisone, dosed to avoid Cushing syndrome |
| **Thyroid** | Low free T4 with low or inappropriately normal TSH | Levothyroxine to the upper normal free T4 |
| **Gonadal** | Low estradiol with unelevated FSH, low FSH after menopause, or low testosterone with unelevated LH | Estrogen with progesterone or testosterone, or gonadotropins when fertility is wanted |
| **Growth hormone** | Low IGF-1 and an abnormal stimulation test with insulin hypoglycemia, glucagon, or macimorelin | Recombinant GH to improve body composition and possibly quality of life |

- Central adrenal insufficiency has no hyperkalemia, salt wasting, or hyperpigmentation, unlike primary disease
- Prolactin can be high with stalk compression and low with pituitary hemorrhage or infarction
- Causes are hypothalamic mass or infiltrative lesions and pituitary adenoma, surgery, irradiation, hypophysitis, hemochromatosis, Sheehan syndrome, apoplexy, and mutations

#### Retrieval prompts

- Why is cortisol replaced before thyroid hormone
- Which two values together confirm central hypothyroidism

### GnRH Analogs and Gonadotropin Therapy

*How do GnRH superagonists, GnRH antagonists, and gonadotropin preparations act, and where does each fit in IVF and prostate cancer treatment?*

*Also searched as* Leuprolide Versus Degarelix · IVF Hormone Sequence

#### Rapid answer

- **Natural GnRH needs pulses, and continuous superagonist exposure first stimulates then desensitizes the receptor, which gives chemical castration**
- **Antagonists block the receptor, so there is no early LH or testosterone rise and castration is faster**
- **hCG acts like LH, FSH preparations stimulate follicles, and the agent type must be matched to the indication**

#### Comparison

| Feature | Leuprolide (superagonist) | Degarelix (antagonist) |
|---|---|---|
| **Early effect** | LH rise and testosterone flare, 65% surge on the chart | No rise, 96% testosterone fall at day 3 |
| **Name ending** | -relin, leuprolide excepted | -relix |
| **Dosing** | Depot for 1 to 12 months | Daily or every 4 to 28 days |
| **Adverse effects** | Flare of prostate cancer symptoms, osteoporosis | Osteoporosis with chronic use, flare absent |

| IVF step | Agent | Purpose |
|---|---|---|
| **Block endogenous LH and FSH** | GnRH agonist or antagonist | Controlled stimulation, no premature LH surge |
| **Stimulate follicles** | FSH preparation such as follitropin beta | Many follicles mature |
| **Trigger ovulation** | hCG | Mimics LH surge, retrieval about 36 hours later |
| **Prepare endometrium** | Progesterone | Implantation, placenta later supplies hormones |

- Castration-resistant prostate cancer reflects adrenal androgens, so abiraterone blocks CYP17A1 and androgen receptor antagonists block residual androgens
- Gonadotropin risks are ovarian hyperstimulation syndrome and multiple births

- Peer-shared answer (Sharing Answers item 1) uses pulsatility to explain treatment, since continuous GnRH analogues in precocious puberty, prostate cancer, endometriosis, and IVF downregulate the hypothalamic-pituitary-gonadal axis and stop estrogen and testosterone production

#### Retrieval prompts

- Why does leuprolide cause an early flare
- Which agent triggers ovulation in IVF
- Why does abiraterone need glucocorticoid replacement

*Further reading:* [[Endo/Other/Study Material/Concepts/Hypothalamic-Pituitary Axis Releasing and Inhibiting Hormones|Hypothalamic-Pituitary Axis Releasing and Inhibiting Hormones]] · [[Endo/Other/Study Material/Concepts/Pituitary Control by Hypothalamic Factors and Feedback|Pituitary Control by Hypothalamic Factors and Feedback]] · [[Endo/Other/Study Material/Concepts/Hypothalamic Nuclei and Lesion Syndromes|Hypothalamic Nuclei and Lesion Syndromes]] · [[Endo/Other/Study Material/Concepts/POMC Derivatives and Melanocortin Signaling|POMC Derivatives and Melanocortin Signaling]] · [[Endo/Other/Study Material/Concepts/Growth Hormone and Prolactin Physiology|Growth Hormone and Prolactin Physiology]] · [[Endo/Other/Study Material/Concepts/GH IGF-1 Growth and Metabolic Actions|GH IGF-1 Growth and Metabolic Actions]] · [[Endo/Other/Study Material/Concepts/Lactation Hormonal Control and Milk Ejection|Lactation Hormonal Control and Milk Ejection]] · [[Endo/Other/Study Material/Concepts/Acromegaly Diagnosis and Treatment|Acromegaly Diagnosis and Treatment]] · [[Endo/Other/Study Material/Concepts/Pituitary Neuroendocrine Tumors and Hypopituitarism|Pituitary Neuroendocrine Tumors and Hypopituitarism]] · [[Endo/Other/Study Material/Concepts/Hypopituitarism Evaluation and Replacement|Hypopituitarism Evaluation and Replacement]] · [[Endo/Other/Study Material/Concepts/GnRH Analogs and Gonadotropin Therapy|GnRH Analogs and Gonadotropin Therapy]] · [[Endo/Other/Study Material/Topics/Endo - Physiology|Physiology Topic]] · [[Endo/Other/Study Material/Concepts/Primary Secondary and Tertiary Endocrine Disorders|Primary, Secondary, Tertiary]] · [[Endo/Other/Study Material/Concepts/Appetite Hormones and Hypothalamic Nuclei|Appetite Hormones and Hypothalamic Nuclei]] · [[Endo/Other/Study Material/Topics/Endo - Pathology|Pathology Topic]] · [[Endo/Other/Study Material/Concepts/Hormone Integration in Exercise and Fuel Switching|Hormone Integration in Exercise and Fuel Switching]] · [[Endo/Other/Study Material/Concepts/Feedback Loops and Hormone Secretion Patterns|Feedback Loops and Hormone Secretion Patterns]] · [[Endo/Other/Study Material/Topics/Endo - Diagnostics|Diagnostics Topic]] · [[Endo/Other/Study Material/Concepts/Embryologic Origins of Endocrine Tissues|Embryologic Origins of Endocrine Tissues]] · [[Endo/Other/Study Material/Concepts/Peptide and Protein Hormone Pharmacology|Peptide and Protein Hormone Pharmacology]] · [[Endo/Other/Study Material/Topics/Endo - Pharmacology|Pharmacology Topic]] · [[EX.4 Hypothalamic-Pituitary Axis - Detailed Notes|EX.4 detailed note]] · [[Endo/Lecture/E4 Physiology of the Hypothalamus and Pituitary - Detailed Notes|E4 detailed note]] · [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes|E5 detailed note]] · [[Endo/Lecture/E8 Physiology of Growth Hormone and Prolactin - Detailed Notes|E8 detailed note]] · [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes|E24 detailed note]] · [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes|E6 detailed note]] · [[Endo/Lecture/E20 Physiology of Energy Homeostasis - Integration of Metabolism - Detailed Notes|E20 detailed note]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes|E9 detailed note]] · [[Endo/Lecture/E11 Pituitary Diseases - Detailed Notes|E11 detailed note]]


## 3. Posterior pituitary and water balance

*The posterior pituitary comes next, where the same hypothalamic control works through vasopressin and water balance*

```mermaid
flowchart LR
    N0["<b>Vasopressin physiology</b><br/>1 concept"]
    N1["<b>Deficiency and excess</b><br/>2 concepts"]
    N2["<b>Workup and correction</b><br/>2 concepts"]
    N0 --> N1
    N1 --> N2
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class N0,N1,N2 a
```

*Schematic · how the concepts in this domain build on one another*

| Concept | Question it answers |
|---|---|
| **Vasopressin Actions and Water Balance Regulation** | What stimulates ADH, what do its receptors do, and how does it set urine concentration? |
| **AVP Deficiency Versus SIADH** | From urine volume, serum sodium, and urine concentration, how do you tell too little ADH from too much? |
| **Postoperative Triphasic AVP Response** | Why can DI, SIADH, and permanent DI follow hypothalamic or pituitary surgery, and why should long-acting desmopressin be avoided early? |
| **Polyuria and Polydipsia Workup** | How are AVP deficiency, AVP resistance, primary polydipsia, and glucose or calcium causes separated in a child with polyuria and polydipsia? |
| **Hypernatremia Evaluation and Correction** | How is hypernatremia sorted by volume status and cause, how is the free-water deficit corrected, and why must chronic hypernatremia be lowered slowly? |

### Vasopressin Actions and Water Balance Regulation

*What stimulates ADH, what do its receptors do, and how does it set urine concentration?*

*Also searched as* ADH Actions and Release · Vasopressin Receptors V1A V1B V2

#### Rapid answer

- **ADH is made in the SON and PVN and stored in the posterior pituitary, and release rises with high osmolality, low effective volume, and angiotensin II**
- **V1A constricts arterioles, V1B releases ACTH, and V2 inserts aquaporins in the collecting duct**
- **High ADH gives concentrated urine and lowers serum osmolality, and low ADH gives dilute urine**

#### Map

| Receptor | Site | Action |
|---|---|---|
| **V1A** | Arteriolar smooth muscle, vascular endothelium | Vasoconstriction, von Willebrand factor release |
| **V1B** | Anterior pituitary | ACTH release, cortisol |
| **V2** | Collecting duct principal cells | Aquaporin phosphorylation and luminal insertion |

- No ADH gives urine as dilute as 50 mOsm/kg with more than 3 L per day
- ADH present allows urine up to 1200 mOsm/kg and under a liter per day
- Cortisol inhibits ADH release and ANP blocks its collecting duct effect
- Congestive heart failure has high volume but low effective circulating volume

- E7 adds AVP release at about 280 mOsm/kg before thirst at about 288 to 294, V2 insertion of aquaporin-2 through cAMP and protein kinase A, and urine ranging from 50 to 1,000 mOsm/L or more

- **E13 says V1 receptors mediate vasoconstriction and platelet aggregation, V2 receptors in the collecting duct insert aquaporin-2 and release von Willebrand factor and factor VIII, so desmopressin treats hemophilia and von Willebrand disease type 1, and excess desmopressin causes hyponatremia**

#### Retrieval prompts

- Which receptor makes the kidney concentrate urine
- Why does angiotensin II raise ADH

### AVP Deficiency Versus SIADH

*From urine volume, serum sodium, and urine concentration, how do you tell too little ADH from too much?*

*Also searched as* Central Diabetes Insipidus Versus SIADH · ADH Excess and Deficiency

#### Rapid answer

- **AVP deficiency gives polyuria, dilute urine, dehydration, and hypernatremia, and DDAVP treats it**
- **SIADH gives water retention, hyponatremia, low serum osmolality, and inappropriately concentrated urine, and fluid restriction treats it**

#### Comparison

| Feature | AVP deficiency | SIADH |
|---|---|---|
| **ADH** | Low | High despite low osmolality |
| **Serum sodium** | High | Low |
| **Urine** | Dilute, large volume | Concentrated, urine sodium high |
| **Volume status** | Dehydration | Normal or slightly high, no edema |
| **Causes** | CNS tumor, brain surgery, head trauma | CNS and lung disease, drugs, ectopic ADH from small cell lung carcinoma |
| **Management** | DDAVP | Fluid restriction, hypertonic saline if severe, tolvaptan, slow correction |

- Nephrogenic diabetes insipidus is resistance to ADH at the kidney, so ADH is normal or high
- Rapid sodium correction risks osmotic demyelination syndrome

- E5 adds water deprivation testing, where urine osmolality rises with a synthetic AVP analog in central DI but not in nephrogenic DI, copeptin as a stable marker, and gestational DI from placental vasopressinase

- E6 adds desmopressin as a V2 selective agonist with fatal hyponatremia risk, and tolvaptan and conivaptan as vasopressin receptor antagonists

- E7 adds the causes of deficiency and resistance, the postoperative triphasic response (DI, SIADH, permanent DI), and the water deprivation and copeptin workup

#### Retrieval prompts

- Which lab pattern separates SIADH from a water-drinking contest
- Why is there no edema in SIADH

### Postoperative Triphasic AVP Response

*Why can DI, SIADH, and permanent DI follow hypothalamic or pituitary surgery, and why should long-acting desmopressin be avoided early?*

*Also searched as* Triple Phase Response

#### Rapid answer

- **Phase 1 is DI for 0.5 to 2 days from edema and reduced vascularity impairing release of stored AVP**
- **Phase 2 is SIADH for 1 to 10 days as dying neurons release stored AVP, and a longer phase 2 suggests permanent loss**
- **Phase 3 is permanent DI after loss of about 80 to 90% of AVP neurons and needs long-term treatment**

#### Comparison

| Phase | Condition | Cause | Duration | Sodium and urine |
|---|---|---|---|---|
| **1st** | DI | Edema, reduced vascularity | 0.5 to 2 days | High sodium, high urine output |
| **2nd** | SIADH | Necrosis and stored AVP release | 1 to 10 days | Low sodium, low urine output |
| **3rd** | DI | Cell loss | Permanent | High sodium, high urine output |

- Distinguish phase 1 from excretion of intraoperative IV fluid by serum sodium and osmolality
- Avoid long-acting desmopressin in the first 48 to 72 hours after hypothalamic or pituitary injury because SIADH may follow and fluid overload can worsen
- The transition between phases is unpredictable and patients can move back and forth

- Peer-shared answer (Sharing Answers item 2) links the response to AVP being made in the hypothalamus and stored in the posterior pituitary, and asks whether a patient discharged in phase 2 could decompensate at home if the response is not suspected

#### Retrieval prompts

- Why is phase 2 SIADH-like
- Why is dDAVP delayed after surgery
- Which phase signals permanent deficiency

### Polyuria and Polydipsia Workup

*How are AVP deficiency, AVP resistance, primary polydipsia, and glucose or calcium causes separated in a child with polyuria and polydipsia?*

*Also searched as* Water Deprivation Test · Copeptin Testing

#### Rapid answer

- **Intake over 2 L/m² per day with serum osmolality over 300 and urine osmolality under 300 means a vasopressin defect, and urine over 600 or serum under 270 means no DI**
- **Aqueous vasopressin that about doubles urine osmolality shows AVP deficiency, and little response shows renal resistance**
- **Copeptin can replace water deprivation, with a baseline over 21.4 pmol/L diagnosing nephrogenic DI and hypertonic saline stimulated copeptin under 4.9 pmol/L pointing to central DI**

![[Endo/Other/Media/Concept Diagrams/Polyuria Polydipsia Workup.excalidraw.svg|800]]

*Editable source: [[Endo/Other/Media/Concept Diagrams/Polyuria Polydipsia Workup.excalidraw.md|open in Excalidraw]]. Diagram based on this concept note and its linked lecture sources.*

#### Comparison

| Condition | Serum osmolality | Urine osmolality | Response to aqueous vasopressin |
|---|---|---|---|
| **AVP deficiency** | Over 300 | Low | About doubles |
| **AVP resistance** | Over 300 | Low | Minimal |
| **Primary polydipsia** | Under 270 or low normal | Over 600 on testing | Not needed |
| **Partial AVP deficiency** | Rising | Intermediate | Variable |

- Exclude hyperglycemia, hypercalcemia, and hypokalemia first
- Stop the water deprivation test for vital sign change and not weight loss alone
- The slide and the transcript differ on the urine cutoff of 300 versus 600, which the E7 note records

#### Retrieval prompts

- Which findings rule out DI
- Why does primary polydipsia give a blunted concentrating response
- Why is copeptin high in nephrogenic DI

### Hypernatremia Evaluation and Correction

*How is hypernatremia sorted by volume status and cause, how is the free-water deficit corrected, and why must chronic hypernatremia be lowered slowly?*

*Also searched as* Free-Water Deficit · Idiogenic Osmoles

#### Rapid answer

- **Assess volume first, since hypovolemic hypernatremia from free-water loss or poor intake is the usual pattern and euvolemic or hypervolemic hypernatremia usually means salt overload**
- **The free-water deficit is 0.6 times lean body weight times (measured sodium minus 140) over 140, given as half normal or quarter normal saline**
- **Lower sodium no faster than 0.5 mmol/L per hour, or 10 to 12 mmol/L per day, because idiogenic osmoles make cells swell and cause cerebral edema if correction is fast**

#### Comparison

| Pattern | Examples | Next step |
|---|---|---|
| **Free-water loss** | Skin (burns, sweating), lungs, GI losses, osmotic diuresis, AVP deficiency or resistance | Correct deficit, treat cause |
| **Inadequate intake** | Newborns unable to feed, sick infants, neurologically devastated children, adipsia | Correct deficit, provide water |
| **Salt overload** | Concentrated formula, salt poisoning, hypertonic saline | Stop the cause |

- Kidney causes need urine osmolality, and under 600 with serum over 300 points to AVP deficiency or resistance after excluding hyperglycemia, hypokalemia, and hypercalcemia
- Severe hypovolemia or shock gets isotonic resuscitation before free-water correction

#### Retrieval prompts

- Why does fast correction of chronic hypernatremia harm the brain
- Which causes of hypernatremia are euvolemic or hypervolemic
- What is the sodium denominator in the free-water deficit formula

*Further reading:* [[Endo/Other/Study Material/Concepts/Vasopressin Actions and Water Balance Regulation|Vasopressin Actions and Water Balance Regulation]] · [[Endo/Other/Study Material/Concepts/AVP Deficiency Versus SIADH|AVP Deficiency Versus SIADH]] · [[Endo/Other/Study Material/Concepts/Postoperative Triphasic AVP Response|Postoperative Triphasic AVP Response]] · [[Endo/Other/Study Material/Concepts/Polyuria and Polydipsia Workup|Polyuria and Polydipsia Workup]] · [[Endo/Other/Study Material/Concepts/Hypernatremia Evaluation and Correction|Hypernatremia Evaluation and Correction]] · [[Endo/Other/Study Material/Topics/Endo - Physiology|Physiology Topic]] · [[Endo/Other/Study Material/Topics/Endo - Pathology|Pathology Topic]] · [[Endo/Other/Study Material/Concepts/Prohormone Processing and Surrogate Markers|Prohormone Processing and Surrogate Markers]] · [[Endo/Other/Study Material/Topics/Endo - Diagnostics|Diagnostics Topic]] · [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes|E7 detailed note]] · [[EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes|EX.5 detailed note]] · [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes|E13 detailed note]] · [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes|E6 detailed note]] · [[Endo/Lecture/E5 Pathology of Hypothalamus and Pituitary - Detailed Notes|E5 detailed note]]


## 4. Thyroid

*The thyroid applies the axis logic to a gland with its own synthesis, transport, testing, and treatment steps*

```mermaid
flowchart LR
    N0["<b>Synthesis, transport, and action</b><br/>3 concepts"]
    N1["<b>Testing and disease</b><br/>3 concepts"]
    N2["<b>Nodules and cancer</b><br/>2 concepts"]
    N0 --> N1
    N1 --> N2
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class N0,N1,N2 a
```

*Schematic · how the concepts in this domain build on one another*

| Concept | Question it answers |
|---|---|
| **Thyroid Hormone Synthesis and Its Interference** | Which step makes thyroid hormone, which enzyme runs it, and where do iodine, drugs, and binding proteins interfere? |
| **Thyroid Hormone Transport and Action** | How do T4 and T3 travel in blood, become active in a cell, and change gene transcription, and why does TBG shift total but not free hormone? |
| **Thyroid Hormone Effects and Development** | What do thyroid hormones do to metabolism, the heart, the brain, and growth, and why does early deficiency cause permanent harm? |
| **Thyroid Function Test and Uptake Patterns** | From TSH, T4 and T3, antibodies, and radioactive iodine uptake, which thyroid disorder is present? |
| **Thyroiditis and Goiter Pathology Compared** | From the symptoms, TSH, antibodies, uptake, and the gland on gross and microscopic examination, which non-neoplastic thyroid disease is present? |
| **Antithyroid Drugs and Thyroid Hormone Therapy** | Which drug treats each thyroid disorder, at which step does it act, and what are its main cautions? |
| **Thyroid Nodule Work-up and Thyroid Cancer Staging** | Which test answers which question in a thyroid nodule, and how are staging, recurrence risk, and treatment matched to the tumor? |
| **Thyroid Cancer Types and Molecular Genetics** | Which thyroid cancer fits the histology, spread, marker, and mutation? |

### Thyroid Hormone Synthesis and Its Interference

*Which step makes thyroid hormone, which enzyme runs it, and where do iodine, drugs, and binding proteins interfere?*

*Also searched as* Thyroid Synthesis Steps · Wolff-Chaikoff Effect

#### Rapid answer

- **Seven steps run from iodide trapping to proteolysis, and thyroid peroxidase oxidizes iodide, iodinates thyroglobulin, and couples MIT and DIT**
- **Excess iodine briefly turns off thyroid peroxidase (Wolff-Chaikoff)**
- **Glucocorticoids, beta-blockers, and propylthiouracil block peripheral T4 to T3 conversion**

#### Steps

| Step | What happens |
|---|---|
| **1 Iodide trapping** | Sodium-iodide symporter |
| **2 Thyroglobulin synthesis** | ER, secreted into colloid |
| **3 Iodide oxidation** | Thyroid peroxidase makes iodine |
| **4 Organification** | MIT and DIT form |
| **5 Coupling** | DIT plus DIT is T4, DIT plus MIT is T3 |
| **6 Endocytosis** | Colloid taken up into vesicles |
| **7 Proteolysis** | Lysosomes free hormone, MCT8 exports |

- **The lecturer in E10 specifically emphasizes familiarity with the seven steps**
- NIS sits on the basolateral membrane and pendrin on the apical membrane, dual oxidases make the hydrogen peroxide thyroid peroxidase needs, and coupling of MIT and DIT gives T3 while two DIT give T4
- TBG carries thyroid hormone, and pregnancy or estrogen pills change TBG and total levels
- Deiodinases give active T3 or inactive reverse T3
- **E12 teaches that NIS concentrates iodide 20 to 40 times the plasma level, perchlorate and thiocyanate block trapping by competing at NIS, and radioactive iodide is trapped the same way for imaging and treatment**
- **The Wolff-Chaikoff effect temporarily blocks hormone synthesis and release in an acute iodine overload, from sources such as contrast dye, amiodarone, or kelp, and Lugol iodine is used before surgery for hyperthyroidism and in thyroid storm because it also reduces gland vascularity**
- **Potassium iodide tablets in a nuclear emergency flood the gland so radioactive iodine is not taken up, and the opposite Jod-Basedow effect is an iodine load triggering hyperthyroidism in autonomous nodules or prior iodine deficiency**
- Lithium mainly blocks hormone release, and E12 says up to 80% of T4 is converted to T3 in peripheral organs

- **E15 says iodination and coupling by thyroid peroxidase are the steps to remember, and PTU and methimazole inhibit both, but their effect is delayed 3 to 4 weeks until the stored iodinated thyroglobulin is used up**
- E15 lists perchlorate and thiocyanate at iodide transport, colchicine, lithium, and iodide at colloid resorption, and PTU at T4 deiodination, and says perchlorate and thiocyanate are not used clinically
- E15 says high-dose iodide inhibits organification and proteolysis, so hormone release stops within 1 to 7 days but the gland escapes after 2 to 8 weeks, and it is given at least 1 hour after the thioamide

#### Retrieval prompts

- What does TPO do in three functions
- Why can iodinated contrast change thyroid tests

### Thyroid Hormone Transport and Action

*How do T4 and T3 travel in blood, become active in a cell, and change gene transcription, and why does TBG shift total but not free hormone?*

*Also searched as* Thyroid Hormone Binding and Receptors · Deiodinases and TBG

#### Rapid answer

- **The gland releases about 90% T4, 10% T3, and under 1% reverse T3, and T3 is the active hormone because it binds the thyroid hormone receptor with higher affinity**
- **D1 in liver and kidney and D2 in heart, skeletal muscle, fat, pituitary, and brain convert T4 to T3, and D3 makes inactive reverse T3**
- **More than 99% of T3 and T4 is bound to TBG, albumin, and transthyretin, so a change in TBG moves total hormone while free hormone and thyroid function stay normal**
- **T3 binds TR, usually as a heterodimer with RXR, and activates or represses transcription, and tissue D2 sets how responsive each cell is**

#### Transport and activation

| Step | Fact |
|---|---|
| **Release** | About 90% T4, 10% T3, under 1% reverse T3 |
| **Binding** | TBG, albumin, and transthyretin carry over 99% |
| **Half-life** | T4 8 days, T3 1 day |
| **Conversion** | D1 and D2 make T3, D3 makes reverse T3 |
| **Entry** | Carrier-mediated transport, T4 converted to T3 in the cell |
| **Action** | T3 on TR and RXR activates or represses genes |

| TBG change | Causes | Total T3 and T4 | Free T3 and T4 |
|---|---|---|---|
| **Increased** | Pregnancy, oral estrogen, acute hepatitis, X-linked trait | Higher | Normal |
| **Decreased** | Steroids, nephrotic syndrome, chronic hepatitis, glucocorticoids, testosterone | Lower | Normal |

- A cell with little D2 leaves TR and RXR unliganded with corepressors, so T3-responsive genes stay repressed
- A cell with high D2 makes T3 that binds TR and RXR, so the genes are activated
- Severe nephrotic syndrome can overwhelm compensation and cause hypothyroidism
- With age D1 and D2 activity and TSH fall, T4 stays unchanged, T3 falls, and reverse T3 rises

- **E15 says T3 is the active form and T4 is about 10% as potent, D1 and D2 activate T4 and D3 makes reverse T3, and TR forms TR:RXR heterodimers that repress genes without T3 and activate them with it**
- E15 gives T4 and T3 binding as above 99.96% and 99.6% with TBG as the main carrier, and says estrogen or pregnancy changes free hormone little when the axis is intact but patients on exogenous hormone need dose changes
- E15 says TR alpha is in heart, muscle, bone, and CNS and TR beta in liver, kidney, brain, and pituitary, and a TR beta agonist, resemitron as spelled on the slides, is approved for MASH without the cardiac effects of TR alpha agonists
- E15 says the lecturer deemphasizes the transcription machinery and TR distribution for exams

#### Retrieval prompts

- Why is free T4 normal in pregnancy
- Which enzyme makes reverse T3
- How does a low-D2 cell differ from a high-D2 cell

### Thyroid Hormone Effects and Development

*What do thyroid hormones do to metabolism, the heart, the brain, and growth, and why does early deficiency cause permanent harm?*

*Also searched as* Thyroid Hormone Actions · Cretinism and Congenital Hypothyroidism

#### Rapid answer

- **Thyroid hormone raises basal metabolic rate, oxygen consumption, protein turnover, lipolysis, and cardiac output, so excess gives weight loss despite eating and deficiency gives weight gain**
- **Excess shifts protein and lipid metabolism to net catabolism and lowers cholesterol and triglycerides, and very high levels break down muscle**
- **Thyroid hormone is essential for bone growth and brain development, so hypothyroidism before epiphyseal fusion gives short stature and long early deficiency gives permanent intellectual impairment**
- **The lecturer stresses measuring thyroid hormone in every newborn so treatment starts early**

#### Comparison

| Feature | Hyperthyroidism | Hypothyroidism |
|---|---|---|
| **Weight** | Falls despite more eating | Rises despite less eating |
| **Heat** | Heat intolerance, sweating | Cold intolerance |
| **Heart** | Higher rate, force, and output | Slower, lower output |
| **Sleep and mind** | Nervous, paranoid, poor sleep | 12 to 14 hours of sleep, lethargy, poor memory |
| **Lipids** | Cholesterol and triglycerides fall | Decreased lipid synthesis and degradation |

- Cretinism is mental disability, short stature, delayed motor development, coarse hair, and abdominal fat
- Treatment of congenital hypothyroidism at 4.5 years restores bone age and height but not mental capacity
- Thyroid hormone production rises 50% in pregnancy, and hCG has thyrotropic effects through the alpha subunit shared with TSH
- The fetus relies on maternal hormone until its own thyroid starts around 16 to 20 weeks

#### Retrieval prompts

- Why does hyperthyroidism cause weight loss despite a big appetite
- Which effect of early hypothyroidism is permanent
- Why is hCG thyrotropic in the first trimester

### Thyroid Function Test and Uptake Patterns

*From TSH, T4 and T3, antibodies, and radioactive iodine uptake, which thyroid disorder is present?*

*Also searched as* Thyroid Lab Patterns · TSH T4 RAIU Patterns

#### Rapid answer

- **TSH is the most sensitive early test, high in primary hypothyroidism and low in primary hyperthyroidism**
- **Secondary disease moves TSH, T4, and T3 together, all down in secondary hypothyroidism and all up in secondary hyperthyroidism**
- **Uptake is high and diffuse in Graves, focal in toxic nodules, and low in thyroiditis, iodine deficiency, and exogenous hormone**

![[Endo/Other/Media/Concept Diagrams/Thyroid Lab and Uptake Decision Tree.excalidraw.svg|800]]

*Editable source: [[Endo/Other/Media/Concept Diagrams/Thyroid Lab and Uptake Decision Tree.excalidraw.md|open in Excalidraw]]. Diagram based on this concept note and its linked lecture sources.*

#### Pattern table

| Disorder | TSH | T4 and T3 | Uptake | Clue |
|---|---|---|---|---|
| **Hashimoto thyroiditis** | High | T4 low | Low | TPO and Tg antibodies, heterogeneous US |
| **Graves disease** | Low | Markedly high | Diffuse, high | TRAb and TSI, proptosis |
| **Toxic adenoma or multinodular goiter** | Low | High | Focal, high | Hot nodules |
| **Subacute granulomatous thyroiditis** | Low early | High early | Low | Tender goiter, high ESR |
| **Exogenous hyperthyroidism** | Low | High | Absent | Supplements or thyroid-tissue meat |
| **Secondary hyperthyroidism** | High | High | High | TSH-making pituitary adenoma |
| **Pregnancy** | Low-normal | Total high, free T4 normal | Not indicated | High TBG |
| **Euthyroid sick syndrome** | Normal or low | Low T3 | Not indicated | Illness |

- **TSH with free T4 is enough to screen, and TSH is the best single test while the pituitary is intact**
- A TSH-secreting adenoma gives high TSH with high T3 and T4, and secondary hypothyroidism gives low TSH
- Stimulating TRAb testing can replace RAIU when the patient wants to avoid radiation
- Iodine contrast and iodide drugs can distort tests through the Wolff-Chaikoff effect
- **E12 sorts hyperthyroidism by RAIU and TSH, with high uptake and low TSH meaning overproduction in Graves disease, toxic multinodular goiter, or a toxic adenoma, and low uptake and low TSH meaning leakage from destructive thyroiditis or exogenous hormone, while a TSH-secreting tumor gives high uptake with a high or normal TSH**
- **TPO antibodies are in over 90% of Hashimoto thyroiditis and 60 to 80% of Graves disease, TRAb in about 90% of Graves disease, and thyroglobulin antibodies mainly track thyroid cancer**
- **Central hypothyroidism is an exception to TSH screening because free T4 can be low with a normal or low TSH, and serum thyroglobulin is high in destructive thyroiditis and low with exogenous hormone**
- Multinodular goiter gives patchy uptake, and toxic multinodular goiter gives hot nodules with suppressed surrounding tissue
- If TSH is abnormal, check free T4, plus free T3 when T3 toxicosis is suspected, then antibodies, and use RAIU or ultrasound only when the cause is not obvious

- **E15 says levothyroxine dosing is monitored by TSH and not by memorizing a range, and TSH is unreliable in central hypothyroidism where free T4 is used instead**
- E15 says overreplacement gives subclinical hyperthyroidism with a suppressed TSH and normal free T4 and T3, which predisposes to osteoporosis and fractures

- **E18 says a low TSH in a nodule leads to a radionuclide scan, where a hot nodule is autonomous and rarely malignant and a cold nodule is mostly benign with about 5 to 10% malignancy risk**
- E18 says thyroglobulin is not used to diagnose a new nodule and is a follow-up marker after thyroidectomy, with anti-Tg antibodies interfering

#### Retrieval prompts

- Which uptake pattern separates Graves from toxic multinodular goiter
- Why is free T4 normal in pregnancy

### Thyroiditis and Goiter Pathology Compared

*From the symptoms, TSH, antibodies, uptake, and the gland on gross and microscopic examination, which non-neoplastic thyroid disease is present?*

*Also searched as* Autoimmune Thyroid Disease and Goiter · Thyroiditis Comparison · Hashimoto Graves Goiter Comparison

#### Rapid answer

- **Hashimoto thyroiditis and Graves disease are mirror images, T cells and antibodies destroy the gland in Hashimoto and stimulating TSH-receptor antibodies drive it in Graves, and because the antibodies are non-monoclonal mixtures that wax and wane, the two can coexist or convert**
- **TSH is the screening test, then free T4, then antibodies, and radioactive iodine uptake separates overproduction (high uptake) from leakage or exogenous hormone (low uptake)**
- **Iodine deficiency makes a diffuse colloid goiter, chronic TSH stimulation makes it multinodular, and some nodules become autonomous in toxic multinodular goiter**

#### Comparison

| Disease | Mechanism and clue | Uptake | Pathology |
|---|---|---|---|
| **Graves disease** | **Stimulating TRAb, women 20 to 40, exophthalmos and pretibial myxedema, hyperthyroid** | **Diffuse, high** | **Beefy-red gland, tall columnar cells with papillary infoldings and scalloped colloid** |
| **Hashimoto thyroiditis** | **TPOAb over 90%, women 45 to 60, painless goiter then hypothyroidism, hashitoxicosis early** | **Low** | **Fish-flesh gross, germinal centers, Hürthle cells, reactive atypia** |
| **Postpartum thyroiditis** | **Painless within a year of delivery, hyper then hypo then recovery, normal ESR** | Low in the hyper phase | No germinal centers or Hürthle cells |
| **De Quervain thyroiditis** | **Painful after a viral infection, high ESR and CRP, self-limited** | Low early | **Granulomas with multinucleated giant cells** |
| **Riedel thyroiditis** | **Rock-hard fixed gland, IgG4-related, hoarseness, may cause hypoparathyroidism** | Low | **Fibrosis crosses the capsule, no Hürthle cells, IgG4-positive plasma cells** |
| **Colloid goiter** | **Iodine deficiency, dyshormonogenesis, pregnancy or puberty, euthyroid** | Not the focus | Distended follicles with fractured colloid and flat epithelium |
| **Multinodular goiter** | **Most common thyroid disease, four times more common in women, compressive symptoms** | **Patchy** | Cysts, hemorrhage, fibrosis, and calcification |
| **Toxic multinodular goiter** | **Plummer disease, autonomous nodules in older patients** | **Hot nodules with suppressed surrounding tissue** | As multinodular goiter |

- **The lecturer emphasizes TPOAb and TRAb as the more useful antibody tests, Hashimoto thyroiditis can coexist with or follow Graves disease, and Graves ophthalmopathy can persist after hormone levels normalize**
- Hashimoto atypia on aspiration can be reactive, Riedel thyroiditis can extend into the parathyroids, and low uptake with high hormone in hashitoxicosis and destructive thyroiditis is leakage and not synthesis
- **TPOAb is the most commonly ordered antibody, TRAb defines Graves disease, and thyroglobulin antibodies are used mainly after thyroid cancer and not for autoimmune disease**
- **Lid lag occurs with any thyrotoxicosis, while exophthalmos and pretibial myxedema are specific to Graves disease**
- **The most preventable cause of intellectual disability is iodine deficiency, so treat a woman with iodine-deficiency goiter, especially in pregnancy, to prevent cretinism**
- Fibrosis outside the capsule separates Riedel thyroiditis from fibrosing Hashimoto thyroiditis
- An asymmetric nodule may be cancer, and the slide quotes a cancer frequency of 25 to 60% in multinodular goiter against an overwhelmingly benign description of the same disease
- Management runs from levothyroxine for hypothyroidism, to methimazole then radioactive iodine then surgery for Graves disease, to observation or surgery for compressive goiters

- **E15 says thyroiditis is self-limited and is treated with supportive care, beta-blockers, NSAIDs, or corticosteroids and not radioactive ablation, and thioamides are generally ineffective because preformed hormone is released**
- E15 says Graves disease and toxic adenomas make hormone independent of TSH, and Graves disease is usually treated with radioactive iodine in the United States

#### Retrieval prompts

- Which microscopic finding separates Hashimoto thyroiditis from postpartum thyroiditis
- Why does Riedel thyroiditis mimic anaplastic carcinoma
- Why can Graves disease convert to hypothyroidism

### Antithyroid Drugs and Thyroid Hormone Therapy

*Which drug treats each thyroid disorder, at which step does it act, and what are its main cautions?*

*Also searched as* Levothyroxine and Thioamides · Hyperthyroidism Treatment · Hypothyroidism Treatment

#### Rapid answer

- **Levothyroxine treats hypothyroidism, is dosed by TSH, and is started slowly in older patients with possible heart disease**
- **Methimazole and PTU inhibit thyroid peroxidase and take 3 to 4 weeks, iodide stops hormone release in 1 to 7 days, and radioactive iodine destroys tissue**
- **Methimazole is preferred, PTU is used in the first trimester, and agranulocytosis is the most serious adverse effect of both**
- **Beta-blockers are used in every hyperthyroid state**

#### Comparison

| Drug or class | Step or target | Key points |
|---|---|---|
| **Levothyroxine (T4)** | Replaces hormone, converted to T3 by D1 and D2 | Once daily, half-life 7 days, empty stomach, TSH monitored, slow titration in the elderly |
| **Liothyronine (T3) and liotrix** | Active hormone directly | Potency 4 times T4, half-life 1 day, dosed 1 to 3 times daily |
| **Methimazole** | Thyroid peroxidase iodination and coupling | Preferred, once daily, faster euthyroidism, no D1 block, used after the first trimester |
| **Propylthiouracil** | Thyroid peroxidase and D1 | Boxed warning for hepatotoxicity, first trimester of pregnancy, twice-daily dosing on the slide |
| **Potassium iodide** | Organification and proteolysis, so release | Falls in 1 to 7 days, gland escapes after 2 to 8 weeks, give 1 hour after the thioamide |
| **Radioactive iodine (I-131)** | Taken up by NIS, destroys follicular cells | Graves disease in the United States, hypothyroid in 2 to 6 months, contraindicated in pregnancy |
| **Beta-blockers, diltiazem, or verapamil** | Adrenergic symptoms | All hyperthyroid states, and the calcium channel blockers if asthma prevents beta-blockers |
| **Teprotumumab** | IGF-1 receptor on orbital fibroblasts | Graves orbitopathy, 8 infusions every 3 weeks, very costly |

- Thioamides do not stop release of stored hormone, so thyroiditis that releases preformed hormone does not respond to them
- High-dose propranolol, PTU, and glucocorticoids also block peripheral T4 to T3 conversion
- Thyroid storm combines a thioamide, iodide, propranolol, and hydrocortisone, with iodide started only after the thioamide
- Radioactive iodine can worsen Graves orbitopathy through a rise in TRAb, so thioamides are preferred in active orbitopathy, and smoking should stop
- Myxedema coma needs an IV T4 load and IV corticosteroids
- Levothyroxine absorption falls with aluminum antacids, metabolism rises with carbamazepine, T4 to T3 conversion falls with amiodarone, and estrogens raise TBG
- Overtreatment gives subclinical hyperthyroidism, osteoporosis, and fractures

- **E15 gives radioactive iodine as the most common Graves treatment in the United States, while E12 lists methimazole first, then radioactive iodine, then surgery**

#### Retrieval prompts

- Why does methimazole take weeks to work and iodide take days
- Why is PTU used in the first trimester and methimazole later
- Which drugs lower levothyroxine effect and by what mechanism

### Thyroid Nodule Work-up and Thyroid Cancer Staging

*Which test answers which question in a thyroid nodule, and how are staging, recurrence risk, and treatment matched to the tumor?*

*Also searched as* Thyroid Nodule Evaluation · AJCC and ATA Risk · Thyroglobulin Surveillance

#### Rapid answer

- **The work-up runs history and exam, then TSH and ultrasound, then FNA if indicated, then selected tests, and each test answers one question**
- **A low TSH leads to a radionuclide scan, a hot nodule is rarely malignant, and a cold nodule is mostly benign, so cold does not prove cancer**
- **FNA shows papillary nuclei but cannot see capsular or vascular invasion, so follicular and oncocytic tumors need surgical histology**
- **Thyroglobulin follows treated differentiated cancer and is not a test for a new nodule, and calcitonin and CEA follow medullary cancer**
- **AJCC staging predicts death and ATA risk predicts recurrence**

![[Endo/Other/Media/Concept Diagrams/Thyroid Nodule Test Selection.excalidraw.svg|800]]

*Editable source: [[Endo/Other/Media/Concept Diagrams/Thyroid Nodule Test Selection.excalidraw.md|open in Excalidraw]]. Diagram based on this concept note and its linked lecture sources.*

#### Comparison

| Test or system | Question it answers | Caution |
|---|---|---|
| **TSH** | Is function normal or suppressed | Does not identify cancer |
| **Ultrasound** | Is it suspicious, and is it large enough for FNA | Structure only, with irregular margins, punctate foci, and taller-than-wide as clues |
| **FNA with Bethesda** | What do the cells show | Cannot see invasion, so indeterminate results need repeat FNA, molecular testing, or surgery |
| **Radionuclide scan** | Is the nodule overactive | Hot rarely malignant, cold 5 to 10% malignant |
| **Calcitonin, CEA, RET, metanephrines** | Medullary cancer, hereditary disease, pheochromocytoma | Check metanephrines before surgery in MEN2 |
| **Thyroglobulin with anti-Tg** | Residual or recurrent differentiated cancer | Normal tissue makes it, and antibodies interfere |
| **AJCC and TNM** | Risk of death, with age 55 as the cutoff | Does not predict recurrence |
| **ATA 2025 risk groups** | Low, low-intermediate, intermediate-high, or high chance of persistence or recurrence | Refined by dynamic risk assessment after treatment |

- Punctate microcalcifications on ultrasound correspond to psammoma bodies in papillary carcinoma
- Low-risk papillary cancer may be watched, lobectomy suits selected low-risk disease, total thyroidectomy and node dissection suit extensive disease, radioiodine is selective, and levothyroxine suppresses TSH to a target
- Medullary cancer gets surgery and RET inhibitors and no radioiodine, and anaplastic cancer gets airway assessment first and dabrafenib plus trametinib when BRAF V600E is present
- Radioiodine ablation needs a low-iodine state, iodine-123 images, and iodine-131 destroys tissue
- Redifferentiation aims to restore iodine uptake in iodine-refractory tumors

#### Retrieval prompts

- Why can FNA not separate follicular adenoma from carcinoma
- Why is thyroglobulin useless in medullary carcinoma
- What does AJCC predict and what does ATA predict

### Thyroid Cancer Types and Molecular Genetics

*Which thyroid cancer fits the histology, spread, marker, and mutation?*

*Also searched as* Papillary Follicular Medullary Anaplastic · Thyroid Carcinoma Comparison

#### Rapid answer

- **Papillary is most common, lymphatic, excellent prognosis, with Orphan Annie nuclei and BRAF or RET/PTC**
- **Follicular is hematogenous with capsule and vessel invasion and RAS or PAX8-PPARgamma**
- **Medullary arises from C cells with RET, calcitonin and CEA markers, and anaplastic is aggressive with TP53 and TERT**

#### Comparison

| Type | Spread | Treatment | Markers | Prognosis |
|---|---|---|---|---|
| **Papillary** | Lymphatic | Surgery with or without RAI, TSH suppression | Thyroglobulin, anti-Tg | Excellent |
| **Follicular** | Blood | Same | Same | Excellent |
| **Medullary** | Both | Surgery plus RET inhibitors, no RAI | Calcitonin, CEA | Variable |
| **Anaplastic** | Both | Multimodal | None listed | Poor |

- Childhood head and neck radiation and MEN2 raise risk
- BRAF V600E predicts RAI resistance and TERT promoter mutation predicts poor prognosis

- **E18 says papillary carcinoma is recognized by clear Orphan Annie nuclei, grooves, and pseudoinclusions with optional psammoma bodies and lymphatic spread, while follicular and oncocytic carcinoma are proven only by capsular or vascular invasion**
- **E18 gives BRAF V600E and RET or NTRK fusions for papillary, RAS-like changes and PAX8::PPARG for follicular, TP53 and TERT for anaplastic, and activating RET variants for medullary carcinoma**
- E18 says anaplastic carcinoma is an airway emergency with ineffective radioiodine, medullary carcinoma has amyloid and needs germline RET testing and pheochromocytoma screening, and primary thyroid lymphoma follows Hashimoto thyroiditis and needs core biopsy
- E18 says oncocytic carcinoma was formerly Hürthle cell carcinoma and has reduced but variable radioiodine uptake
- E18 says the lecturer wants gene associations recognized and signaling arrows not memorized

#### Retrieval prompts

- Which type spreads to lung and bone through blood
- Which marker follows medullary carcinoma

*Further reading:* [[Endo/Other/Study Material/Concepts/Thyroid Hormone Synthesis and Its Interference|Thyroid Hormone Synthesis and Its Interference]] · [[Endo/Other/Study Material/Concepts/Thyroid Hormone Transport and Action|Thyroid Hormone Transport and Action]] · [[Endo/Other/Study Material/Concepts/Thyroid Hormone Effects and Development|Thyroid Hormone Effects and Development]] · [[Endo/Other/Study Material/Concepts/Thyroid Function Test and Uptake Patterns|Thyroid Function Test and Uptake Patterns]] · [[Endo/Other/Study Material/Concepts/Thyroiditis and Goiter Pathology Compared|Thyroiditis and Goiter Pathology Compared]] · [[Endo/Other/Study Material/Concepts/Antithyroid Drugs and Thyroid Hormone Therapy|Antithyroid Drugs and Thyroid Hormone Therapy]] · [[Endo/Other/Study Material/Concepts/Thyroid Nodule Work-up and Thyroid Cancer Staging|Thyroid Nodule Work-up and Thyroid Cancer Staging]] · [[Endo/Other/Study Material/Concepts/Thyroid Cancer Types and Molecular Genetics|Thyroid Cancer Types and Molecular Genetics]] · [[Endo/Other/Study Material/Topics/Endo - Physiology|Physiology Topic]] · [[Endo/Other/Study Material/Concepts/Hormone Classes and Receptor Signaling Pathways|Hormone Classes and Receptor Signaling Pathways]] · [[Endo/Other/Study Material/Concepts/Growth Hormone and Prolactin Physiology|Growth Hormone and Prolactin Physiology]] · [[Endo/Other/Study Material/Topics/Endo - Diagnostics|Diagnostics Topic]] · [[Endo/Other/Study Material/Topics/Endo - Pathology|Pathology Topic]] · [[Endo/Other/Study Material/Topics/Endo - Pharmacology|Pharmacology Topic]] · [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes|E15 detailed note]] · [[EX.6 All About the Thyroid - Detailed Notes|EX.6 detailed note]] · [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes|E10 detailed note]] · [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes|E12 detailed note]] · [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes|E18 detailed note]]


## 5. Calcium, phosphate, and bone

*Calcium and bone repeat the hormone and feedback logic with PTH, vitamin D, and calcitonin, and extend it to tumor syndromes and drugs*

```mermaid
flowchart LR
    N0["<b>Hormones and calcium handling</b><br/>3 concepts"]
    N1["<b>Hypercalcemia and hypocalcemia</b><br/>3 concepts"]
    N2["<b>Parathyroid tumors and syndromes</b><br/>2 concepts"]
    N3["<b>Bone</b><br/>3 concepts"]
    N0 --> N1
    N1 --> N2
    N2 --> N3
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class N0,N1,N2,N3 a
```

*Schematic · how the concepts in this domain build on one another*

| Concept | Question it answers |
|---|---|
| **PTH Calcitriol and Calcitonin Actions** | What do PTH, calcitriol, and calcitonin each do to bone, kidney, and gut, and how is vitamin D activated? |
| **Vitamin D Synthesis and Activation** | How is vitamin D made, activated, and regulated, and what does calcitriol do in the gut and bone? |
| **Serum Calcium Fractions and pH Effects** | Why can total serum calcium look normal while ionized calcium is abnormal, and which test should be ordered? |
| **Hypercalcemia Mechanisms** | Given hypercalcemia, how do PTH, PTHrP, vitamin D, and urinary calcium separate the causes? |
| **Familial Hypocalciuric Hypercalcemia Versus Primary Hyperparathyroidism** | How is familial hypocalciuric hypercalcemia told from primary hyperparathyroidism, and why does it matter before surgery? |
| **Hypocalcemia Causes and Management** | Given a low calcium, how do PTH, magnesium, vitamin D, and the ECG decide the cause and the treatment? |
| **Parathyroid Tumors and Familial Hyperparathyroidism** | How do parathyroid hyperplasia, adenoma, and carcinoma differ, and which inherited syndrome and gene fits the parathyroid lesion? |
| **MEN Syndromes and Neuroendocrine Tumors Compared** | Which MEN syndrome or neuroendocrine tumor fits the organs involved and the hormone or marker? |
| **Bone Remodeling and PTH Timing** | How do osteoblasts, osteocytes, and osteoclasts remodel bone, and why does brief PTH build bone while sustained PTH resorbs it? |
| **Osteoporosis Diagnosis and Treatment Thresholds** | When does the E23 slide set call bone density osteoporosis, and when does it recommend pharmacologic fracture prevention? |
| **Osteoporosis and Paget Disease Drug Therapy** | Which drug treats osteoporosis or Paget disease, what does it target, and why do antiresorptives stabilize bone while anabolic drugs build it? |

### PTH Calcitriol and Calcitonin Actions

*What do PTH, calcitriol, and calcitonin each do to bone, kidney, and gut, and how is vitamin D activated?*

*Also searched as* Calcium Hormones · Vitamin D Activation

#### Rapid answer

- **PTH raises serum calcium and lowers serum phosphate, and stimulates renal 1-alpha-hydroxylase**
- **Calcitriol raises calcium and phosphate absorption in the gut, which PTH does only through calcitriol**
- **Calcitonin inhibits osteoclasts and lowers calcium**

#### Comparison

| Hormone | Bone | Kidney | Gut |
|---|---|---|---|
| **PTH** | More resorption through osteoblasts | Ca reabsorption up, phosphate reabsorption down | Indirect through calcitriol |
| **Calcitriol** | Osteoclast activity up | Ca and phosphate reabsorption up | Ca and phosphate absorption up |
| **Calcitonin** | Osteoclasts inhibited | Minimal | None |

- Liver 25-hydroxylase makes 25(OH)D, the status marker, and kidney 1-alpha-hydroxylase makes calcitriol
- 24-hydroxylase inactivates vitamin D, and sarcoid macrophages make calcitriol
- Phosphate is also set by FGF23, which is high in PHEX hypophosphatemic rickets

- **E16 says low ionized calcium is sensed by CaSR on parathyroid chief cells and in the thick ascending limb and distal tubule, where it controls renal calcium reabsorption**
- **E16 says calcitriol raises FGF23, which lowers phosphate reabsorption and 1-alpha hydroxylase, so unlike PTH it inhibits calcitriol production, and alpha-Klotho is the coreceptor**
- E16 says calcitriol acts through the nuclear VDR, which pairs with another nuclear receptor to regulate transcription, and 25-hydroxyvitamin D binds VDR poorly
- E16 says D3 is better absorbed, more stable, and more efficiently activated than D2, and oxalates and phytates inhibit calcium absorption
- **E16 says excess PTH gives hypercalcemia with low or low-normal phosphate because renal phosphate excretion offsets bone release**

- **E14 says PTH acts on the kidney in three ways, which separate calcium from phosphate through more distal tubule calcium reabsorption, less proximal tubule phosphate reabsorption, and more 1-alpha hydroxylase, and the lecturer calls the kidney the most important PTH site**
- **E14 says PTH receptors are on osteoblasts and not osteoclasts, and there are no PTH receptors in the gut, so PTH reaches the gut only through calcitriol**
- E14 says that without PTH about 90% of filtered phosphate is reabsorbed and with PTH about 60%, so PTH controls about 30% of the filtered load
- E14 says calcitonin from parafollicular C cells is not essential under normal conditions, and it lowers calcium by inhibiting osteoclasts
- E14 says brief PTH builds bone and sustained PTH resorbs it, see [[Endo/Other/Study Material/Concepts/Bone Remodeling and PTH Timing|Bone Remodeling and PTH Timing]] and [[Endo/Other/Study Material/Concepts/Vitamin D Synthesis and Activation|Vitamin D Synthesis and Activation]]

- **E19 says calcitonin binds osteoclast receptors to lower resorption and is a weak, rarely used osteoporosis drug that may relieve bone pain**
- E19 says glucocorticoids antagonize vitamin D and raise resorption, and FGF23 lowers gut absorption and bone mineralization

#### Retrieval prompts

- Why does PTH lower phosphate
- Which enzyme is stimulated by PTH, low calcium, and low phosphate

### Vitamin D Synthesis and Activation

*How is vitamin D made, activated, and regulated, and what does calcitriol do in the gut and bone?*

*Also searched as* Calcitriol Synthesis · 1-alpha Hydroxylase Regulation · Vitamin D D2 Versus D3

#### Rapid answer

- **Skin makes D3 when UV light opens the B ring of 7-dehydrocholesterol, and diet supplies D2 from plant ergosterol or D3**
- **The liver makes 25-OH-D, the major circulating form, and the kidney 1-alpha hydroxylase makes active 1,25-(OH)2-D**
- **PTH, low calcium, and low phosphate switch 1-alpha hydroxylase on, and calcitriol limits its own production**
- **The gut is the major target, and calcium supplements need adequate vitamin D**

#### Comparison

| Step or regulator | Result |
|---|---|
| UV light on skin | 7-dehydrocholesterol to previtamin D3, then vitamin D3 with temperature |
| Liver 25-hydroxylase | 25-OH-D3, inhibited by available vitamin D |
| Kidney 1-alpha hydroxylase | 1,25-(OH)2-D3, the major regulated step |
| Kidney 24-hydroxylase | Inactive 24,25-(OH)2-D3, favored by high phosphate or absent PTH |
| PTH | Switches 1-alpha hydroxylase on directly |
| Low phosphate | Lowers bone FGF23, which normally inhibits 1-alpha hydroxylase, so calcitriol rises |
| Calcitriol | Negative feedback on its own production |

- D2 has an extra double bond between positions 21 and 22 and about the same receptor affinity, so D2 and D3 are treated as equivalent, while D3 binds the carrier more tightly and lasts longer
- The active form is about 10 times as potent as 24,25-(OH)2-D3, and plasma levels are about 0.03 ug/L for the active form and 2 ug/L for the nearly inactive form
- The carrier is an alpha-globulin and the half-life is 1 to 3 days, with no controlled store
- Low phosphate corrects hypophosphatemia without PTH, because calcitriol raises phosphate absorption while PTH would waste phosphate in urine
- In the gut calcium enters through apical TRPV channels, is carried by calbindin, and leaves through the PMCA pump, and phosphate enters through NaPi-2b
- There are no PTH receptors in the gut, so PTH acts there only by raising calcitriol
- Bone mineralization needs vitamin D mainly to maintain calcium and phosphate, so its role is permissive
- Calcium absorption falls as intake rises, and vitamin D raises the fraction absorbed at any load
- Excess vitamin D from overdoing supplements causes hypercalcemia, and the lecturer says the broader immune, colon, and prostate effects are to be recognized and not memorized

- **E14 says FGF23 acts through its receptor with Klotho to inhibit 1-alpha hydroxylase, which agrees with E16 and adds the low-phosphate route that works without PTH**

#### Retrieval prompts

- Which enzyme is the major regulated step and where is it
- How can low phosphate raise calcitriol without PTH
- Why do calcium supplements come with vitamin D

### Serum Calcium Fractions and pH Effects

*Why can total serum calcium look normal while ionized calcium is abnormal, and which test should be ordered?*

*Also searched as* Ionized Calcium and Albumin · Total Versus Ionized Calcium

#### Rapid answer

- **About 50% of serum calcium is ionized, 45% is protein bound, and 5% is complexed to anions**
- **Acidemia raises ionized calcium and alkalemia lowers it, because H+ and calcium compete for albumin**
- **Order ionized calcium first when albumin or pH is abnormal**

#### Comparison

| State | Total Ca | Ionized Ca |
|---|---|---|
| **Hypoalbuminemia** | Low | Normal |
| **Hyperalbuminemia** | High | Normal |
| **Alkalemia (altitude)** | Normal | Low |
| **Acidosis** | Normal | High |
| **Citrate transfusion** | Normal | Low |

- Total range is 8.4 to 10.2 mg/dL and phosphate is 3.5 to 4.5 mg/dL
- Low ionized calcium causes cramps and spasms with Chvostek and Trousseau signs

- **E16 gives corrected calcium as measured calcium plus 0.8 times 4.0 minus serum albumin, and says to order albumin with every calcium and report the corrected value**
- E16 slide splits calcium into ionized 50%, protein bound 41%, and anion complexed 9%, which differs from the EX.7 split of 50%, 45%, and 5%
- E16 pseudohypocalcemia is low total calcium with normal ionized calcium in hypoalbuminemia, and in multiple myeloma high total calcium can be abnormal globulin binding or true osteolytic hypercalcemia
- **E16 says hyperventilation causes respiratory alkalosis, which lowers ionized calcium and gives perioral paresthesias and tetany with a normal total calcium**
- E16 ELS New works through 7.6 mg/dL total calcium with albumin 2.2 g/dL, which corrects to 9.04 mg/dL, displayed as 9.0 mg/dL on the slide, so the low uncorrected total calcium does not establish true hypocalcemia [E16 ELS New pp. 13–14]

- **E14 says to monitor free ionized calcium when a significant acidosis such as diabetic ketoacidosis is corrected, because falling hydrogen ion frees albumin sites and unmasks hypocalcemia**
- E14 gives plasma calcium as 4.3 to 5.3 mEq/L with about 50% free ionized, 10% bound but ultrafiltrable, and 40% bound to macromolecules, while EX.7 gives 45% protein-bound and 5% complexed and E16 gives different figures, so quote the lecture you are studying

#### Retrieval prompts

- Why does respiratory alkalosis cause symptoms with a normal total calcium
- What does hypoalbuminemia do to the total and ionized values

### Hypercalcemia Mechanisms

*Given hypercalcemia, how do PTH, PTHrP, vitamin D, and urinary calcium separate the causes?*

*Also searched as* PTH PTHrP Calcitriol and CaSR Hypercalcemia · Hypercalcemia Workup Logic

#### Rapid answer

- **Primary hyperparathyroidism has high PTH with low phosphate and high renal calcium reabsorption**
- **PTHrP from tumors suppresses PTH and keeps vitamin D normal**
- **Sarcoidosis raises calcitriol through macrophage 1-alpha-hydroxylase and suppresses PTH**
- **FHH has CaSR loss of function, mild hypercalcemia, normal or mild PTH, and low urine calcium**

#### Comparison

| Cause | PTH | Vitamin D | Urine calcium or clue |
|---|---|---|---|
| **Primary hyperparathyroidism** | High | Not stated | Hypophosphatemia, stones in MEN 1 and 2A |
| **PTHrP malignancy** | Suppressed | Normal | Squamous or renal cell carcinoma, calcium 14 |
| **Sarcoidosis** | Suppressed | High 1,25(OH)2D | Extrarenal activation |
| **FHH** | Normal or mildly high | Normal | Low, under 100 mg/day |

- Thiazides raise renal calcium reabsorption and can unmask hyperparathyroidism
- Cinacalcet sensitizes the calcium-sensing receptor to lower PTH
- The revised E16 ELS deck names squamous cell, renal, bladder, and ovarian cancers as PTHrP-associated examples, while the earlier E16 slide and transcript use different tumor lists, so these are kept as source-specific examples [E16 ELS New p. 24, E16 Source Conflicts]

- **E16 sorts hypercalcemia by PTH, with a high or inappropriately normal PTH meaning primary, tertiary, or FHH disease and a suppressed PTH meaning malignancy, vitamin D excess, granulomatous disease, drugs, or milk-alkali syndrome**
- **E16 says order PTH before PTHrP, and a normal PTH with high calcium is inappropriately normal**
- E16 gives hypercalcemia of malignancy as PTHrP in about 80%, osteolysis in about 20%, rare calcitriol from lymphomas, and ectopic PTH only in case reports
- **E16 says severe hypercalcemia is treated with saline, subcutaneous calcitonin for 24 to 48 hours, and IV zoledronic acid that works in 3 to 4 days, with dialysis as a last resort, and granulomatous disease gets prednisone 20 to 40 mg/day**
- E16 says hypercalcemia shortens the QT interval and can mimic myocardial infarction on ECG

- **E17 gives the causes of primary hyperparathyroidism as a single adenoma in 80 to 85%, hyperplasia in 10 to 15%, multiple adenomas in about 5%, and carcinoma in under 1%, with increased cell proliferation and calcium-insensitive PTH release in all**
- E17 says about 10% of primary hyperparathyroidism is hereditary, so age under 45, several glands, carcinoma, or a family history call for genetic testing

- **E14 says primary hyperparathyroidism gives hypercalcemia with low phosphate because the kidney still wastes phosphate, while secondary hyperparathyroidism in CKD follows phosphate retention, high FGF23, low calcitriol, and low calcium, so the gland responds appropriately**
- E14 says PTHrP from tumor cells mimics PTH and feeds a TGF-beta positive loop in bone, and excess vitamin D from supplements can also raise calcium
- E14 says sustained PTH excess resorbs bone most in the ribs, clavicles, pelvic girdle, and mandible, see [[Endo/Other/Study Material/Concepts/Bone Remodeling and PTH Timing|Bone Remodeling and PTH Timing]]

#### Retrieval prompts

- Which lab pattern separates PTHrP from primary hyperparathyroidism
- Why does FHH not need parathyroidectomy

### Familial Hypocalciuric Hypercalcemia Versus Primary Hyperparathyroidism

*How is familial hypocalciuric hypercalcemia told from primary hyperparathyroidism, and why does it matter before surgery?*

*Also searched as* FHH Versus PHPT · FHH Workup

#### Rapid answer

- **Both give hypercalcemia with elevated or inappropriately normal PTH, so urinary calcium and family history separate them**
- **FHH has low urinary calcium from inactivating CaSR variants, and primary hyperparathyroidism needs parathyroidectomy while FHH is not treated**
- **The lecturer says to rule out FHH before sending a patient to surgery**

#### Comparison

| Feature | FHH | Primary hyperparathyroidism |
|---|---|---|
| **Inheritance** | Autosomal dominant, often CaSR inactivating variant FHH1 | Usually sporadic, genetic testing only in selected patients |
| **Calcium** | Mild and longstanding, usually under 11 mg/dL | Can be higher, with values above 13 unusual |
| **PTH** | Normal or mildly elevated | Elevated or inappropriately normal on two occasions two weeks apart |
| **Urine calcium** | **Low**, with a low calcium-to-creatinine clearance ratio | Raised calcium excretion, with stones |
| **Onset and symptoms** | Often before age 30, family history, few symptoms | Often incidental, nephrolithiasis |
| **Treatment** | None, and avoid surgery | Parathyroidectomy or monitoring |

- Inactivating CaSR variants make the parathyroid glands and kidneys read circulating calcium as low, so PTH is not suppressed and renal calcium is retained
- Check a 24-hour urine calcium and the calcium-to-creatinine clearance ratio and ask about hypercalcemia in parents and siblings, then use genetic testing if results are inconclusive
- Genetic testing for primary hyperparathyroidism is for patients under 30, with a family history, an atypical adenoma, or suspected MEN 1, MEN 2A, or jaw tumor syndrome

#### Retrieval prompts

- Why does FHH keep PTH nonsuppressed and urine calcium low
- Which test and which history point separate FHH from primary hyperparathyroidism before surgery

### Hypocalcemia Causes and Management

*Given a low calcium, how do PTH, magnesium, vitamin D, and the ECG decide the cause and the treatment?*

*Also searched as* Low Calcium Workup · Hypocalcemia Treatment

#### Rapid answer

- **Correct calcium for albumin first, then order PTH, vitamin D, phosphate, and magnesium together**
- **Low or inappropriately low PTH means a parathyroid cause, and high PTH means a compensatory response from vitamin D deficiency or kidney disease**
- **Severe symptoms, a prolonged QT interval, or corrected calcium of 7.5 mg/dL or less need IV calcium, and hypoparathyroidism needs calcitriol plus calcium**

#### Comparison

| Cause group | Examples | PTH | Key point |
|---|---|---|---|
| **PTH defect** | Surgery, autoimmune APS-1, DiGeorge, activating CaSR mutation, low or high magnesium | Low | HAM triad is hypoparathyroidism, adrenal insufficiency, and mucocutaneous candidiasis |
| **Vitamin D defect** | Low supply, failed activation in kidney or liver disease, VDR resistance | High | Rickets in children and osteomalacia in adults |
| **Other** | Hungry bones, citrate, pancreatitis, sepsis, hyperphosphatemia, tumor lysis, low dietary calcium | Variable | Tumor lysis hypocalcemia is not corrected if asymptomatic |

- Hypocalcemia prolongs the QT interval, and Trousseau and Chvostek signs mark tetany
- Hypomagnesemia must be corrected or calcium will not correct
- Calcitriol bypasses the 1-alpha hydroxylase step that fails without PTH or with kidney disease
- The revised E16 ELS summary adds bisphosphonates, cinacalcet, and anticonvulsants as drug-associated hypocalcemia examples without distinguishing their mechanisms [E16 ELS New p. 19]

- **E14 says the parathyroid glands may be stunned for several weeks after thyroidectomy, so plasma calcium has to be monitored carefully and supplemented as needed**
- E14 says correcting a significant acidosis can unmask hypocalcemia because ionized calcium falls as hydrogen ion falls, and low vitamin D or CKD lowers calcitriol and gut calcium absorption
- E14 says calcium supplements work best with adequate vitamin D, see [[Endo/Other/Study Material/Concepts/Vitamin D Synthesis and Activation|Vitamin D Synthesis and Activation]]

#### Retrieval prompts

- Why is magnesium checked in every hypocalcemic patient
- Which findings call for IV calcium
- Why give calcitriol and not plain vitamin D in hypoparathyroidism

### Parathyroid Tumors and Familial Hyperparathyroidism

*How do parathyroid hyperplasia, adenoma, and carcinoma differ, and which inherited syndrome and gene fits the parathyroid lesion?*

*Also searched as* Parathyroid Hyperplasia Adenoma Carcinoma · HPT-JT MEN1 MEN2A MEN4 Parathyroid

#### Rapid answer

- **Primary hyperparathyroidism is a single adenoma in 80 to 85%, hyperplasia in 10 to 15%, multiple adenomas in about 5%, and carcinoma in under 1%**
- **Hyperplasia is multiglandular with altered cords, an adenoma is one encapsulated nodule with a compressed normal rim, and carcinoma is diagnosed only by unequivocal invasion or metastasis**
- **Only HPT-JT among the syndromes has carcinoma, in 10 to 15%, and carcinoma is not a feature of MEN1, MEN2A, or MEN4**

#### Comparison

| Lesion or syndrome | Gene and protein | Parathyroid lesion | Other features |
|---|---|---|---|
| **Sporadic adenoma** | MEN1 in 30 to 40%, cyclin D1 overexpression in about 40% | One gland, chief cell predominant | Women, sixth decade, cured by removal |
| **Sporadic carcinoma** | CDC73 in 70 to 100%, CCND1 in about 90% | One gland with invasion or metastasis | Age 40 to 50, high calcium, lifelong follow-up |
| **MEN1 (Wermer)** | MEN1 loss, menin, chromosome 11 | Multiglandular adenoma or hyperplasia in about 90% | Pancreas and anterior pituitary, no genotype-phenotype link |
| **MEN2A (Sipple)** | RET gain of function, chromosome 10, codon 634 in 85% | Hyperplasia in 20 to 30% | Medullary thyroid carcinoma and pheochromocytoma, genotype predicts severity |
| **MEN4** | CDKN1B loss, p27, chromosome 12 | Single adenoma in about 75%, mild hypercalcemia | Looks like MEN1 but later and milder |
| **HPT-JT** | CDC73 loss, parafibromin, chromosome 1 | Adenoma 85 to 90%, **carcinoma 10 to 15%**, about 80% affected | Jaw fibro-osseous lesions, kidney and uterine lesions |

- Suspect heritable disease with age under 45, several glands, carcinoma, a failed parathyroidectomy, other tumors, or a family history, and offer counseling and germline testing
- Every inherited syndrome in the lecture is autosomal dominant

#### Retrieval prompts

- Which finding is required to diagnose parathyroid carcinoma
- Why is a carcinoma a clue to HPT-JT and not MEN1
- Which gene is lost in MEN4 and in HPT-JT

### MEN Syndromes and Neuroendocrine Tumors Compared

*Which MEN syndrome or neuroendocrine tumor fits the organs involved and the hormone or marker?*

*Also searched as* MEN 1 MEN 2A MEN 2B · NET Syndromes by Hormone

#### Rapid answer

- **MEN 1 is pituitary, parathyroid, and pancreas, and MEN 2A and 2B are RET with medullary thyroid carcinoma and pheochromocytoma**
- **MEN 2A adds parathyroid and MEN 2B adds mucosal neuromas**
- **NETs are named by hormone, and C-peptide, 5-HIAA, VMA and HVA, and calcitonin are the markers**

#### Comparison

| Syndrome or tumor | Organs or cells | Gene or marker |
|---|---|---|
| **MEN 1** | Pituitary, parathyroid, pancreas | MEN1, menin, chromosome 11 |
| **MEN 2A** | MTC, pheochromocytoma, parathyroid | RET, chromosome 10 |
| **MEN 2B** | MTC, pheochromocytoma, neuromas, marfanoid | RET |
| **Insulinoma** | Beta cells | High insulin and C-peptide |
| **Carcinoid** | Intestine or lung | Urinary 5-HIAA |
| **Neuroblastoma** | Adrenal medulla, neural crest | N-myc, urinary HVA and VMA |

- RET carriers need prophylactic thyroidectomy
- **MEN2B mucosal neuromas and ganglioneuromatosis can appear well before pheochromocytoma, and pheochromocytoma occurs in only about 1–3% of neurofibromatosis type 1 (E25)**
- **Adrenal tumor genes in E25 are *TP53* and mismatch repair genes with cortical carcinoma, *MEN1* with cortical adenoma or carcinoma, *RET*, *VHL*, *NF1*, and *SDH* with pheochromocytoma, and 11p15.5 with Beckwith-Wiedemann cortical tumors and neuroblastoma**
- **About 30–40% of pheochromocytomas are genetic, and pheochromocytoma must be excluded before MEN2 thyroid surgery with alpha-blockade before beta-blockade (E25)**
- Exogenous insulin gives low C-peptide

- **E17 adds MEN4, from CDKN1B loss of p27 on chromosome 12, which looks like MEN1 with parathyroid, pancreas, and pituitary tumors but starts later and is milder, and HPT-JT, from CDC73 loss of parafibromin on chromosome 1, with parathyroid tumors and jaw lesions**
- E17 gives parathyroid disease in about 90% of MEN1, 20 to 30% of MEN2A, about 75% of MEN4, and about 80% of HPT-JT, and parathyroid carcinoma only in HPT-JT at 10 to 15%
- **E17 says MEN1 has no genotype-phenotype correlation while MEN2A does, because the RET mutation predicts the severity of medullary thyroid carcinoma and the other endocrinopathies**

#### Retrieval prompts

- Which MEN lacks hyperparathyroidism
- How does C-peptide separate insulinoma from insulin overdose

### Bone Remodeling and PTH Timing

*How do osteoblasts, osteocytes, and osteoclasts remodel bone, and why does brief PTH build bone while sustained PTH resorbs it?*

*Also searched as* Intermittent PTH · RANKL OPG Signaling · Estrogen and Bone Turnover

#### Rapid answer

- **Osteoblasts form bone, osteocytes move calcium between bone and interstitial fluid, and osteoclasts resorb bone and release mineral and collagen**
- **PTH receptors are on osteoblasts and not on osteoclasts, so PTH reaches osteoclasts only through osteoblast signals**
- **Brief PTH exposure builds bone, and sustained exposure beyond about 16 hours resorbs it, which the lecturer says will be important**
- **Estrogen limits osteoclast resorption, so its loss after menopause leads to osteoporosis**

#### Comparison

| Feature | Brief or intermittent PTH | Sustained PTH |
|---|---|---|
| Exposure | One injection, raised for about an hour | Elevated for 16 to 24 hours or longer |
| Osteoblast signal | Activated before osteoclasts are recruited | RANKL up and OPG down |
| Osteoclasts | Not recruited in time | Activated and newly recruited from marrow precursors |
| Net bone | **Formation** | **Resorption** |
| Where it appears | Teriparatide for osteoporosis | Primary hyperparathyroidism and secondary hyperparathyroidism |

- RANKL from the osteoblast binds RANK on the pre-osteoclast to drive differentiation, fusion, and activation, and OPG is a decoy receptor that binds RANKL and blocks RANK
- Osteoblasts also make M-CSF, and osteoclasts secrete hydrogen ion and hydrolytic enzymes that dissolve bone and leave pits for osteoblasts to refill
- The osteon is the unit of cortical bone, a set of mineralized layers around a Haversian canal with osteocytes linked by projections
- The 16-hour figure is an illustration and not a strict cutoff in the lecture
- Teriparatide, a recombinant PTH fragment, uses the intermittent effect, and new bone formation is harder to achieve than blocking resorption
- Bone resorption is inhibited by sex steroids, calcitonin, and bisphosphonates, and the lecturer says to focus on estrogen
- Weigh the skeletal benefit of hormone replacement against cardiovascular and thromboembolic risk, and separate relative from absolute risk
- Other bone loss factors named are long-term PTH excess, calcium deficiency, and bed rest or weightlessness, and impact exercise and dietary calcium help

- **E14 slides give bone turnover as about 15% a year while the Notes later say about 10% with some bones at 25%, so the lecture does not fix one figure**

- **E19 says bone formation only occurs where resorption has dug a pit, the cycle takes about 17 weeks, and drugs that lower resorption therefore also limit formation, and it adds sclerostin from osteocytes and OPG raised by estrogen**
- E19 says teriparatide and abaloparatide use intermittent PTH for up to 2 years and romosozumab neutralizes sclerostin for 1 year, with denosumab mimicking OPG
- E19 says the lecturer does not require memorizing the remodeling stages

#### Retrieval prompts

- Why does a once-daily PTH injection build bone but continuous PTH resorb it
- Which cell has the PTH receptor and which cell does the resorbing
- What does OPG do to RANKL

### Osteoporosis Diagnosis and Treatment Thresholds

*When does the E23 slide set call bone density osteoporosis, and when does it recommend pharmacologic fracture prevention?*

*Also searched as* DXA T-score and Fracture Risk Thresholds · Osteopenia Treatment Criteria · Osteoporosis Drug Eligibility

#### Rapid answer

- **A fragility fracture can establish osteoporosis even without a qualifying DXA T-score** [E23 RLS p. 21]
- **A T-score of −2.5 or lower is osteoporosis, while below −1.0 but above −2.5 is osteopenia** [E23 RLS p. 23]
- **The treatment slide recommends medication after hip or vertebral fracture or at T-score −2.5 or lower** [E23 RLS p. 24]
- **With osteopenia, the slide uses a calculated 10-year hip-fracture risk at least 3% or major-fracture risk at least 20%** [E23 RLS pp. 24, 26]

#### Comparison

| Finding | Interpretation or action on the E23 slides |
|---|---|
| Hip or vertebral fragility fracture | Osteoporosis diagnosis and pharmacologic treatment consideration |
| T-score −1.0 or greater | Normal bone density |
| T-score below −1.0 and above −2.5 | Osteopenia, with medication if calculated fracture risk meets the slide thresholds |
| T-score −2.5 or lower | Osteoporosis, with pharmacologic treatment consideration after evaluating secondary causes |
| Z-score | Comparison with age- and ethnicity-matched population, rather than the young-reference T-score |

*Sources E23 RLS pp. 21, 23–24, 26*

- The slides also list independent fracture risks such as older age, prior fracture, glucocorticoid therapy, low body weight, parental hip fracture, smoking, and excess alcohol
- Secondary causes include estrogen deficiency before menopause, several medications, inflammatory bowel disease, celiac disease, hyperthyroidism, and hyperparathyroidism
- The thresholds are recorded as this course slide's teaching and are not individualized treatment advice

*Sources E23 RLS pp. 22, 24*

#### Retrieval prompts

- Why can a patient with a fragility fracture have osteoporosis without a T-score at or below −2.5
- Which T-score band defines osteopenia on the E23 slide
- What 10-year fracture-risk thresholds does the E23 slide use for treating osteopenia

### Osteoporosis and Paget Disease Drug Therapy

*Which drug treats osteoporosis or Paget disease, what does it target, and why do antiresorptives stabilize bone while anabolic drugs build it?*

*Also searched as* Bisphosphonates and Denosumab · Anabolic Bone Drugs · Antiresorptive Versus Anabolic Therapy

#### Rapid answer

- **Bone formation only occurs at resorption pits, so antiresorptives stabilize bone and anabolic drugs are needed to build it**
- **Nitrogen bisphosphonates, the -dronate drugs, are first-line, inhibit farnesyl pyrophosphate synthase in osteoclasts, and need an empty stomach, slow IV infusion, and a GFR above 30**
- **Denosumab blocks RANKL, teriparatide and abaloparatide are given intermittently for up to 2 years, and romosozumab blocks sclerostin for 1 year, each followed by an antiresorptive**
- **Paget disease responds to bisphosphonates and not to denosumab**

#### Comparison

| Drug | Target and effect | Key points |
|---|---|---|
| **Alendronate, risedronate, ibandronate** | Nitrogen bisphosphonates that inhibit FPPS in osteoclasts | Oral on an empty stomach, esophageal irritation, ONJ and atypical fractures rare, spine and hip fractures fall |
| **Zoledronate** | IV nitrogen bisphosphonate | 5 mg yearly for osteoporosis, 4 mg every 3 weeks for bone metastases, slow infusion to avoid kidney injury |
| **Denosumab** | Anti-RANKL antibody that mimics OPG | Subcutaneous every 6 months, spine and hip fractures fall, agent of choice if GFR is below 30, expensive, not for Paget disease |
| **Estrogens** | Raise OPG and lower resorption | Hip and spine fractures fall, but VTE, stroke, and breast and uterine cancer risk keep them second-line |
| **Raloxifene** | SERM, agonist in bone and antagonist in breast | Spine only, no breast or endometrial cancer risk, VTE and hot flashes, second-line |
| **Calcitonin** | Binds osteoclast receptors | Weak, very safe, analgesic, rarely used |
| **Teriparatide, abaloparatide** | Intermittent PTH, raises formation and inhibits sclerostin | Daily subcutaneous, up to 2 years, osteosarcoma in rats, then an antiresorptive |
| **Romosozumab** | Anti-sclerostin antibody | 1 year, spinal fractures fall, suppresses osteoclasts initially, then an antiresorptive |

- Bone mineral density may rise only after 6 to 12 months or never on a bisphosphonate, and fracture risk can still fall
- Extract teeth 3 to 6 months before starting an antiresorptive, and cancer-dose therapy carries the highest jaw osteonecrosis risk
- With severe GERD, IV ibandronate, IV zoledronic acid, or subcutaneous denosumab replaces oral alendronate
- Paget disease is focal disorganized remodeling with high alkaline phosphatase, and a short bisphosphonate course works for years

- **E14 teaches intermittent PTH builds bone and sustained PTH resorbs it, and E19 applies this to teriparatide**

#### Retrieval prompts

- Why do bisphosphonates raise bone density so little
- Which drug replaces a bisphosphonate when GFR is below 30
- Which drug treats Paget disease and which does not

*Further reading:* [[Endo/Other/Study Material/Concepts/PTH Calcitriol and Calcitonin Actions|PTH Calcitriol and Calcitonin Actions]] · [[Endo/Other/Study Material/Concepts/Vitamin D Synthesis and Activation|Vitamin D Synthesis and Activation]] · [[Endo/Other/Study Material/Concepts/Serum Calcium Fractions and pH Effects|Serum Calcium Fractions and pH Effects]] · [[Endo/Other/Study Material/Concepts/Hypercalcemia Mechanisms|Hypercalcemia Mechanisms]] · [[Endo/Other/Study Material/Concepts/Familial Hypocalciuric Hypercalcemia Versus Primary Hyperparathyroidism|Familial Hypocalciuric Hypercalcemia Versus Primary Hyperparathyroidism]] · [[Endo/Other/Study Material/Concepts/Hypocalcemia Causes and Management|Hypocalcemia Causes and Management]] · [[Endo/Other/Study Material/Concepts/Parathyroid Tumors and Familial Hyperparathyroidism|Parathyroid Tumors and Familial Hyperparathyroidism]] · [[Endo/Other/Study Material/Concepts/MEN Syndromes and Neuroendocrine Tumors Compared|MEN Syndromes and Neuroendocrine Tumors Compared]] · [[Endo/Other/Study Material/Concepts/Bone Remodeling and PTH Timing|Bone Remodeling and PTH Timing]] · [[Endo/Other/Study Material/Concepts/Osteoporosis Diagnosis and Treatment Thresholds|Osteoporosis Diagnosis and Treatment Thresholds]] · [[Endo/Other/Study Material/Concepts/Osteoporosis and Paget Disease Drug Therapy|Osteoporosis and Paget Disease Drug Therapy]] · [[Endo/Other/Study Material/Topics/Endo - Physiology|Physiology Topic]] · [[Endo/Other/Study Material/Topics/Endo - Diagnostics|Diagnostics Topic]] · [[Endo/Other/Study Material/Topics/Endo - Pathology|Pathology Topic]] · [[Endo/Other/Study Material/Topics/Endo - Pharmacology|Pharmacology Topic]] · [[Calcium and Bone Disorders|Calcium and Bone Disorders Comparator]] · [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes|E19 detailed note]] · [[EX.7 Calcium and Phosphate Metabolism - Detailed Notes|EX.7 detailed note]] · [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes|E14 detailed note]] · [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes|E16 detailed note]] · [[EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes|EX.9 detailed note]] · [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes|E17 detailed note]] · [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes|E25 detailed note]] · [[Endo/Lecture/E23 Mineral Metabolism Disorders - Clinical Case Study - Detailed Notes|E23 detailed note]]


## 6. Adrenal gland

*The adrenal gland joins trophic stimulation, steroid synthesis, excess and deficiency, and tumor behavior*

```mermaid
flowchart LR
    N0["<b>Structure and steroid synthesis</b><br/>2 concepts"]
    N1["<b>Excess, insufficiency, and tumors</b><br/>2 concepts"]
    N0 --> N1
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class N0,N1 a
```

*Schematic · how the concepts in this domain build on one another*

| Concept | Question it answers |
|---|---|
| **Adrenal Trophic Stimulation and Gland Morphology** | Which trophic signal drives each adrenal zone, and what does the gland look like when that signal is high, low, or bypassed |
| **Adrenal Steroidogenesis and CAH Patterns** | Which blocked enzyme explains the electrolytes, blood pressure, and genitalia in a given CAH presentation? |
| **Adrenal Excess and Insufficiency Patterns** | Which adrenal hormone is in excess or deficit, and how do the labs and treatment follow? |
| **Adrenal Tumor Malignancy Criteria and Neuroblastic Tumors** | What proves an adrenal tumor malignant, and how do the cortical and medullary tumors differ |

### Adrenal Trophic Stimulation and Gland Morphology

*Which trophic signal drives each adrenal zone, and what does the gland look like when that signal is high, low, or bypassed*

*Also searched as* ACTH Versus RAAS Dependence of the Adrenal · Adrenal Hyperplasia Versus Atrophy

#### Rapid answer

- **The fasciculata and reticularis depend on ACTH, so high ACTH gives bilateral hyperplasia and suppressed ACTH gives atrophy**
- **The glomerulosa depends on renin and angiotensin II and not ACTH, so it is preserved in pituitary disease and in steroid atrophy**
- **Aldosterone-producing adenomas suppress renin and leave the surrounding cortex intact, while cortisol-producing tumors suppress ACTH and atrophy the adjacent and contralateral cortex**
- **Cushing disease and 21-hydroxylase deficiency both give bilateral hyperplasia from high ACTH even though cortisol is high in one and low in the other**
- **Autoimmune Addison disease destroys and shrinks the cortex, so it cannot show compensatory hyperplasia, which needs viable cortical cells as in CAH**

#### Comparison

| Situation | ACTH | Cortisol | Gland morphology |
|---|---|---|---|
| **Exogenous glucocorticoid** | Suppressed | High | Bilateral cortical atrophy, glomerulosa spared |
| **Pituitary or ectopic ACTH** | High | High | Bilateral diffuse hyperplasia, variable nodularity |
| **Cortisol-producing adenoma or carcinoma** | Suppressed | High | Tumor plus atrophic adjacent and contralateral cortex |
| **Aldosterone-producing adenoma** | Normal | Normal | Small yellow tumor, no atrophy, renin suppressed |
| **Primary nodular disease** | Suppressed or independent | High | Macronodular or micronodular hyperplasia |
| **21-hydroxylase deficiency (CAH)** | High | Low | Cerebriform, tan-brown, 10–15 times normal, corticotroph hyperplasia |
| **Autoimmune Addison disease** | High | Low | Irregularly shrunken cortex with lymphoid infiltrates, medulla preserved |
| **Secondary insufficiency** | Low | Low | Small flat atrophic cortex, medulla preserved |

- **The color tracks lipid, yellow in lipid-rich hyperplasia, adenoma, and aldosterone tumors, and tan-brown in lipid-depleted CAH glands**
- **Brown pigment in micronodular disease is lipofuscin, and PPNAD adds *PRKAR1A* with internodular atrophy**
- **Diffuse hyperplasia is generally ACTH-dependent and nodular hyperplasia can become autonomous, possibly a later stage of the same process (E25)**
- **The medulla is spared in secondary insufficiency because preganglionic sympathetic fibers and not ACTH regulate it (E25)**

#### Retrieval prompts

- Why does an aldosterone-producing adenoma not atrophy the rest of the cortex
- Why do Cushing disease and 21-hydroxylase deficiency both enlarge the adrenals
- Why is the zona glomerulosa preserved after long steroid use
- Why is slide wording of atrophy from ACTH overproduction a source conflict

### Adrenal Steroidogenesis and CAH Patterns

*Which blocked enzyme explains the electrolytes, blood pressure, and genitalia in a given CAH presentation?*

*Also searched as* CAH Enzyme Deficiencies · Adrenal Steroid Pathway

#### Rapid answer

- **21-hydroxylase deficiency has low cortisol and aldosterone with high 17-OH progesterone, virilization, and salt wasting**
- **11-beta and 17-alpha deficiencies give hypertension with hypokalemia**
- **Low cortisol raises ACTH, which drives hyperplasia and androgen shunting**
- **StAR moves cholesterol into mitochondria, the rate-limiting step of acute steroidogenesis, and cholesterol desmolase then makes pregnenolone (E24)**
- **DOC separates the forms, low in 21-hydroxylase deficiency and high in 11-beta and 17-alpha deficiency (E24)**

#### Comparison

| Deficiency | Sodium and potassium | Blood pressure | Genitalia and puberty |
|---|---|---|---|
| **21-hydroxylase** | Low Na, high K | Low, shock | Female virilization, early pubic hair |
| **11-beta-hydroxylase** | High Na, low K | High | Female virilization |
| **17-alpha-hydroxylase** | High Na, low K | High | Females normal genitalia with primary amenorrhea, males under-masculinized |

- Aldosterone is set mainly by RAAS and potassium, cortisol by CRH and ACTH, and androgens by the reticularis
- E24 shares of CAH are 95% 21-hydroxylase, 5% 11-beta, and under 1% 17-alpha

| E24 finding | 21-hydroxylase | 11-beta-hydroxylase | 17-alpha-hydroxylase | StAR or desmolase |
|---|---|---|---|---|
| Aldosterone | Low | Low | Low | Low |
| DOC | Low | **High** | **High** | Low |
| Androgens | **High** | **High** | **Low** | **Low** |

- Slides say aldosterone is low in 17-alpha deficiency, while the E24 lecturer says it will probably look normal
- E24 question teaching adds that 17,20-lyase inhibition lowers androgens and a CYP11B2 defect mainly loses aldosterone
- Treatment is glucocorticoid with mineralocorticoid as needed and surgery for ambiguous genitalia

#### Retrieval prompts

- Why is 17-hydroxyprogesterone high in 21-hydroxylase deficiency
- Which deficiency gives hypertension with primary amenorrhea
- Why does 11-beta deficiency raise blood pressure when aldosterone is low
- Why do the adrenals enlarge in CAH but not in Addison disease

### Adrenal Excess and Insufficiency Patterns

*Which adrenal hormone is in excess or deficit, and how do the labs and treatment follow?*

*Also searched as* Cushing Conn Pheochromocytoma Addison · Adrenal Disorder Lab Patterns

#### Rapid answer

- **Cushing is cortisol excess, Conn is aldosterone excess, and pheochromocytoma is catecholamine excess**
- **Primary insufficiency has high ACTH, high renin, hyperpigmentation, and salt wasting, and secondary has low ACTH with preserved aldosterone**
- **Long-term steroids suppress the HPA axis, so taper and stress dose**
- **Primary aldosteronism has low renin, and secondary aldosteronism is a normal gland driven by high renin from low renal perfusion (E24)**
- **Cortisol and ACTH are measured first, and low cortisol with high ACTH means primary adrenal disease (E24)**
- **Renin separates primary from secondary hyperaldosteronism, ACTH below 5 or above 29 pg/mL separates adrenal from ACTH-dependent Cushing syndrome, and hyporeninemic hypoaldosteronism with diabetes is type IV renal tubular acidosis (E25)**
- **Waterhouse-Friderichsen syndrome from meningococcemia and abrupt steroid withdrawal are the acute crises, and Addison disease is chronic, 60–70% autoimmune (E25)**

#### Comparison

| Disorder | Key finding | Test or lab | Treatment as taught |
|---|---|---|---|
| **Cushing syndrome** | Central obesity, wide purple striae | Urine free cortisol, late-night salivary cortisol, dexamethasone suppression | Surgery, ketoconazole, metyrapone, mitotane |
| **Primary aldosteronism** | Resistant hypertension, hypokalemia | RAAS suppressed | Spironolactone or eplerenone |
| **Pheochromocytoma** | Headache, palpitations, diaphoresis | Catecholamines | Phenoxybenzamine then propranolol |
| **Addison disease** | Hyperpigmentation, hypotension | Low cortisol, high ACTH and renin | Hydrocortisone and fludrocortisone |

| E24 Cushing cause | Share of endogenous cases | ACTH |
|---|---|---|
| **Pituitary adenoma (Cushing disease)** | 60–70% | High |
| Adrenal adenoma or carcinoma | 15–20% | **Low** |
| Ectopic ACTH | 10–15% | High |
| Exogenous glucocorticoid | Most common cause overall | **Low** |

- **Very high cortisol overwhelms 11-beta-HSD2 and acts on the mineralocorticoid receptor, giving hypertension and hypokalemia with normal aldosterone (E24)**
- Aldosterone escape limits sodium retention in primary aldosteronism (E24)

- Dexamethasone is about 25 times hydrocortisone in EX.8 and 30 times cortisol in E24, with negligible mineralocorticoid activity
- Abrupt stopping of prednisone causes secondary adrenal insufficiency

#### Retrieval prompts

- Why does secondary insufficiency lack salt wasting
- Which drug inhibits 11-beta-hydroxylase
- Why is pigmentation minimal in pituitary Cushing disease but marked in Addison disease
- Why can hypertension and hypokalemia occur without high aldosterone

### Adrenal Tumor Malignancy Criteria and Neuroblastic Tumors

*What proves an adrenal tumor malignant, and how do the cortical and medullary tumors differ*

*Also searched as* Adenoma Versus Carcinoma Adrenal · Pheochromocytoma Versus Neuroblastoma

#### Rapid answer

- **Adrenocortical carcinoma is proven only by local invasion or distant metastasis, since cell appearance and nuclear atypia can mislead in both directions**
- **Pheochromocytoma malignancy is diagnosed by metastasis to sites without normal chromaffin tissue, because capsular and vascular invasion and pleomorphism occur in benign tumors**
- **Follicular and oncocytic thyroid carcinomas also look like adenomas but need capsular or vascular invasion, so adrenal cortical carcinoma uses invasion and metastasis while pheochromocytoma needs metastasis (E25 recall of E18)**
- **Virilization or feminization with an adrenal mass, or rapid Cushing syndrome with virilization, raises suspicion for carcinoma**
- **Neuroblastoma is the immature neuroblast tumor of children and pheochromocytoma is the differentiated chromaffin cell tumor of adults**

#### Comparison

| Feature | Adrenocortical adenoma | Adrenocortical carcinoma | Pheochromocytoma | Neuroblastoma |
|---|---|---|---|---|
| **Cell of origin** | Cortical cell | Cortical cell | Chromaffin cell | Neuroblast |
| **Typical age** | 5th to 7th decade | Any age | 20–60 | Under 5 |
| **Gross** | Small, circumscribed, yellow | Large, hemorrhagic, necrotic | Circumscribed, red-brown, dichromate dark brown | Grey-white, lobulated, calcified |
| **Histology** | Lipid-rich cells in trabeculae, intact reticulin | Pleomorphic, mitoses, disrupted reticulin, SF1 positive | Zellballen nests with sustentacular cells | Small round blue cells, Homer-Wright pseudorosettes |
| **Marker** | Hormone made | Cortisol, sex hormones, mixed | Metanephrines | Urinary HVA and VMA |
| **Malignant if** | Not applicable | Invasion or metastasis | Metastasis | Stage, age, histology, MYCN |

- **Reticulin framework preserved favors adenoma, and disrupted framework with necrosis, venous invasion, or more than 5 mitoses per 50 high-power fields supports carcinoma**
- **MYCN amplification, ALK amplification, 1p36.3 or 11q23 deletion, near-diploid DNA, older age, and stages 3 and 4 are unfavorable, while stage 4S, age under 18 months, and maturation are favorable**
- **Alpha-blockade precedes beta-blockade before pheochromocytoma resection**

#### Retrieval prompts

- Why can a well-differentiated adrenal carcinoma look like an adenoma
- What makes metastatic pheochromocytoma definite
- Why does stage 4S neuroblastoma have a good prognosis despite spread
- How do urinary metanephrines and HVA with VMA separate the two medullary tumors

*Further reading:* [[Endo/Other/Study Material/Concepts/Adrenal Trophic Stimulation and Gland Morphology|Adrenal Trophic Stimulation and Gland Morphology]] · [[Endo/Other/Study Material/Concepts/Adrenal Steroidogenesis and CAH Patterns|Adrenal Steroidogenesis and CAH Patterns]] · [[Endo/Other/Study Material/Concepts/Adrenal Excess and Insufficiency Patterns|Adrenal Excess and Insufficiency Patterns]] · [[Endo/Other/Study Material/Concepts/Adrenal Tumor Malignancy Criteria and Neuroblastic Tumors|Adrenal Tumor Malignancy Criteria and Neuroblastic Tumors]] · [[Endo/Other/Study Material/Concepts/Primary Secondary and Tertiary Endocrine Disorders|Primary Secondary and Tertiary Endocrine Disorders]] · [[Endo/Other/Study Material/Topics/Endo - Pathology|Pathology Topic]] · [[Endo/Other/Study Material/Concepts/MEN Syndromes and Neuroendocrine Tumors Compared|MEN Syndromes and Neuroendocrine Tumors Compared]] · [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes|E25 detailed note]] · [[EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes|EX.8 detailed note]] · [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes|E24 detailed note]]


## 7. Energy balance and body weight

*The last two domains turn from axes to fuel, beginning with energy balance and body weight*

```mermaid
flowchart LR
    N0["<b>Fuel use</b><br/>2 concepts"]
    N1["<b>Appetite and expenditure</b><br/>2 concepts"]
    N2["<b>Obesity evaluation and treatment</b><br/>4 concepts"]
    N0 --> N1
    N1 --> N2
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class N0,N1,N2 a
```

*Schematic · how the concepts in this domain build on one another*

| Concept | Question it answers |
|---|---|
| **Fuel Use in Fed Fasting and Exercise States** | Which fuel and hormones dominate in the fed state, early fasting, prolonged fasting, and exercise? |
| **Hormone Integration in Exercise and Fuel Switching** | How do insulin, glucagon, epinephrine, growth hormone, cortisol, and thyroid hormone coordinate fuel supply with demand in feeding, fasting, and exercise? |
| **Appetite Hormones and Hypothalamic Nuclei** | Which hormones raise or lower appetite, and which hypothalamic nucleus does each act on? |
| **Energy Expenditure and Weight Loss Arithmetic** | What makes up energy expenditure, and why is a reasonable weight loss goal hard to reach by exercise alone |
| **BMI Limits and Body Composition** | What does BMI measure, when does it mislead, and which measures of fat and fat distribution add to it |
| **Obesity Evaluation and Clinical Staging** | How is obesity identified and staged, which secondary causes and comorbidities are looked for, and what does each weight loss benefit threshold mean |
| **Anti-Obesity Medication Mechanisms and Efficacy** | How does each FDA-approved weight loss drug work, how much weight loss does it give, and what is its main safety limit |
| **Weight Regain and Neurohormonal Adaptation** | Why is weight regain common after dieting, and what neurohormonal signals drive it |

### Fuel Use in Fed Fasting and Exercise States

*Which fuel and hormones dominate in the fed state, early fasting, prolonged fasting, and exercise?*

*Also searched as* Energy Homeostasis Fuel Switching · Fed Fasting Exercise Hormones

#### Rapid answer

- **Fed state is insulin with glycogenesis, and early fasting is hepatic glycogenolysis for 12 to 18 hours**
- **Prolonged fasting and prolonged exercise lower insulin and raise glucagon and catecholamines, with fat then ketones**
- **A sprint uses muscle glycogen and epinephrine drives muscle glycogenolysis**

![[Endo/Other/Media/Concept Diagrams/Fuel Switching Timeline.excalidraw.svg|800]]

*Editable source: [[Endo/Other/Media/Concept Diagrams/Fuel Switching Timeline.excalidraw.md|open in Excalidraw]]. Diagram based on this concept note and its linked lecture sources.*

#### Comparison

| State | Hormones | Fuel |
|---|---|---|
| **Fed** | Insulin high | Glycogen synthesis |
| **First 12 to 18 h fasting** | Glucagon rising | Liver glycogen |
| **Prolonged fasting** | Glucagon high | Fatty acids, ketones after 2 to 3 days |
| **Prolonged exercise** | Insulin low, glucagon and catecholamines high | Fat after glycogen |
| **Sprint** | Epinephrine | Muscle glycogen |

- Only adipose tissue and skeletal muscle express GLUT4
- Glucagon acts on liver and not skeletal muscle

- **E20 says liver glycogen alone can release glucose to the blood, muscle glycogen serves only its muscle, triglyceride lasts weeks, and glucose can become fat but fat cannot become glucose**
- E20 says the brain adapts to ketone bodies over a couple of days of fasting, the kidney may make 20 to 30% of glucose in long starvation, and fat alone supports only about half of maximum effort
- E20 says plasma glucose stays constant in steady exercise while insulin falls, and the respiratory quotient falls from about 1.0 toward 0.7 as fat use rises
- E28 attributes marathon fatigue to running out of glucose stores and not fat, with adipose triglyceride near 337,500 kJ against about 7,500 kJ in muscle and liver glycogen combined

#### Retrieval prompts

- Why does ketogenesis rise in a 48-hour fast
- Which hormone drives muscle glycogenolysis in exercise

### Hormone Integration in Exercise and Fuel Switching

*How do insulin, glucagon, epinephrine, growth hormone, cortisol, and thyroid hormone coordinate fuel supply with demand in feeding, fasting, and exercise?*

*Also searched as* Counter-Regulatory Hormone Synergy · Permissive Hormones and Fuel Metabolism · Glucose Sparing

#### Rapid answer

- **Insulin is almost the only anabolic hormone, and the catabolic counter-regulatory hormones are redundant, so a fall in insulin matters as much as a rise in the others**
- **Glucagon and epinephrine add together, and with permissive cortisol they synergize**
- **In steady exercise plasma glucose stays constant while muscle uptake rises many-fold, insulin falls, and fat use rises with time and carbohydrate depletion**
- **Only liver glycogen releases glucose to the blood, and fat cannot become glucose, so fat only spares glucose**

#### Comparison

| Hormone | Role in fuel metabolism |
|---|---|
| **Insulin** | Dominant anabolic regulator, falls in exercise and fasting |
| **Glucagon** | Acts almost only on liver, raises glucose, protects against hypoglycemia |
| **Epinephrine** | Rapid, glycogenolysis and lipolysis in muscle and fat, and raises cardiac output to deliver fuel |
| **Growth hormone** | Lipolytic, lowers peripheral insulin sensitivity, glucose sparing, and renal ammonia and glucose production |
| **Cortisol** | Permissive, hepatic gluconeogenesis and protein catabolism, essential for life |
| **Thyroid hormone** | Permissive, sets basal metabolic rate |

- Cortisol alone gives a small rise in blood glucose, glucagon a fast fading rise, epinephrine a slower rise, glucagon plus epinephrine the sum, and all three together a prolonged synergistic rise
- Muscle glycogen is trapped because muscle lacks glucose 6-phosphatase, and adipose tissue needs glucose for the glycerol backbone of triglyceride
- Respiratory quotient runs from 0.7 for fat to 1.0 for carbohydrate, falls during prolonged exercise, and carbohydrate loading delays the fall
- Fat alone supports only about half of maximum effort, and fatigue correlates with muscle glycogen without proven causation
- Glucose taken during exercise can trigger insulin release, and overdrinking water can cause hyponatremia that mimics hypoglycemia
- After exercise muscle is anabolic and liver and fat are catabolic, under insulin, glucagon, and epinephrine acting together
- E28 adds that marathon insulin falls largely through sympathetic activity, so the insulin-to-glucagon ratio favors glucagon, while thyroid hormone is too slow to matter acutely
- E28 says hormones play little role during a 10 to 30 second sprint but matter for repletion afterward

#### Retrieval prompts

- Why can muscle glycogen not supply the blood glucose
- What is the difference between additive and synergistic hormone effects
- Why does insulin fall during exercise

### Appetite Hormones and Hypothalamic Nuclei

*Which hormones raise or lower appetite, and which hypothalamic nucleus does each act on?*

*Also searched as* Ghrelin Leptin Hypothalamus · Orexigenic and Anorexigenic Hormones

#### Rapid answer

- **Ghrelin drives hunger, and leptin and insulin lower appetite**
- **The lateral nucleus drives hunger and the ventromedial nucleus drives satiety**
- **Prader-Willi syndrome raises ghrelin and causes hyperphagia**

#### Comparison

| Item | Role |
|---|---|
| **Ghrelin** | Hunger, rises with fasting and sleep loss |
| **Leptin** | Long-term satiety from fat stores |
| **Insulin** | Short-term satiety |
| **Peptide YY and GLP-1** | Satiety, PYY inhibits ghrelin |
| **Lateral nucleus** | Hunger, lesion gives aphagia |
| **Ventromedial nucleus** | Satiety, lesion gives obesity |
| **Arcuate nucleus** | Senses leptin and insulin |

- Weight loss lowers leptin and adaptive thermogenesis, favoring regain
- The leptin POMC and NPY/AgRP detail is not for the module exam
- E22 says ghrelin from the stomach rises about 30 minutes before a meal, PYY from the small intestine signals satiety, and leptin is the long-term signal in proportion to fat
- E22 lists NPY, galanin, MSH, MCH, and ghrelin as stimulators and serotonin, insulin, CCK, urocortin, α-MSH, enterostatin, TRH, and GLP-1 as suppressors
- E22 says ghrelin stimulates hypothalamic NPY neurons and leptin and insulin inhibit them

#### Retrieval prompts

- Which nucleus injury causes insatiable appetite
- Why do dieters gain weight back

### Energy Expenditure and Weight Loss Arithmetic

*What makes up energy expenditure, and why is a reasonable weight loss goal hard to reach by exercise alone*

*Also searched as* 3500 Calorie Rule · Why Exercise Alone Fails · Components of Energy Expenditure

#### Rapid answer

- **Expenditure is about 70% resting metabolic rate, 15% thermogenesis, and 15% physical activity, so 85% is fixed**
- **One pound of fat is about 3500 kcal, so losing 1 lb a week needs 500 kcal a day, about 25% of typical intake**
- **Exercise alone would need a 133% increase in activity, because activity is only 375 kcal of 2,500 kcal**
- **Forced restriction lowers total energy expenditure more than the weight loss predicts, which narrows the real deficit and causes plateaus**

#### Comparison

| Component | Share | Note |
|---|---|---|
| **Resting metabolic rate** | 70% | Muscle mass, age, sex, genetics, thyroid hormone, body size |
| **Thermogenesis** | 15% | Food, cold, stress |
| **Physical activity** | 15% | The only voluntary part |

- Heredity explains 30 to 40% of the variability in weight between individuals
- Reducing carbohydrate shifts energy supply to fat oxidation, while reducing dietary fat barely changes it
- Exercise lowers body weight, fat mass, and especially visceral fat in a dose-dependent way

#### Retrieval prompts

- Why does doubling exercise raise total expenditure by only 15%
- Why does a diet plateau despite continued restriction

### BMI Limits and Body Composition

*What does BMI measure, when does it mislead, and which measures of fat and fat distribution add to it*

*Also searched as* BMI as a Screen for Fatness · Sarcopenic and Hypermuscular Obesity · Visceral Versus Subcutaneous Fat

#### Rapid answer

- **BMI is non-invasive and the most used index, but it assumes excess weight is fat and is not a full predictor**
- **Hypermuscular obesity is a high BMI from muscle, and sarcopenic obesity is muscle replaced by fat with unchanged weight and BMI**
- **At BMI 30 the screen has sensitivity of 43% and specificity of 96%, so a positive result needs other measures and a negative result does not exclude excess fat**
- **Visceral fat carries more risk than subcutaneous fat, males store proportionally more visceral fat, and women have more essential fat**

#### Comparison

| Measure | What it adds |
|---|---|
| **Waist circumference and WHR** | Abdominal fat storage, useful in the elderly |
| **Bioelectrical impedance** | Fat estimated from lower conductivity of fat |
| **DEXA** | Gold standard for bone mineral, lean, and fat mass, but costly |
| **Essential fat** | About 12% in females and 3% in males, tied to fertility |
| **Storage fat** | About 15% in females and 12% in males |

- Clinical obesity needs organ dysfunction or limits on daily activity, and preclinical obesity does not
- Normal BMI of 18.5 to 24.9 was set by lowest mortality, and the population curve is J-shaped
- The lecturer calls sarcopenic obesity something students should really be aware of

#### Retrieval prompts

- Why can an athlete have a BMI over 30 without obesity
- What does a BMI below 30 fail to exclude

### Obesity Evaluation and Clinical Staging

*How is obesity identified and staged, which secondary causes and comorbidities are looked for, and what does each weight loss benefit threshold mean*

*Also searched as* Preclinical Versus Clinical Obesity · BMI Screens Not Diagnoses · Obesity Workup

#### Rapid answer

- **BMI screens and does not diagnose, so confirm adiposity, assess complications, function, and patient goals**
- **Overweight is BMI 25.0 to 29.9, and Obesity Class I, II, and III are 30.0 to 34.9, 35.0 to 39.9, and 40.0 or higher**
- **Preclinical obesity is excess adiposity with preserved organ function, and clinical obesity is excess adiposity with altered organ function, end-organ damage, and complications**
- **Weight loss of 3 to 10% prevents type 2 diabetes in prediabetes, and 5 to 10% or more lowers A1C in type 2 diabetes**

#### Comparison

| Clue on exam | Associated condition |
|---|---|
| **Supraclavicular fullness, dorsocervical fat pad, moon facies, wide hyperpigmented striae, proximal weakness** | Hypercortisolemia |
| **Acanthosis nigricans, skin tags, central adiposity** | Insulin resistance |
| **Goiter, delayed relaxation of reflexes** | Hypothyroidism |
| **Hirsutism, acne** | PCOS |
| **Testicular atrophy** | Male hypogonadism |
| **Poor soft palate and uvula view** | OSA |
| **Hepatomegaly** | MASLD |

- Measure waist circumference at the iliac crest at the end of a normal expiration, with a snug tape parallel to the floor
- Basic labs are CBC, CMP, lipid profile, hemoglobin A1C, and TSH
- Single-gene causes named are MC4R and leptin deficiency, and Prader-Willi syndrome is the named genetic syndrome
- E22 defines clinical obesity by organ dysfunction or limits on daily activity after confirmed excess fat mass, and preclinical obesity by their absence
- E22 says BMI is not sufficient and needs an index of fat, with sarcopenic obesity easily missed
- E22 lists underweight as below 18.5 and normal as 18.5 to 24.9, with Class III as above 40

#### Retrieval prompts

- What separates clinical from preclinical obesity
- Which exam finding points to insulin resistance rather than hypercortisolemia

### Anti-Obesity Medication Mechanisms and Efficacy

*How does each FDA-approved weight loss drug work, how much weight loss does it give, and what is its main safety limit*

*Also searched as* Weight Loss Drugs · GLP-1 and GIP Agonists for Obesity · FDA-Approved Obesity Medications

#### Rapid answer

- **Sympathomimetics raise norepinephrine to cut appetite and are approved for 3 months, orlistat inhibits pancreatic lipase so about 30% of fat is not absorbed**
- **Naltrexone/bupropion sustains α-MSH release from POMC neurons, and phentermine/topiramate adds GABA and glutamate modulation and carbonic anhydrase inhibition to norepinephrine**
- **GLP-1 agonists reduce appetite in the hypothalamus, slow gastric emptying, raise insulin, and lower glucagon, and tirzepatide adds GIP receptor agonism**
- **Placebo-subtracted loss is about 6.1% liraglutide, 13% semaglutide, 18% tirzepatide, and bariatric surgery is highest at 25 to 35%**

#### Comparison

| Drug | Mechanism as taught | Placebo-subtracted loss | Limit as taught |
|---|---|---|---|
| **Sympathomimetics** | Norepinephrine up, appetite down | 2 to 10 kg | Insomnia, palpitations, hypertension, 3 months |
| **Orlistat** | Pancreatic lipase inhibitor | About 4% at 1 year | Fecal fat GI events, fat-soluble vitamin loss |
| **Naltrexone/bupropion** | Blocks POMC autoinhibition and activates POMC neurons | About 6.3% at 56 weeks | Uncontrolled HTN, chronic opioid use, angle-closure glaucoma |
| **Phentermine/topiramate** | Norepinephrine plus GABA, glutamate, carbonic anhydrase | About 9% at 108 weeks | Cleft lip and palate, glaucoma, acidosis |
| **Liraglutide** | GLP-1 receptor agonist, daily | About 6.1% | Transient nausea, diarrhea, constipation |
| **Semaglutide** | GLP-1 receptor agonist, weekly or oral | About 13% | Transient nausea, diarrhea, constipation |
| **Tirzepatide** | GIP and GLP-1 receptor agonist | About 18% | GI events during dose escalation |
| **Orforglipron** | Oral nonpeptide GLP-1 agonist | About 9% | Nausea, vomiting, diarrhea, constipation |

- Setmelanotide is approved for obesity from POMC, PCSK1, LEPR deficiency, or Bardet-Biedl syndrome
- Metformin is not an FDA-approved anti-obesity medication in the lecture list
- Pipeline agents add glucagon or amylin receptor activity, with retatrutide a GLP-1, GIP, and glucagon triple agonist

#### Retrieval prompts

- Which drug blocks pancreatic lipase and which one needs vitamin supplements
- Which drug combination acts on POMC neurons

### Weight Regain and Neurohormonal Adaptation

*Why is weight regain common after dieting, and what neurohormonal signals drive it*

*Also searched as* Adaptive Thermogenesis and Regain · Neurohormonal Changes With Weight Loss

#### Rapid answer

- **Weight regain is common and physiologic, so it is not personal failure and it requires chronic treatment**
- **Fat mass and leptin fall, ghrelin rises, and insulin falls, so NPY and AgRP rise and α-MSH falls in the arcuate nucleus**
- **TRH and MC4R signaling fall in the paraventricular nucleus and MCH rises in the lateral hypothalamus, which lowers energy expenditure and raises food intake**
- **Adaptive thermogenesis is a slowing of resting metabolic rate beyond what body composition changes predict**

#### Comparison

| Signal after diet-induced weight loss | Direction |
|---|---|
| **Leptin** | Down |
| **Ghrelin** | Up |
| **Insulin** | Down |
| **NPY and AgRP** | Up |
| **α-MSH** | Down |
| **TRH and MC4R signal** | Down |
| **MCH** | Up |
| **Energy expenditure** | Down |
| **Food intake** | Up |

- About 20% of overweight individuals maintain at least a 10% loss after 1 year of a program
- In the slide graph all three non-drug programs regain weight over 5 years
- EX.12 labels the leptin, POMC, and NPY/AgRP detail as not for the module exam, while the E21 slide teaches the pathway
- E22 shows forced weight loss lowering total energy expenditure more than the weight loss predicts, and forced weight gain raising it, which supports a hypothalamic set point for body fat
- E22 puts most of the change in basal metabolic thermogenesis through futile cycles, Na+/K+-ATPase activity, and mitochondrial proton leak
- E22 says the sympathetic system raises expenditure, the parasympathetic system lowers it, and glucocorticoids matter, with adrenalectomy reversing obesity in animal models
- E22 says most human obesity has elevated leptin and leptin resistance

#### Retrieval prompts

- Which hormones rise and fall after weight loss
- Why does a dieter's metabolism slow more than expected

*Further reading:* [[Endo/Other/Study Material/Concepts/Fuel Use in Fed Fasting and Exercise States|Fuel Use in Fed Fasting and Exercise States]] · [[Endo/Other/Study Material/Concepts/Hormone Integration in Exercise and Fuel Switching|Hormone Integration in Exercise and Fuel Switching]] · [[Endo/Other/Study Material/Concepts/Appetite Hormones and Hypothalamic Nuclei|Appetite Hormones and Hypothalamic Nuclei]] · [[Endo/Other/Study Material/Concepts/Energy Expenditure and Weight Loss Arithmetic|Energy Expenditure and Weight Loss Arithmetic]] · [[Endo/Other/Study Material/Concepts/BMI Limits and Body Composition|BMI Limits and Body Composition]] · [[Endo/Other/Study Material/Concepts/Obesity Evaluation and Clinical Staging|Obesity Evaluation and Clinical Staging]] · [[Endo/Other/Study Material/Concepts/Anti-Obesity Medication Mechanisms and Efficacy|Anti-Obesity Medication Mechanisms and Efficacy]] · [[Endo/Other/Study Material/Concepts/Weight Regain and Neurohormonal Adaptation|Weight Regain and Neurohormonal Adaptation]] · [[Endo/Other/Study Material/Topics/Endo - Physiology|Physiology Topic]] · [[Endo/Other/Study Material/Concepts/GH IGF-1 Growth and Metabolic Actions|GH IGF-1 Growth and Metabolic Actions]] · [[Endo/Other/Study Material/Topics/Endo - Diagnostics|Diagnostics Topic]] · [[Endo/Other/Study Material/Concepts/Adrenal Excess and Insufficiency Patterns|Adrenal Excess and Insufficiency Patterns]] · [[Endo/Other/Study Material/Topics/Endo - Pathology|Pathology Topic]] · [[Endo/Study Material/Drugs/Hormone Comparator|Hormone Comparator]] · [[Endo/Other/Study Material/Concepts/POMC Derivatives and Melanocortin Signaling|POMC Derivatives and Melanocortin Signaling]] · [[Endo/Other/Study Material/Concepts/Oral Antihyperglycemic Drug Mechanisms|Oral Antihyperglycemic Drug Mechanisms]] · [[Endo/Other/Study Material/Topics/Endo - Pharmacology|Pharmacology Topic]] · [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes|E28 detailed note]] · [[Endo/Lecture/E20 Physiology of Energy Homeostasis - Integration of Metabolism - Detailed Notes|E20 detailed note]] · [[EX.12 Energy Homeostasis, Endocrine Pancreas and Neurohormonal Regulation of Appetite - Detailed Notes|EX.12 detailed note]] · [[Endo/Lecture/E22 Body Weight Control - Detailed Notes|E22 detailed note]] · [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes|E21 detailed note]]


## 8. Endocrine pancreas and diabetes

*Diabetes closes the review because it joins insulin secretion, drug mechanisms, and complications*

```mermaid
flowchart LR
    N0["<b>Insulin secretion</b><br/>1 concept"]
    N1["<b>Types and drugs</b><br/>2 concepts"]
    N2["<b>Complications</b><br/>1 concept"]
    N0 --> N1
    N1 --> N2
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class N0,N1,N2 a
```

*Schematic · how the concepts in this domain build on one another*

| Concept | Question it answers |
|---|---|
| **Beta Cell Insulin Secretion and Incretin Effect** | How does the beta cell turn a meal into insulin release, and why does oral glucose release more insulin than intravenous glucose? |
| **Type 1 Versus Type 2 Diabetes Mellitus** | How do type 1 and type 2 diabetes differ in mechanism, presentation, acute emergencies, diagnosis, and treatment? |
| **Oral Antihyperglycemic Drug Mechanisms** | Where does each diabetes drug class act, and what adverse effect follows from that target? |
| **Diabetic Complications and Screening** | Which diabetic complications are screened for, when does screening start, and what changes the risk |

### Beta Cell Insulin Secretion and Incretin Effect

*How does the beta cell turn a meal into insulin release, and why does oral glucose release more insulin than intravenous glucose?*

*Also searched as* Glucose Stimulated Insulin Secretion · Incretin Effect · Biphasic Insulin Release

#### Rapid answer

- **Glucose is the primary signal, entering through GLUT2 and raising the ATP/ADP ratio so that KATP channels close, the cell depolarizes, calcium enters, and insulin leaves with C-peptide by exocytosis**
- **Incretins (GLP-1 and GIP) released by the gut potentiate that response, which is why oral glucose gives much more insulin than matched intravenous glucose**
- **Other signals mainly modify the glucose response, with meal-linked nutrients and parasympathetic input raising it and somatostatin and α2 sympathetic input lowering it**

#### Trigger sequence

| Step | Event |
|---|---|
| 1 | Glucose enters through **GLUT2**, which does not need insulin |
| 2 | Glucokinase makes glucose-6-phosphate and metabolism proceeds |
| 3 | **ATP/ADP ratio rises** |
| 4 | **KATP channel closes**, the site where sulfonylureas also act |
| 5 | **Membrane depolarizes** |
| 6 | **Voltage-gated calcium channels open** |
| 7 | **Insulin and C-peptide** are released by exocytosis |

#### Modifiers

| Signal | Pathway as taught | Effect on insulin |
|---|---|---|
| **GLP-1** | GLP-1 receptor, Gs, cAMP, protein kinase A | Raises it only when glucose is elevated |
| **Acetylcholine** | M3 receptor, Gq, calcium | Raises it |
| **α2 adrenergic** | Gi, lower cAMP | Lowers it, the physiological sympathetic effect |
| **β2 adrenergic** | Gs, higher cAMP | Raises it, mostly a pharmacologic effect |
| **Amino acids** | Transporter, partly through ATP | Raise it, especially arginine |
| **Somatostatin** | Paracrine | Lowers it |

#### Time course and dose response

- **First phase is a burst of preformed insulin from granules**
- **Second phase is slower, reflects new synthesis and secretion, and lasts as long as the stimulus**
- A meal gives a smoother rise because incretins and amino acids add to the early burst

| Point on the curve | Plasma glucose |
|---|---|
| Threshold | about 50 mg/dL |
| Half-maximal | about 150 mg/dL |
| Maximal | about 300 mg/dL |

- **Normal glucose of 90–100 mg/dL sits on the steep part**, so insulin can move in either direction

#### Oral versus intravenous glucose

![[Endo/Other/Media/E28 - Physiology of the Endocrine Pancreas/Oral vs IV Glucose Insulin and C-peptide Response full slide - Diagram.webp|620]]
*Lecture Slides Photos, E28 · Matched plasma glucose with larger insulin and C-peptide responses after oral glucose · RLS p. 12*

- Insulin peaked near 120 mU/L after oral glucose and under 30 mU/L after matched intravenous glucose
- GIP and GLP-1 rose after the oral load and not after the infusion
- **DPP-4 degrades GLP-1 within minutes**, which is the basis for DPP-4 inhibitors and DPP-4-resistant analogs

#### Retrieval prompts

- Which step in the beta cell sequence do sulfonylureas act on directly
- Why does GLP-1 carry a lower risk of hypoglycemia
- Why does oral glucose release more insulin than the same plasma level given intravenously
- Which adrenergic receptor accounts for the fall in insulin during stress
- Why is C-peptide a better index of secretion than plasma insulin

### Type 1 Versus Type 2 Diabetes Mellitus

*How do type 1 and type 2 diabetes differ in mechanism, presentation, acute emergencies, diagnosis, and treatment?*

*Also searched as* Diabetes Classification · DKA Versus HHS

#### Rapid answer

- **Type 1 is autoimmune beta cell destruction with little or no insulin, always treated with insulin, and DKA is the typical emergency**
- **Type 2 is insulin resistance plus inadequate secretion, usually with obesity, strong heredity, and metabolic syndrome, and HHS is the typical emergency**
- **Both are diagnosed by fasting glucose of 126 mg/dL or more, HbA1c of 6.5% or more, random glucose of 200 mg/dL or more with symptoms, or a 2-hour glucose tolerance test of 200 mg/dL or more**

#### Comparison

| Feature | Type 1 | Type 2 |
|---|---|---|
| **Primary defect** | Immune destruction of beta cells by CD8+ cells and autoantibodies | Insulin resistance with inadequate secretion |
| **Typical patient** | Young, thin, acute onset | Adult or child with obesity, slow onset |
| **Genetics** | HLA-DR3 and DR4, weak heredity | Strong polygenic heredity, 70 to 90% twin concordance |
| **Insulin level** | Low or zero | Variable, often high |
| **Islet autoantibodies** | 85 to 95% | 5 to 10% |
| **Ketoacidosis** | Common | Rare |
| **Insulin treatment** | Always | Only after diet and oral agents fail |
| **Comorbidities** | Other autoimmune disease | Metabolic syndrome, fatty liver, sleep apnea |

#### Acute emergencies

| Feature | DKA | HHS |
|---|---|---|
| **Cause** | Insulin lack plus stress, lipolysis to ketoacids | Extreme glucose with insulin still present |
| **Ketones** | Present | Absent |
| **pH** | Low | Normal |
| **Breathing** | Kussmaul | Usually normal |
| **Neurologic symptoms** | Less common | More common |
| **Abdominal pain** | More common | Less common |
| **Onset** | Hours to days | Days to weeks |

- Type 2 progresses from insulin resistance to beta cell compensation (prediabetes) to beta cell failure (exhaustion and glucotoxicity), so many type 2 patients eventually require insulin (E29)
- In E29, **teplizumab (Tzield)**, an anti-CD3 monoclonal antibody, slows autoimmune beta-cell destruction to delay Stage 3 T1D onset in Stage 2 patients >1 year old and slow insulin decline in recently diagnosed Stage 3 children aged 8–17 years
- HbA1c reflects about 3 months of glucose and may be misleading in hemolytic anemia or end-stage renal disease
- The renal threshold is 180 mg/dL in the text, while the brick questions say urine dipstick glucose appears above 240 mg/dL, and the note keeps both

#### Clinical classification and staging from E31

- **Type 1 is 5–10% of cases, type 2 about 90%, and other causes 1–5%**
- **Type 1 stage 1 is two or more autoantibodies with normal tolerance, stage 2 abnormal tolerance, and stage 3 clinical diabetes**
- **Think monogenic with onset before 25–35, lean habitus, two or more affected generations, and no islet autoantibodies**
- **Pancreatic diabetes loses glucagon too, which raises hypoglycemia risk**
- Teplizumab eligibility differs, age 8 and older in E31 and above 1 year in E29
- HHS ketones differ, E31 allows mild ketoacidosis while the table above lists them as absent
- E31 places DKA more often under age 65 over about 24 hours and HHS over 65 across several days

#### Case reasoning from E32

- **Type 1 declares itself abruptly, while type 2 is insidious and may already have organ damage**
- **Type 2 early on is hyperinsulinemic, so insulin is almost never its first drug**
    - Long disease exhausts beta cells, and insulin may then be needed
- **A hyperosmolar crisis with normal bicarbonate and ketones shows enough remaining insulin to restrain ketosis**

*Sources [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes|E32]] RLS pp. 11, 21, 33, and 35*

#### Management contrast from E35

- **Type 1 always needs insulin, because too few beta cells remain for a secretagogue**
- **Type 2 drugs are chosen for heart, kidney, and weight benefit, and insulin is rarely first**
- A honeymoon phase can lower insulin need for a while after type 1 diagnosis

*Sources [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|E35]] Filled pp. 2 and 8*

#### Retrieval prompts

- Which test best tracks glycemic control over time
- Why does HHS lack ketones while DKA has them
- Which HLA types go with type 1 diabetes

### Oral Antihyperglycemic Drug Mechanisms

*Where does each diabetes drug class act, and what adverse effect follows from that target?*

*Also searched as* Diabetes Drug Classes

#### Rapid answer

- **Biguanides (metformin) are first-line oral T2DM therapy, euglycemic, weight neutral or loss, and lower CV mortality, but contraindicated below eGFR 30 for lactic acidosis (E29)**
- **Sulfonylureas (glyburide, glipizide, glimepiride) and shorter glinides (repaglinide, nateglinide) close the beta-cell KATP channel to drive insulin release, risking hypoglycemia (octreotide treats severe SU overdose in E29)**
- **Thiazolidinediones (pioglitazone, rosiglitazone) bind nuclear PPAR-gamma with slow onset over weeks to months, shifting visceral fat to subcutaneous depots with heart failure, fracture, and rare pioglitazone bladder cancer risks (E29)**
- **GLP-1 analogues (-tide, e.g., exenatide, semaglutide, and dual GLP-1/GIP tirzepatide) raise glucose-dependent insulin release, slow gastric emptying, and lower appetite with weight loss and CV benefit, carrying pancreatitis and thyroid C-cell tumor warnings (E29)**
- **Gliptins (-gliptin) block DPP-4 orally with lower efficacy and weight neutrality, and linagliptin needs no renal adjustment (E29)**
- **SGLT-2 inhibitors (-gliflozin) block proximal tubule SGLT2 (lowering glycosuria threshold ~180 to ~90 mg/dL) with CV, renal, and non-diabetic HF benefits (dapagliflozin) alongside genital fungal infections, Fournier's gangrene, amputation, and euglycemic DKA (E29)**
- **Adjunctive options in E29 include pramlintide (amylin analog before meals), acarbose/miglitol (α-glucosidase inhibitors causing flatulence), colesevelam (bile-acid sequestrant), and rapid-release bromocriptine (controversial CV data)**

- **E31 picks type 2 therapy first by heart, kidney, and weight goals rather than metformin for everyone**, which differs from the E29 first-line teaching
- E31 source [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|E31 detailed note]], RLS p. 88

#### Comparison

| Class | Target | Effect | Brick caution |
|---|---|---|---|
| **Biguanides** | Liver and tissue insulin sensitivity | Less hepatic glucose output, euglycemic, CV benefit | First-line oral agent, lactic acidosis if eGFR <30 (E29) |
| **Sulfonylureas / Glinides** | Beta-cell KATP channel (SUR subunit) | Glucose-independent insulin secretion | Hypoglycemia (propranolol masks, octreotide for severe SU overdose), weight gain (E29) |
| **Thiazolidinediones** | PPAR-gamma nuclear receptor | Slow transcriptional sensitization (weeks to months) | Fluid retention, CHF, fractures, CYP2C8, pioglitazone bladder cancer (E29) |
| **GLP-1 / Dual GIP agonists** | GLP-1 (and GIP) receptors | Glucose-dependent insulin, slower emptying, satiety | Weight loss, CV benefit, pancreatitis, thyroid C-cell tumor boxed warning (E29) |
| **Gliptins (DPP-4i)** | DPP-4 enzyme | Prolong endogenous incretins orally | **Weight neutral**, nasopharyngitis/URI, linagliptin no renal dose change (E29) |
| **SGLT-2 inhibitors** | Proximal tubule SGLT2 (90% reabsorption) | Osmotic diuresis, glycosuria threshold ~90 mg/dL | CV/HF/renal benefit, genital fungal infections, **Fournier's gangrene**, euglycemic DKA (E29) |
| **α-Glucosidase inhibitors** | Intestinal α-glucosidase | Delay starch/disaccharide absorption (insulin-sparing) | Flatulence, diarrhea, abdominal pain (E29) |
| **Amylin analog (pramlintide)** | Hypothalamus, stomach, glucagon | Slows emptying, suppresses glucagon, satiety | Pre-meal s.c. with insulin, weight loss, hypoglycemia, GI upset (E29) |

- Question 11 matches biguanides A, sulphonylureas E, thiazolidinediones F, GLP-1 analogues C, gliptins B, and SGLT-2 inhibitors D
- Insulin is always needed in type 1 and only after diet and oral agents fail in type 2

#### Retrieval prompts

- Which drug class closes the beta cell K+ channel
- Which class acts through a nuclear receptor
- Why does propranolol hide hypoglycemia in a patient on glyburide

### Diabetic Complications and Screening

*Which diabetic complications are screened for, when does screening start, and what changes the risk*

*Also searched as* Microvascular and Macrovascular Complications of Diabetes

#### Rapid answer

- **Microvascular disease is retinopathy, nephropathy, and neuropathy, and macrovascular disease is coronary, cerebral, and peripheral arterial disease**
- **Screen yearly from diagnosis in type 2 and from 5 years after diagnosis in type 1**
- **Early intensive glucose control lowers microvascular disease, with macrovascular benefit appearing later**

#### Screening and findings

| Complication | Screen with | Key finding | Action |
|---|---|---|---|
| **Retinopathy** | dilated eye exam | hemorrhages, exudates, cotton wool spots, then neovascularization | VEGF inhibitor or laser for advanced disease |
| **Nephropathy** | spot albumin to creatinine ratio | 30–299 mg/g moderate, 300 or higher severe, confirmed twice more over 3–6 months | glucose and pressure control, ACE inhibitor or ARB, SGLT2 inhibitor, finerenone, GLP-1 agonist |
| **Peripheral neuropathy** | foot exam for protective sensation | stocking-glove loss | foot care teaching |
| **Foot ulcer risk** | pulses, sensation, deformity, existing ulcers | neuropathy plus arterial disease | daily self-checks and suitable shoes |
| **Autonomic neuropathy** | history | tachycardia, postural hypotension, gastroparesis, bladder or erectile dysfunction | consider with long poor control |

#### Evidence on control

| Trial | Group | Result |
|---|---|---|
| DCCT and EDIC | type 1 | microvascular benefit, later macrovascular benefit |
| UKPDS | new type 2 | microvascular benefit, later macrovascular benefit |
| ACCORD, ADVANCE, VADT | long-standing type 2 at high risk | microvascular benefit only, higher mortality in ACCORD |

#### Case reasoning from E32

- **Complications are the same in both types and depend on duration and control**
- **Acute blurred vision comes from the lens, and later visual loss from retinal new vessels**
- **Neuropathy reflects injury to the vasa nervorum, and gabapentin only relieves symptoms**
- **Baseline EKG looks for silent infarction**
- A foot ulcer can progress to osteomyelitis and amputation

*Sources [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes|E32]] RLS pp. 20–23, 28–30, and 35*

#### Screening plan from E35

- **Type 1 microvascular screening starts 5 years after diagnosis, and type 2 screening starts at diagnosis**
- **Confirm a raised urine albumin to creatinine ratio with at least two more samples over 3–6 months**
- Add a foot and sensory exam, dilated eye exam, eGFR, baseline EKG, and liver tests

*Sources [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|E35]] RLS pp. 8, 15, and 17*

#### Retrieval prompts

- Why does screening start at diagnosis in type 2 but 5 years later in type 1
- Why does one raised albumin ratio not make the diagnosis
- Which trial warns against very intensive control in long-standing disease

*Further reading:* [[Endo/Other/Study Material/Concepts/Beta Cell Insulin Secretion and Incretin Effect|Beta Cell Insulin Secretion and Incretin Effect]] · [[Endo/Other/Study Material/Concepts/Type 1 Versus Type 2 Diabetes Mellitus|Type 1 Versus Type 2 Diabetes Mellitus]] · [[Endo/Other/Study Material/Concepts/Oral Antihyperglycemic Drug Mechanisms|Oral Antihyperglycemic Drug Mechanisms]] · [[Endo/Other/Study Material/Concepts/Diabetic Complications and Screening|Diabetic Complications and Screening]] · [[Endo/Other/Study Material/Topics/Endo - Physiology|Physiology Topic]] · [[Diabetes Mellitus|Diabetes Mellitus Condition Comparator]] · [[Endo/Other/Study Material/Topics/Endo - Pathology|Pathology Topic]] · [[Endo/Study Material/Drugs/Drug Comparator|Drug Comparator]] · [[Endo/Study Material/Drugs/Hormone Comparator|Hormone Comparator]] · [[Endo/Other/Study Material/Topics/Endo - Pharmacology|Pharmacology Topic]] · [[Endo/Study Material/Conditions/Comparator/Diabetes Mellitus|Diabetes Mellitus Condition Comparator]] · [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes|E28 detailed note]] · [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29 detailed note]] · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|E31 detailed note]] · [[Endo/Lecture/EX RXBricks/EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes|EX.11 detailed note]] · [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes|E32 detailed note]] · [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|E35 detailed note]]
