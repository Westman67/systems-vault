---
title: Net Filtration Pressure
aliases:
  - NFP
  - Net filtration pressure
type: concept
tags:
  - concept
  - microcirculation
  - exchange
modules:
  - Microcirculation
system: Cardiovascular
status: active
cssclasses:
  - study-guide
---
# Net Filtration Pressure

**The algebraic sum of the four [[Starling Forces|Starling forces]]** — the term that decides the
*direction* of fluid movement.

$$\boxed{NFP = (P_c - P_i) - (\pi_c - \pi_i)}$$

$$Q_f = K_{fc} \cdot NFP$$

| | |
|---|---|
| **NFP > 0** | **Filtration** — fluid leaves the capillary |
| **NFP < 0** | **Absorption** — fluid returns to the capillary |

## The worked capillary

With **P<sub>i</sub> = π<sub>i</sub> = 2** and **π<sub>c</sub> = 25 mmHg** constant, and **P<sub>c</sub> falling 30 → 20** along the capillary:

| End | Calculation | NFP |
|---|---|---|
| **Arterial** | (30 − 2) − (25 − 2) = 28 − 23 | **+5 mmHg → filtration** |
| **Venous** | (20 − 2) − (25 − 2) = 18 − 23 | **−5 mmHg → absorption** |

## In Microcirculation

### There is a point of zero net flux

> [!important] The capillary passes *through* NFP = 0
> *"When decreasing capillary pressure continuously, **at some point the net filtration becomes zero**.
> Towards the artery end, **the filtration is predominant**; towards the venous end, **the absorption is
> predominant**."*
>
> The capillary is not two halves with a sharp boundary — **P<sub>c</sub> falls continuously**, so NFP falls
> continuously with it, crossing zero somewhere in the middle. Where that crossing sits depends only on how
> far P<sub>c</sub> has fallen, since [[Starling Forces|the other three forces are constant]].

### The bracket trap — the lecturer sets it deliberately

> [!danger] Five versions of the equation, and only one is right
> The notes ask, without answering:
> *"Is NFP = P<sub>c</sub> − P<sub>i</sub> − π<sub>c</sub> − π<sub>i</sub>? Is NFP = P<sub>i</sub> − P<sub>c</sub> − π<sub>c</sub> − π<sub>i</sub>? Is NFP = P<sub>c</sub> − P<sub>i</sub> − π<sub>i</sub> − π<sub>c</sub>?
> Is NFP = P<sub>i</sub> − P<sub>c</sub> − π<sub>i</sub> − π<sub>c</sub>? **Are the four equations above correct? Are they the same as
> NFP = (P<sub>c</sub> − P<sub>i</sub>) − (π<sub>c</sub> − π<sub>i</sub>)?**"*
>
> Expand the bracketed form properly:
> $$(P_c - P_i) - (\pi_c - \pi_i) = P_c - P_i - \pi_c \;\mathbf{+}\; \pi_i$$
>
> **Note the +π<sub>i</sub>.** Every version written with "− π<sub>i</sub>" is wrong. **Always work from the bracketed form**;
> the minus sign in front of the second bracket flips π<sub>i</sub>'s sign, and that is exactly what the question is
> testing.

### Worked examples across the materials

| Source | P<sub>c</sub> | P<sub>i</sub> | π<sub>c</sub> | π<sub>i</sub> | NFP |
|---|---|---|---|---|---|
| Slide 11, arterial end | 30 | 2 | 25 | 2 | **+5** |
| Slide 11, venous end | 20 | 2 | 25 | 2 | **−5** |
| Notes p. 15, in-text Q2 | **32** | 2 | 25 | 2 | **+7** ✅ |
| Practice **Q6** | 30 | 2 | 25 | 2 | **+5** ✅ |

*(Two different P<sub>c</sub> values across the two questions — check which you are given.)*

### The pulmonary question the notes leave open

> [!tip] *"What is the net filtration pressure in pulmonary circulation? **If the pulmonary capillary
> pressure is 10 mmHg, can you calculate the pulmonary NFP?**"*
> Using the same other three forces: **(10 − 2) − (25 − 2) = −15 mmHg** — strongly **absorptive**.
> **That is why the normal lung stays dry**, and why pulmonary oedema requires a substantial rise in
> pulmonary capillary pressure before it appears.

See [[Filtration Coefficient]] for K<sub>fc</sub>, the other half of Q<sub>f</sub>, and [[Edema]] for what happens when the
balance fails.

**First Aid:** p. **301** (*capillary fluid exchange*).

![[micro-starling-nfp.webp]]
*The four Starling forces and how net filtration pressure changes along the capillary.*

## Appears in

- C6-1 - Microcirculation - Structure and Transcapillary Exchange

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here.
Extend this note as later lectures reference the same idea.*
