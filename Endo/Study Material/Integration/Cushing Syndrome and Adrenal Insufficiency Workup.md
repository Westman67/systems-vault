---
title: Cushing Syndrome and Adrenal Insufficiency Workup
type: integration
system: Endo
status: complete
exam_unit: Final
exam_priority: high
domains:
  - physiology
  - pathology
  - diagnostics
  - pharmacology
lectures:
  - E24
  - E25
  - E27
  - E30
  - EX.8
cssclasses:
  - study-guide
---

# Cushing Syndrome and Adrenal Insufficiency Workup

> [!summary]
> Separate **cortisol excess (Cushing)** from **cortisol failure (adrenal insufficiency)** by reading the HPA axis in two steps: first confirm autonomous cortisol elevation (at least two abnormal screens from 1 mg overnight dexamethasone, 24-hour urine free cortisol, or late-night salivary cortisol) or insufficient cortisol (morning cortisol <3 µg/dL or cosyntropin-stimulated <18 µg/dL), then use **plasma ACTH** to localize pituitary/ectopic versus primary adrenal disease—while matching mineralocorticoid status (`aldosterone`/`K+`) and CAH enzyme-block precursors (`17-OHP` vs. `DOC`).

## Mental model

Adrenal cortex disorders obey two vertical axes:
1. **Zona fasciculata (ACTH → Cortisol):** Controlled by CRH/ACTH negative feedback. Exogenous glucocorticoids suppress CRH/ACTH (secondary adrenal insufficiency + exogenous Cushing features). In endogenous hypercortisolism, **ACTH <5 pg/mL** points to the adrenal gland, whereas **ACTH >20 pg/mL** (or >29 pg/mL per E25) points to a pituitary adenoma or ectopic ACTH source.
2. **Zona glomerulosa (RAAS → Aldosterone):** Driven primarily by angiotensin II and K<sup>+</sup>, *not* ACTH. Therefore **primary adrenal insufficiency** loses *both* cortisol and aldosterone (**hyperkalemia, salt wasting, hypotension, ↑ ACTH/MSH hyperpigmentation**), whereas **central (secondary/tertiary) adrenal insufficiency** loses ACTH/cortisol while **preserving aldosterone** (no hyperkalemia, no hyperpigmentation).

```mermaid
flowchart TD
    A{"Suspected HPA Axis Disorder"} -->|"Cortisol Excess Clues<br/>wide purple striae, plethora,<br/>proximal weakness"| B["Confirm with ≥2 screens:<br/>1 mg overnight DST >1.8 µg/dL,<br/>24h UFC, late-night salivary cortisol"]
    B -->|"Exclude exogenous steroids first"| C{"Check Plasma ACTH"}
    C -->|"ACTH <5 pg/mL<br/>(suppressed)"| D["ACTH-Independent:<br/>Adrenal adenoma/carcinoma<br/>→ Adrenal CT/MRI"]
    C -->|"ACTH >20 pg/mL"| E{"High-dose DST (8 mg or 2 mg q6h)<br/>CRH/dDAVP · IPSS"}
    E -->|"≥50% suppression /<br/>central-to-peripheral IPSS ≥2–3"| F["Cushing Disease<br/>(Pituitary ACTH adenoma, ~68–70%)"]
    E -->|"No suppression /<br/>flat IPSS gradient"| G["Ectopic ACTH (~12–15%)<br/>e.g., SCLC, carcinoid"]
    A -->|"Cortisol Deficiency Clues<br/>hypotension, weight loss, fatigue"| H["Morning cortisol <3 µg/dL<br/>or 250 µg cosyntropin <18 µg/dL"]
    H --> I{"Check ACTH, K+, Renin, Skin"}
    I -->|"↑ ACTH, hyperpigmentation,<br/>↑ K+, ↓ aldosterone, ↑ renin"| J["Primary AI (Addison / CAH)<br/>Hydrocortisone + Fludrocortisone"]
    I -->|"↓ ACTH, normal skin,<br/>aldosterone & K+ preserved"| K["Central AI (Pituitary / Steroid Taper)<br/>Glucocorticoid replacement only"]
```

## Master synthesis

*Legend: `↑` = elevated, `↓` = decreased, `↔` = normal.*

