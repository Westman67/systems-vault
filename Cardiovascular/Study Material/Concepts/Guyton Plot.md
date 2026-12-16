---
title: Guyton Plot
aliases:
  - Guyton Analysis
  - Equilibrium Point
  - Cardiac and Vascular Function Curves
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
# Guyton Plot

**A single graph carrying both the [[Cardiac Function Curve|cardiac function curve]] and the
[[Vascular Function Curve|vascular function curve]], whose intersection gives the steady-state
[[Cardiac Output|cardiac output]] and [[Central Venous Pressure|central venous pressure]].**

Pioneered by **Arthur Guyton** and colleagues in the **1960s**.

> [!danger] The axes flip — this is the commonest error
> On a **standalone vascular function curve**, CO is the *independent* variable (x-axis) and CVP the
> *dependent* one (y-axis). On a **Guyton plot** they are swapped — **CVP on x, CO on y** — so that the
> vascular curve can be overlaid on the cardiac curve, which is drawn that way.
>
> Consequences:
> - **[[Mean Circulatory Pressure|P_mc]] becomes the x-intercept** (it is the y-intercept on the standalone curve)
> - **Rotation directions reverse.** Increased TPR rotates the vascular curve **counterclockwise** on a
>   Guyton plot, where the same change looked clockwise before. The guide says so explicitly: *"this
>   rotation is opposite from the clockwise rotation we saw earlier… because we have shifted the x- and
>   y-axes."*

## In Cardiac Output and Venous Return

### The equilibrium point, and why it is stable

**The intersection is the only stable operating point** — the only place where the venous return dictated
by the vascular curve equals the cardiac output dictated by the cardiac curve.

Baseline example: **CO = 5 L/min, CVP = 2 mmHg (Point D).**

The stability argument is worth reproducing, because it is the mechanism, not just the definition:

1. Displace CVP to **4 mmHg** (Point A), changing neither curve.
2. The cardiac curve now dictates **CO = 7 L/min** (Point B).
3. That elevated CO **shifts blood from the venous to the arterial compartment**, so CVP falls.
4. The operating point slides **B → C → D**. CO falls 7 → 5, CVP falls 4 → 2.

**Any displacement self-corrects back to the intersection.**

### The four interventions

| Intervention | Cardiac curve | Vascular curve | Net |
|---|---|---|---|
| **Sympathetic stimulation** | **Up** | Unchanged | CO jumps to 8 L/min, settles at only **~6**, with **lower CVP** |
| **Transfusion / venoconstriction** | Unchanged | **Parallel right shift**, ↑P<sub>mc</sub> | **~6 L/min, CVP 3 mmHg** |
| **Hemorrhage / venodilation** | Unchanged | **Parallel left shift**, ↓P<sub>mc</sub> | ↓CO |
| **↑ TPR** | **Down** (↑afterload) | **Rotates counterclockwise** | **↓CO**, CVP roughly unchanged |

> [!important] Two lessons the guide states outright
> 1. **"Cardiac stimulation alone can have only a limited positive influence on CO."** A heart pumping
>    harder drains the venous reservoir that supplies its own [[Preload|preload]], lowering CVP and
>    self-limiting the rise. This is why exercise requires *vascular* changes as well as cardiac ones.
> 2. **↑TPR is the only intervention that moves both curves** — because TPR is simultaneously the
>    denominator of [[Venous Return|venous return]] *and* the origin of the ventricle's
>    [[Afterload|afterload]].

### The three integrated scenarios

| | Primary change | Compensation | Preload at the new equilibrium |
|---|---|---|---|
| **Hemorrhage** | ↓ volume → ↓P<sub>mc</sub> (7 → 4) | ↑ contractility (cardiac curve up), then venoconstriction (P<sub>mc</sub> → 5.5) | **LOWER** than baseline |
| **Exercise** | ↑ contractility *and* ↑HR; ↓TPR, venoconstriction, muscle pump | — (this *is* the response) | **HIGHER**; CO 5 → ~22 L/min, P<sub>mc</sub> → 20 mmHg |
| **Heart failure** | ↓ contractility → cardiac curve depressed | ↑ blood volume via renal salt/water retention (P<sub>mc</sub> 7 → 9) | **HIGHER** — this is *congestive* failure |

> [!tip] The mirror-image pair worth memorising
> **Hemorrhage: low preload compensated by high contractility.**
> **Heart failure: low contractility compensated by high preload.**
> Read the *final* CVP off the plot and you can tell which you are looking at.

### Reading one under exam conditions

Rota's own advice: identify the **flat-portioned curve as the vascular function curve**, then anchor on
**P<sub>mc</sub>** (the x-intercept). A right-shifted P<sub>mc</sub> = more blood or a smaller container. A depressed cardiac
curve with an **unadjusted** vascular curve = an **acute** cardiac event, because reflex venoconstriction
and fluid retention have not yet had time to act (practice Q12: acute myocardial infarction).

**First Aid:** p. 291 (*cardiac and vascular function curves*).

## In Venous System (C8)

C8 uses the plot to show that **↑TPR shifts both curves downward**:

- Arteriolar constriction **↑afterload → ↓CO** → the **cardiac function curve falls**.
- Arteriolar constriction **↓[[Peripheral Venous Pressure|PVP]]** → the **venous return curve rotates
  counterclockwise/down**.
- New equilibrium sits at **lower CO and lower VR**.

The exam trap: accounting only for afterload. You must also count the fall in PVP-driven venous return.


![[CV Function Curve Increased Contractility.webp]]
*Increased contractility shifts the cardiac function curve, moving the intersection with the venous return curve.*

![[CV Function Curve Decreasing Venous Return.webp]]
*A new equilibrium point after ↓venous return (e.g. nitroglycerin: ↑venous capacitance/venodilation).*

![[CV Function Curve Normal.webp]]
*The normal baseline Guyton plot — cardiac and vascular function curves crossing at the operating point.*

## Cardio Pictures visual atlas

> [!info]
> Supplemental visuals from `Other/Cardio Pictures`; lecture/source claims remain in the linked canonical notes.

![[Cardiac and vascular function curves.webp|900]]
*Cardiac and vascular function curves showing shifts with inotropy, volume/venous tone, and TPR.*

## Retrieval prompts

1. Define Guyton Plot using the supplied physiologic variable or graphical location.
2. Predict the direction of the PV-loop, cardiac-function, or vascular-function change when guyton plot rises.
3. Contrast Guyton Plot with the nearest load, pump, or resistance variable that is commonly confused with it.

## Appears in

- C8-2 - Venous System - Physiological Factors Regulating Venous Return
- C4-3 - Cardiac Output and Venous Return - Vascular and Cardiac Function Curves
- C4-4 - Cardiac Output and Venous Return - Integrated Examples

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here.
Extend this note as later lectures reference the same idea.*
