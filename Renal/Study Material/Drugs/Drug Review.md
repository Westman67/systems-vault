---
title: Drug Review
type: completed-drug
system: Renal
layer: Drugs
status: complete
source: Renal/Study Material/Drugs/
cssclasses:
  - study-guide
aliases:
  - "Renal Drugs - Completed"
---

# Drug Review

*Drugs are grouped by the problem they treat or the nephron site they act on, and every drug is named in Title Case. Each individual note remains linked as the source layer. Use the [[Renal/Study Material/Drugs/Drug Comparator|Drug Comparator]] for side-by-side Step 1 comparison, the [[Renal/Other/Study Material/Drugs/Renal Drug Index|Drug Index]] for navigation, and the [[Renal/Study Material/Topics/Pharmacology|Completed Pharmacology Topic]] for the topic-level review.*

## 1. Diuretics by nephron site

*The target segment explains the urine pattern, the electrolyte risk, and the use.*

![[Renal/Other/Media/Study Guide Diagrams/Renal - Diuretic Sites of Action.excalidraw.svg|760]]

*Schematic · primary nephron site of each diuretic class*

| Class | Site | Urinary pattern | Max filtered Na⁺ excreted |
|---|---|---|:--:|
| **CA inhibitor** ([[Renal/Other/Study Material/Drugs/Acetazolamide\|Acetazolamide]]) | Proximal HCO₃⁻ reclamation | Na⁺ ↑, **K⁺ ↑↑**, Ca²⁺ and Mg²⁺ unchanged | 5% |
| **Osmotic** ([[Renal/Other/Study Material/Drugs/Mannitol\|Mannitol]]) | Water-permeable segments | **Na⁺ ↑↑**, K⁺ ↑, Mg²⁺ ↑ | 20% |
| **Loop** ([[Renal/Other/Study Material/Drugs/Furosemide\|Furosemide]], [[Renal/Other/Study Material/Drugs/Ethacrynic Acid\|Ethacrynic Acid]]) | TAL NKCC2 | **Na⁺ ↑↑↑, K⁺ ↑↑, Ca²⁺ ↑↑**, Mg²⁺ ↑ | 25% |
| **Thiazide** ([[Renal/Other/Study Material/Drugs/Renal - Hydrochlorothiazide\|Hydrochlorothiazide]], [[Renal/Other/Study Material/Drugs/Chlorthalidone\|Chlorthalidone]]) | DCT NCC | Na⁺ ↑↑, K⁺ ↑, **Ca²⁺ ↓**, Mg²⁺ ↑ | 8% |
| **MR antagonist** ([[Renal/Other/Study Material/Drugs/Spironolactone\|Spironolactone]], [[Renal/Other/Study Material/Drugs/Finerenone\|Finerenone]]) | MR upstream of ENaC | Na⁺ ↑, **K⁺ ↓** | 3% |
| **ENaC blocker** ([[Renal/Other/Study Material/Drugs/Amiloride\|Amiloride]]) | Direct ENaC block | Na⁺ ↑, **K⁺ ↓** | 3% |
| **V2 antagonist** ([[Renal/Other/Study Material/Drugs/Tolvaptan\|Tolvaptan]], [[Renal/Other/Study Material/Drugs/Conivaptan\|Conivaptan]]) | Collecting-duct water | **Aquaresis** without salt wasting | not listed |

- Arrows describe **urinary excretion**, not plasma concentration
- **Loops and thiazides** tend toward hypokalemic alkalosis, whereas **ENaC and MR blockers** tend toward hyperkalemia and acidosis
- **Loop plus thiazide** compounds K⁺ loss, **loop plus acetazolamide** opposes acid–base effects but compounds K⁺ depletion
- **Sulfonamide group** is shared by CA inhibitors, thiazides, and most loops, and ethacrynic acid is the exception
- **HCTZ can raise lithium**, and amiloride limits lithium entry


### Acetazolamide

> [!summary] Rapid recall
> - **Prototype proximal carbonic anhydrase inhibitor**, and the main CA inhibitor the lecturer says to know
> - Causes **bicarbonaturia and alkaline urine**
> - Final Na⁺ loss is modest (**about 5% of the filtered load**) because downstream segments compensate
> - **K⁺ wasting** and a self-limited **hyperchloremic metabolic acidosis**

#### Mechanism and effects

- Interrupts H⁺ recycling for **NHE3-linked HCO₃⁻ reabsorption**
- Increased distal Na⁺, HCO₃⁻, and flow promote K⁺ wasting
- Plasma HCO₃⁻ falls, so diuresis wanes as less filtered HCO₃⁻ remains to inhibit

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["<b>Acetazolamide</b><br/>blocks CA"] --> B["↓ H⁺ recycling<br/>↓ NHE3-linked<br/>HCO₃⁻ reabsorption"] --> C["<b>Bicarbonaturia<br/>alkaline urine</b>"]
    C --> D["↑ distal Na⁺, HCO₃⁻, flow"] --> E["<b>K⁺ wasting</b>"]
    C --> F["↓ plasma HCO₃⁻"] --> G["<b>Hyperchloremic acidosis</b><br/>self-limited"]
    classDef drug fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class A drug
    class B,D proc
    class C,E,F,G out
