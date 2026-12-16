---
title: Mean Circulatory Pressure
aliases:
  - Pmc
  - P<sub>mc</sub>
  - Mean Systemic Filling Pressure
  - Pmsf
type: concept
tags:
  - concept
  - cardiac-output
  - hemodynamics
modules:
  - Cardiac Output and Venous Return
system: Cardiovascular
status: active
cssclasses:
  - study-guide
---
# Mean Circulatory Pressure

**The pressure that would be measured everywhere in the cardiovascular system if the cardiac output were
zero** — i.e. if the circulation were halted and all pressure gradients had dissipated. Also called the
**mean systemic filling pressure (P<sub>msf</sub>)**.

$$P_{mc} = \frac{V}{C} = \frac{\text{total blood volume}}{\text{total vascular compliance}}$$

> [!danger] Not mean arterial pressure
> The study guide flags this in the objective itself: **"N.B. This is not the same as mean systemic
> arterial pressure!"** [[Mean Arterial Pressure|MAP]] is ~93–100 mmHg; **P<sub>mc</sub> is ~7 mmHg**. They are
> different quantities measured under different conditions.

It is a **real value that is never achieved during life**, because CO is never zero in a living subject.

## In Cardiac Output and Venous Return

### How the lecture derives it

Stop the pump. Flow out of the heart is zero, but flow across the peripheral resistance continues while a
gradient remains. The gradient dissipates until **pressure is uniform and there is no flow anywhere**.

The value it settles at follows from [[Vascular Compliance|compliance]]: veins are **~19–20× more compliant**
than arteries, so as blood shifts arteries → veins, **venous pressure rises 1 mmHg for every 19 mmHg
arterial pressure falls**:

| P<sub>a</sub> (mmHg) | 102 | 83 | 64 | 45 | 26 | **7** |
|---|---|---|---|---|---|---|
| **P<sub>v</sub> (mmHg)** | 2 | 3 | 4 | 5 | 6 | **7** |

They converge at **7 mmHg**. Rota's version: *"you stop the system, there is no gradient anymore, and the
pressure you have is going to be equal in the entire circulatory system."*

### What moves it — and what does not

| Intervention | P<sub>mc</sub> | Why |
|---|---|---|
| **Transfusion / ↑ blood volume** | **↑** (7 → 9) | More blood in the same-sized container |
| **Hemorrhage / ↓ blood volume** | **↓** (7 → 5) | Less blood in the same-sized container |
| **Venoconstriction** | **↑** | Same blood in a **smaller** container |
| **Venodilation** | **↓** | Same blood in a **larger** container |
| **↑ or ↓ TPR** (arteriolar) | **Unchanged** | Arteriolar tone changes the *resistance*, not the container's capacity |

> [!important] This is the whole reason to distinguish veno- from vaso-
> Because veins hold **64% of the blood volume**, they *are* the container. Arterioles set resistance.
> So **venous tone moves P<sub>mc</sub>; arteriolar tone moves the slope** of the
> [[Vascular Function Curve|vascular function curve]]. See [[Venoconstriction and Venodilation]].

### Where to find it on a graph

- **Standalone vascular function curve** (CO on x, CVP on y) → P<sub>mc</sub> is the **y-intercept**
- **[[Guyton Plot|Guyton plot]]** (CVP on x, CO on y) → P<sub>mc</sub> is the **x-intercept**

Rota made this the anchor for reading these graphs under exam pressure: *"I like all the time to focus on
the mean circulatory pressure. If you stop the heart, is there an increase in the pressure in the system?"*
A rightward-shifted P<sub>mc</sub> means **more blood or a smaller container**.

### Values in the three integrated examples

| Scenario | P<sub>mc</sub> |
|---|---|
| Baseline | **7 mmHg** |
| Hemorrhage, acute | **4 mmHg** |
| Hemorrhage, after venoconstriction | **≈ 5.5 mmHg** |
| Heart failure with fluid retention | **9 mmHg** |
| Exercise | **20 mmHg** |

**First Aid:** no direct Cardiovascular entry — follow the lecture.

## In Venous System (C8)

MSFP is the **upstream driving pressure** for [[Venous Return|venous return]], **~7 mmHg** normally:

$$MSFP = \frac{\text{systemic blood volume (mainly CBV)}}{\text{systemic vascular compliance (mainly venous compliance)}}$$

- **↑CBV** (transfusion, saline, AngII→ADH/aldosterone) → ↑MSFP → ↑VR; **↓CBV** (hemorrhage, dehydration,
  sweating, diuretics, burns) → ↓MSFP → ↓VR.
- **Venoconstriction** ↓ systemic compliance → ↑MSFP → ↑VR; venodilation the reverse. Venomotor tone acts on
  MSFP far more than arteriolar tone does, because venous compliance dominates the denominator.
- On the [[Vascular Function Curve|venous return curve]], **MSFP is the x-intercept** (where RAP = MSFP,
  VR = 0); raising MSFP shifts the curve **upward in parallel** (Dr. Sun's RVR = 1.4 stays constant at
  MSFP = 7 and MSFP = 14).


![[CV Function Curve Exercise or Upward-Shift.webp]]
*Transfusion/venoconstriction raises MSFP, shifting the venous return curve upward in parallel.*

## Retrieval prompts

1. Define Mean Circulatory Pressure using the supplied physiologic variable or graphical location.
2. Predict the direction of the PV-loop, cardiac-function, or vascular-function change when mean circulatory pressure rises.
3. Contrast Mean Circulatory Pressure with the nearest load, pump, or resistance variable that is commonly confused with it.

## Appears in

- C8-1 - Venous System - Features of the Venous System
- C8-2 - Venous System - Physiological Factors Regulating Venous Return
- C4-3 - Cardiac Output and Venous Return - Vascular and Cardiac Function Curves
- C4-4 - Cardiac Output and Venous Return - Integrated Examples

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here.
Extend this note as later lectures reference the same idea.*
