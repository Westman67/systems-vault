---
title: SIADH, Diabetes Insipidus, and Water Balance Workup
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
  - E7
  - E11
  - EX.5
cssclasses:
  - study-guide
---

# SIADH, Diabetes Insipidus, and Water Balance Workup

> [!summary]
> Plasma osmolality (~280–290 mOsm/kg) is defended by **AVP (ADH)** before thirst triggers, acting via **V<sub>2</sub> receptors → cAMP/PKA → apical aquaporin-2 insertion** in collecting duct principal cells. Split **hypernatremia/polyuria** using **Posm vs. Uosm** and **desmopressin (dDAVP) response** (central DI concentrates urine; nephrogenic DI stays dilute; primary polydipsia concentrates partially and has suppressed copeptin), separate both from **SIADH** (euvolemic hypotonic hyponatremia with concentrated urine and high UNa), and correct chronic dysnatremias **slowly** to avoid cerebral edema or osmotic demyelination.

## Mental model

Water balance disorders mirror each other across one receptor switch (**V<sub>2</sub> in collecting duct principal cells**):
1. **Too little V<sub>2</sub> action (Diabetes Insipidus):** Collecting duct stays water-impermeable → large volumes of dilute urine (up to ~24 L/day) → **hypernatremia** whenever water access or thirst is impaired.
   - **Central (AVP deficiency):** Hypothalamic/stalk loss of AVP; **kidneys still respond** to exogenous **dDAVP**.
   - **Nephrogenic (AVP resistance):** High AVP/**copeptin**, but kidneys fail to respond (X-linked V<sub>2</sub>, AQP2, **lithium**, hypercalcemia, hypokalemia).
2. **Too much V<sub>2</sub> action despite hypo-osmolality (SIADH):** Unregulated AVP retains free water → dilutional **hyponatremia** + low Posm, yet **no peripheral edema** because volume expansion triggers natriuresis (high urine Na<sup>+</sup>).

```mermaid
flowchart TD
    A{"Serum Na+ & Osmolality"} -->|"High Na+ / Polyuria<br/>(Posm >300, Uosm <300)"| B["Rule out osmotic diuresis (glucose),<br/>hypercalcemia, hypokalemia"]
    B --> C{"Water Deprivation + Aqueous AVP<br/>(or Hypertonic Saline + Copeptin)"}
    C -->|"Uosm ~doubles after dDAVP;<br/>stimulated copeptin <4.9 pmol/L"| D["<b>Central DI (AVP Deficiency)</b><br/>Treat: dDAVP (watch breakthrough!)"]
    C -->|"Minimal Uosm rise after dDAVP;<br/>baseline copeptin >21.4 pmol/L"| E["<b>Nephrogenic DI (AVP Resistance)</b><br/>Stop lithium; fix Ca2+/K+"]
    C -->|"Uosm >600 or rises to ~700,<br/>Posm <270, copeptin >4.9"| F["<b>Primary Polydipsia</b><br/>Restrict water intake"]
    A -->|"Low Na+ (<135), Low Posm<br/>Euvolemic, No Edema"| G["Check Uosm (>100, often >600)<br/>and Urine Na+ (high)"]
    G --> H["<b>SIADH</b> (SCLC, CNS, lung, SSRIs,<br/>carbamazepine, cyclophosphamide)<br/>Fluid restriction / 3% NaCl / Tolvaptan"]
```

## Master synthesis

*Legend: `↑` = elevated, `↓` = decreased, `↔` = normal.*

| Disorder | Serum Na<sup>+</sup> & P<sub>osm</sub> | Urine osm & U<sub>Na</sub> | AVP / Copeptin | Response to dDAVP / Water deprivation | Key causes & treatment |
|---|---|---|---|---|---|
| **Central DI (AVP deficiency)** | **↑** (if water restricted) | **↓** (<300 mOsm/kg) | **↓** (stimulated copeptin <4.9 pmol/L) | **U<sub>osm</sub> ~doubles** at 1 h post-vasopressin | **Neurosurgery** (most common inpatient), stalk lesion/craniopharyngioma, trauma, Wolfram, AD misfolding → **dDAVP** (allow daily urine breakthrough!) |
| **Nephrogenic DI (AVP resistance)** | **↑** (if water restricted) | **↓** (<300 mOsm/kg) | **↑↑** (baseline copeptin >21.4 pmol/L) | Minimal or absent response to vasopressin | X-linked **V<sub>2</sub>**, AD/AR **AQP2**, **lithium**, **hypercalcemia**, **hypokalemia**, demeclocycline, PKD, sickle cell nephropathy → treat cause (chlorothiazide/amiloride in infants) |
| **Primary polydipsia** | **↓** or low-normal (<270–280) | **↔ / ↑** (up to ~650–700 after deprivation) | Suppressed basally; rises with hypertonic saline (>4.9) | Concentrates partially (medullary gradient washed out, reversible) | Habitual/psychogenic water drinking → behavioral fluid reduction |
| **SIADH** | **↓** (<135; low P<sub>osm</sub>) | **↑↑** (inappropriately concentrated; **↑ U<sub>Na</sub>**) | **↑↑** (inappropriate for P<sub>osm</sub>) | Already maximally antidiuretic; no edema (natriuresis) | **Small cell lung cancer**, stroke/trauma, pneumonia/TB, **SSRIs, carbamazepine, cyclophosphamide, vincristine, NSAIDs** → **fluid restriction**, 3% saline if seizures, **tolvaptan** |

## Why the pattern occurs

- **Why osmoreceptors fire before thirst while baroreceptors fire larger surges:** Osmoreceptors around the third ventricle respond to a **1–2% P<sub>osm</sub> rise** (threshold ~280 mOsm/kg) to conserve water early, before thirst activates (~288–294 mOsm/kg). Hemodynamic volume/BP loss requires a **~10% drop** to activate, but then drives massive AVP surges (>20 pg/mL) that also cause **V<sub>1A</sub> arteriolar vasoconstriction** (used clinically in ICU hypotension).
- **Why desmopressin (dDAVP) lasts 12 hours without vasoconstriction:** Deaminating the N-terminal cysteine prevents aminopeptidase cleavage (extending half-life from **5 min → 12 h**), while substituting **D-arginine** at position 8 creates **V<sub>2</sub> selectivity** (losing V<sub>1A</sub> pressor activity). Higher doses also release **Factor VIII and vWF** (treating hemophilia A and von Willebrand disease).
- **Why chronic dysnatremias must be corrected slowly:**
  - **Chronic hypernatremia:** Brain cells synthesize intracellular **idiogenic osmoles** to restore cell volume; lowering Na<sup>+</sup> faster than **0.5 mmol/L/h (≤10–12 mmol/L/day)** draws water rapidly into brain cells → **cerebral edema**.
  - **Chronic hyponatremia (SIADH):** Brain cells have extruded intracellular osmoles; raising Na<sup>+</sup> too rapidly shrinks brain cells → **osmotic demyelination syndrome**.

## What changes when...

- **Postoperative hypothalamic/pituitary surgery (e.g., craniopharyngioma) — Triphasic AVP Response:**
  1. **Phase 1 (0.5–2 days):** **DI** from stalk edema/reduced vascularity blocking release of stored AVP.
  2. **Phase 2 (1–10 days):** **SIADH** from necrosis of dying AVP neurons dumping stored hormone uncontrollably (risk of severe hyponatremia if long-acting dDAVP was given!).
  3. **Phase 3 (permanent):** **Permanent DI** once 80–90% of magnocellular neurons are lost.
  - **Clinical rule:** **Avoid long-acting dDAVP during the first 48–72 hours** post-op; use short-acting/titratable fluids or IV vasopressin until trajectory is clear.
- **Neonates/infants on dDAVP:** Because liquid milk supplies all calories, strict fluid restriction (1 L/m<sup>2</sup>/day) with maximal dDAVP causes caloric starvation or dilutional hyponatremia; manage with low-solute formula + **chlorothiazide (± amiloride)** or low-dose intermittent dDAVP allowing daily urine breakthrough.
- **Desmopressin + unrestricted drinking:** Once dDAVP locks collecting ducts open, the kidney *cannot* excrete free water → **iatrogenic water intoxication / hyponatremia** (E13 Q: nasal dDAVP overdose → Na<sup>+</sup> 118, Posm 260, Uosm 600).
- **Hypernatremia volume assessment & free-water deficit formula:** Resuscitate hypovolemic shock with isotonic saline first, then replace free-water deficit with **0.45% or 0.225% saline** slowly:
  $$\text{Free-water deficit (L)} = 0.6 \times \text{lean body weight (kg)} \times \frac{\mathrm{Na_{measured}} - 140}{140}$$

## Common confusions and exceptions

- **Copeptin replaces uncomfortable water-deprivation tests:** Equimolar C-terminal fragment of preprovasopressin, far more stable in plasma; baseline **>21.4 pmol/L** diagnoses nephrogenic DI immediately, and hypertonic-saline-stimulated **<4.9 pmol/L** separates central DI from primary polydipsia.
- **High-volume polyuria with normal Posm/glucose check:** Always rule out **osmotic diuresis (uncontrolled DM)**, **hypercalcemia**, and **hypokalemia** before diagnosing a primary AVP disorder.
- **Cross-system links:** See [[Renal/Renal Hub|Renal Hub]] (`R7`, `R8`, `R23`, `R24`, `R26`) for medullary countercurrent gradient, nephrogenic DI electrolyte mechanisms, and broader hyponatremia/hypernatremia sorting; see [[Pulmonary/Pulmonary Hub|Pulmonary Hub]] for small-cell lung carcinoma, pneumonia, and TB causes of SIADH.

## Retrieval prompts

- Four days after craniopharyngioma resection, a patient who initially had polyuria develops Na<sup>+</sup> 122, Uosm 580, and low urine output. What phase of the triphasic response is occurring, what causes it, and what medication mistake worsens it?
- A patient on lithium presents with polyuria (8 L/day), serum Na<sup>+</sup> 149, Posm 308, and Uosm 160 that rises only to 175 after aqueous vasopressin. What would baseline plasma copeptin show?
- Why does SIADH produce high urinary sodium without peripheral edema?

## Sources

- [[Endo/Lecture/E7 Posterior Pituitary Hormones - Detailed Notes|E7]] — AVP/copeptin synthesis, osmotic vs. volume thresholds, V1/V2/V3 receptors, water deprivation, copeptin, triphasic response, dDAVP dosing
- [[Endo/Lecture/E11 Pituitary Diseases - Detailed Notes|E11]] — post-pituitary surgery DI and pituitary clinical cases
- [[Endo/Lecture/E13 Quiz 1 Review - Detailed Notes|E13]] — dDAVP-induced hyponatremia quiz case
- [[Endo/Lecture/EX RXBricks/EX.5 Posterior Pituitary Hormones, Water Balance, AVP Deficiency, and SIADH - Detailed Notes|EX.5]] (Q1–Q9) — V1A vs. V2 signaling, SIADH labs/causes/treatment, DDAVP indications (central DI, enuresis, hemophilia A, vWD)
- Comparators & Concepts: [[Endo/Study Material/Conditions/Comparator/Pituitary and Water Balance Disorders|Pituitary and Water Balance Disorders]], [[Endo/Other/Study Material/Concepts/AVP Deficiency Versus SIADH|AVP Deficiency Versus SIADH]], [[Endo/Other/Study Material/Concepts/Polyuria and Polydipsia Workup|Polyuria and Polydipsia Workup]], [[Endo/Other/Study Material/Concepts/Postoperative Triphasic AVP Response|Postoperative Triphasic AVP Response]], [[Endo/Other/Study Material/Concepts/Hypernatremia Evaluation and Correction|Hypernatremia Evaluation and Correction]]