```

*Schematic · proximal CA inhibition*

#### Uses taught

- Glaucoma pressure reduction
- Altitude-sickness prophylaxis
- Short-term augmentation of distal diuretics
- Correction of loop-related metabolic alkalosis
- Weak-acid excretion by urine alkalinization
- Topical dorzolamide and brinzolamide are separate eye agents

#### Cautions

- **K⁺ depletion and cirrhosis are stated contraindications**
- Alkaline urine may favor calcium-phosphate stones

#### Exam clues

- The lecturer explicitly says acetazolamide is the main CA inhibitor to know
- **Pharmacokinetics are not on his exam**
- In the post-hypercapnic alkalosis case it is an option after ventilation improves but retained bicarbonate persists
    - The presenter reserved it for refractory alkalosis and said volume and chloride replacement sufficed in this patient
    - The case is not a standing instruction to give acetazolamide after intubation

*Further reading:* [[R16 Diuretics I (Pharmacology) - Detailed Notes|R16]] (RLS pp. 7, 9–17 · transcript pp. 3, 5–7) · [[R35 Acid-Base Case Studies Advanced (Clinical) - Detailed Notes|R35]] (RLS pp. 10–12 · transcript p. 6) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Concepts/Diuretic Segment and Electrolyte Logic|Diuretic Segment and Electrolyte Logic]]

*Individual note* [[Renal/Other/Study Material/Drugs/Acetazolamide|Acetazolamide]]

### Mannitol

> [!summary] Rapid recall
> - **Osmotic diuretic** that keeps water in tubular fluid and increases urinary water loss
> - **IV, freely filtered, not reabsorbed**
> - Strongest in the water-permeable **proximal tubule**
> - **Hypovolemia** is the main adverse effect

#### Mechanism

- Luminal osmotic effect retains water in the filtrate rather than binding a receptor
- Unreabsorbed glucose causes the same osmotic diuresis, and glucose is not proposed as a prescribed diuretic
- Depends on filtration to reach the lumen
- The R7 diuretic summary names no narrower site

#### Uses and cautions

- Uses named are **rapid lowering of intraocular or intracranial pressure** and prevention or treatment of early oliguric AKI (rhabdomyolysis is an example)
- **Hypovolemia, CHF, established anuria, and active intracranial bleeding** are cautions or contraindications
- Maximum filtered Na⁺ excretion is about 20% for the class
- **Urea, glycerin, and isosorbide are explicitly not test targets**

#### Tonicity application

- Mannitol is an effective extracellular osmole that can draw water out of cells and **lower measured serum sodium despite elevated tonicity**
- This is hypertonic dilution, not the high-lipid or high-protein laboratory artifact called pseudohyponatremia

*Further reading:* [[R7 Countercurrent Mechanism, Distal Tubule & Collecting Duct (Physiology) - Detailed Notes|R7]] (RLS p. 23 · transcript Part 4 p. 1) · [[R16 Diuretics I (Pharmacology) - Detailed Notes|R16]] (RLS pp. 18–19 · transcript pp. 7–8) · [[R24 Electrolyte Disorders (Pathophysiology) - Detailed Notes|R24]] (RLS pp. 12–14 · transcript p. 4) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]]

*Individual note* [[Renal/Other/Study Material/Drugs/Mannitol|Mannitol]]

### Furosemide

> [!summary] Rapid recall
> - **Inhibits the TAL Na⁺/K⁺/2Cl⁻ cotransporter (NKCC2)**, the prototype high-ceiling loop diuretic
> - Mimics **Bartter-type K⁺ wasting and metabolic alkalosis**
> - **Raises urinary Ca²⁺ and Mg²⁺** and impairs both urine dilution and concentration
> - **Overdiuresis is the most common adverse presentation**, with AIN and ototoxicity less common

#### Mechanism and site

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

#### Effects to expect

- Course estimate is up to about **25% of filtered Na⁺ excreted**
- **Chloride is affected more than sodium** (FECl above FENa), with substantial kaliuresis
- Loop effect is described as stronger than the NCC-targeting thiazide examples
- IV loop action can rapidly increase venous capacitance before diuresis in **pulmonary edema**, and later diuresis helps the edema
- The course also discusses selected calcium and K⁺ excess and early AKI contexts

#### Adverse effects and cautions

- **Hypokalemic, hypochloremic metabolic alkalosis**
- **Ototoxicity**, dose dependent
- **Mg²⁺ loss**
- **Urate retention and gout**
- **Hypovolemia and overdiuresis**
- Possible **AIN** with WBC casts
- No dose or patient-specific prescribing rule is supplied

#### Case applications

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

#### Compare

| Drug | Contrast |
|---|---|
| [[Renal/Other/Study Material/Drugs/Ethacrynic Acid\|Ethacrynic Acid]] | Non-sulfonamide loop |
| [[Renal/Other/Study Material/Drugs/Renal - Hydrochlorothiazide\|Hydrochlorothiazide]] | DCT NCC, lowers urine Ca²⁺ |

*Further reading:* [[R7 Countercurrent Mechanism, Distal Tubule & Collecting Duct (Physiology) - Detailed Notes|R7]] (RLS pp. 12, 23 · transcript Parts 3–4) · [[R16 Diuretics I (Pharmacology) - Detailed Notes|R16]] (RLS pp. 20–25) · [[R17 Diuretics II (Pharmacology) - Detailed Notes|R17]] (RLS pp. 3–6) · [[R24 Electrolyte Disorders (Pathophysiology) - Detailed Notes|R24]] (transcript pp. 1, 15–16 · Lecture Slides pp. 28, 30–31) · [[R26 Serum Calcium & Magnesium Regulation (Pathophysiology) - Detailed Notes|R26]] (RLS pp. 9, 13, 27 · transcript pp. 6–7, 16–17) · [[R32 Serum Potassium Regulation (Pathophysiology) - Detailed Notes|R32]] (RLS pp. 15, 22, 28 · transcript pp. 6, 12–13) · [[R35 Acid-Base Case Studies Advanced (Clinical) - Detailed Notes|R35]] (RLS pp. 5–7, 10–12 · transcript pp. 3–6) · [[R36 Treatment Pitfalls & AI Use Case Studies (Clinical) - Detailed Notes|R36]] (RLS pp. 12–13 · Lecture Slides pp. 10–11 · transcript pp. 10–12) · [[R38 Nephrology Clinical Case Discussion - Detailed Notes|R38]] (RLS pp. 4, 11, 24, 27 · transcript pp. 13–14) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Concepts/Diuretic Segment and Electrolyte Logic|Diuretic Segment and Electrolyte Logic]]

*Individual note* [[Renal/Other/Study Material/Drugs/Furosemide|Furosemide]]

### Ethacrynic Acid

> [!summary] Rapid recall
> - **The non-sulfonamide loop diuretic**, and the lecturer explicitly says this distinction can be examined
> - Blocks the TAL NKCC2 pathway like furosemide
> - Relatively **more ototoxic**

#### Mechanism and distinction

- Blocks TAL NKCC2 like [[Renal/Other/Study Material/Drugs/Furosemide|Furosemide]] but **lacks the sulfonamide group**
- The RLS describes a prodrug whose **cysteine adduct** is the active form
- Most loops, thiazides, and carbonic anhydrase inhibitors are sulfonamides, so this is the exception to remember

#### Use and caution

- Presented as a **loop alternative in the sulfonamide-allergy teaching**
- Said to be relatively more ototoxic
- Sulfonamide-associated AIN is less likely with it
- Keep this as course context, not an unqualified cross-reactivity or prescribing rule

*Further reading:* [[R16 Diuretics I (Pharmacology) - Detailed Notes|R16]] (RLS pp. 20–22 · transcript pp. 8–9) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Concepts/Diuretic Segment and Electrolyte Logic|Diuretic Segment and Electrolyte Logic]]

*Individual note* [[Renal/Other/Study Material/Drugs/Ethacrynic Acid|Ethacrynic Acid]]

### Hydrochlorothiazide

> [!summary] Rapid recall
> - Named thiazide that **inhibits distal convoluted tubule NCC** and can mimic the **Gitelman** pattern
> - **Lowers urinary Ca²⁺**, unlike loops
> - **Dilution is impaired but concentration is preserved**
> - **HCTZ can raise lithium levels**

#### Mechanism and site

- Site is the distal convoluted tubule Na⁺/Cl⁻ cotransporter, NCC
- More NaCl and water reach the downstream nephron, with less potent diuresis than the loop example
- Lower intracellular DCT Na⁺ favors **basolateral Na⁺/Ca²⁺ exchange**, so Ca²⁺ reabsorption rises and urine Ca²⁺ falls
- Chlorothiazide is the other named class example, and no separate pharmacokinetics are taught here

![[Renal/Other/Media/Solute Handling/R17 RLS p09.webp|560]]

*RLS p. 9, R17 · Ion transport across the distal convoluted tubule with PTH influence (Katzung)*

#### Uses taught

- Hypertension and edema
- **Calcium stones and osteoporosis** through hypocalciuria
- **Nephrogenic DI**

#### Adverse effects and cautions

- **Hyponatremia**
- **Hypokalemic alkalosis**, since downstream flow and ENaC promote K⁺ excretion
- Volume depletion
- Gout
- Reduced glucose tolerance
- Hyperlipidemia
- **Renal Mg²⁺ wasting** and possible hypercalcemia with chronic use
- **HCTZ can raise lithium**, so the AI-derived amiloride and HCTZ suggestion for lithium DI is not a standalone recommendation
- No dose or patient-specific prescribing rule is supplied

#### Case applications

- **Hyponatremia**
    - HCTZ initiation illustrates impaired DCT dilution with preserved ADH-dependent concentration
    - Continued renal sodium loss and water retention can cause hypotonic hyponatremia even when the exam looks nearly euvolemic
- **Calcium stone case**
    - A marked calcium rise after a thiazide can unmask primary hyperparathyroidism

#### Compare

| Drug | Contrast |
|---|---|
| [[Renal/Other/Study Material/Drugs/Chlorthalidone\|Chlorthalidone]] | Thiazide-like, long half-life |
| [[Renal/Other/Study Material/Drugs/Furosemide\|Furosemide]] | TAL loop, raises urine Ca²⁺ |

*Further reading:* [[R7 Countercurrent Mechanism, Distal Tubule & Collecting Duct (Physiology) - Detailed Notes|R7]] (RLS pp. 14, 23 · Notes pp. 9, 15) · [[R17 Diuretics II (Pharmacology) - Detailed Notes|R17]] (RLS pp. 8–12, 20 · Lecture Slides p. 20) · [[R26 Serum Calcium & Magnesium Regulation (Pathophysiology) - Detailed Notes|R26]] (RLS pp. 13, 19–20, 35 · transcript pp. 11–12, 16–17) · [[R27 Fluid Imbalance Case Studies (Clinical) - Detailed Notes|R27]] (Hyponatremia Guide pp. 12, 15, 23–24) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]]

*Individual note* [[Renal/Other/Study Material/Drugs/Renal - Hydrochlorothiazide|Renal - Hydrochlorothiazide]]

### Chlorthalidone

> [!summary] Rapid recall
> - **Important thiazide-like agent** that blocks DCT NCC, and the lecturer says to **recognize chlorthalidone and indapamide**
> - **Long half-life (about 47 hours)** and red-cell distribution, in contrast to shorter-acting thiazides
> - Class effects include **hypocalciuria and reduced urine dilution**

#### Mechanism and pharmacology

- NCC-blocking pharmacology like [[Renal/Other/Study Material/Drugs/Renal - Hydrochlorothiazide|Renal - Hydrochlorothiazide]]
- Long stated half-life and red-cell distribution contrast with shorter-acting thiazides

#### Class effects and cautions

- **Hypocalciuria** and **reduced urine dilution**
- Potential **K⁺ loss**
- **Hyponatremia**
- Volume depletion
- Gout
- Glucose intolerance
- Hyperlipidemia

#### Case applications

- **Severe hyponatremia and hypokalemia**
    - Chlorthalidone exposure plus vomiting in an older patient combines thiazide-like impaired dilution, GI losses, and nonosmotic ADH
    - The case does not establish that every chlorthalidone patient has the same volume pattern
- **Calcium stones**
    - The lecturer lists chlorthalidone 25 or 50 mg as a hypercalciuria option
    - **High dietary Na⁺ can overwhelm thiazide benefit**, and hypokalemia or hypocitraturia may oppose stone prevention
    - His later evidence slide questions benefit without citrate, which is source teaching and not a universal regimen

*Further reading:* [[R17 Diuretics II (Pharmacology) - Detailed Notes|R17]] (RLS pp. 8–12 · transcript pp. 5–8) · [[R27 Fluid Imbalance Case Studies (Clinical) - Detailed Notes|R27]] (Hyponatremia Guide pp. 25–26) · [[R33 Stones & Obstruction (Urology) - Detailed Notes|R33]] (RLS pp. 40–41 · transcript p. 10) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Concepts/Diuretic Segment and Electrolyte Logic|Diuretic Segment and Electrolyte Logic]]

*Individual note* [[Renal/Other/Study Material/Drugs/Chlorthalidone|Chlorthalidone]]

### Amiloride

> [!summary] Rapid recall
> - **Directly blocks the epithelial Na⁺ channel ENaC**
> - Reduces downstream Na⁺ uptake and the **K⁺-secretory pathway**
> - **Spares K⁺ and H⁺**, so hyperkalemia and acidosis are possible
> - Treats **Liddle syndrome** and limits **lithium entry**

#### Mechanism and site

- Site is the ENaC-bearing late distal and collecting-duct principal-cell pathway
- Direct ENaC blockade leaves the lumen less negative, so K⁺ and H⁺ secretion fall
- Unlike [[Renal/Other/Study Material/Drugs/Spironolactone|Spironolactone]] it does **not** require aldosterone-receptor antagonism for its mechanism
- Weak natriuretic at about 3% of filtered Na⁺

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["<b>Amiloride</b><br/>blocks ENaC"] --> B["↓ electrogenic Na⁺ uptake"] --> C["Lumen less negative"] --> D["<b>↓ K⁺ and H⁺ secretion</b>"] --> E["<b>Hyperkalemia<br/>acidosis possible</b>"]
    A --> F["<b>Liddle syndrome</b><br/>activated ENaC targeted"]
    A --> G["<b>↓ lithium entry</b><br/>into principal cells"]
    classDef drug fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class A drug
    class B,C,D proc
    class E,F,G out
```

