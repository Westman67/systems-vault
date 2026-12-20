---
title: R4 - Renal Plasma Flow (Physiology) - Detailed Notes
lecture_id: R4
module: Renal
system: Renal
exam_unit: Unit 1 - Physiology and Acid-Base Foundations
type: detailed-lecture-note
status: complete
source_manifest: Renal/Other/Production/R4 - Renal Plasma Flow (Physiology)/lecture-manifest.json
cssclasses:
  - study-guide
---

# R4 — Renal Plasma Flow (Physiology)

> [!summary] Lecture in one minute
> - Renal plasma flow (RPF) is plasma volume entering the kidneys per time
> - Low-dose PAH clearance estimates it because filtered PAH plus proximal-tubule secretion nearly remove PAH in one pass. **RBF = RPF/(1 − hematocrit)** and **filtration fraction (FF) = GFR/RPF**
> - Afferent resistance alters inflow and glomerular pressure in the same direction · efferent resistance alters flow and pressure in opposite directions
> - Reduced RPF can also make glomerular oncotic pressure rise faster, limiting filtration despite an initially elevated Pgc

## Learning objectives

- Derive RPF from steady-state fluid and solute balance and explain when PAH clearance is or is not a valid RPF estimate
- Calculate RBF from RPF and hematocrit, and FF from GFR and RPF, with units and physical limits
- Predict how isolated afferent or efferent constriction/dilation changes RPF, Pgc, GFR, and FF in the lecturer's model
- Explain the capillary-length oncotic-pressure graph, the excessive-efferent-constriction caveat, and Kf's distinct role
- Apply these relationships to Mr. Krank, the Notes' ACE-inhibitor and saturated-PAH questions, and the supplied self-assessment quiz

## Sources reconciled

- The authentic 26-page RLS, 10-page professor Lecture Notes, 15-page user-curated Lecture Slides, one-page Extra Slide, three transcript parts, and three-page professor Quiz were reviewed, including their visual diagrams and annotations
- Full source metadata and hashes are in the [[Renal/Other/Production/R4 - Renal Plasma Flow (Physiology)/lecture-manifest.json|manifest]]
- One user-made RLS capture is present at `Picture Quiz/Renal/Manual/R4` · it is supplied, not automatically extracted or used to generate a quiz

> [!warning] Source cautions
> - Lecture Notes p. 6 says in one sentence that afferent dilation makes FF “increase,” but its own table, the RLS table, transcript, and Lecture Slides say the larger RPF increase makes FF **decrease slightly**
> - Preserve the contradictory sentence as a source error, not as an alternative mechanism
> - The RLS oncotic examples deliberately hold GFR at 120 mL/min while changing RPF · the lecturer says actual GFR would change
> - The Quiz uses unusually large printed plasma/urine concentration units · its calculations below follow those stated units rather than substituting clinical values

## Core teaching

### Case, flow, and completion of the equation set

- Mr. Krank's five days of severe watery diarrhea caused volume contraction and reduced systemic pressure
- At age 65, he fell from 165 lb (75 kg) to 145 lb, became lethargic with dry mucosa and skin and poor turgor, had pulse 112/min, respirations 27/min, standing BP 87/59, and only 250 mL urine/24 h
- Serum Na⁺ was 140 mEq/L, inside the slide's 135–145 reference · RBC concentration was elevated
- The supplied normal comparators are pulse 60–100/min, respirations 12–18/min, BP 120/80, and urine 750–2,000 mL/day
- The Lecture Slides connect his isosmotic volume loss to reduced total water and effective arterial blood volume (EABV), lower pressure, reduced RPF, and compensatory attempts to maintain filtration
- The case asks how RPF, filtration, and compensation change · it does not provide direct RPF/GFR measurements or specify a single measured compensatory pathway. (RLS p. 3 · Lecture Slides p. 2 · [[R2 Fluid Regulation & Fluid Compartments (Physiology) - Detailed Notes|R2]].)

- R4 completes R3's kidney-equation list
- The filtration relations are **SNGFR = Kf(Pgc − PT − πgc)** and **solute solvent drag Js = SNGFR × C × (1 − σ)**
- Functional measures include **excretion rate = UxV**, **clearance Cx = UxV/Px**, **GFR approximated by inulin or creatinine clearance in this course**, and **filtered load = GFR × Px** for a freely filtered solute
- R4 adds RPF and FF below
- Do not confuse urine flow V with RPF or GFR · the first is roughly 1–2 mL/min in the source's normal illustration, versus RPF around 600 and GFR around 120 mL/min. (RLS pp. 5–6, 12 · Lecture Slides p. 3 · transcript Part 2 pp. 1–2.)

