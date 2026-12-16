---
title: Furosemide
aliases:
  - Lasix
type: drug
system: Renal
class: loop diuretic
tags:
  - renal
  - diuretic
cssclasses:
  - renal-guide
---

# Furosemide

> [!summary] Rapid recall
> - **Inhibits the TAL Na⁺/K⁺/2Cl⁻ cotransporter (NKCC2)**, the prototype high-ceiling loop diuretic
> - Mimics **Bartter-type K⁺ wasting and metabolic alkalosis**
> - **Raises urinary Ca²⁺ and Mg²⁺** and impairs both urine dilution and concentration
> - **Overdiuresis is the most common adverse presentation**, with AIN and ototoxicity less common

## Mechanism and site

- **Site** is the thick ascending limb, also called the straight distal tubule
- Blocks apical Na⁺/K⁺/2Cl⁻ transport, which leaves more salt and water in the tubular fluid
- Removes the ROMK-supported **lumen-positive voltage**, so paracellular Ca²⁺ and Mg²⁺ reabsorption falls
- Reduces the salt contribution to the medullary concentrating gradient
- The Bartter analogy is a transport phenotype, not a claim that every genetic Bartter variant is one molecular lesion

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    F["<b>Furosemide</b><br/>blocks NKCC2"] --> V["↓ lumen-positive voltage"] --> C["<b>↑ urinary Ca²⁺ and Mg²⁺</b>"]
    F --> D["↑ distal Na⁺ and flow"] --> E["↑ ENaC-supported<br/>K⁺ and H⁺ secretion"] --> A["<b>Hypokalemic<br/>metabolic alkalosis</b>"]
    F --> G["Medullary gradient falls"] --> I["<b>Dilution and<br/>concentration impaired</b>"]
    classDef drug fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class F drug
    class V,D,E,G proc
    class C,A,I out
```

*Schematic · consequences of NKCC2 blockade*

![[Renal/Other/Media/Solute Handling/R16 RLS p22.webp|560]]

*RLS p. 22, R16 · Ion transport across the thick ascending limb cell (Katzung)*

## Effects to expect

- Course estimate is up to about **25% of filtered Na⁺ excreted**
- **Chloride is affected more than sodium** (FECl above FENa), with substantial kaliuresis
- Loop effect is described as stronger than the NCC-targeting thiazide examples
- IV loop action can rapidly increase venous capacitance before diuresis in **pulmonary edema**, and later diuresis helps the edema
- The course also discusses selected calcium and K⁺ excess and early AKI contexts

## Adverse effects and cautions

- **Hypokalemic, hypochloremic metabolic alkalosis**
- **Ototoxicity**, dose dependent
- **Mg²⁺ loss**
- **Urate retention and gout**
- **Hypovolemia and overdiuresis**
- Possible **AIN** with WBC casts
- No dose or patient-specific prescribing rule is supplied

## Case applications

- **Hypernatremia from unmatched diuresis**
    - Lasix is the loop example, and impaired medullary concentrating ability can contribute to hypovolemic hypernatremia when diuresis is not matched by water intake
    - In the opening CHF case prior diuretics make actual depletion possible, so neither another dose nor saline follows from the label or Na⁺ 120 alone
- **Calcium and magnesium**
    - NKCC2 inhibition removes lumen positivity so urine losses of both rise, in contrast to the thiazide urine-calcium pattern
- **Alkalosis cases**
    - A volume-depleted wrestler with K⁺ 2.3, HCO₃⁻ 36, and nearly iso-osmotic urine shows loop-associated hypokalemic, chloride-responsive alkalosis
    - Urine Na⁺ and Cl⁻ may be high during dosing and low after the effect subsides
    - In chronic hypercapnia, furosemide-related volume and chloride depletion helps maintain post-intubation alkalosis
- **Hyperkalemia with heart failure**
    - The lecturer favors furosemide over HCTZ when the patient still makes urine, because of the distal-delivery mechanism
- **Adverse-effect case**
    - After IV furosemide 80 mg twice daily for heart-failure congestion the patient improves but can develop low BP, tachycardia, K⁺ 3.2, and urine near 400 mL/day
    - WBC casts from possible AIN and dose-dependent hearing loss are possible toxicities
    - **Overdiuresis is the more common presentation**
- **Shock and ATN recovery**
    - Prior loop exposure is one of several prerenal stressors when septic hypotension develops, and the lecture does not attribute ATN to furosemide alone
    - A much larger diuresis continues after the drug stops as tubules recover, and continuing a diuretic in that phase could renew hypoperfusion

## Compare

| Drug | Contrast |
|---|---|
| [[Ethacrynic Acid\|Ethacrynic Acid]] | Non-sulfonamide loop |
| [[Renal/Study Material/Drugs/Hydrochlorothiazide\|Hydrochlorothiazide]] | DCT NCC, lowers urine Ca²⁺ |

*Further reading:* [[Renal/Lecture/R7 - Countercurrent Mechanism, Distal Tubule & Collecting Duct (Physiology)/R7 - Detailed Notes|R7]] (RLS pp. 12, 23 · transcript Parts 3–4) · [[Renal/Lecture/R16 - Diuretics I (Pharmacology)/R16 - Detailed Notes.md|R16]] (RLS pp. 20–25) · [[Renal/Lecture/R17 - Diuretics II (Pharmacology)/R17 - Detailed Notes.md|R17]] (RLS pp. 3–6) · [[Renal/Lecture/R24 - Electrolyte Disorders (Pathophysiology)/R24 - Detailed Notes.md|R24]] (transcript pp. 1, 15–16 · Lecture Slides pp. 28, 30–31) · [[Renal/Lecture/R26 - Serum Calcium & Magnesium Regulation (Pathophysiology)/R26 - Detailed Notes.md|R26]] (RLS pp. 9, 13, 27 · transcript pp. 6–7, 16–17) · [[Renal/Lecture/R32 - Serum Potassium Regulation (Pathophysiology)/R32 - Detailed Notes.md|R32]] (RLS pp. 15, 22, 28 · transcript pp. 6, 12–13) · [[Renal/Lecture/R35 - Acid-Base Case Studies Advanced (Clinical)/R35 - Detailed Notes.md|R35]] (RLS pp. 5–7, 10–12 · transcript pp. 3–6) · [[Renal/Lecture/R36 - Treatment Pitfalls & AI Use Case Studies (Clinical)/R36 - Detailed Notes.md|R36]] (RLS pp. 12–13 · Lecture Slides pp. 10–11 · transcript pp. 10–12) · [[Renal/Lecture/R38 - Nephrology Clinical Case Discussion/R38 - Detailed Notes.md|R38]] (RLS pp. 4, 11, 24, 27 · transcript pp. 13–14) · [[Renal/Study Material/Topics/Pharmacology|Pharmacology]] · [[Renal/Study Material/Concepts/Diuretic Segment and Electrolyte Logic|Diuretic Segment and Electrolyte Logic]]