*Schematic · direct ENaC blockade*

#### Uses taught

- Potassium-sparing contrast to loop and thiazide-induced K⁺ wasting
- **Liddle syndrome**, where renin and aldosterone are low and spironolactone is not the effective target
- **Lithium-induced nephrogenic DI**, by limiting lithium entry into principal cells
- With HCTZ for hypertension and edema

#### Cautions

- **Possible hyperkalemia and acidosis**, as listed for K⁺-sparing agents
- **HCTZ coadministration can raise lithium**, so lithium accumulation is a flagged caution
- No dose is supplied

#### Case applications

- **Aldosterone-driven hypertension and hypokalemia**
    - Amiloride is the direct-ENaC alternative to receptor blockade
    - Reduced electrogenic Na⁺ uptake lowers the lumen-negative drive for K⁺ secretion, which differs from spironolactone even though both are called potassium-sparing
    - The case supplies no dose or final treatment choice
- **Magnesium**
    - Amiloride is **Mg²⁺-sparing** through more favorable distal Mg entry
    - ENaC blockade can also reduce lithium reabsorption

*Further reading:* [[R7 Countercurrent Mechanism, Distal Tubule & Collecting Duct (Physiology) - Detailed Notes|R7]] (RLS p. 23 · Lecture Slides p. 14) · [[R13 Physiologist and Physician Mini-Case Study Review (Physiology) - Detailed Notes|R13]] (RLS pp. 18–19 · transcript pp. 13–14) · [[R17 Diuretics II (Pharmacology) - Detailed Notes|R17]] (RLS pp. 13–16, 20 · Lecture Slides pp. 16, 20) · [[R26 Serum Calcium & Magnesium Regulation (Pathophysiology) - Detailed Notes|R26]] (RLS pp. 13, 38–39 · transcript p. 17) · [[R39 Renal Mystery Illness Questions for Discussion - Detailed Notes|R39]] (RLS pp. 29–31 · Lecture Slides pp. 19–20 · transcript p. 14) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]]

