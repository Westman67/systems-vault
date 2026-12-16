---
title: Ohms Law and Driving Force
aliases:
  - Ohms law
  - Driving force
  - Ionic current equation
type: concept
modules:
  - Cardiac Electrical Activity
  - Cardiac Cycle
  - Cardiac Output and Venous Return
  - Microcirculation
  - Hemodynamics
tags:
  - cardiac-electrical-activity
  - concept
  - biophysics
system: Cardiovascular
status: active
cssclasses:
  - study-guide
---
# Ohms Law and Driving Force

The single equation the whole of Part 1 is built on:

$$I_x = \frac{V_m - E_x}{R}$$

| Term | Meaning |
|---|---|
| **I** | Current — the flux of ions |
| **ΔV = V<sub>m</sub> − E<sub>x</sub>** | The **driving force**: factors promoting ion flux |
| **V<sub>m</sub>** | Transmembrane potential — the **electrical gradient** |
| **E<sub>x</sub>** | [[Equilibrium Potential\|Equilibrium potential]] for the ion — the **chemical gradient** |
| **R** | Resistance — i.e. **the opening of the channel**. Channels open → low R. Channels closed → R infinite → **no current** |

**Conductance** is the reciprocal of resistance; on a current–voltage plot it is the **slope** of the
line, proportional to how open the channels are.

> [!important] Sign convention (stated repeatedly on the slides)
> **Flow of positive ions INTO the cell = NEGATIVE current value = downward deflection** of a current
> trace. Outward positive current = positive/upward.

## Worked examples from the lecture

| Scenario | Calculation | Result |
|---|---|---|
| Na⁺ channel open, V<sub>m</sub> = −60 mV | (−60 − (+72)) / R = −132/R | Inward I<sub>Na</sub> |
| Na⁺ channel open, V<sub>m</sub> = +72 mV | (+72 − (+72)) / R = 0 | No net current (at E<sub>Na</sub>) |
| Ca²⁺ channel open, V<sub>m</sub> = −10 mV | (−10 − (+123)) / R = −133/R | Inward I<sub>Ca</sub> |
| I<sub>K1</sub> open, V<sub>m</sub> = −88 mV | (−88 − (−88)) / R = 0 | No net K⁺ flux at rest |
| I<sub>K</sub> open, V<sub>m</sub> = +10 mV | (+10 − (−88)) / R = +98/R | Outward I<sub>K</sub> |

> [!tip] Rule of thumb
> Because V<sub>m</sub> during the AP never reaches E<sub>Na</sub> or E<sub>Ca</sub>, **Na⁺ and Ca²⁺
> currents are always inward** when their channels open; because the cell depolarizes above
> E<sub>K</sub>, **K⁺ current is outward**.

## In Cardiac Cycle

The same relation governs bulk blood flow, not just ionic current:

$$\text{Blood flow} = Q = \frac{\Delta P}{R}$$

Every event of the [[Cardiac Cycle|cardiac cycle]] follows from it. Valves move **passively**, opening and
closing on **pressure gradients**; blood flows from chamber to chamber down those gradients; and
[[Valve Stenosis|stenosis]] raises R, so ΔP across the valve must rise to sustain the same flow — which is
exactly the gradient measured at catheterisation in [[Aortic Stenosis|aortic stenosis]].

## In Cardiac Output and Venous Return

The same relation, now applied to the **whole systemic circuit**:

$$CO = VR = \frac{MAP - RAP}{TPR}$$

- **Numerator** — the pressure gradient from aorta to right atrium. *"If you have a low right atrial
  pressure, a lot of blood will go from the aorta to the right atrium; the opposite if you have an
  elevation of right atrial pressure."*
- **Denominator** — [[Total Peripheral Resistance|total peripheral resistance]], set essentially by
  **arteriolar** tone.

> [!important] The extreme case makes the form obvious
> Close the arterioles completely: TPR → ∞, so **[[Cardiac Output|CO]] and [[Venous Return|VR]] → zero.**
> No passage of blood at all.

This equation is the direct basis of the **[[Vascular Function Curve|vascular function curve]]**: holding
MAP and TPR constant, **raising RAP narrows the gradient and therefore reduces venous return** — the
curve's downward slope. Drop RAP to zero and VR is maximal.

It is also how the guide defines TPR in the first place: *"the TPR and the pressure gradient determine the
cardiac output."*

