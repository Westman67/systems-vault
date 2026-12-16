---
title: Venous Return
aliases:
  - VR
  - CO = VR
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
# Venous Return

**The total flow of blood returning to the heart during a period of time**, normally taken as flow back to
the **right atrium** from the systemic circulation. Expressed in **L/min**, like [[Cardiac Output]].

$$VR = \frac{AoP - RAP}{TPR}$$

Venous return is [[Ohms Law and Driving Force|Ohm's law]] applied to the whole systemic circuit: the
aorta-to-right-atrium pressure gradient divided by [[Total Peripheral Resistance|total peripheral
resistance]].

## In Cardiac Output and Venous Return

### CO = VR — with a caveat

> [!important] Only in the steady state
> *"In general you have that cardiac output is equal to venous return, **but there are some adjustments**."*
> In **transient** situations VR differs from CO — and that inequality is precisely the mechanism that
> drives the system back to equality, because a mismatch changes [[Preload|preload]] and therefore the next
> beat's [[Stroke Volume|stroke volume]].

The canonical transients:

| Event | Effect on VR | What follows |
|---|---|---|
| **Standing up from supine** | **↓** — blood pools in dependent leg veins | ↓ preload → weaker contraction → ↓CO; may cause syncope without reflex adjustment |
| **Venoconstriction** | **↑** — see [[Venoconstriction and Venodilation]] | ↑ preload → ↑CO |
| **[[Skeletal Muscle Pump\|Skeletal muscle pump]]** | **↑** | ↑ preload → ↑CO |
| **Inspiration** | **↑ to the RA, ↓ to the LA** | See [[Respiratory Effects on Venous Return]] |

### The circular logic worth learning

CO from the LV becomes the flow through the peripheral circulation → VR is set by the aorta-to-RA gradient
and TPR → VR fills the ventricle, determining **preload** → preload determines **stroke volume** →
which determines **CO**. The loop closes.

*(The study guide draws this with HR held constant and the heart collapsed to a single ventricle. In fact
VR to the RV sets RV output, which becomes VR to the LV, which sets LV output.)*

### VR is the x-axis of one curve and the y-axis of another

On a standalone [[Vascular Function Curve|vascular function curve]], CO (≡ VR in the steady state) is the
**independent** variable. On a [[Guyton Plot|Guyton plot]] the axes are flipped and CO is on the y-axis.
Same quantity, two orientations — a reliable source of exam confusion.

### If the two ventricles disagree

**They cannot, for long.** [[Frank-Starling Law of the Heart|Starling's Law]] enforces it: a ventricle that
ejects more delivers a greater VR to its partner, which then increases its own output to match. Were it
otherwise, blood volume would progressively accumulate in whichever circulation the stronger ventricle
served.

## In Venous System (C8)

C8 **reframes** the same quantity. C4 wrote VR as Ohm's law across the whole circuit,
$VR = (AoP - RAP)/TPR$; C8 rewrites it on the **venous side**, because peripheral venous pressure cannot be
measured across every organ:

$$VR = \frac{PVP - RAP}{R_v} \;=\; \frac{MSFP - RAP}{RVR}$$

- Driving pressure = **[[Mean Circulatory Pressure|MSFP]] − RAP**; resistance = **[[Resistance to Venous Return|RVR]]**.
- **RVR is low and nearly constant**, so VR is governed by the **gradient (MSFP − RAP)** — moved by blood
  volume, venomotor tone (both change MSFP) or by cardiac/respiratory/postural effects (change RAP).
- The four features of the [[Venous System]] (low pressure, high capacity, high compliance, low resistance)
  are what make this framing work.


![[CV Function Curve Decreasing Venous Return.webp]]
*A downward shift of the venous return curve — decreased venous return.*

![[CV Function Curve Decreased VR.webp]]
*Decreased venous return (e.g. venodilator) — the vascular curve shifts left/down.*

![[CV Function Curve Increased VR.webp]]
*Increased venous return (e.g. IV saline) — the vascular curve shifts right/up.*

## Retrieval prompts

1. Define Venous Return using the supplied physiologic variable or graphical location.
2. Predict the direction of the PV-loop, cardiac-function, or vascular-function change when venous return rises.
3. Contrast Venous Return with the nearest load, pump, or resistance variable that is commonly confused with it.

## Appears in

- C8-1 - Venous System - Features of the Venous System
- C8-2 - Venous System - Physiological Factors Regulating Venous Return
- C4-1 - Cardiac Output and Venous Return - Basic Concepts and Measurements
- C4-3 - Cardiac Output and Venous Return - Vascular and Cardiac Function Curves

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here.
Extend this note as later lectures reference the same idea.*