*Individual note* [[Renal/Other/Study Material/Drugs/Amiloride|Amiloride]]

### Spironolactone

> [!summary] Rapid recall
> - **Antagonizes aldosterone upstream of ENaC**, and does **not** plug the ENaC pore
> - Spares K⁺ and H⁺, so **hyperkalemia and acidosis** are possible
> - Used for **primary or secondary aldosteronism, cirrhotic edema, and NYHA III–IV heart failure**

#### Mechanism and distinction

- Site and pathway is aldosterone-regulated distal and collecting-duct Na⁺ uptake
- **MR antagonism reduces aldosterone-induced ENaC availability and basolateral Na⁺ transport**
- The RLS and Notes use "target ENaC" as pathway shorthand, and the annotated slide distinguishes direct amiloride blockade
- In **Liddle syndrome** the activated ENaC is aldosterone independent, so amiloride is favored instead

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R17 - Guide photo 48.webp|560]]

*Lecture Slides Photos, R17 · Mineralocorticoid-receptor signaling and ENaC expression*

#### Uses taught

- Primary and secondary aldosteronism
- Cirrhotic edema
- Thiazide pairing in hypertension
- NYHA III–IV heart failure

#### Adverse effects and cautions

- **Hyperkalemia and acidosis** from K⁺ and H⁺ sparing
- Off-target endocrine effects, since it is less receptor selective than finerenone
- No dose is supplied

#### Case applications

- **Aldosterone excess case**
    - Proposed to oppose the measured high aldosterone, reduce pressure, and mitigate renal K⁺ loss
    - This is MR antagonism, not direct ENaC channel blockade
    - Finding an autonomous adenoma versus bilateral adrenal hyperplasia still matters because the RLS does not establish the source
- **Spironolactone, finerenone, and amiloride**
    - Steroidal spironolactone is contrasted with nonsteroidal finerenone and direct ENaC blocker amiloride
    - MR blockade can also reduce inflammatory and fibrotic signaling, but the comparison is explicitly not on the physiology quiz

#### Compare

| Drug | Contrast |
|---|---|
| [[Renal/Other/Study Material/Drugs/Amiloride\|Amiloride]] | Direct ENaC block |
| [[Renal/Other/Study Material/Drugs/Finerenone\|Finerenone]] | Nonsteroidal, more selective MR antagonist |

*Further reading:* [[R7 Countercurrent Mechanism, Distal Tubule & Collecting Duct (Physiology) - Detailed Notes|R7]] (Lecture Slides p. 14) · [[R13 Physiologist and Physician Mini-Case Study Review (Physiology) - Detailed Notes|R13]] (RLS p. 19 · transcript pp. 13–15 · Lecture Slides p. 13) · [[R17 Diuretics II (Pharmacology) - Detailed Notes|R17]] (RLS pp. 16–20 · transcript pp. 9–12) · [[R39 Renal Mystery Illness Questions for Discussion - Detailed Notes|R39]] (RLS pp. 7, 29–31 · Lecture Slides pp. 15, 19 · transcript pp. 13–14) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]]

*Individual note* [[Renal/Other/Study Material/Drugs/Spironolactone|Spironolactone]]

### Finerenone

> [!summary] Rapid recall
> - **Nonsteroidal MR antagonist** discussed after spironolactone and eplerenone
> - Kidney and heart **anti-inflammatory and antifibrotic** framing in addition to aldosterone signaling blockade
> - **K⁺ elevation** is a mechanism-based class concern
> - In CKD it is used to **reduce albuminuria**

#### Mechanism and framing

- Opposes MR-driven gene responses like [[Renal/Other/Study Material/Drugs/Spironolactone|Spironolactone]], with greater receptor selectivity
- The lecturer and annotated slides describe kidney and heart anti-inflammatory and antifibrotic effects
- Named as an MR antagonist while contrasting receptor blockade with direct ENaC blockade, and not specified as the chosen treatment in the aldosterone case

#### Use and caution

- The lecturer displays a then-current product-label description of risk reduction in CKD-related outcomes but says the slide was prepared just before class
- Do not convert this course excerpt into current-label or individualized treatment guidance
- In the CKD strategy it provides nonsteroidal mineralocorticoid blockade to reduce albuminuria
- The extended comparison was treated as outside the physiology exam when first met and is developed as pharmacology content in the diuretics lecture

