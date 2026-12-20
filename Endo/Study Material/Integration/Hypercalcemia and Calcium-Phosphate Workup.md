---
title: Hypercalcemia and Calcium-Phosphate Workup
type: integration
system: Endo
domains:
  - physiology
  - pathology
  - diagnostics
  - pharmacology
lectures:
  - E14
  - E16
  - E17
  - E19
  - E23
  - EX.7
  - EX.9
status: complete
cssclasses:
  - study-guide
---

# Hypercalcemia and Calcium-Phosphate Workup

> [!summary]
> Confirm true hypercalcemia (albumin-corrected or ionized Ca<sup>2+</sup>), then branch **first on PTH**: high or inappropriately normal PTH points to **primary hyperparathyroidism (PHPT)** or **FHH** (separated by urinary Ca<sup>2+</sup>/Cr clearance before any surgery); suppressed PTH points to **PTHrP malignancy (~80%)**, **osteolysis (~20%)**, or **1,25-(OH)<sub>2</sub>D excess** (granulomatous disease / lymphoma).

## Mental model

Calcium homeostasis runs on a three-organ loop (bone, kidney, gut) governed by the **calcium-sensing receptor (CaSR)** on parathyroid chief cells and renal tubular cells. Any hypercalcemia question collapses into two sequential splits:
1. **Is PTH appropriately suppressed?** A *normal* PTH in the setting of high Ca<sup>2+</sup> is **inappropriately normal** (PTH-dependent).
2. **If PTH-dependent, does the kidney excrete or retain Ca<sup>2+</sup>?** PHPT raises urinary Ca<sup>2+</sup> (stones); inactivating *CASR* variants in FHH fool both the parathyroid and kidney into retaining Ca<sup>2+</sup> (low urinary Ca<sup>2+</sup>, no surgery).

```mermaid
flowchart TD
    A["High serum Ca2+ (confirm with ionized Ca or albumin correction)"] --> B{"Check intact PTH first"}
    B -->|"High or inappropriately normal"| C{"Check 24h urine Ca & Ca/Cr clearance ratio"}
    C -->|"High urine Ca / ratio > 0.02"| D["Primary Hyperparathyroidism (80-85% single adenoma; check MEN 1/2A if <45 or multigland)"]
    C -->|"Low urine Ca (<100 mg/d) / ratio < 0.01"| E["FHH (inactivating CaSR) — Do NOT operate"]
    B -->|"Suppressed PTH"| F{"Check PTHrP, 25-OH-D, 1,25-(OH)2D"}
    F -->|"High PTHrP, low PO4, normal/low 1,25-D"| G["Humoral hypercalcemia of malignancy (~80% of malignancy)"]
    F -->|"High 1,25-(OH)2D, high PO4"| H["Granulomatous disease (sarcoidosis) or lymphoma (macrophage 1-alpha-hydroxylase)"]
    F -->|"Normal PTHrP & D, bone lesions"| I["Osteolytic malignancy (~20%), drugs (thiazides, Vit D/A), milk-alkali"]
```

## Master synthesis

*Legend: `↑` = elevated, `↓` = decreased, `↔` = normal or inappropriately normal.*

| Etiology | PTH | PO<sub>4</sub> | 1,25-(OH)<sub>2</sub>D | Urine Ca<sup>2+</sup> | Discriminating clue & management |
|---|---|---|---|---|---|
| **Primary hyperparathyroidism** | **↑** or **↔** | **↓** (renal wasting) | **↑** | **↑** (stones) | Single adenoma 80–85%, hyperplasia 10–15%, multiple adenomas ~5%, carcinoma <1%; parathyroidectomy or monitor; genetic testing if age <45, multigland, carcinoma, or family history (MEN 1/2A) |
| **FHH (inactivating *CASR*)** | **↔** or mild **↑** | **↔** or mild **↓** | **↔** | **↓** (<100 mg/day; Ca/Cr ratio <0.01) | Autosomal dominant, mild longstanding Ca<sup>2+</sup> (<11 mg/dL), family history; **no treatment, avoid surgery** |
| **PTHrP malignancy** | **↓** | **↓** | **↔** or **↓** | **↑** | ~80% of malignancy hypercalcemia (e.g., squamous cell, renal, bladder, ovarian in revised E16 deck); rapid severe Ca<sup>2+</sup> (often ~14 mg/dL) |
| **Osteolytic malignancy** | **↓** | **↔** or **↑** | **↓** | **↑** | ~20% of malignancy hypercalcemia; local bone destruction suppresses PTH |
| **Sarcoidosis / lymphoma** | **↓** | **↑** | **↑** | **↑** | Extrarenal macrophage 1α-hydroxylase activates vitamin D without PTH control; responds to **prednisone 20–40 mg/day** |
| **Secondary HPT (CKD)** *(contrast)* | **↑** (appropriate) | **↑** (retention) | **↓** (high FGF23 + lost renal 1α-hydroxylase) | **↓** | **Hypocalcemia** drives compensatory PTH rise; cinacalcet sensitizes CaSR |

## Why the pattern occurs

