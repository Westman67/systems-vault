---
title: Ventricular Volumes and Reserves
aliases:
  - End-Diastolic Volume
  - EDV
  - LVEDV
  - End-Systolic Volume
  - ESV
  - LVESV
  - EDVmax
  - Residual Volume
  - Diastolic Reserve Volume
  - Systolic Reserve Volume
  - DRV
  - SRV
type: concept
tags:
  - concept
  - cardiac-output
  - mechanics
modules:
  - Cardiac Output and Venous Return
system: Cardiovascular
status: active
cssclasses:
  - study-guide
---
# Ventricular Volumes and Reserves

The C4 study guide defines the ventricle's volumes precisely, and adds two **reserve** volumes that the
earlier blocks did not use. They are what let you say *why* preload and contractility are each finite.

## The five volumes

| Volume | Definition |
|---|---|
| **End-diastolic volume (EDV)** | Volume in the ventricle at the end of diastole, when the mitral (L) or tricuspid (R) valve closes. **This determines [[Preload\|preload]]** — it represents the maximal wall stress at end-diastole |
| **EDV_max** | The **maximum** volume that can enter the ventricle — reached when the diastolic reserve is zero. Set by ventricular pressure and compliance. **Not rigidly fixed**: more of a *virtual* volume, since further pressure can always add a little more |
| **End-systolic volume (ESV)** | Volume remaining at the end of systole. **Smaller with low [[Afterload\|afterload]] or high [[Contractility\|contractility]]** |
| **Residual volume (RV)** | The **minimum** attainable end-systolic volume. The walls cannot collapse on themselves, so some blood always remains. Generally fixed for a given heart — but **can change with [[Myocardial Compensation\|hypertrophy or remodeling]]** |
| **[[Stroke Volume\|Stroke volume]] (SV)** | **EDV − ESV** |

## The two reserves

| Reserve | Definition | Used up by |
|---|---|---|
| **Diastolic reserve volume (DRV)** | **EDV_max − EDV** — the volume by which preload can still be increased | **↑ preload** |
| **Systolic reserve volume (SRV)** | **ESV − residual volume** — the volume by which ejection can still be increased | **↓ afterload** or **↑ contractility** |

> [!important] Why the reserves are the useful idea
> They convert "preload increases stroke volume" into something with a **limit**. Raising preload
> **consumes diastolic reserve**; raising contractility **consumes systolic reserve**. When a reserve
> reaches zero, that lever stops working.
>
> On the [[Pressure-Volume Loop|PV loop]] this is why the [[Cardiac Function Curve|cardiac function curve]]
> has a **plateau** rather than rising forever.

## In Cardiac Output and Venous Return

Stroke volume is determined by all three levers, each acting through a different volume:

| Lever | Acts on | Also affects |
|---|---|---|
| **Preload** | **EDV** | Stroke work |
| **Afterload** | **ESV** | — (stroke work unchanged) |
| **Contractility** | **ESV** | Stroke work |

The examinable grid, in reserve terms:

| Isolated change | ESV | SV | Reserve consumed |
|---|---|---|---|
| ↑ **Preload** | Unchanged | ↑ | **Diastolic** |
| ↑ **Contractility** | **↓** | ↑ | **Systolic** |
| ↑ **Afterload** | **↑** | ↓ | — (systolic reserve *restored*) |

**The exercise PV loop shows both reserves being spent at once:** ↑preload with **reduced end-diastolic
reserve**, ↑contractility with **reduced end-systolic reserve**, giving ↑SV and ↑[[Stroke Work|stroke
work]].

Related: [[Ejection Fraction]] (SV/EDV), [[End-Systolic Pressure-Volume Relationship]] (the E<sub>max</sub> line
through the loop's upper-left corner).

**First Aid:** p. 289, p. 290 (*cardiac output variables and equations*).

## In Venous System (C8)

C8 uses RV volumes to explain how **cardiac activity changes RAP** and thus venous return:

- **↑Inotropy** (EDV/preload constant) → **↓RVESV** → better RV emptying → lower RV diastolic and right
  atrial pressure → **↓RAP → ↑(MSFP − RAP) → ↑VR**.
- **Right heart failure** → **↑RVESV → ↑RVEDV → ↑RVDP → ↑RAP** → gradient falls → **↓VR**.


![[PV Loop Normal.webp]]
*EDV, ESV and the reserves read directly off the normal pressure-volume loop.*

## Appears in

- C8-2 - Venous System - Physiological Factors Regulating Venous Return
- C4-2 - Cardiac Output and Venous Return - Factors Affecting Cardiac Output

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here.
Extend this note as later lectures reference the same idea.*
