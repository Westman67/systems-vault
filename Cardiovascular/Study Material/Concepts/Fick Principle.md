---
title: Fick Principle
aliases:
  - Ficks Principle
  - Fick Equation
  - Fick Method
type: concept
tags:
  - concept
  - cardiac-output
  - measurement
modules:
  - Cardiac Output and Venous Return
system: Cardiovascular
status: active
cssclasses:
  - study-guide
---
# Fick Principle

**Conservation of mass applied to oxygen**, and traditionally the **"gold standard" for measuring
[[Cardiac Output|cardiac output]]**.

The oxygen leaving the pulmonary circulation equals the oxygen entering it plus the oxygen added across the
alveoli — and in a steady state that last term is whole-body oxygen consumption, $\dot{V}_{O_2}$:

$$CO \times [O_2]_{pv} = CO \times [O_2]_{pa} + \dot{V}_{O_2}$$

$$\boxed{CO = \frac{\dot{V}_{O_2}}{[O_2]_{pv} - [O_2]_{pa}}}$$

## In Cardiac Output and Venous Return

### The substitution that makes it usable

Pulmonary artery and pulmonary vein samples are hard to obtain, so in practice:

- $[O_2]_{art}$ (**systemic arterial**) substitutes for $[O_2]_{pv}$
- $[O_2]_{RA}$ (**right atrial**) or mixed venous substitutes for $[O_2]_{pa}$

> [!danger] The exam trick — choose the right venous sample
> Questions deliberately supply **jugular vein** and **femoral vein** oxygen values as distractors.
>
> **The right atrial sample is the correct stand-in for pulmonary arterial blood**, because only the RA
> contains properly **mixed** venous blood from the whole body. A jugular or femoral value reflects one
> regional bed's extraction, not the body's average. Both the study guide's Example 1 and practice **Q1**
> turn on exactly this, and the answer key says so explicitly.

### Units

With $\dot{V}_{O_2}$ in **mL O₂/min** and $[O_2]$ in **mL O₂ per mL blood**, CO comes out in **mL/min**.

### Worked examples

| Source | $\dot{V}_{O_2}$ | $[O_2]_{art}$ | $[O_2]_{RA}$ | CO |
|---|---|---|---|---|
| **Slide 26** | 300 | 0.20 | **0.14** | 300 / 0.06 = **5,000 mL/min** |
| Guide, Example 1 | 250 | 0.20 | 0.15 | 250 / 0.05 = **5,000 mL/min** |
| Guide, Example 2 | 800 | 0.20 | 0.12 | 800 / 0.08 = **10,000 mL/min** |
| Practice **Q1** | 270 | 0.20 | 0.15 | 270 / 0.05 = **5,400 mL/min = 5.40 L/min** |

> [!tip] What Example 2 quietly teaches
> $\dot{V}_{O_2}$ **triples** (250 → 800) but CO only **doubles** (5,000 → 10,000). The difference is
> absorbed by a **widening a-v O₂ difference** (0.05 → 0.08) — tissues extract more oxygen per unit of
> blood delivered. Increased demand is met by *both* more flow and more extraction, not flow alone.

### The in-class question (slide 26–27) ✅ **A**

> V̇_O₂ = **300 mL O₂/min**; [O₂]art = **0.2**; [O₂]RA = **0.14 mL O₂/mL**
>
> $$CO = \frac{300}{0.20 - 0.14} = \frac{300}{0.06} = \mathbf{5{,}000\ mL/min}$$

*(Distractor B, 4,286 mL/min, is 300/0.07 — the arithmetic you get from a femoral-type value of 0.13.)*

> [!note] The lecture and the handout use different worked examples — both are internally consistent
> The **slide** uses V̇_O₂ = 300 with [O₂]RA = **0.14**. The **guide's Example 1** uses V̇_O₂ = 250 with
> [O₂]RA = **0.15**. Both give 5,000 mL/min. **They are different examples, not a contradiction** — do not
> mix the numbers between them.

See [[Measurement of Cardiac Output]] for the alternatives (Doppler, indicator dilution, thermodilution).

**First Aid:** no direct Cardiovascular entry — follow the lecture.

![[co-fick-principle.webp]]
*The Fick principle — CO = V̇O₂ / (pulmonary vein − pulmonary artery O₂ content).*

## Retrieval prompts

1. Write the supplied Fick cardiac-output relation and identify every measurement required.
2. Predict how increasing versus decreasing fick principle changes the nearest pressure, flow, volume, or bedside variable.
3. Name the closest concept that can mimic the same numerical change and give the discriminator.

## Appears in

- C15-1 - Clinical Cardiology - Introduction and Pathophysiology of Heart Failure
- C4-1 - Cardiac Output and Venous Return - Basic Concepts and Measurements
- C4-4 - Cardiac Output and Venous Return - Integrated Examples

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here.
Extend this note as later lectures reference the same idea.*