### Deriving renal plasma flow with the Fick balance

- **RPF** is the rate of plasma-volume entry into the kidneys, in mL/min
- At steady state, **RPF = renal venous plasma flow (RVF) + urine flow (V)**
- The full solute mass balance for x is **[RPx]RPF = [RVx]RVF + [Ux]V**, where arterial and renal-venous concentrations are distinguished
- With the course's RPF 600 and V about 1 mL/min, RVF is about 599 mL/min · therefore RVF ≈ RPF is a useful approximation, not literal identity
- Rearrangement yields the renal Fick relation **RPF ≈ [Ux]V/([RPx] − [RVx])**
- It can be used for a measured solute if arterial and renal-venous concentrations are known
- A peripheral arterial sample may stand for [RPx] · obtaining a renal-vein sample is difficult
- The RLS's initial solute labels alone are concentrations and require multiplication by the corresponding flows to become rates. (RLS p. 6 · Notes p. 3 · transcript Part 2 p. 1 · Lecture Slides p. 3.)

- **Para-aminohippuric acid (PAH)** is administered exogenously
- Under the lecture's low-concentration, nonsaturated condition, PAH is freely filtered · the PAH left in unfiltered plasma is actively secreted from peritubular capillaries into proximal tubular lumen
- Thus its renal-venous concentration is treated as nearly zero, and **RPF ≈ CPAH = [UPAH]V/[PPAH]** without sampling the renal vein
- Roughly 20% of plasma is filtered · the remaining PAH is removed by secretion, not by complete glomerular filtration, reabsorption, or rapid degradation
- The taught secretory transport maximum is **80 mg/min**
- If PAH delivery saturates that capacity, PAH persists in renal venous plasma and simple PAH clearance no longer validly measures total RPF in the source model
- Measuring arterial and renal-venous PAH and using the full Fick difference restores a measurement route
- These are the exact conditions behind Notes question 3. (RLS pp. 6–8 · Notes pp. 3, 9–10 · transcript Part 2 pp. 1–2 · Lecture Slides p. 4.)

- The RLS PAH reveal asks how one-pass removal is possible when only 20% of plasma is filtered
- Its options are A, complete glomerular filtration · B, secretion of unfiltered PAH along the nephron · C, PAH reabsorption · D, rapid PAH degradation. **B** is the taught answer
- The transcript specifically rejects A, C, and D for the mechanisms just described. (RLS pp. 7–8 · transcript Part 2 p. 2.)

### RBF, filtration fraction, and a calculation example

- Plasma is the **(1 − hematocrit)** fraction of blood. **RBF = RPF/(1 − hematocrit)**, using hematocrit as a fraction rather than the number 60 for 60%
- FF is the proportion of incoming plasma filtered into tubules, **FF = GFR/RPF ≈ Cinulin or Ccreatinine / CPAH** under the course's marker assumptions
- FF is dimensionless and cannot exceed 1 because filtered volume cannot exceed delivered plasma volume
- The normal illustration 120/600 gives **0.20 or 20%**
- A clearance is not interchangeable with any of these other quantities unless its marker properties justify the substitution. (RLS pp. 9–12 · Notes pp. 4–5 · transcript Part 2 p. 3 · Lecture Slides pp. 5–6.)

- The professor's Mr. Berry self-assessment supplies urine collection **1,000 mL/1,000 min**, so V = **1 mL/min**, Uin = 200 mg/mL, Pin = 2 mg/mL, UPAH = 125 mg/mL, PPAH = 0.25 mg/mL, hematocrit **60%**, UNa = 50 mEq/mL, and PNa = 150 mEq/mL
- It also prints Uglucose = 0 mg/mL and Pglucose = 165 mg/mL but does not use them in questions 1–7
- From the printed numbers, **GFR = 100 mL/min**, **RPF = 500 mL/min**, **RBF = 1,250 mL/min**, **FF = 0.20**, **Na⁺ excretion = 50 mEq/min**, **Na⁺ clearance = 0.33 mL/min**, and **Na⁺ filtered load = 15,000 mEq/min**
- These are arithmetic results for the quiz's stated concentrations, not physiological reference values. (Quiz pp. 1–3.)

