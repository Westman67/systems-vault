---
title: Lithium
aliases:
  - lithium therapy
type: drug
system: Renal
class: mood stabilizer
tags:
  - renal
  - calcium
  - CaSR
cssclasses:
  - renal-guide
---

# Lithium

> [!summary] Rapid recall
> - **Raises the calcium threshold at which CaSR suppresses PTH**, so PTH and serum calcium can be mildly elevated
> - Causes **nephrogenic DI** through AVP resistance
> - **Enters collecting-duct principal cells through ENaC**, so amiloride limits its entry
> - **HCTZ can raise lithium levels**

## Mechanism

- At a calcium level that normally suppresses PTH, the shifted CaSR threshold permits continued PTH secretion
- The instructor observes this in patients treated for bipolar disorder
- The RLS states lithium enters through ENaC in the collecting duct
- Cinacalcet sensitizes CaSR, whereas lithium desensitizes it

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    L["<b>Lithium</b>"] --> C["↑ CaSR set point<br/>for PTH suppression"] --> H["<b>PTH and calcium<br/>mildly ↑</b>"]
    L --> E["Enters principal cells<br/>through <b>ENaC</b>"] --> A["Disrupts ADH–V₂–cAMP–AQP2"] --> D["<b>Nephrogenic DI</b>"]
    M["<b>Amiloride</b>"] -.-> E
    classDef drug fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class L,M drug
    class C,E,A proc
    class H,D out
```

*Schematic · the two renal actions of lithium*

## Associations

- **Hypercalcemia** and possible volume or kidney problems
- Long-term **AVP resistance**
- Chronic tubulointerstitial nephritis and cysts
- Type 1 RTA
- Minimal change disease
- Hyperparathyroidism

## Nephrogenic DI case

- The case has **6 L/day dilute urine, Na⁺ 154 mEq/L, and unchanged urine osmolality of 120 mOsm/L after desmopressin**
- Loss of access to drinking water during intubation exposes a defect that may have been compensated before admission
- The lecturer corrected any implication that stopping lithium necessarily caused the concentrating defect
- Amiloride is listed when lithium must continue, and hydrochlorothiazide is another taught option
- The dialysis threshold is not presented as an independent current protocol

## Cautions

- The calcium handout lists discontinuing a contributing medication as a cause-directed hypercalcemia strategy
- The course supplies no dosing, monitoring interval, or individualized stopping rule

*Further reading:* [[Renal/Lecture/R26 - Serum Calcium & Magnesium Regulation (Pathophysiology)/R26 - Detailed Notes.md|R26]] (RLS p. 13 · transcript p. 8 · Calcium Notes pp. 1–2) · [[Renal/Lecture/R36 - Treatment Pitfalls & AI Use Case Studies (Clinical)/R36 - Detailed Notes.md|R36]] (RLS pp. 21–25 · Lecture Slides pp. 19–20, 28 · transcript pp. 20–23, 29) · [[Renal/Study Material/Topics/Pharmacology|Pharmacology]] · [[Renal/Study Material/Concepts/Renal Calcium and Magnesium Transport|Renal Calcium and Magnesium Transport]] · [[Renal/Study Material/Concepts/ADH, Aquaporins and Water Balance.md|ADH and Water Balance]]