*Further reading:* [[R13 Physiologist and Physician Mini-Case Study Review (Physiology) - Detailed Notes|R13]] (transcript pp. 13–15) · [[R17 Diuretics II (Pharmacology) - Detailed Notes|R17]] (Lecture Slides p. 19 · transcript pp. 11–12) · [[R31 Treatment Strategies & Dialysis - Detailed Notes|R31]] (RLS p. 15) · [[R39 Renal Mystery Illness Questions for Discussion - Detailed Notes|R39]] (Lecture Slides p. 12 · transcript p. 12) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Concepts/Diuretic Segment and Electrolyte Logic|Diuretic Segment and Electrolyte Logic]]

*Individual note* [[Renal/Other/Study Material/Drugs/Finerenone|Finerenone]]

### Tolvaptan

> [!summary] Rapid recall
> - **Selective V2 antagonist** that reduces ADH–cAMP–AQP2-dependent water reabsorption in collecting-duct principal cells
> - **Oral**, with a 12–24 hour duration
> - Listed for **hyponatremia and SIADH**
> - An aquaretic, not a salt-wasting diuretic

#### Mechanism

- Blocks V2 receptors, so cAMP and apical AQP2 insertion fall and less water leaves the collecting duct
- Lecture slide lists oral administration and a 12–24 hour duration

#### Use and exam clues

- Uses listed are hyponatremia and SIADH
- The lecturer largely skipped this slide for time, so presence in the RLS is **not** a special exam emphasis
- In the SIADH case a V2 antagonist is mentioned but **not chosen** for the confused, near-euvolemic patient
    - Treat the cause, restrict water, give salt with loop diuresis, and consider hypertonic saline by severity
    - A drug mention is not a recommendation in this vignette

#### Compare

| Drug | Contrast |
|---|---|
| [[Renal/Other/Study Material/Drugs/Conivaptan\|Conivaptan]] | IV V1a/V2 antagonist |
| [[Renal/Other/Study Material/Drugs/Amiloride\|Amiloride]] | ENaC blocker, a different mechanism from a V2 antagonist |

*Further reading:* [[R17 Diuretics II (Pharmacology) - Detailed Notes|R17]] (RLS pp. 22–23 · transcript p. 12) · [[R27 Fluid Imbalance Case Studies (Clinical) - Detailed Notes|R27]] (transcript p. 34 · RLS p. 40) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Concepts/Diuretic Segment and Electrolyte Logic|Diuretic Segment and Electrolyte Logic]]

*Individual note* [[Renal/Other/Study Material/Drugs/Tolvaptan|Tolvaptan]]

### Conivaptan

> [!summary] Rapid recall
> - **V1a/V2 antagonist** that reduces collecting-duct water reabsorption by interrupting the ADH pathway
> - **IV, usually continuous**
> - Listed contexts are **hyponatremia and CHF**
> - An aquaretic, not a salt-wasting diuretic

#### Mechanism and use

- V1a/V2 antagonism interrupts ADH signaling in the collecting duct
- The RLS lists IV administration, usually continuous
- Contexts listed are hyponatremia and CHF
- The lecturer mostly skipped this section for time, and no individualized treatment recommendation follows from the slide

#### Compare

| Drug | Contrast |
|---|---|
| [[Renal/Other/Study Material/Drugs/Tolvaptan\|Tolvaptan]] | Oral selective V2 antagonist |

*Further reading:* [[R17 Diuretics II (Pharmacology) - Detailed Notes|R17]] (RLS pp. 22–23 · transcript p. 12) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Concepts/Diuretic Segment and Electrolyte Logic|Diuretic Segment and Electrolyte Logic]]

*Individual note* [[Renal/Other/Study Material/Drugs/Conivaptan|Conivaptan]]

## 2. Electrolyte and calcium drugs

*Match each drug to the ion it moves, and note which ones only shift, stabilize, or sensitize.*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    H["<b>Hyperkalemia with ECG changes</b>"] --> S["<b>Stabilize</b><br/>Calcium Gluconate"]
    H --> T["<b>Shift into cells</b><br/>insulin with dextrose, albuterol"]
    H --> R["<b>Remove</b><br/>dialysis if excretion fails"]
    C["<b>Cinacalcet</b><br/>↑ CaSR sensitivity"] --> P1["PTH suppressed at lower calcium"]
    L["<b>Lithium</b><br/>↑ CaSR threshold"] --> P2["PTH continues, calcium mildly ↑"]
    classDef a fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef b fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class H,C,L a
    class S,T,R,P1,P2 b
```

*Schematic · the three hyperkalemia actions and the two CaSR-directed drugs*


### Calcium Gluconate

> [!summary] Rapid recall
> - **Immediate cardiac-membrane stabilizer** in severe hyperkalemia with ECG changes
> - **Does not move K⁺ into cells and does not remove it**
> - Effect is temporary, so the underlying excess and impaired elimination still need attention

#### Mechanism and context

- Stabilizes myocardial electrical behavior during severe hyperkalemia
- Context is K⁺ 7 mEq/L with hyperacute T waves in acute renal failure
- The lecture gives no IV dose, so this is the mechanism distinction, not a treatment protocol

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    H["<b>Hyperkalemia with ECG changes</b>"] --> S["<b>Stabilize membrane</b><br/>calcium gluconate"]
    H --> T["<b>Shift K⁺ into cells</b><br/>insulin with dextrose<br/>albuterol"]
    H --> R["<b>Remove K⁺</b><br/>dialysis if<br/>excretion fails"]
    classDef start fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class H start
    class S,T,R out
```

*Schematic · stabilize, shift, remove*

*Further reading:* [[R32 Serum Potassium Regulation (Pathophysiology) - Detailed Notes|R32]] (RLS p. 9 · transcript pp. 2–3 · Pre Lecture p. 1) · [[Renal/Other/Study Material/Topics/Renal - Clinical|Renal - Clinical]] · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]]

*Individual note* [[Renal/Other/Study Material/Drugs/Calcium Gluconate|Calcium Gluconate]]

### Cinacalcet

> [!summary] Rapid recall
> - **Calcimimetic that increases CaSR sensitivity to calcium**, so a lower serum calcium suppresses PTH
> - **Opposite of lithium's raised CaSR threshold**
> - Used for **hyperparathyroidism**, including CKD mineral-bone complications

#### Mechanism

- The lecture frames PTH as a response to low sensed calcium
- Cinacalcet makes CaSR respond earlier, which **turns down PTH release at a lower calcium concentration**