- **Why phosphate splits PHPT/PTHrP from sarcoidosis:** Both PTH and PTHrP act on renal proximal tubules to waste phosphate (↓ PO<sub>4</sub>), whereas calcitriol (1,25-(OH)<sub>2</sub>D) in sarcoidosis increases gut absorption of *both* Ca<sup>2+</sup> and PO<sub>4</sub> while suppressing PTH (↑ PO<sub>4</sub>).
- **Why FHH mimics PHPT in blood but diverges in urine:** Inactivating CaSR mutations shift the calcium set-point upward in *both* the parathyroid (PTH stays nonsuppressed) and the renal thick ascending limb (Ca<sup>2+</sup> is aggressively reabsorbed → hypocalciuria).
- **Why continuous PTH destroys bone while intermittent PTH builds it:** Sustained PTH elevation drives osteoblast RANKL expression and osteoclast resorption (ribs, clavicles, pelvis, mandible), whereas intermittent low-dose PTH analogs (teriparatide, abaloparatide) are anabolic — see [[Endo/Other/Study Material/Concepts/Bone Remodeling and PTH Timing|Bone Remodeling and PTH Timing]].

## What changes when...

- **Severe acute hypercalcemia (shortened QT, MI mimic on ECG):** Follow the E16 time-staged sequence:
  1. **IV normal saline** (immediate — restores volume and promotes calciuresis).
  2. **Subcutaneous calcitonin** (rapid bridge for **24–48 hours** before tachyphylaxis).
  3. **IV zoledronic acid** (durable osteoclast inhibition taking **3–4 days** to peak).
  4. **Prednisone 20–40 mg/day** if granulomatous disease/lymphoma; **dialysis** as last resort.
- **Alkalosis or hypoalbuminemia:** Low albumin lowers *total* Ca<sup>2+</sup> without changing *ionized* Ca<sup>2+</sup>; acute alkalosis lowers *ionized* Ca<sup>2+</sup> (H<sup>+</sup> leaves albumin, freeing binding sites for Ca<sup>2+</sup>) — see [[Endo/Other/Study Material/Concepts/Serum Calcium Fractions and pH Effects|Serum Calcium Fractions and pH Effects]].
- **Thiazide diuretics:** Increase distal renal Ca<sup>2+</sup> reabsorption and can unmask underlying primary hyperparathyroidism.
- **Refractory hypocalcemia:** Always check **Mg<sup>2+</sup>** — severe hypomagnesemia impairs both PTH secretion and target-organ PTH response.

## Common confusions and exceptions

- **Order PTH *before* PTHrP** (E16): never jump straight to PTHrP before proving PTH is suppressed.
- **FHH must be ruled out before parathyroidectomy** (E16): removing parathyroids in FHH fails to cure hypercalcemia and risks permanent hypoparathyroidism.
- **Genetic testing cutoffs vary slightly across lectures:** E16 cites age <30 for PHPT genetic testing (alongside family history, atypical adenoma, or suspected MEN 1/2A/jaw tumor syndrome), while E17 cites age <45, multigland disease, carcinoma, or family history — remember both thresholds as red flags for hereditary disease.
- **Cross-system link:** For renal tubular handling of calcium and magnesium, see [[Renal/Renal Hub|Renal Hub]].

## Retrieval prompts

- A patient has Ca<sup>2+</sup> 10.8 mg/dL, normal PTH, and 24-hour urine Ca<sup>2+</sup> 60 mg/day. What is the mechanism and why is surgery contraindicated?
- Why does sarcoidosis cause hyperphosphatemia alongside hypercalcemia, whereas PHPT and PTHrP cause hypophosphatemia?
- Sequence the 3-step acute inpatient treatment of severe hypercalcemia by onset time.

## Sources

- [[Endo/Lecture/E14 Physiology of the Parathyroid Glands, Calcium, Vit. D - Detailed Notes|E14]] — PTH/calcitriol/FGF23 physiology, PHPT vs. CKD secondary HPT, bone resorption sites
- [[Endo/Lecture/E16 Calcium, Calcium Sensing Receptors and Correction for Albumin FHH - Detailed Notes|E16]] — PTH-first sorting, FHH vs. PHPT, malignancy breakdown, acute hypercalcemia treatment sequence
- [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes|E17]] — PHPT etiology percentages, hereditary red flags, MEN 1
- [[Endo/Lecture/E19 Medical Treatment of Metabolic Bone Disease - Detailed Notes|E19]] — bisphosphonates, RANKL/OPG, intermittent vs. continuous PTH
- [[Endo/Lecture/E23 Mineral Metabolism Disorders - Clinical Case Study - Detailed Notes|E23]] — clinical case application
- [[Endo/Lecture/EX RXBricks/EX.7 Calcium and Phosphate Metabolism - Detailed Notes|EX.7]] (review questions 2, 3, 5–12) & [[Endo/Lecture/EX RXBricks/EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes|EX.9]] (review questions 1, 8) — Ca<sup>2+</sup>/pH/FHH/PHPT/sarcoidosis/PTHrP & MEN1/MEN2A vs. MEN2B parathyroid calcium
- Concepts: [[Endo/Other/Study Material/Concepts/Hypercalcemia Mechanisms|Hypercalcemia Mechanisms]], [[Endo/Other/Study Material/Concepts/Familial Hypocalciuric Hypercalcemia Versus Primary Hyperparathyroidism|FHH Versus Primary Hyperparathyroidism]], [[Endo/Other/Study Material/Concepts/Serum Calcium Fractions and pH Effects|Serum Calcium Fractions and pH Effects]], [[Endo/Other/Study Material/Concepts/Bone Remodeling and PTH Timing|Bone Remodeling and PTH Timing]]

- [[Endo/Lecture/E36 Quiz 2 - Detailed Notes#Question routes by topic|E36 Quiz 2 review]] · Q4–Q5, Q7–Q8, Q10 and Q14 rehearse the pathway from calcium and PTH to phosphate, urinary calcium and calcitriol
