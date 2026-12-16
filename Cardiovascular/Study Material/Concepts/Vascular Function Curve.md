---
title: Vascular Function Curve
aliases:
  - Venous Return Curve
  - Vascular Function Curves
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
# Vascular Function Curve

**The relationship between [[Cardiac Output|cardiac output]] and [[Central Venous Pressure|central venous
pressure]] — how much CVP results from a given CO.**

> [!important] Which variable is which
> On the standalone curve, **CO is the independent variable and CVP is the dependent variable.** The guide
> says this twice, because the [[Guyton Plot|Guyton plot]] later flips the axes and it is easy to lose
> track. Since **CO = [[Venous Return|VR]]** in the steady state, the x-axis can equally be read as venous
> return.

The intuition: **high right atrial pressure opposes the return of blood.** Raise RAP and the
aorta-to-RA gradient narrows, so VR falls. Drop RAP to zero and VR is maximal.

## In Cardiac Output and Venous Return

### Constructing it (the guide's model)

A simplified circulation with one pumping chamber. Baseline: **CO = 5 L/min**, **TPR = 20 mmHg/L/min**,
therefore **ΔP = 100 mmHg**, with **P<sub>v</sub> = CVP = 2 mmHg** — this is **Point A**.

**Stop the pump (CO = 0).** Flow across the resistance continues until the gradient dissipates. The uniform
pressure that results is the **[[Mean Circulatory Pressure|mean circulatory pressure, P_mc = 7 mmHg]]** —
the curve's intercept.

**Restart it.** Raising CO shifts blood from veins to arteries until ΔP suffices to drive that CO through
the TPR. For **CO = 1 L/min**, ΔP = 20 mmHg, reached at P<sub>a</sub> = 26 and **P<sub>v</sub> = 6 mmHg** (**Point B**).

The curve through **P<sub>mc</sub>, B and A** is the vascular function curve.

> [!note] The flat portion at the bottom
> Once **CVP falls below 0 mmHg the collapsible veins collapse.** They don't stop flow, but they
> **prevent any further increase** in it — so the curve drops vertically at **CVP = 0, CO ≈ 7 L/min**.
> Rota: *"if you have negative pressure, you suck, and the vessel collapses."* The guide concedes this is
> *"somewhat of a theoretical prediction… but true enough for our purposes."*
>
> **Practical use:** on a [[Guyton Plot|Guyton plot]], the curve **with the flat portion** is the vascular
> one. That is how you tell the two curves apart under exam pressure.

### The two ways to move it — height vs. slope

| Intervention | P<sub>mc</sub> (intercept) | Slope | Curve |
|---|---|---|---|
| **↑ Blood volume** (transfusion) | **↑** 7 → 9 | Unchanged | **Parallel shift** toward higher CVP |
| **↓ Blood volume** (hemorrhage) | **↓** 7 → 5 | Unchanged | **Parallel shift** toward lower CVP |
| **[[Venoconstriction and Venodilation\|Venoconstriction]]** | **↑** | Unchanged | Same as transfusion |
| **Venodilation** | **↓** | Unchanged | Same as hemorrhage |
| **↓ TPR** (arteriolar vasodilation) | **Unchanged** | **Steeper** | **Rotates** — more CO for a given ΔP |
| **↑ TPR** (arteriolar vasoconstriction) | **Unchanged** | **Shallower** | Rotates the other way |

> [!danger] Height is venous; slope is arteriolar
> **Blood volume and venous tone move the intercept.** **Arteriolar tone moves the slope.** A curve that
> has shifted *parallel* is a volume or venous-capacity change; a curve that has *rotated* is a
> [[Total Peripheral Resistance|TPR]] change. This single distinction answers most graph questions.
>
> The parallel-shift claim depends on assuming **venous tone does not change TPR** — the guide is explicit
> that this is a *simplifying assumption*: veins do contribute to TPR, just *"relatively small."*

### Why parallel and not rotated?

Because when CO is then increased, blood shifts from veins to arteries exactly as it did at baseline —
nothing about **TPR, C<sub>a</sub> or C<sub>v</sub>** has changed. Only the starting pressure differs. Hence a pure translation.

**First Aid:** p. 291 (*cardiac and vascular function curves*).

## In Venous System (C8)

Plotted as **VR vs. RAP**. Key readings Dr. Sun draws out:

- **x-intercept = [[Mean Circulatory Pressure|MSFP]]** (RAP = MSFP → gradient 0 → VR = 0).
- Raising MSFP (transfusion/venoconstriction) shifts the curve **upward in parallel**.
- **RVR is constant**: at RAP = 0, $RVR = (7{-}0)/5 = 1.4$ and $(14{-}0)/10 = 1.4$ — so VR is set by the
  **gradient (MSFP − RAP)**, not by resistance. See [[Resistance to Venous Return]].
- ↑TPR rotates the curve **counterclockwise/down** (via ↓[[Peripheral Venous Pressure|PVP]]).


![[CV Function Curve Exercise or Upward-Shift.webp]]
*Transfusion/venoconstriction shifts the VR curve up*

![[CV Function Curve Decreasing Venous Return.webp]]
*Decreasing venous return shifts it down*

![[CV Function Curve Shifts.webp]]
*Vascular function curve shifts — driven by blood volume, venous capacitance, or SVR.*

## Retrieval prompts

1. Define Vascular Function Curve using the supplied physiologic variable or graphical location.
2. Predict the direction of the PV-loop, cardiac-function, or vascular-function change when vascular function curve rises.
3. Contrast Vascular Function Curve with the nearest load, pump, or resistance variable that is commonly confused with it.

## Appears in

- C8-1 - Venous System - Features of the Venous System
- C8-2 - Venous System - Physiological Factors Regulating Venous Return
- C4-3 - Cardiac Output and Venous Return - Vascular and Cardiac Function Curves
- C4-4 - Cardiac Output and Venous Return - Integrated Examples

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here.
Extend this note as later lectures reference the same idea.*