The practice **Q2** answer key invokes it once more, for the pulmonary circuit: after lung volume has
stabilised during a sustained inspiration, *"the driving force for venous return to the left atrium once
again becomes a simple Ohm's law relationship dependent upon pulmonary vascular resistance and pulmonary
flow."*

## In Microcirculation

The same relation again, now as the organising equation of local flow control:

$$F = \frac{\Delta P}{R}$$

**C6 uses it three ways:**

1. **To justify arteriolar control.** Combined with Poiseuille (`R = 8ηl/πr⁴`), it shows why a small
   diameter change dominates flow — see [[Arterioles and Arteriolar Tone]].
2. **To define [[Autoregulation|autoregulation]].** *"Flow remains constant even as blood pressure changes.
   **What does that imply? Resistance must adjust!**"*
   $$\text{Acute: } \frac{\uparrow\Delta P}{R} = F\uparrow \qquad
   \text{Steady: } \frac{\uparrow\Delta P}{\uparrow R} = F$$
   *"If blood pressure to the kidney increases by 50%, the vascular resistance in the kidney must also
   increase by 50% to maintain a constant blood flow."*
3. **For coronary flow.** The driving pressure is **aortic pressure − right atrial pressure** — though the
   left coronary artery is the standing exception where **flow does *not* follow pressure**, because
   myocardial compression dominates. See [[Phasic Coronary Blood Flow]].

> [!important] The place where Ohm's law is *not* enough
> Left coronary flow is *"dependent but **not closely correlated**"* with aortic pressure: *"in ventricular
> diastole the coronary flow is higher than in systole, but the aortic pressure is **lower** than
> systole."* The missing term is **extravascular compression** — a resistance that is not a property of the
> vessel at all.

## In Hemodynamics

C5 makes this equation the spine of the whole lecture — *"fundamental to the study of the cardiovascular
system."*

$$F(Q) = \frac{\Delta P}{R} \qquad R = \frac{\Delta P}{F}$$

> [!important] Pressure and flow are measured; resistance is calculated
> You never measure R directly — you rearrange the equation. Objective C 1 is computing any one term from
> the other two.

**Applied to the systemic circuit:** F = CO = HR·SV, ΔP = MABP − CVP, R = TPR, giving
**MABP − CVP = CO·TPR**, and (since CVP ≈ 2–6 mmHg ≪ MABP) the workhorse **MABP = HR·SV·TPR**. See
[[Mean Arterial Pressure]].

> [!warning] The two venous terms you cannot always neglect
> - **Systemic:** neglecting CVP is safe *only* when it is low. In **RHF/volume overload (CVP 10–20)** the
>   true driving pressure MABP − CVP falls and perfusion is overestimated.
> - **Pulmonary: MPAP − LAP = CO·PVR.** LAP (6–12 mmHg) is high and variable, so the pulmonary gradient is
>   very sensitive to it — elevated LAP in **left heart failure / mitral stenosis** drives pulmonary
>   congestion. See [[Pulmonary Edema]].

**The recurring "why" method:** because **flow is constant** ([[Cardiac Output|CO = VR]]), a *large* ΔP
across a segment means *high* resistance (arterioles = major TPR) and a *low* pressure means *low*
resistance (why pulmonary pressure is low). Ohm's law + constant flow answers most of the lecture.

![[hemo-pressure-profile.webp]]
*The pressure profile along the vascular tree — the driving-pressure gradient Ohm's law describes.*

## Retrieval prompts

1. Write the flow relation, assign each term, and predict the effect of changing resistance.
2. Predict how increasing versus decreasing ohms law and driving force changes the nearest pressure, flow, volume, or bedside variable.
3. Name the closest concept that can mimic the same numerical change and give the discriminator.

## Appears in

- C2-1 - Introduction and Excitability of Cardiac Cells
- C3-1 - Events of the Cardiac Cycle - Wiggers Diagram
- C4-1 - Cardiac Output and Venous Return - Basic Concepts and Measurements
- C4-3 - Cardiac Output and Venous Return - Vascular and Cardiac Function Curves
- C6-1 - Microcirculation - Structure and Transcapillary Exchange
- C6-2 - Microcirculation - Control of Local Blood Flow
- C6-3 - Microcirculation - Coronary Circulation
- C5-2 - Hemodynamics - Ohms Law, Blood Flow and Blood Pressure
- C5-3 - Hemodynamics - Flow Resistance and Vessel Arrangement

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here. Extend this
note as later lectures reference the same idea. Content drawn only from the supplied C2 materials.*