| Drug | CaSR effect | Result |
|---|---|---|
| **Cinacalcet** | Raises sensitivity | PTH suppressed at lower calcium |
| **[[Renal/Other/Study Material/Drugs/Lithium\|Lithium]]** | Raises threshold | PTH continues despite higher calcium |

#### Uses and cautions

- Medical treatment of **hyperparathyroidism**
- The calcium handout lists calcimimetics for chronic hyperparathyroidism or parathyroid cancer
- In the CKD strategy it is a calcimimetic treatment of mineral-bone complications
- It is a cause-directed option, not a substitute for deciding whether the patient has primary hyperparathyroidism or FHH
- Neither source supplies a dose or a detailed adverse-effect list

*Further reading:* [[R26 Serum Calcium & Magnesium Regulation (Pathophysiology) - Detailed Notes|R26]] (RLS pp. 13–14 · transcript p. 8 · Calcium Notes p. 2) · [[R31 Treatment Strategies & Dialysis - Detailed Notes|R31]] (RLS p. 18) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Concepts/Renal Calcium and Magnesium Transport|Renal Calcium and Magnesium Transport]]

*Individual note* [[Renal/Other/Study Material/Drugs/Cinacalcet|Cinacalcet]]

### Lithium

> [!summary] Rapid recall
> - **Raises the calcium threshold at which CaSR suppresses PTH**, so PTH and serum calcium can be mildly elevated
> - Causes **nephrogenic DI** through AVP resistance
> - **Enters collecting-duct principal cells through ENaC**, so amiloride limits its entry
> - **HCTZ can raise lithium levels**

#### Mechanism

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

#### Associations

- **Hypercalcemia** and possible volume or kidney problems
- Long-term **AVP resistance**
- Chronic tubulointerstitial nephritis and cysts
- Type 1 RTA
- Minimal change disease
- Hyperparathyroidism

#### Nephrogenic DI case

- The case has **6 L/day dilute urine, Na⁺ 154 mEq/L, and unchanged urine osmolality of 120 mOsm/L after desmopressin**
- Loss of access to drinking water during intubation exposes a defect that may have been compensated before admission
- The lecturer corrected any implication that stopping lithium necessarily caused the concentrating defect
- Amiloride is listed when lithium must continue, and hydrochlorothiazide is another taught option
- The dialysis threshold is not presented as an independent current protocol

#### Cautions

- The calcium handout lists discontinuing a contributing medication as a cause-directed hypercalcemia strategy
- The course supplies no dosing, monitoring interval, or individualized stopping rule

*Further reading:* [[R26 Serum Calcium & Magnesium Regulation (Pathophysiology) - Detailed Notes|R26]] (RLS p. 13 · transcript p. 8 · Calcium Notes pp. 1–2) · [[R36 Treatment Pitfalls & AI Use Case Studies (Clinical) - Detailed Notes|R36]] (RLS pp. 21–25 · Lecture Slides pp. 19–20, 28 · transcript pp. 20–23, 29) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Concepts/Renal Calcium and Magnesium Transport|Renal Calcium and Magnesium Transport]] · [[Renal/Other/Study Material/Concepts/ADH, Aquaporins and Water Balance|ADH and Water Balance]]

*Individual note* [[Renal/Other/Study Material/Drugs/Lithium|Lithium]]

## 3. CKD and mineral-bone drugs

*Each drug addresses one CKD problem, and each is one option within a wider strategy.*

| Problem | Drug | Role |
|---|---|---|
| **Proteinuria and progression** | [[Renal/Other/Study Material/Drugs/Losartan\|Losartan]], [[Renal/Other/Study Material/Drugs/Sparsentan\|Sparsentan]], [[Renal/Other/Study Material/Drugs/Finerenone\|Finerenone]] | RAAS, endothelin, or MR blockade |
| **Mineral-bone disease** | [[Renal/Other/Study Material/Drugs/Calcitriol\|Calcitriol]], [[Renal/Other/Study Material/Drugs/Cinacalcet\|Cinacalcet]] | Active vitamin D and a calcimimetic |
| **Acidosis** | [[Renal/Other/Study Material/Drugs/Sodium Bicarbonate\|Sodium Bicarbonate]] | Target bicarbonate above 22 mEq/L if possible |
| **Anemia** | [[Renal/Other/Study Material/Drugs/Daprodustat\|Daprodustat]] | HIF-pathway option beside ESAs, iron, transfusion |


### Losartan

> [!summary] Rapid recall
> - **RAAS blockade (ARB) that reduces proteinuria and slows CKD progression** in the diabetic-nephropathy trial shown
> - Monitor **potassium and hemodynamic response** when individualizing therapy
> - The course graph is not a universal effect size

#### Use and caution

- Greater albuminuria reduction goes with a lower hazard ratio for renal end points
- One option within a wider CKD strategy that also includes SGLT2 inhibitors, finerenone, and sparsentan
- Not an individual treatment order

![[Renal/Other/Media/R31/R31 RLS p12.webp|600]]

*RLS p. 12, R31 · Change in albuminuria versus hazard ratio for the renal end point and ESRD (RENAAL analysis)*

#### Retrieval prompts

- Which CKD problem does losartan address
- What monitoring tradeoff goes with RAAS blockade

*Further reading:* [[R31 Treatment Strategies & Dialysis - Detailed Notes|R31]] (RLS pp. 10, 12–13) · [[Renal/Other/Study Material/Drugs/Sparsentan|Sparsentan]] · [[Renal/Other/Study Material/Drugs/Finerenone|Finerenone]] · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]]

*Individual note* [[Renal/Other/Study Material/Drugs/Losartan|Losartan]]

### Sparsentan

> [!summary] Rapid recall
> - **Dual endothelin and angiotensin receptor antagonist**
> - **Proteinuria-reduction example** in the CKD strategy
> - Do not assume efficacy across all proteinuric diseases from the slide

#### Use and caution

- Course example of combined endothelin and angiotensin blockade for proteinuria
- Evidence shown is disease specific, so extrapolation across proteinuric diseases is not supported
- One option within a wider CKD strategy, not an individual treatment order

#### Retrieval prompts

- Which two receptor systems does sparsentan block
- Which other proteinuria drugs sit beside it

*Further reading:* [[R31 Treatment Strategies & Dialysis - Detailed Notes|R31]] (RLS p. 16) · [[Renal/Other/Study Material/Drugs/Losartan|Losartan]] · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]]

*Individual note* [[Renal/Other/Study Material/Drugs/Sparsentan|Sparsentan]]

### Calcitriol

