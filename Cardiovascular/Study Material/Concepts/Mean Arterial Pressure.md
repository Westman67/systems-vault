---
title: Mean Arterial Pressure
aliases:
  - MAP
  - MABP
  - Mean Arterial Blood Pressure
type: concept
tags:
  - concept
  - hemodynamics
modules:
  - Cardiac Output and Venous Return
  - Hemodynamics
system: Cardiovascular
status: active
cssclasses:
  - study-guide
---
# Mean Arterial Pressure

**The average pressure (energy) present on the arterial side of the circulation**, in mmHg.

$$MAP = P_{dias} + \frac{PP}{3}$$

where PP is the [[Pulse Pressure|pulse pressure]]. *(The diastolic pressure is weighted more heavily
because the heart spends more of the cycle in diastole.)*

**The difference between MAP and [[Central Venous Pressure|CVP]] is the driving force for total blood flow
through the peripheral circulation:**

$$CO = \frac{MAP - RAP}{TPR}$$

> [!danger] MAP is not [[Mean Circulatory Pressure|mean circulatory pressure]]
> The study guide flags this in an objective: *"N.B. This is not the same as mean systemic arterial
> pressure!"* MAP is ~90–100 mmHg in a live subject; **P<sub>mc</sub> is ~7 mmHg** and is what pressure would be
> **everywhere** if the circulation stopped. Different quantities, different conditions, ~13× different
> magnitude.

![[BP Determinants.webp]]
*Determinants of blood pressure — systolic BP = diastolic BP + pulse pressure; diastolic BP rises
with ↑SVR or ↑arterial blood volume, pulse pressure rises with ↑SV or ↓aortic compliance.*

## In Cardiac Output and Venous Return

### MAP is a regulated variable — which is why afterload usually isn't the problem

Because arterial blood pressure is **a tightly regulated homeostatic variable**, changes in
[[Afterload|afterload]] are **not normally a major factor in altering cardiac output.** Afterload becomes
important only in pathology — **hypertension, [[Aortic Stenosis|aortic valve stenosis]],
arteriosclerosis**.

### Exercise — the counterintuitive result

> [!important] MAP rises during exercise *despite* the fall in TPR
> Arteriolar vasodilation lowers [[Total Peripheral Resistance|TPR]] substantially, yet **MAP and afterload
> both increase.** The rise is *"quite modest compared to the > 4-fold increase in CO"* — and it is modest
> **because** TPR fell.
>
> **This is not hypertension.** It is a physiological, temporary response; in a healthy individual MAP
> returns to baseline after the exercise bout. Practice **Q7** tests precisely this: at peak stress,
> systemic systolic BP is **increased**, and only **TPR** has decreased.

### When MAP falls too far

Practice **Q8**: on standing, blood pools peripherally, CVP and CO fall, and MAP falls with them. *"If the
MABP falls below the threshold for cerebral blood flow autoregulation, the subject would report symptoms
associated with underperfusion of the brain, i.e. syncope or light-headedness."*

In severe hemorrhage, **↑TPR** is recruited specifically to **preserve MAP** — a compensation that changes
the *slope* of the [[Vascular Function Curve|vascular function curve]].

**First Aid:** p. 290 (*cardiac output equations, incl. MAP*); p. 304 (*hypertension*); p. 318 (*syncope*).

## In Hemodynamics

C5 derives MABP two independent ways and shows they agree:

$$MABP = HR \cdot SV \cdot TPR \quad(\text{from Ohm's law, CVP}\approx 0)
\qquad
MABP = DP + \tfrac{1}{3}PP \quad(\text{from the waveform})$$

> [!important] Not the SP/DP average — weighted toward diastole
> $$MABP = \frac{1}{T}\int P\,dt \approx DP + \tfrac{1}{3}PP$$
> Worked: **120/90 → PP 30, MABP 100.** The lecturer flags a **Berne & Levy textbook error** that shows the
> mean as the SP/DP average across editions — *"the correct MABP = DP + ⅓PP."*

> [!important] The clinical division of labour (C5-4)
> **MABP is set by CO and TPR** (physiological determinants); **[[Pulse Pressure|PP]] by SV and compliance**
> (physical determinants). And **diastolic pressure indexes TPR** — a persistently high DP after a
> β-blocker signals high TPR and the need for a vasodilator. See
> C5-4 - Hemodynamics - Compliance and Pulse Pressure.

## In Blood Pressure Control (C9)

MABP is the **primary stimulus for the [[Baroreceptor Reflex]]**, whose maximal sensitivity sits **around
the normal MABP (~90 mmHg)** over an operating range of **60–200 mmHg**. It is the regulated variable in
short-term (neural) and long-term (renal, via CBV) blood-pressure control, and defines cerebral perfusion:
**CPP = MABP − ICP** (see [[Cerebral Circulation]]).

![[Blood Pressure.webp]]
*The arterial pressure waveform and its components*

## Retrieval prompts

1. Reconstruct the supplied pressure approximations and the CO–TPR relation.
2. Predict how increasing versus decreasing mean arterial pressure changes the nearest pressure, flow, volume, or bedside variable.
3. Name the closest concept that can mimic the same numerical change and give the discriminator.

## Appears in

- C9-1 - Blood Pressure Control - Baroreceptor Reflex and Autonomic Control
- C4-1 - Cardiac Output and Venous Return - Basic Concepts and Measurements
- C4-4 - Cardiac Output and Venous Return - Integrated Examples
- C5-2 - Hemodynamics - Ohms Law, Blood Flow and Blood Pressure
- C5-4 - Hemodynamics - Compliance and Pulse Pressure

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here.
Extend this note as later lectures reference the same idea.*