| Pattern | Cortisol | ACTH | Aldosterone / K<sup>+</sup> | Key clinical & diagnostic discriminator | Primary management |
|---|---|---|---|---|---|
| **Exogenous Cushing** | **↓** (endogenous) | **↓** | **↔** | Most common Cushing cause; medication history; **abrupt stop risks adrenal crisis** | Gradual steroid taper |
| **Cushing disease (pituitary)** | **↑** | **↑** (often >29 pg/mL) | **↔** | ~68–70% of endogenous cases; **Crooke hyaline change**; suppresses on high-dose DST; positive IPSS gradient | Transsphenoidal resection; [[Endo/Other/Study Material/Drugs/Ketoconazole\|ketoconazole]] / [[Endo/Other/Study Material/Drugs/Metyrapone\|metyrapone]] |
| **Adrenal Cushing (adenoma/ACC)** | **↑** | **↓** (<5 pg/mL) | **↔** | Contralateral & adjacent cortex atrophic; ACC >4 cm, necrosis, vascular/capsular invasion, virilization | Resection + post-op stress-dose steroids; **mitotane** for ACC |
| **Ectopic ACTH (e.g., SCLC)** | **↑↑** | **↑↑** | **↓ K<sup>+</sup>** (cortisol overwhelms 11β-HSD2) | Fails high-dose DST suppression; hyperpigmentation; rapid weight loss/myopathy | Treat tumor; **IV [[Endo/Other/Study Material/Drugs/Etomidate\|etomidate]]** (rapid 11β-hydroxylase block) or [[Endo/Other/Study Material/Drugs/Ketoconazole\|ketoconazole]]/[[Endo/Other/Study Material/Drugs/Metyrapone\|metyrapone]]/[[Endo/Other/Study Material/Drugs/Endo - Mifepristone\|mifepristone]] |
| **Primary AI (Addison)** | **↓** (<3 µg/dL) | **↑↑** (with MSH) | **↓ Aldo / ↑ K<sup>+</sup>** | 60–70% autoimmune (APS-1/2); hyperpigmentation, salt craving; cosyntropin <18 µg/dL; check VLCFAs in Ab-negative males | **Hydrocortisone + 9α-fludrocortisone**; IV NS + D5 + IV hydrocortisone 100 mg q6h in crisis |
| **Central AI (secondary/tertiary)** | **↓** | **↓** | **↔ Aldo / ↔ K<sup>+</sup>** | Pituitary lesion (mass/Sheehan/apoplexy) or steroid withdrawal; **hyponatremia still occurs** (lost cortisol brake on AVP) | **Glucocorticoid alone** + stress dosing (no routine fludrocortisone) |
| **21-Hydroxylase CAH (~90–95%)** | **↓** | **↑** | **↓ Aldo / ↑ K<sup>+</sup>** | **↑↑ 17-OHP** (newborn screen), salt-wasting shock, female virilization; **testicular adrenal rest tumors (TARTs)** in undertreated men | Glucocorticoid + fludrocortisone (suppresses ACTH) |
| **11β-Hydroxylase CAH (~5%)** | **↓** | **↑** | **↓ Aldo / ↓ K<sup>+</sup>** | **↑ DOC** & 11-deoxycortisol → **hypertension + hypokalemia + female virilization** | Glucocorticoid + K<sup>+</sup>-sparing diuretic or CCB |
| **17α-Hydroxylase CAH (<1%)** | **↓** | **↑** | **↑ DOC / ↓ K<sup>+</sup>** | **Hypertension + hypokalemia + ↓ androgens/estrogens** → primary amenorrhea, scant hair, XY undervirilization | Glucocorticoid + antihypertensive + pubertal sex steroids |

## Why the pattern occurs

- **Why primary AI causes hyperpigmentation and hyperkalemia while central AI causes neither:** In primary adrenal destruction (>90% cortex lost), lost cortisol feedback drives pituitary **POMC** transcription, co-producing **ACTH and α-MSH** (skin/mucosal hyperpigmentation), while lost zona glomerulosa eliminates aldosterone (renal Na<sup>+</sup> wasting and **hyperkalemia**). Central AI lacks both ACTH/MSH elevation and aldosterone loss—though **hyponatremia** can still develop because cortisol normally suppresses AVP release.
- **Why ectopic ACTH and severe hypercortisolism cause hypokalemia without elevated aldosterone:** Normally, renal tubular **11β-HSD2** converts cortisol to inactive cortisone so cortisol cannot activate mineralocorticoid receptors. Extreme cortisol levels (or licorice / 11β-HSD2 deficiency) overwhelm this enzymatic shield, producing mineralocorticoid-like **hypertension and hypokalemia** with suppressed renin and aldosterone.
- **Why CAH enzyme blocks diverge on blood pressure and virilization:** All three classic blocks drop cortisol and raise ACTH. Blocks *before* 17α-hydroxylase (21- and 11β-) shunt precursors into **adrenal androgens** (virilization in 46,XX; precocious puberty/TARTs in 46,XY); 21-hydroxylase blocks upstream of **DOC**, causing salt-wasting hypotension, whereas **11β- and 17α-hydroxylase** blocks accumulate **DOC** (a mineralocorticoid precursor), causing **hypertension and hypokalemia**.

## What changes when...

