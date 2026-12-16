---
title: Autonomic Control of Heart Rate
aliases:
  - Autonomic control
  - Vagal tone
  - Sympathetic and parasympathetic effects on heart rate
  - Chronotropy
type: concept
modules:
  - Cardiac Electrical Activity
  - Cardiac Output and Venous Return
tags:
  - cardiac-electrical-activity
  - concept
  - pacemaker
  - autonomic-nervous-system
system: Cardiovascular
status: active
cssclasses:
  - study-guide
---
# Autonomic Control of Heart Rate

## Innervation pattern (slide 41)

> **Parasympathetic (vagus) → SA node and AV node only.**
> **Sympathetic → the entire rest of the heart** (atria and ventricles).

The lesson notes draw the consequence: **Purkinje fibres are not innervated by either type of autonomic
nerve**, so their firing frequency stays constant — though it may rise slightly under very high levels
of circulating epinephrine.

## Three mechanisms available to change firing rate

Firing rate is modulated by **the duration of the diastolic depolarization** — the longer phase 4 takes
to reach threshold, the lower the rate.

| # | Mechanism | Slower firing when… |
|---|---|---|
| 1 | **Slope of the diastolic depolarization** | Slope is **flatter** |
| 2 | **Maximum diastolic potential (MDP)** | MDP is **more negative** |
| 3 | **Threshold potential for the upstroke** | Threshold is **less negative** |

## Acetylcholine reduces heart rate

Vagal release of **acetylcholine (ACh)** acts on **muscarinic (G-protein-coupled) receptors**:

| Action | Consequence |
|---|---|
| **↓ [[Funny Current (If)\|I<sub>f</sub>]]** | Reduces the slope of DD *(1)* |
| **↓ [[L-type Calcium Current (ICa)\|I<sub>Ca</sub>]]** | Reduces DD slope *(1)* **and** shifts the upstroke threshold to **less negative** potentials *(3)* |
| **Activates ACh-gated K⁺ channels, I<sub>K(ACh)</sub>** | Outward current → **more negative MDP** *(2)* |

## Catecholamines increase heart rate

**Norepinephrine** (sympathetic) and circulating **epinephrine** act on **β₁-adrenergic receptors** →
**cyclic AMP** → **protein kinase A**-dependent phosphorylation:

| Action | Consequence |
|---|---|
| **↑ I<sub>f</sub>** | Increases the slope of DD *(1)* |
| **↑ I<sub>Ca</sub>** | Increases DD slope *(1)* **and** shifts the upstroke threshold to **more negative** potentials *(3)* |

> [!important] Nerves do not move the threshold; some drugs do
> The lesson notes: nerve stimulation does not typically alter firing threshold, but **quinidine** and
> **procainamide** shift it to **less negative** levels, making pacemakers less likely to fire — acting
> as antiarrhythmic / rhythm-stabilising agents.

## The resting balance

At rest there is **tonic parasympathetic activity** at both nodes and **very little sympathetic drive**.
Heart rate rises **first by withdrawing parasympathetic activity** (up to ~110 bpm), and only then by
**adding sympathetic activity**, with overlap in the 100–120 bpm range. See [[Intrinsic Heart Rate]].

## In Cardiac Output and Venous Return

Heart rate is one of the two **"cardiac factors"** determining [[Cardiac Output|cardiac output]] — and C4
adds the crucial qualification that **raising it does not simply raise CO.**

### The mechanism, restated

**HR is increased by (a) withdrawal of parasympathetic input to the SAN and (b) addition of sympathetic
input.** Rota routes it through the channels: sympathetic and parasympathetic transmitters converge on
**adenylyl cyclase → cyclic AMP → protein kinase A**, which phosphorylates the channels and calcium-handling
proteins — modulating **I<sub>f</sub>** (the [[Funny Current (If)|funny current]]) and **ACh-activated K⁺ channels**
at the node, and contractility in the myocytes. See [[Beta-Adrenergic Receptor Signaling]].

*"The autonomic nervous system is the principal means by which the heart rate is controlled. There are
intrinsic modifiers, but you don't need to know those."*

### Why HR alone cannot carry cardiac output

> [!danger] Diastole shortens disproportionately
> | HR (bpm) | Cycle (ms) | Systole (ms) | Diastole (ms) |
> |---|---|---|---|
> | **60** | 1000 | 400 | **600** |
> | **120** | 500 | 350 | **150** |
> | **180** | 333 | 280 | **53** |
>
> Doubling HR from 60 to 120 cuts diastolic filling time by **75%**. With **atrial pacing** — contractility
> and venous return held constant — **CO plateaus by ~100 bpm** while [[Stroke Volume|stroke volume]] falls
> throughout, and pushing further makes CO *fall*.
>
> Rota's clinical corollary: *"Why is ventricular fibrillation bad? If it were just a few extra beats per
> minute it would not be a problem. The problem is that the heart has no time to fill."*

**Physiologically HR never rises by pacing alone.** It rises as part of a coordinated autonomic pattern
that also raises contractility and alters TPR and venous tone — *"all of which can serve to support,
maintain, or even enhance VR during the reduced filling time at elevated HRs."* That is why the exercise
curve looks nothing like the pacing curve.

The pacing data are **Kumada et al., *Jpn. J. Physiol.* (1967) 17: 538.**

## In Blood Pressure Control (C9)

The efferent limb of the **[[Baroreceptor Reflex]]**. **Parasympathetic (vagus) → ACh → M2 muscarinic at the
SA/AV nodes → ↓HR**; sparse ventricular innervation, so little direct effect on contractility. **Sympathetic
→ NE → ↑HR, ↑contractility**, plus vascular ↑TPR and venoconstriction.

- **↑BP → depressor:** ↑vagal + ↓sympathetic → ↓HR. **↓BP → pressor:** ↓vagal + ↑sympathetic → ↑HR.
- **At rest vagal tone dominates** (see [[Intrinsic Heart Rate]]). Acutely, the baroreflex buffers a BP fall
  first by **withdrawing vagal tone** to raise HR.

## In Autonomic Pharmacology (C10)

Pharmacologic levers on the same wiring: **[[Muscarinic Receptors|M2]]** (vagal, ↓HR) is blocked by
**[[Atropine]]** → tachycardia; **β₁** (sympathetic, ↑HR/contractility) is driven by
**[[Sympathomimetics|dobutamine/isoproterenol]]**. Atropine also blocks the vagal **reflex bradycardia**
that an α₁ pressor (norepinephrine, phenylephrine) provokes via the [[Baroreceptor Reflex]].

![[elec-autonomic-hr.webp]]
*Autonomic modulation of the pacemaker — sympathetic steepens, vagal flattens phase-4 depolarization.*

## Appears in

- C10-1 - Autonomic Pharmacology of the Cardiovascular System
- C9-1 - Blood Pressure Control - Baroreceptor Reflex and Autonomic Control
- C2-3 - Automaticity
- C4-2 - Cardiac Output and Venous Return - Factors Affecting Cardiac Output

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here. Extend this
note as later lectures reference the same idea. Content drawn only from the supplied C2 materials.*
