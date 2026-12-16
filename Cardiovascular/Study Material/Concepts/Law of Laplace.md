---
title: Law of Laplace
aliases:
  - Laplace's law
  - Young-Laplace equation
  - Wall tension
type: concept
tags:
  - concept
  - cardiac-muscle
  - mechanics
  - hemodynamics
modules:
  - Cardiac and Vascular Muscle
  - Cardiac Cycle
  - Cardiac Output and Venous Return
  - Hemodynamics
system: Cardiovascular
status: active
cssclasses:
  - study-guide
---
# Law of Laplace

> [!info] Source
> Handout only, p. 18 — not in the slide decks.

The Young–Laplace equation describes the relationship between pressure and surface tension at an
interface between two static fluids. Adapted for cardiovascular structures: **wall tension is related
to the pressure inside the structure** (strictly, the pressure difference across the wall) **and to the
wall thickness**. The exact formula depends on geometry.

For a ventricle approximated as a **sphere**:

$$T = \frac{P \cdot r}{2h}$$

where **T** = wall tension, **P** = intraventricular pressure, **r** = ventricular radius,
**h** = wall thickness.

- Wall tension **T rises** with a **pressure overload (↑P)** or a **volume overload (↑V → ↑r)**.
- **Cardiac hypertrophy** thickening the wall (**↑h**) tends to **normalise T** back toward its
  original value.

> [!tip] Laplace versus Starling
> The handout closes with A. C. Burton's light verse setting the two laws against each other: greater
> diastolic volume means greater output ([[Frank-Starling Law of the Heart|Starling]]) — **but** once
> the heart reaches a much larger size the governing law is **Laplace's**, leading to failure and
> decompensation, for which the response is to reduce blood volume.

*(Thomas Young 1773–1829; Pierre Simon Laplace 1749–1827.)* The block objectives list wall tension
again under **Hemodynamics**, later in the course.

## In Cardiac Cycle

`T = Pr/w` supplies the reason [[Afterload|afterload]] has to be estimated from a *pressure*. Afterload is
properly the **tension developed by the LV musculature during ejection**; since wall tension cannot be
measured directly in a patient, a pressure stands in for it.

Normally systolic or mean arterial pressure will do — but in **[[Aortic Stenosis|aortic stenosis]]** LV and
aortic pressures differ substantially during systole, so **LV systolic pressure** is the better index. See
Cardiac Cycle Practice Questions Q6.

## In Cardiac Output and Venous Return

C4 uses Laplace to make one specific point: **[[Afterload|afterload]] is wall tension, not pressure.**

| Geometry | Relation |
|---|---|
| Thin-walled **cylinder** (blood vessels) | $T = PR$ |
| Thin-walled **sphere** | $T = PR/2$ |
| **The heart** — not thin-walled; wall thickness *h* distributes tension as **stress σ** | $\sigma = T/h$, giving the LV form $\boxed{\sigma = \dfrac{PR}{2h}}$ |

> [!warning] Three renderings of the same formula in the C4 sources
> | Source | Written as |
> |---|---|
> | **Slide 50** (the LV-specific form) | **σ = PR/2h** |
> | Study guide, p. 14 | **σ = T/h**, left generic after giving T = PR and T = PR/2 |
> | The lecturer's margin note under slide 50 | "wall stress = P × r / h" — **the 2 omitted** |
>
> They reconcile: substitute the **spherical** tension **T = PR/2** into σ = T/h and you get **σ = PR/2h**.
> **Use σ = PR/2h for the left ventricle.** The margin note's omission of the 2 is a slip.

*"Usually we think of ventricular afterload in terms of the systolic pressure that the ventricle develops…
But afterload, strictly speaking, is the load the cardiac muscle is asked to lift."* Which is why a
**dilated** heart faces a larger afterload than its systolic pressure suggests — R has grown.

### Rota's engineering intuition

