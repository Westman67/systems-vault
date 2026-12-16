---
title: Cardiac Output
aliases:
  - CO
type: concept
tags:
  - concept
  - cardiac-cycle
  - mechanics
modules:
  - Cardiac Cycle
  - Cardiac Output and Venous Return
  - Hemodynamics
system: Cardiovascular
status: active
cssclasses:
  - study-guide
---
# Cardiac Output

**The total volume of blood ejected by the ventricle per minute.**

$$CO = \text{Heart rate} \times \text{Stroke volume}$$

## In Cardiac Cycle

Slide 8's worked example: **85 mL × 75 bpm = 6,375 mL/min**.

Its two determinants pull in opposite directions at high rates: raising heart rate raises CO, but
**diastole shortens far faster than systole does**, so filling time — and hence
[[Preload|preload]] and [[Stroke Volume|stroke volume]] — is compromised. At **HR 220 the entire cycle is
only 273 ms**, against ~650–670 ms of *diastole alone* at HR 60.

> [!important] The two sides must match
> In equilibrium the **right and left ventricles eject comparable volumes** — right cardiac output equals
> left. Blood moves right → lungs → left because pulmonary artery pressure exceeds left atrial pressure.

Because atrial systole contributes little at rest, **atrial fibrillation does not by itself prevent a
normal resting cardiac output** — see [[Ventricular Filling]].

## In Cardiac Output and Venous Return

The C4 lecture is built entirely around this quantity. Three additions.

### CO = [[Venous Return|VR]] — in the steady state

*"In general cardiac output is equal to venous return, **but there are some adjustments**."* Transient
inequality is not an error in the model; it is the **mechanism** that restores equality, by changing
[[Preload|preload]] and hence the next beat's stroke volume. **Standing up from supine** is the canonical
transient.

Formally, CO is [[Ohms Law and Driving Force|Ohm's law]] for the whole systemic circuit:

$$CO = \frac{MAP - RAP}{TPR}$$

### The four determinants — two cardiac, two coupling

| | Factor | Why it belongs there |
|---|---|---|
| **Cardiac** | Heart rate; [[Contractility\|myocardial contractility]] | Intrinsic to the heart; set by the autonomic nervous system |
| **Coupling** | [[Preload]]; [[Afterload]] | Depend on a **functional coupling between the heart and the peripheral vasculature** |

This cardiac/coupling split is objective 2 and is examinable as such.

### Normalise for body size

CO varies with body size, so populations are compared using the
**[[Cardiac Index|cardiac index]] = CO / BSA**, normally **2.5–4.0 L/min/m²**. A small person with a small
CO is **not** in failure.

### Measuring it

**[[Fick Principle|Fick]]** is the traditional gold standard — and the exam's calculation. Alternatives:
Doppler/VTI, indicator dilution, thermodilution. See [[Measurement of Cardiac Output]].

### The graphical treatment

CO is the y-axis of both the [[Cardiac Function Curve|cardiac function curve]] and the
[[Guyton Plot|Guyton plot]], and the x-axis of the standalone
[[Vascular Function Curve|vascular function curve]]. **The intersection of the two curves is the only
stable operating point** — the steady-state CO and [[Central Venous Pressure|CVP]].

> [!important] Heart failure, defined
> Rota's working definition: *"the cardiac output is not sufficient for the metabolic demand of that
> person."* Hence a person in failure *"may not be able to run — the heart is not able to match the cardiac
> output needed to feed the rest of the body during exercise."* The primary determinant of CO is the
> **metabolic demand of the body ($\dot{V}_{O_2}$)**, with temperature regulation and digestion as
> secondary influences.

**First Aid:** pp. 289, 290

## In Hemodynamics

C5 opens with **CO = VR** as its organising axiom and extends it to a statement about *every*
cross-section:

> [!important] Flow is the same everywhere
> In the steady state **CO = VR**, **CO_LV = CO_RV**, and **BF_sys = BF_pul** — and *"blood flow is the same
> across all cross-sectional areas of the cardiovascular system."* The total flow through the aorta = through
> all systemic arteries = through all capillaries = CO (≈ 5 L/min).

This constant-flow fact is the tool C5 uses to answer nearly every "why": inverse velocity–area
([[Blood Flow Velocity and Cross-Sectional Area]]), why pulmonary pressure is low, why the arteriolar ΔP is
large, and why the lungs receive 100% of CO. See C5-1 - Hemodynamics - General Information and Flow-Velocity.

![[Cardiac Output.webp]]
*Determinants of cardiac output*

## Retrieval prompts

1. Reconstruct the defining equation and explain what can change even when the product is preserved.
2. Predict how increasing versus decreasing cardiac output changes the nearest pressure, flow, volume, or bedside variable.
3. Name the closest concept that can mimic the same numerical change and give the discriminator.

## Cardio Pictures supplement

![[Cardiac output equations.webp|900]]
*Supplemental equation table for stroke volume, ejection fraction, cardiac output, pulse pressure and mean arterial pressure.*

## Appears in

- C15-1 - Clinical Cardiology - Introduction and Pathophysiology of Heart Failure
- C3-1 - Events of the Cardiac Cycle - Wiggers Diagram
- C3-2 - Events of the Cardiac Cycle - Pressure-Volume Loop
- C4-1 - Cardiac Output and Venous Return - Basic Concepts and Measurements
- C4-2 - Cardiac Output and Venous Return - Factors Affecting Cardiac Output
- C4-3 - Cardiac Output and Venous Return - Vascular and Cardiac Function Curves
- Cardiac Output and Venous Return Practice Questions
- C5-1 - Hemodynamics - General Information and Flow-Velocity

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here.
Extend this note as later lectures reference the same idea.*