> [!summary] Rapid recall
> - **Active 1,25-vitamin-D supplementation** in CKD mineral-bone management
> - **Distinct from nutritional vitamin D3 or ergocalciferol**

#### Use and distinction

- Active 1,25-vitamin D replaces what the failing kidney can no longer make
- Nutritional vitamin D3 (ergocalciferol) is a separate first intervention in the same pathway
- One option within a wider CKD strategy, not an individual treatment order

![[Renal/Other/Media/R31/R31 RLS p18.webp|640]]

*RLS p. 18, R31 · CKD mineral and bone pathway with the four listed interventions*

#### Retrieval prompts

- Which CKD problem does calcitriol address, and how does it differ from vitamin D3
- Which other drugs share the pathway

*Further reading:* [[R31 Treatment Strategies & Dialysis - Detailed Notes|R31]] (RLS p. 18) · [[Renal/Other/Study Material/Drugs/Cinacalcet|Cinacalcet]] · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]]

*Individual note* [[Renal/Other/Study Material/Drugs/Calcitriol|Calcitriol]]

### Sodium Bicarbonate

> [!summary] Rapid recall
> - **CKD metabolic-acidosis treatment toward serum bicarbonate above 22 mEq/L if possible**
> - Adds sodium and volume, and can cause gas or bloating
> - A poor rise in HCO₃⁻ after a bicarbonate load signals **ongoing acid generation**

#### Use and caution

- CKD acidosis is treated with a low acid-producing diet, reduced animal protein, and bicarbonate or citrates
- Sodium and volume tradeoffs and potassium must stay visible
- One option within a wider CKD strategy, not an individual treatment order

#### Bicarbonate space

$$
\mathrm{HCO}_{3}^{-}\ \text{given (mEq)}=0.5\times\text{weight (kg)}\times\Delta[\mathrm{HCO}_{3}^{-}]
$$

- 400 mEq in a 70 kg patient predicts a rise of about **11–12 mEq/L** from the teaching 35-L distribution space
- The toxic-alcohol case rose only from 6 to 7 mEq/L, which is evidence of continuing acid generation and not a fixed dose rule
- The first workshop case does not call for routine bicarbonate at pH 7.28, because ketoacid metabolism can restore bicarbonate equivalents

#### Retrieval prompts

- Which CKD problem does bicarbonate address, and to what target
- What does a small HCO₃⁻ rise after a large dose imply

*Further reading:* [[R31 Treatment Strategies & Dialysis - Detailed Notes|R31]] (RLS p. 20) · [[R35 Acid-Base Case Studies Advanced (Clinical) - Detailed Notes|R35]] (RLS pp. 4, 16–18) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]]

*Individual note* [[Renal/Other/Study Material/Drugs/Sodium Bicarbonate|Sodium Bicarbonate]]

### Daprodustat

> [!summary] Rapid recall
> - **HIF-pathway drug listed as a CKD-anemia option** alongside ESAs, iron, and transfusion
> - The lecture supplies no individualized selection criteria or dosing

#### Place in CKD anemia care

| Option | Role |
|---|---|
| **ESAs** | Erythropoiesis-stimulating agents |
| **Iron** | Replace deficiency |
| **Daprodustat** | HIF-pathway oral option |
| **Transfusion** | Listed alongside the others |

- One option within a wider CKD strategy, not an individual treatment order

*Further reading:* [[R31 Treatment Strategies & Dialysis - Detailed Notes|R31]] (RLS p. 22) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]]

*Individual note* [[Renal/Other/Study Material/Drugs/Daprodustat|Daprodustat]]

## 4. Stone and urology drugs

*The stone material or the obstruction context decides which drug fits.*

| Setting | Drug | Point |
|---|---|---|
| **Uric-acid stone** | [[Renal/Other/Study Material/Drugs/Potassium Citrate\|Potassium Citrate]] | Alkalinization dissolves it |
| **Calcium stone** | [[Renal/Other/Study Material/Drugs/Potassium Citrate\|Potassium Citrate]], thiazide | Citrate inhibitor, thiazide if hypercalciuria |
| **Infected struvite** | Drainage and clearance | **Potassium citrate is not sole therapy** |
| **Passage and stent symptoms** | [[Renal/Other/Study Material/Drugs/Renal - Tamsulosin\|Tamsulosin]] | Adjunct, **does not relieve infected obstruction** |


### Potassium Citrate

> [!summary] Rapid recall
> - **Type-specific answer for uric-acid stone dissolution** through urine alkalinization
> - **Citrate inhibitor for calcium-stone prevention**
> - Part of hydration and alkalinization in **cystinuria**
> - **Not definitive treatment for an infected struvite calculus**

#### Mechanism

- Raises urinary citrate and urine pH
- Citrate reduces calcium-crystal formation
- Higher pH improves uric-acid and cystine solubility
- Uric-acid stones can dissolve as pH rises, unlike the usual calcium-stone prevention goal

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    U["<b>Uric-acid stone</b>"] --> UK["↑ urine pH<br/><b>dissolution</b>"]
    C["<b>Calcium stone</b><br/>low citrate"] --> CK["↑ citrate<br/><b>prevention</b>"]
    Y["<b>Cystinuria</b>"] --> YK["Hydration plus<br/>alkalinization"]
    S["<b>Infected struvite</b>"] --> SK["<b>Not sufficient</b><br/>infection control and<br/>complete clearance"]
    classDef src fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    classDef bad fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    class U,C,Y,S src
    class UK,CK,YK out
    class SK bad