| Quiz item | Options as printed, in order | Source answer and calculation |
|---|---|---|
| 1 GFR | 400, 200, 150, 100 mL/min | D, 200×1/2 = **100 mL/min** |
| 2 RPF | 1,250, 600, 500, 100 mL/min | C, 125×1/0.25 = **500 mL/min** |
| 3 RBF | 1,250, 600, 500, 100 mL/min | A, 500/(1−0.60) = **1,250 mL/min** |
| 4 FF | 2.5, 1.0, 0.2, 0.08 | C, 100/500 = **0.2** |
| 5 Na⁺ excretion | 1, 50, 100, 150 mEq/min | B, 50×1 = **50 mEq/min** |
| 6 Na⁺ clearance | 100, 50, 3, 0.33 mL/min | D, 50/150 = **0.33 mL/min** |
| 7 Na⁺ filtered load | 15,000 mEq/min, 0.2 mEq/min, 100 mL/min, 5,000 mEq/min | A, 100×150 = **15,000 mEq/min** |

- Quiz item 8 asks the kidney's functions
- The key gives volume, solute/waste/toxin, and pH regulation · release of hormones and vasoactive factors including calcitriol, renin, and prostaglandins · and a role in erythropoiesis
- Item 9 offers increased GFR, decreased renin, decreased renal oxygen delivery, and increased Na⁺ reabsorption · the key chooses **decreased oxygen delivery** for increased erythropoietin production
- Item 10 asks the *major normal promoting force* for glomerular filtration · its options are Kf, peritubular hydraulic pressure, Bowman's-capsule oncotic pressure, glomerular-capillary hydrostatic pressure, and large endothelial fenestrations
- The key chooses **glomerular-capillary hydrostatic pressure**. (Quiz pp. 2–3.)

### Afferent and efferent resistance as control valves

- The renal vascular route is renal artery → interlobar/arcuate/interlobular arteries → afferent arteriole → glomerular capillaries → efferent arteriole → peritubular capillaries → venous branches → renal vein
- In the RLS schematic, pressure steps are **100 → 85 → 60 → 59 → 18 → 8 → 4 mmHg**
- The source labels the corresponding successive drops **15%, 25%, 1%, 41%, 10%, and 4%**, using the original 100-mmHg scale for its displayed percentages
- The largest drops occur across the afferent and efferent arterioles, which bracket the filtering capillary bed
- Their resistance changes alter total RPF and Pgc · a net increase in the sum of afferent plus efferent resistance lowers RPF, but moving the resistance to one side or the other has different effects on Pgc
- The lecturer uses an approximate one-million-nephrons-per-kidney illustration and warns that “RPF” may describe whole-kidney flow or flow into individual glomeruli according to context. (RLS p. 15 · Notes pp. 5–6 · transcript Part 3 pp. 1–2 · Lecture Slides p. 8.)

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R4 - Guide photo 08.webp|600]]

*Lecture Slides Photos, R4 · Direction of RPF, glomerular pressure, GFR, and FF after arteriole changes*

| Isolated change | RPF | Pgc | Initial GFR tendency | FF tendency and qualifier |
|---|---:|---:|---:|---|
| Afferent constriction | ↓ | ↓ | ↓ | Same if RPF/GFR fall proportionally<br>source says RPF usually falls more, so FF can rise slightly |
| Afferent dilation | ↑ | ↑ | ↑ | Same if increases are proportional<br>source says RPF usually rises more, so FF can fall slightly |
| Efferent constriction | ↓ | ↑ | ↑ initially | ↑ in simple pressure model<br>severe constriction's oncotic effect can reverse GFR benefit |
| Efferent dilation | ↑ | ↓ | ↓ | ↓ |

- Afferent constriction throttles entry, reducing Pgc and GFR · dilation has the converse effect
- Efferent constriction impedes exit and initially increases Pgc and filtration despite reducing total RPF · efferent dilation relieves back pressure and lowers Pgc and GFR
- These are isolated-change directions, not claims about every mixed disease or drug state
- The RLS question reveal chooses **C, decrease GFR** for afferent constriction and **A, increase GFR** for the simple efferent-constriction case · the other listed options for each are increase, no effect, or decrease
- The asterisk beside efferent-constriction FF points to the later oncotic caveat. (RLS pp. 16–20, 23–24 · Notes p. 6 · transcript Part 3 pp. 2–4 · Lecture Slides pp. 9–11, 14.)

> [!important] Explicit lecturer emphasis
> - The lecturer says the whole RPF/Pgc/GFR/FF resistance table is “key” and “a cornerstone” for later autoregulation, and tells students to learn it well
> - This cue covers the table's relationships and caveat, not a promise that every vascular pressure percentage is tested. (Transcript Part 3 p. 4.)

- The Notes' applied question asks about a patient with diabetic nephropathy, creatinine 2.6 mg/dL, and hypertension
- In that specified comparison, ACE inhibition dilates the efferent arteriole because endogenous angiotensin preferentially constricts it, lowering Pgc and GFR
- A comparator antihypertensive acting mainly by afferent dilation increases Pgc and GFR in the simple model
- This is the professor's mechanistic exercise, not a universal medication recommendation or outcome prediction
- A separate Notes question says increased FF leaves a higher protein concentration at the efferent end. (Notes pp. 9–10.)

