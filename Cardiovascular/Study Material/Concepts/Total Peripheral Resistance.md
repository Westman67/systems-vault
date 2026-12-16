---
title: Total Peripheral Resistance
aliases:
  - TPR
  - Systemic Vascular Resistance
  - SVR
type: concept
tags:
  - concept
  - hemodynamics
  - cardiac-output
modules:
  - Cardiac Output and Venous Return
  - Microcirculation
  - Hemodynamics
system: Cardiovascular
status: active
cssclasses:
  - study-guide
---
# Total Peripheral Resistance

**The combined resistance to blood flow through the peripheral circulation.** It determines the pressure
gradient the left ventricle must generate to drive the cardiac output around the circuit — or, read the
other way, the TPR and the gradient together *determine* the cardiac output.

$$CO = \frac{MAP - RAP}{TPR}$$

Units: **mmHg·min·L⁻¹** or mmHg·min·mL⁻¹. The C4 model uses **TPR = 20 mmHg/L/min**.

This is [[Ohms Law and Driving Force|Ohm's law]] for bulk blood flow — the same relation the vault first
met as the driving force for ionic current.

## In Cardiac Output and Venous Return

### It is the arterioles

> [!danger] Vaso- means arterioles. Veno- means veins. Rota stops the lecture for this.
> **Vaso**constriction and **vaso**dilation refer to **arterioles**, which are muscular and can contract or
> relax. *"Arterioles are the ones that determine total peripheral resistance."*
>
> **Veins do contribute to TPR — but very little**, because they are a small fraction of the series
> resistance. The guide is explicit that ignoring them is a **simplifying assumption**, *"even if it is not
> 100% accurate… we know that their contribution is not zero."*
>
> Practice **Q3** is built on this: venoconstriction does **not** significantly raise TPR. See
> [[Venoconstriction and Venodilation]].

### The extreme case

Rota's thought experiment: close the arterioles completely. TPR → ∞, so
**[[Cardiac Output|CO]] and [[Venous Return|VR]] → zero.** No passage of blood at all.

### TPR moves *both* curves — uniquely

> [!important] The one intervention that changes cardiac *and* vascular function
> On a [[Guyton Plot|Guyton plot]], changing blood volume moves only the vascular curve and changing
> inotropy moves only the cardiac curve. **↑TPR moves both:**
>
> - the **[[Vascular Function Curve|vascular curve]] rotates** (shallower — less CO for a given CVP),
>   because TPR is the denominator of VR;
> - the **[[Cardiac Function Curve|cardiac curve]] is depressed**, because greater TPR means greater
>   **[[Afterload|afterload]]**, and *"you are focused more on generating pressure and not on ejecting
>   blood."*
>
> Net: **CO falls**; CVP changes little, and the exact end point depends on the relative size of the two
> effects.

Note that **[[Mean Circulatory Pressure|P_mc]] is unaffected by TPR** — resistance does not change how much
blood the container holds. TPR changes the **slope**; volume and venous tone change the **intercept**.

### Where TPR falls physiologically

**Exercise:** arteriolar vasodilation in active muscle, the coronary circulation and the skin produces *"a
significant drop in TPR."* This is practice **Q7**'s answer — at peak exercise, TPR is the one listed
parameter that has **decreased**. It is also why MAP rises only modestly despite a >4-fold rise in CO.

Also lowered by **anemia** (reduced viscosity), per the practice **Q12** answer key.

**First Aid:** p. 291 (*resistance, pressure, flow*); p. 304 (*hypertension*).

## In Microcirculation

> [!important] This module is what TPR is *made of*
> C4 treated TPR as a single number in `CO = (AoP − RAP)/TPR`. **C6 opens it up: TPR is arteriolar
> diameter**, acting through Poiseuille's law.
>
> $$R = \frac{8\eta l}{\pi r^4} \qquad\qquad MAP = HR \cdot SV \cdot TPR$$

**Why arterioles specifically:** they are *"the last small branches of the arterial system… **control
conduits** through which blood is released into the capillaries"*, with **strong muscular walls that can
close them completely or dilate them severalfold**. *"**Arterioles greatly contribute to total peripheral
resistance.**"*

**The basal tone of arterioles forms the major component of TPR** — and that tone is the balance of
**[[Neurogenic Tone|sympathetic tone]] + [[Myogenic Response|myogenic constriction]]** against
**metabolites + [[Flow-Induced Dilation|endothelium-dependent dilation]]**. See
[[Arterioles and Arteriolar Tone]].

> [!danger] The fourth-power sting
> **A 50% reduction in diameter raises resistance 16-fold** (2⁴). The lecturer uses this to kill a
> plausible-looking distractor in the autoregulation question — *"a 50% increase in vasoconstriction is
> wrong"* — see [[Autoregulation]].

**Feed arteries**, lying **outside** the muscle and beyond the reach of muscle metabolites, contribute
**30–50% of flow resistance** through neurogenic and myogenic tone.

**In the coronary bed**, resistances sit **in series**:
`R_total = R_artery + R_arterioles + R_capillaries + R_venules + R_vein`, and **arterioles dominate** — which
is what lets downstream dilation defend resting flow against an upstream stenosis, at the cost of
[[Coronary Flow Reserve|reserve]].

## In Hemodynamics

C5 gives TPR its full quantitative treatment.

$$TPR = \frac{MAP - RAP}{CO} = \frac{100 - 0}{5} = \mathbf{20\ mmHg\cdot min\cdot L^{-1}}
\qquad
PVR = \frac{MPAP - LAP}{CO} = \frac{15 - 5}{5} = \mathbf{2}$$

> [!important] TPR is 10× PVR — which is why pulmonary pressure is low
> Flow is identical (CO = VR); the systemic ΔP (100) is 10× the pulmonary ΔP (10), so **TPR = 10 × PVR.**
> Low pulmonary pressure is a *consequence of low resistance*, not low flow.

**Conductance = 1/R** — resistance's reciprocal, used interchangeably with it. See
[[Series and Parallel Resistance]].

> [!important] Why arterioles, not capillaries, dominate TPR
> A **single capillary** has the highest resistance (smallest r, [[Poiseuilles Law]]), but there are
> **~1000× more capillaries than arterioles, all in parallel** — and parallel resistances sum to less than
> any branch. So the **arteriolar bed** is the major TPR component, and by the **r⁴ law** small diameter
> changes move TPR enormously. This is the reconciliation C5 builds toward.

## In Venous System (C8)

TPR (arteriolar tone) changes venous return through **[[Peripheral Venous Pressure|PVP]]**, the upstream
driving pressure:

- **Vasoconstriction** → ↓PVP → **↓VR** (and ↓capillary filtration), on top of ↑afterload → ↓CO.
- **Vasodilation** → ↑PVP → **↑VR** (and ↑filtration), with ↓afterload → ↑CO.

On the [[Guyton Plot|Guyton plot]] **↑TPR shifts *both* curves down**: the cardiac function curve (via
↑afterload) and the venous return curve (via ↓PVP), giving a new equilibrium at lower CO **and** lower VR.
Note this **RVR ≠ TPR** — see [[Resistance to Venous Return]].


![[micro-arteriolar-tone.webp]]
*Arteriolar tone — the dominant determinant of total peripheral resistance.*

## Retrieval prompts

1. Define Total Peripheral Resistance using the supplied physiologic variable or graphical location.
2. Predict the direction of the PV-loop, cardiac-function, or vascular-function change when total peripheral resistance rises.
3. Contrast Total Peripheral Resistance with the nearest load, pump, or resistance variable that is commonly confused with it.

## Appears in

- C8-2 - Venous System - Physiological Factors Regulating Venous Return
- C4-3 - Cardiac Output and Venous Return - Vascular and Cardiac Function Curves
- C4-4 - Cardiac Output and Venous Return - Integrated Examples
- C6-1 - Microcirculation - Structure and Transcapillary Exchange
- C6-2 - Microcirculation - Control of Local Blood Flow
- C5-2 - Hemodynamics - Ohms Law, Blood Flow and Blood Pressure
- C5-3 - Hemodynamics - Flow Resistance and Vessel Arrangement

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here.
Extend this note as later lectures reference the same idea.*