- **Acute adrenal crisis (post-op or infection stress):** Do *not* wait for cosyntropin results. Treat immediately with **IV normal saline with dextrose** (corrects volume and hypoglycemia) plus **high-dose IV hydrocortisone** (100 mg IV q6h per E27, which supplies both glucocorticoid and mineralocorticoid activity initially), then taper to oral hydrocortisone + fludrocortisone.
- **Medical management of hypercortisolism when surgery fails or is delayed:**
  - [[Endo/Other/Study Material/Drugs/Ketoconazole|Ketoconazole]] inhibits **CYP17α** (slow onset, hepatotoxicity, antiandrogenic gynecomastia/hypogonadism).
  - [[Endo/Other/Study Material/Drugs/Metyrapone|Metyrapone]] inhibits **11β-hydroxylase** (rapid onset, **shunts precursors to DOC and androgens** → hypertension, hirsutism).
  - [[Endo/Other/Study Material/Drugs/Etomidate|Etomidate]] inhibits **11β-hydroxylase** intravenously at subhypnotic doses for **ICU emergencies** (watch adrenal suppression).
  - [[Endo/Other/Study Material/Drugs/Endo - Mifepristone|Mifepristone]] blocks the **glucocorticoid receptor** (improves glycemic/clinical control while **serum cortisol and ACTH remain high**; must exclude pregnancy).
- **Adrenal incidentaloma (>1 cm on imaging):** Assess malignancy risk first (benign adenoma = smooth, unilateral, **<4 cm**, unenhanced **<10 HU**, >50% contrast washout). Screen for hormone hyperfunction, and **always rule out pheochromocytoma with plasma/urinary metanephrines before any biopsy**.
- **Relative steroid potencies (vs. hydrocortisone = 1):** **Prednisone** (~3.5–4× GC, low MC), **methylprednisolone** (~5× GC), **dexamethasone** (~25–30× GC, negligible MC — best for pure anti-inflammatory or suppression testing), **9α-fludrocortisone** (10× GC, **200–500× MC** — aldosterone replacement).

## Common confusions and exceptions

- **High-dose DST dosing differs across lectures:** E27 teaches 16 mg or 2 mg q6h × 2 days (≥50% suppression favors Cushing disease), whereas E30 teaches an overnight 8 mg high-dose DST; know the principle (pituitary retains partial feedback sensitivity; adrenal and ectopic do not).
- **Primary vs. secondary aldosteronism (contrast with cortisol disorders):** Resistant hypertension + hypokalemia + **suppressed renin** + high aldosterone (>30 ng/dL, ARR >30) = **primary aldosteronism** (bilateral hyperplasia ~60–70% vs. Conn adenoma ~30–35%; treat with spironolactone/eplerenone). High aldosterone + **high renin** = **secondary aldosteronism** (renal artery stenosis, CHF, cirrhosis, volume depletion).
- **Cross-system links:** See [[Renal/Renal Hub|Renal Hub]] for collecting duct aldosterone/ENaC handling and type IV RTA (hyporeninemic hypoaldosteronism), and [[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] for mineralocorticoid receptor antagonist use in heart failure and resistant hypertension.

## Retrieval prompts

- A postoperative patient develops fluid-refractory hypotension, Na<sup>+</sup> 133, K<sup>+</sup> 5.8, and hyperpigmentation of palmar creases. Which hormone deficits explain each finding, and what immediate IV regimen is required?
- How do 21-hydroxylase, 11β-hydroxylase, and 17α-hydroxylase deficiencies separate using only blood pressure, serum K<sup>+</sup>, and virilization?
- Why does serum cortisol remain elevated—or even rise—in a Cushing patient responding clinically to mifepristone?

## Sources

- [[Endo/Lecture/E24 Physiology of the Adrenal Glands - Detailed Notes|E24]] — steroidogenesis, CAH blocks, Cushing vs. Addison, primary/secondary aldosteronism, corticosteroid potencies
- [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes|E25]] — ACTH cutoffs, Crooke hyaline change, Waterhouse-Friderichsen syndrome, type IV RTA, adrenal tumors
- [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes|E27]] — steroid pharmacology, crisis protocol, ketoconazole, metyrapone, etomidate, mifepristone
- [[Endo/Lecture/E30 Adrenal Disorders Blank Case Studies - Detailed Notes|E30]] — Cushing screening/localization, cosyntropin test, TARTs in 21-OH CAH, incidentaloma rules
- [[Endo/Lecture/EX RXBricks/EX.8 Physiology, Pathology and Pharmacology of Adrenal Cortex and Medullary Disorders - Detailed Notes|EX.8]] (Q1–Q10) — CAH questions, primary vs. secondary AI, steroid leukocytosis (neutrophil demargination), spironolactone
- Comparators & Concepts: [[Endo/Study Material/Conditions/Comparator/Adrenal Disorders|Adrenal Disorders]], [[Endo/Study Material/Drugs/Endo - Drug Comparator|Endo - Drug Comparator]], [[Endo/Other/Study Material/Concepts/Adrenal Steroidogenesis and CAH Patterns|Adrenal Steroidogenesis and CAH Patterns]], [[Endo/Other/Study Material/Concepts/Adrenal Excess and Insufficiency Patterns|Adrenal Excess and Insufficiency Patterns]]