### RPF also changes the oncotic-pressure profile

- Plasma proteins are largely retained as water filters, so **πgc rises from afferent to efferent end** and outward filtration tends to decline along the capillary
- The graph plots capillary distance on x and πgc in mmHg on y
- With the lecture's fixed **Pgc = 60** and **PT = 18 mmHg**, outward net force is **42 − πgc**, so local filtration persists while πgc < 42 and ceases at equality
- The 42-mmHg value is conditional on those two pressures, not a universal renal threshold
- The figure's blue curve is lower RPF with a faster πgc rise and possible mid-capillary equilibrium · the red curve is higher RPF with a slower rise · normal is between them
- The capillary schematic's X marks indicate segments beyond the zero-net-force point. (RLS pp. 23–24 · Extra Slide p. 1 · Notes pp. 7–8 · transcript Part 4 pp. 1–3 · Lecture Slides pp. 13–14.)

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R4 - Guide photo 09.webp|600]]

*Lecture Slides Photos, R4 · Oncotic-pressure profiles along the glomerular capillary at different RPF*

| Source's *isolated oncotic* illustration | RPF | GFR deliberately fixed | FF | Taught πgc change |
|---|---:|---:|---:|---|
| Normal | 600 mL/min | 120 mL/min | 20% | about 28 → 34 mmHg, ~20% rise |
| Higher RPF | 1,200 mL/min | 120 mL/min | 10% | about 28 → 31 mmHg, ~10% rise |
| Lower RPF | 240 mL/min | 120 mL/min | 50% | about 28 → 42 mmHg, ~50% rise<br>filtration can stop before efferent end |

- The lecturer explicitly says GFR would *not* truly remain fixed when RPF changes · fixing it isolates FF's effect on πgc
- The pressure figures are rounded conceptual illustrations, not exact solute-mass-balance predictions
- At high RPF, protein concentration and πgc rise more slowly, leaving more local driving force near the efferent end
- At low RPF, πgc rises faster, consuming the driving force · sufficiently severe efferent constriction can therefore reduce rather than indefinitely increase filtration
- This qualifies the prior asterisked arrow and does not erase the initial Pgc effect. (RLS pp. 23–24 · Extra Slide p. 1 · Notes pp. 7–8 · transcript Part 4 pp. 1–3 · Lecture Slides pp. 13–14.)

- **Kf** separately reflects filtration surface/permeability
- Higher Kf increases fluid filtration · lower Kf reduces it
- The transcript names mesangial-cell contraction as an example of reduced available surface and thus Kf
- Disease may alter Kf, but the professor says ordinary GFR regulation is typically by RPF-driven Pgc, with an additional πgc effect, rather than by changing Kf
- This distinguishes a flow/pressure mechanism from a barrier-coefficient mechanism. (RLS p. 25 · Notes p. 6 · transcript Part 4 p. 3 · Lecture Slides p. 15.)

## Emphasized Exam Content

- The lecturer explicitly calls the afferent/efferent resistance table's RPF, Pgc, GFR, and FF relationships “key” and tells students to learn it well, including the efferent-constriction caveat. Transcript Part 3 p. 4 · RLS pp. 16, 23–24

## Not Required

- No explicit lecturer statement excludes a particular R4 topic from assessment. The fixed-GFR oncotic table is an illustration, not a prediction of actual GFR, and the Quiz's printed concentrations are not normal clinical values

## Processing status

- Source manifest: `Renal/Other/Production/R4 - Renal Plasma Flow (Physiology)/lecture-manifest.json`
- Source review: eight PDF sources and the user-supplied R4 Picture Quiz capture reviewed
- Source conflict: Lecture Notes p. 6 afferent-dilation FF sentence contradicts the aligned table and transcript · the correct source interpretation is flagged above
- Last validation: 2026-10-01

## Related

- [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]] · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Topics/Renal - Clinical|Renal - Clinical]] · [[Renal/Other/Study Material/Concepts/Renal Plasma Flow and PAH Clearance|Renal Plasma Flow and PAH Clearance]] · [[Renal/Other/Study Material/Concepts/Arteriolar Resistance and Filtration Fraction|Arteriolar Resistance and Filtration Fraction]] · [[Renal/Study Material/Integration/Volume Contraction and Glomerular Filtration|Volume Contraction and Glomerular Filtration]] · [[Renal - Lecture Index|Renal - Lecture Index]]