```

*Schematic · stone type determines whether potassium citrate fits*

#### Course use

- The lecturer pairs normal dietary calcium, lower salt and animal protein, and hydration with targeted prevention
- He does not treat every isolated urine abnormality
- No universal potassium-citrate dose is supplied

*Further reading:* [[R33 Stones & Obstruction (Urology) - Detailed Notes|R33]] (RLS pp. 36–47 · Lecture Slides pp. 22–30 · transcript pp. 8–12) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Concepts/Stone Type and Urine Chemistry|Stone Type and Urine Chemistry]]

*Individual note* [[Renal/Other/Study Material/Drugs/Potassium Citrate|Potassium Citrate]]

### Tamsulosin

> [!summary] Rapid recall
> - **Alpha blocker** used to facilitate passage of some ureteral stones and ease stent-associated symptoms
> - **Does not remove an infected obstruction**
> - A symptom and passage adjunct, unlike stent or nephrostomy decompression

#### Use and limits

- Considered in renal-colic management and in stent discomfort and frequency
- The lecturer says effectiveness for some stone scenarios is debated
- **Drainage is urgent when the obstruction is infected**
- No dosing schedule or patient-specific eligibility rule is supplied

*Further reading:* [[R33 Stones & Obstruction (Urology) - Detailed Notes|R33]] (RLS pp. 29, 32–33 · transcript pp. 5–7) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Topics/Renal - Clinical|Renal - Clinical]]

*Individual note* [[Renal/Other/Study Material/Drugs/Renal - Tamsulosin|Renal - Tamsulosin]]

## 5. Drug-related renal injury

*Match the exposure to the renal site it injures, and read the full timeline before blaming one drug.*


### Drug-to-injury map

| Exposure | Source-taught renal or urinary pattern |
|---|---|
| **ACE inhibitor** | Bradykinin cough or angioedema<br>Hyperkalemia and hemodynamic creatinine rise |
| **Aminoglycoside** | Megalin/cubilin-mediated proximal ATN<br>Ototoxicity |
| **Amphotericin B** | Renal K⁺ and Mg²⁺ wasting<br>Type 1 RTA, ATN, or vasoconstrictive AKI |
| **Cisplatin** | ATN and Mg loss<br>Distal or Fanconi proximal RTA<br>Gemcitabine combination may cause TMA |
| **Furosemide** | Overdiuresis and hypokalemic alkalosis<br>Possible AIN and ototoxicity |
| **Lithium** | AVP resistance and nephrogenic DI<br>Other chronic renal and PTH effects |
| **NSAID** | Minimal change disease and AIN<br>Papillary or hemodynamic injury<br>Hyporeninemic hyperkalemia |
| **Atazanavir-class protease inhibitor** | Crystalline nephropathy or stones<br>Tenofovir instead favors proximal tubulopathy |
| **Oxycodone or oxybutynin** | Urinary retention and postrenal hydronephrosis |

- This is a case-retrieval map, not a frequency ranking or current prescribing guide
- **Lithium** (nephrogenic DI) and **Furosemide** (overdiuresis, AIN, ototoxicity) are described in the diuretic and electrolyte sections

### Pantoprazole

> [!summary] Rapid recall
> - **Recently started pantoprazole is the answer-selected culprit for drug-induced AIN** in the five-case review
> - Creatinine **1.1 → 4.8 mg/dL, eosinophilia, and WBC casts**
> - **Stop the suspected drug**, and recovery may be complete
> - The attribution is source specific, not proof from a reported biopsy

#### Pattern

| Feature | Teaching |
|---|---|
| **Drug and context** | PPI started for severe reflux |
| **Association** | PPIs listed as 14% of drug-induced AIN agents, without the denominator or study |
| **Supporting clues** | New-drug timing, **pyuria and WBC casts**, eosinophilia |
| **Action** | Identify and withdraw the agent promptly |

- The RLS describes a **drug-induced hypersensitivity reaction in the interstitium**
- It contrasts this WBC-cast pattern with glomerular hematuria and RBC casts
- **NSAID-associated AIN is the exception** that can cause heavy proteinuria
- No pantoprazole-specific molecular mechanism or dose–risk relationship is given
- The slide does not guarantee this patient's outcome

*Further reading:* [[R37 Clinical Nephrology Case Studies (SEA Session) - Detailed Notes|R37 Case 3]] (RLS pp. 21–26) · [[Renal/Other/Study Material/Topics/Renal - Clinical|Renal - Clinical]] · [[Renal/Other/Study Material/Topics/Renal - Diagnostics|Renal - Diagnostics]] · [[Renal/Other/Study Material/Drugs/Renal Drug Index|Drug Index]]

*Individual note* [[Renal/Other/Study Material/Drugs/Pantoprazole|Pantoprazole]]

### Bevacizumab

> [!summary] Rapid recall
> - **Anti-VEGF antineoplastic** linked to **thrombotic microangiopathy** in the course case
> - Six months of treatment for hepatocellular carcinoma precedes renal dysfunction, proteinuria, and biopsy-proven acute TMA
> - A course case association, not a patient-specific treatment recommendation

#### Renal lesion

| Feature | Teaching |
|---|---|
| **Class and action** | Anti-VEGF antineoplastic that interferes with endothelial-cell homeostasis |
| **Lesion** | **Fibrin thrombi in glomerular capillaries and arterioles**, with congestion |
| **Negative findings** | No immune-complex or paraprotein deposits |
| **Clinical tradeoff** | Stopping or substituting treatment is discussed when kidney injury is severe, balancing antineoplastic benefit against renal harm |

*Further reading:* [[R34 Renal Pathology - Renal Diseases - Slide Review - Detailed Notes|R34 detailed notes]] (RLS pp. 83–90 · transcript pp. 11–13) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Topics/Renal - Pathology|Renal - Pathology]]

*Individual note* [[Renal/Other/Study Material/Drugs/Bevacizumab|Bevacizumab]]

### Ibuprofen

> [!summary] Rapid recall
> - **NSAID (Motrin, Advil)** that inhibits prostaglandin synthesis
> - Regular use can **contribute to higher blood pressure**
> - **Does not explain** the aldosterone case's hypokalemia and high-aldosterone, low-renin pattern

#### Mechanism and distinction

- Prostaglandin inhibition reduces the net vasodilatory prostaglandin effect, potentially increasing vascular resistance and BP
- A **possible contributor to hypertension, not the unifying explanation for renal K⁺ wasting**
- The patient takes it daily for cramps and headache without relief

#### Case teaching

- The lecturer distinguishes an occasional dose from regular use
- He describes withholding regular NSAIDs to reassess BP in a newly **mildly** hypertensive patient before committing to long-term therapy
- The case patient has BP 178/102 mmHg with objective weakness and a marked endocrine and electrolyte abnormality
    - That illustrative approach must not replace the secondary-cause evaluation
- The lecture gives no dose or personalized treatment instruction

*Further reading:* [[R39 Renal Mystery Illness Questions for Discussion - Detailed Notes|R39]] (RLS pp. 3, 12–13 · Lecture Slides p. 9 · transcript pp. 8–9) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Topics/Renal - Clinical|Renal - Clinical]] · [[Renal/Other/Study Material/Concepts/Aldosterone and Potassium Secretion|Aldosterone and Potassium Secretion]]

*Individual note* [[Renal/Other/Study Material/Drugs/Ibuprofen|Ibuprofen]]

## Related

[[Renal/Other/Study Material/Drugs/Renal Drug Index|Drug Index]] · [[Renal/Study Material/Topics/Pharmacology|Completed Pharmacology Topic]] · [[Renal/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
