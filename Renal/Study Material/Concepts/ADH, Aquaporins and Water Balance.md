---
title: ADH, Aquaporins and Water Balance
aliases: [Vasopressin and AQP2, ADH water response]
type: concept
system: Renal
domains: [physiology, clinical]
exam_priority: high
cssclasses:
  - renal-guide
---

# ADH, Aquaporins and Water Balance

> [!question] How can ADH conserve water without directly transporting water?
> - **ADH changes late-nephron permeability** and relies on the medullary gradient to pull the water out

## Mechanism

- **Hypothalamic osmolality sensing** is the main ordinary release signal
    - Reduced effective arterial volume increases the ADH response
- Posterior-pituitary ADH binds **basolateral V2 receptors** on the distal and principal-cell pathway
- **Adenylyl cyclase → cAMP → PKA** inserts stored **AQP2** into the apical membrane
- Water enters through AQP2 and exits toward blood through constitutive basolateral **AQP3 and AQP4**
- **The medullary osmotic gradient is required**
    - ADH also supports Na⁺/K⁺/2Cl⁻, NCC, and inner-medullary urea reabsorption to maintain the gradient
- Ethanol suppresses ADH, and nicotine and morphine stimulate it in the course

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    S["<b>↑ osmolality</b> or<br/>↓ EABV"] --> A["<b>ADH</b> release"] --> V["Basolateral <b>V₂</b>"] --> C["AC → cAMP → PKA"] --> Q["<b>Apical AQP2</b><br/>insertion"] --> W["Water exits via<br/>AQP3 and AQP4"] --> U["<b>Concentrated urine</b><br/>needs medullary gradient"]
    classDef start fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class S start
    class A,V,C,Q,W proc
    class U out
```

*Schematic · ADH–V₂–cAMP–AQP2 pathway*

![[Renal/Other/Media/Solute Handling/R8 Slide 009 - Antidiuretic Hormone Mechanism in Principal Cells.webp|620]]

*Lecture Slides Photos, R8 · Antidiuretic hormone mechanism in principal cells*

## Patterns that make dilute urine

| Pattern | Key distinction |
|---|---|
| **Central diabetes insipidus** | Too little ADH, and exogenous ADH can raise urine osmolality if the kidney response is intact |
| **Nephrogenic diabetes insipidus** | ADH is present but the kidney response is impaired, so exogenous ADH does not concentrate urine appropriately |
| **Excessive water intake** | Suppresses ADH through lowered osmolality, and urine can concentrate on water deprivation if the axis is intact |

- **All three can produce dilute urine**, so urine dilution alone does not identify the cause

## Applications

- **Dual-input principle**
    - Low EABV can maintain ADH even when plasma is hypotonic
    - A near-euvolemic SIADH-pattern patient has concentrated urine despite no appropriate volume or tonic stimulus
    - The hypernatremia guide contrasts high ADH with dilute urine in hypercalcemia-associated nephrogenic DI
- **Correction-sensitive consequence**
    - Restoring low EABV can remove nonosmotic stimulation, lower urine osmolality, and abruptly increase free-water clearance
    - Concentrated urine in SIADH is separated from dilute urine in primary polydipsia or low-solute intake, and renal function and medication context remain essential
- **Lithium case**
    - An intubated postoperative patient with long-term lithium use has 6 L/day urine, Na⁺ 154 mEq/L, urine osmolality 120 mOsm/L, and **no rise after desmopressin**
    - That supports **AVP resistance rather than deficiency**, whereas pituitary surgery and subarachnoid hemorrhage would suggest central DI
    - Chronic lithium-related concentrating impairment may only become obvious when the patient cannot drink to replace ongoing losses
    - **Measure urine osmolality first in polyuria** to separate water from solute diuresis, and do not mistake lithium discontinuation for the proven new cause

## Retrieval prompts

- Which aquaporin is regulated, and on which membrane
- Why is a medullary gradient required even after AQP2 insertion
- What separates central DI, nephrogenic DI, and primary polydipsia

*Further reading:* [[Renal/Lecture/R8 - ADH and Aldosterone (Physiology)/R8 - Detailed Notes|R8]] (RLS pp. 9–10, 35–36 · Notes pp. 5–6, 6, 10–11 · transcript Part 2 pp. 3–5) · [[Renal/Lecture/R23 - Fluid Regulation Disorders (Pathophysiology)/R23 - Detailed Notes.md|R23]] (RLS pp. 40–41) · [[Renal/Lecture/R24 - Electrolyte Disorders (Pathophysiology)/R24 - Detailed Notes.md|R24]] (RLS pp. 37–42 · transcript pp. 13–14, 17–18) · [[Renal/Lecture/R27 - Fluid Imbalance Case Studies (Clinical)/R27 - Detailed Notes.md|R27]] (RLS pp. 19–24, 32–40 · Hypernatremia Guide pp. 15–17) · [[Renal/Lecture/R36 - Treatment Pitfalls & AI Use Case Studies (Clinical)/R36 - Detailed Notes.md|R36]] (RLS pp. 21–25 · Lecture Slides pp. 17–20, 28 · transcript pp. 18–23, 29) · [[Renal/Study Material/Topics/Physiology|Physiology]] · [[Renal/Study Material/Concepts/Countercurrent Gradient and Urine Concentration|Countercurrent Gradient]]