An **oxygen cylinder** holds high pressure with a *small radius and a thick wall*; a **tanker truck** holds
atmospheric pressure with a *large radius and a thin wall*. Each geometry is in equilibrium for its own
pressure. *"But if you put the pressure that you find in a gas tank into a truck transporting oil, it's
going to explode, because the stress is going to be too high."*

### It explains both forms of hypertrophy

| Overload | Adaptation | Laplace term corrected |
|---|---|---|
| **Pressure** (aortic stenosis, hypertension) | **Concentric hypertrophy** | ↑P offset by **↑h** |
| **Volume** (transfusion, regurgitation) | **Eccentric hypertrophy** | ↑R offset by **↑h** |

See [[Myocardial Compensation]].

### Historical note from the guide

A simplification of the **Young-Laplace** equation — **Thomas Young** (1773–1829), the British polymath and
physician who laid out the principle descriptively in an 1804 paper, and **Pierre-Simon, marquis de
Laplace** (1749–1827), who gave the formal derivation in *Traité de Mécanique Céleste*, vol. 4 (1805).
Laplace was **Napoleon's examiner** at the École Militaire in 1784.

## In Hemodynamics

C5 applies Laplace to the **vessel wall** (C1/C3/C4 applied it to the ventricle).

$$T = \Delta P \cdot r \quad(\Delta P = \text{transmural pressure}) \qquad \sigma = \frac{T}{h}$$

> [!danger] The capillary-vs-vena-cava paradox
> | | Pressure | Radius | Wall | **Tension** |
> |---|---|---|---|---|
> | **Capillary** | 25 mmHg | 3 µm | 1 µm | **≈ 10 dyne/cm** |
> | **Vena cava** | 5 mmHg | 15 mm | 1 mm | **≈ 10,000 dyne/cm** |
>
> The capillary has 5× the pressure but 1000× thinner wall — resolved by **T = ΔP·r**: the vena cava's huge
> **radius** gives 1000× the tension, so it *needs* the thick wall. Dividing by thickness, **wall stress
> σ ≈ 100,000 dyne/cm² for both** — structure compensates for load. **A thin capillary survives high
> pressure because its radius is tiny.**

> [!important] The aneurysm question (answer = wall tension)
> At an aortic aneurysm, **flow, velocity, TMP and driving pressure are unchanged** (CO = VR; the aorta is a
> low-resistance conduit), but **wall tension is increased** because **radius is larger** (T = ΔP·r). ↑r →
> ↑T → further weakening → rupture, a positive-feedback loop. See [[Transmural Pressure]].

> [!note] Vessel (T = ΔP·r) vs. ventricle (σ = PR/2h)
> First Aid p. 289 writes wall stress as **PR/2h** — the factor of 2 is the *spherical* correction for the
> ventricle. For a **thin-walled cylindrical vessel** the lecture's **T = ΔP·r** (with σ = T/h) is the
> appropriate form. Same law, two geometries.

## In Cardiovascular Pathology (C12)

Wall stress **σ = P·r / 2h** is the hinge of pathology: it drives **[[Myocardial Oxygen Supply and Demand|O₂ demand]]**
(↑afterload, ↑chamber size), and hypertrophy/remodeling in [[Heart Failure]] is the heart's attempt to lower
it by raising wall thickness *h*.

![[path-hf-concentric-lvh.webp]]
*Concentric LVH — the heart's Laplace-driven response to chronic pressure overload.*

## Retrieval prompts

1. Write the supplied vessel/chamber relation and predict the consequence of increasing radius.
2. Predict how increasing versus decreasing law of laplace changes the nearest pressure, flow, volume, or bedside variable.
3. Name the closest concept that can mimic the same numerical change and give the discriminator.

## Appears in

- C12-1 - Cardiovascular Pathology - Heart Failure
- Cardiac Muscle Lesson Notes and Study Guide
- Cardiac Cycle Practice Questions
- C4-2 - Cardiac Output and Venous Return - Factors Affecting Cardiac Output
- C5-2 - Hemodynamics - Ohms Law, Blood Flow and Blood Pressure

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here.
Extend this note as later lectures reference the same idea.*
