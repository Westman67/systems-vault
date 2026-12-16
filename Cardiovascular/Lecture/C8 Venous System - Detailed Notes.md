---
title: C8 Venous System - Detailed Notes
lecture_id: C8
module: Cardiovascular
system: Cardiovascular
exam_unit: Unit 1 - Physiology and Foundations
lecturer: Dong Sun, MD, PhD
type: detailed-lecture-note
status: complete
source_manifest: Cardiovascular/Other/Production/C8 - Venous System/lecture-manifest.json
cssclasses:
- study-guide
---

# C8 — Venous System

> [!summary] Lecture in one minute
> High-capacitance systemic veins hold ~60–65% of blood volume and regulate unstressed vs. stressed volume (MSFP), relying on sympathetic venoconstriction, venous valves, skeletal-muscle pumping, and abdominothoracic respiratory pressure swings to sustain right-atrial filling.

## Venous System: Features of the Venous System

> [!info] About this note
> Part 1 of two. **Dong Sun, MD, PhD**, New York Medical College, source-file prefix **C8**; assigned
> reading **Berne & Levy Physiology, 7th ed., Chapter 17 (Properties of the Vasculature)**. Synthesised
> from the slide deck (image-based, with the lecturer's typed margin notes), the 17-page lecture notes and
> the transcript. This note covers the **four defining features of the venous system** (slides 1–8) and the
> **venous-return framework** they set up. [[Cardiovascular/Lecture/C8 Venous System - Detailed Notes|Part 2]]
> uses these features to work through what actually moves venous return.

The venous system is not passive plumbing. Because it holds most of the blood and is far more distensible
than the arterial side, it is the circulation's **capacitance reservoir** — and small changes in its tone
or filling reset [[Venous Return|venous return]], and therefore [[Preload|preload]] and
[[Cardiac Output|cardiac output]], for the whole heart. This lecture builds that case from four properties.

![[CV Function Curve Decreasing Venous Return.webp]]
*A downward shift of the venous return curve — decreased venous return.*

### Objectives covered here

- C 77 — the VR ↔ CO ↔ MAP relationship (set up here, developed in Part 2)
- C 78 / C 79 — anatomical differences between arteries and veins and their physiologic implications for
  **capacity, compliance, capacitance and resistance**
- C 80 — **compliance vs. distensibility**
- C 81 — arterial vs. venous **pressure gradients**, and what they imply for resistance

### The four features of the venous system

| # | Feature | The number that anchors it |
|---|---|---|
| a | **Low pressure** | < 15 mmHg; PVP → CVP gradient often **< 10 mmHg** |
| b | **High capacity** | Veins hold **> 60%** of circulating blood volume (systemic side ~84% total) |
| c | **High compliance** | Venous compliance **~20–30× arterial** at low pressure |
| d | **Low resistance** | R<sub>v</sub> < R<sub>c</sub> < R<sub>a</sub> — the venous segment drops only ~12 mmHg |

#### a. Low pressure (< 15 mmHg)

Along the pressure profile of the circuit, pressure falls from ~95 mmHg mean in the aorta to a **peripheral
venous pressure (PVP)** in the venules/veins and a **central venous pressure (CVP ≈ 3 mmHg)** at the vena
cava and right atrium.

> [!note] Two distinct venous pressures
> **PVP** is the upstream (peripheral) venous pressure; **CVP** is the downstream pressure at the right
> atrium (≈ RAP). The slide's own caption: *"Average PVP and CVP gradient is often less than 10."* This
> small gradient is the entire driving pressure for venous flow — which is only possible because venous
> resistance is so low (feature d).

#### b. High capacity — the capacitance vessels

The blood-volume table (slide 4, ≈ 5000 mL total ≈ 7% of body weight):

| Compartment | Volume (mL) | % |
|---|---|---|
| Aorta + large arteries | 300 | 6 |
| Small arteries | 400 | 8 |
| Capillaries | 300 | 6 |
| **Small veins** | **2300** | **46** |
| **Large veins** | **900** | **18** |
| *Systemic total* | *4200* | *84* |
| Pulmonary | 440 | 8.8 |
| Heart (end-diastole) | 360 | 7.2 |

**Systemic veins hold > 60%** of circulating blood volume (46 + 18). This is why the veins are the body's
**blood reservoir**, and why venoconstriction can mobilise a large volume back toward the heart.

#### c. High compliance — and it comes from geometry first, wall second

[[Vascular Compliance|Compliance]] is $C = \Delta V / \Delta P$. At the low-pressure range, going from
**ΔP: 0 → 10 mmHg produces ΔV > 200%** in a vein — versus a small change in an artery.

The mechanism, which the lecturer stresses, is **geometric**:

- At low transmural pressure a vein sits **partially collapsed, with an ellipsoidal (irregular) cross-section**.
- Raising transmural pressure first **rounds the cross-section — increasing cross-sectional area without
  changing the perimeter**, so the wall is *not yet stretched*. Large volume is accommodated for little
  pressure → **very high apparent compliance**.
- Once the vessel is **fully rounded**, further volume must **stretch the wall**. Because veins have **little
  elastic tissue**, compliance then **falls off rapidly** at high (non-physiological) pressures.

> [!important] Compliance vs. distensibility (objective C 80)
> **Compliance** is the *absolute* volume change per pressure change, $C = \Delta V/\Delta P$.
> **Distensibility** normalises that to the starting volume — the *fractional* change,
> $\dfrac{\Delta V / V_0}{\Delta P}$. Two vessels can have the same distensibility but very different
> compliance if they start at different volumes. See [[Vascular Compliance]].

#### d. Low resistance

Because flow is the same across every series segment (**CO = VR**, F constant), each segment's resistance
is proportional to the pressure it drops:

$$F = \frac{95-35}{R_a} = \frac{35-15}{R_c} = \frac{15-3}{R_v} \;\Rightarrow\; F=\frac{60}{R_a}=\frac{20}{R_c}=\frac{12}{R_v}$$

$$\boxed{R_a > R_c > R_v}$$

The venous segment drops only ~12 mmHg for the same flow, so **venous resistance is the smallest of the
three** — the practical meaning of "low resistance."

### The venous-return framework this sets up

Driving pressure for venous flow is the gradient between **PVP and RAP**, over venous resistance R<sub>v</sub>:

$$VR = \frac{PVP - RAP}{R_v}$$

But PVP is hard to measure across every organ, so physiology reframes VR using the **mean systemic filling
pressure (MSFP)** and the **resistance to venous return (RVR)**:

$$\boxed{VR = \frac{MSFP - RAP}{RVR}}$$

- **[[Mean Circulatory Pressure|MSFP]]** — the pressure everywhere in the systemic circulation once flow is
  stopped by clamping the great vessels; **normally ~7 mmHg**. It reflects **systemic blood volume ÷ systemic
  vascular compliance**.
- **[[Resistance to Venous Return|RVR]]** — the effective resistance in the VR equation; dominated by
  (low, stable) venous resistance.

![[CV Function Curve Exercise or Upward-Shift.webp]]
*Transfusion/venoconstriction raises MSFP, shifting the venous return curve upward in parallel.*

#### Reading it off the vascular function curve

On the [[Vascular Function Curve|venous return curve]], VR is plotted against RAP:

- When **RAP rises to equal MSFP**, the gradient vanishes and **VR → 0** (x-intercept = MSFP ≈ 7 mmHg).
- Lowering RAP below MSFP **increases** VR.
- Raising MSFP (transfusion/venoconstriction) **shifts the whole curve upward** in a **parallel** fashion.

The lecturer's calculation proves RVR is nearly constant. Dropping a vertical at RAP = 0 through two curves
(MSFP = 7 and MSFP = 14):

$$RVR_{(MSFP=7)} = \frac{7-0}{5} = 1.4 \qquad RVR_{(MSFP=14)} = \frac{14-0}{10} = 1.4$$

Because RVR is the same in both, **the pressure gradient (MSFP − RAP), not RVR, is the primary determinant
of VR** — the organising idea of Part 2.

### Discrepancies between sources

- **Venous capacity numbers differ between handout and transcript.** The lecture notes give baseline venous
  capacity **2400 mL → 1800 mL (sympathetic stimulation) / 2800 mL (inhibition)** ("25% decrease, 16%
  increase"); the slide/transcript work from **2600 → 2000 / 3000 mL**. The *conclusion is identical*
  (venoconstriction lowers venous compliance and raises MSFP); only the worked numbers differ. Detailed in
  [[Cardiovascular/Lecture/C8 Venous System - Detailed Notes|Part 2]].
- **CVP is drawn as 3 mmHg** on the pressure-profile slide, while MSFP ≈ 7 mmHg — consistent, but note the
  pressure profile's CVP (3) and the VR-curve's RAP intercept (MSFP = 7) are different quantities, not the
  same point.

### First Aid cross-reference

> Page pointers only — the body above is lecture-sourced.

- **Preload / cardiac output variables** — p. 289
- **Starling curves** (preload → SV) — p. 290
- **Cardiac and vascular function curves** (the operating point where the cardiac and venous-return curves
  cross; MSFP as the x-intercept of the vascular function curve) — **p. 291**

### Related

- Module: [[Cardiovascular/Lecture/C8 Venous System - Detailed Notes|Venous System MOC]]
- Next: [[Cardiovascular/Lecture/C8 Venous System - Detailed Notes|C8-2 - Venous System - Physiological Factors Regulating Venous Return]]
- Concepts: [[Venous System]] · [[Venous Return]] · [[Mean Circulatory Pressure]] ·
  [[Resistance to Venous Return]] · [[Peripheral Venous Pressure]] · [[Central Venous Pressure]] ·
  [[Vascular Compliance]] · [[Vascular Function Curve]] · [[Total Peripheral Resistance]] · [[Preload]]

`C8 - Venous System (slides).pdf`

---

## Venous System: Physiological Factors Regulating Venous Return

> [!info] About this note
> Part 2 of two. Continues from [[Cardiovascular/Lecture/C8 Venous System - Detailed Notes|Part 1]], which
> established the four features of veins and the equation $VR = (MSFP - RAP)/RVR$. This note works through
> **what physiologically changes VR** (slides 9–15) and closes with the **jugular venous pressure** coda —
> which **Dr. Sun explicitly excludes from his exam.**

Everything here comes back to **two equations**, which the lecturer says to memorise together:

$$1)\;\; MSFP = \frac{\text{systemic blood volume (mainly CBV)}}{\text{systemic vascular compliance (mainly venous compliance)}} \qquad 2)\;\; VR = \frac{MSFP - RAP}{RVR}$$

Because RVR is low and nearly constant (Part 1), a factor changes VR almost entirely through the **pressure
gradient (MSFP − RAP)** — either by moving **MSFP** (via blood volume or venous compliance) or by moving
**RAP**.

### Objectives covered here

- C 82 — preload (volume & pressure components of VR) and its influence on CO and arterial pressure
- C 83 — the importance of **CVP** and **PVP**
- C 84 — the **physical** factors influencing VR and CO
- C 85 — the **physiological** factors influencing VR

### a. Circulating blood volume (CBV)

CBV sits in the *numerator* of the MSFP equation (systemic veins hold ~84% of systemic volume), so it moves
MSFP directly:

$$\uparrow CBV \rightarrow \uparrow MSFP \;(\uparrow \text{driving force}) \rightarrow \uparrow VR \qquad \downarrow CBV \rightarrow \downarrow MSFP \rightarrow \downarrow VR$$

| Raises CBV | Lowers CBV |
|---|---|
| Saline / fluid infusion, transfusion | Hemorrhage, dehydration, **prolonged sweating** |
| Angiotensin II → ↑ADH + aldosterone → renal Na⁺/H₂O retention | Diuretics; **severe burns** (↑capillary permeability + evaporative loss) |

### b. Venomotor effects (venoconstriction / venodilation)

Venomotor tone sits in the *denominator* (systemic vascular compliance is **mainly venous** compliance), and
because veins are ~20–40× more compliant than arteries, **sympathetic activity acts far more strongly on the
venous compliance curve** than the arterial one.

$$\uparrow SNA \rightarrow \text{venoconstriction} \rightarrow \downarrow \text{venous compliance} \rightarrow \uparrow MSFP \rightarrow \uparrow VR$$
$$\downarrow SNA \rightarrow \text{venodilation} \rightarrow \uparrow \text{venous compliance} \rightarrow \downarrow MSFP \rightarrow \downarrow VR$$

**Vasoconstriction/dilation (arteriolar) has far less effect on MSFP** than venomotor tone does — that is the
point of putting venous compliance in the denominator.

> [!note] An equivalent "capacity" way to see it
> Venoconstriction → **↓ venous capacity** → less blood parked in the veins → **more blood back to the heart**
> → ↑VR. Venodilation does the reverse. See [[Venoconstriction and Venodilation]].

> [!warning] Handout and slide use different worked numbers
> At transmural pressure ~10 mmHg, the **lecture notes** give venous capacity **2400 → 1800 mL**
> (sympathetic stimulation) and **→ 2800 mL** (inhibition); the **slide/transcript** use **2600 → 2000 /
> 3000 mL**. Same conclusion, different arithmetic — the lecturer tells you to make the calculation yourself
> from the figure you are given.

### c. Other factors

#### 1) Alterations in cardiac activity (act through RAP)

In the steady state **CO = VR**, so anything that changes cardiac emptying changes RAP and therefore the
gradient:

- **↑ Heart rate** (SV constant) → ↑CO → ↑VR to match.
- **↑ Inotropy** (e.g. exercise) → **↓ RVESV** → better RV emptying → lower RV diastolic and right-atrial
  pressure → **↓RAP → ↑(MSFP − RAP) → ↑VR**. (Shown on a PV-loop with EDV/preload held constant — the
  ESV moves left, SV rises. See [[Ventricular Volumes and Reserves]].)
- **Right heart failure** → RV cannot empty → **↑RVESV → ↑RVEDV → ↑RVDP → ↑RAP** → gradient falls → **↓VR**.

![[PV Loop Normal.webp]]
*EDV, ESV and the reserves read directly off the normal pressure-volume loop.*

#### 2) Postural effect (hydrostatic pressure and venous pooling)

Reference level is the **phlebostatic axis** (4th intercostal space, mid-axillary line — the "0" pressure
point). Moving **recumbent → upright**:

$$\text{gravity} + \text{high \%CBV \& high venous compliance} \rightarrow \text{pooling in lower-extremity veins} \rightarrow \downarrow VR$$

Because veins are highly compliant and hold most of the blood, the **sudden rise in transmural (hydrostatic)
pressure on standing** pulls blood into the leg veins; the transient fall in VR (and preload, and initially
CO) is what the baroreflex must correct. This is also the setup for **capillary filtration** changes with
posture (from the C6/C7 lectures).

#### 3) Skeletal muscle pump (venous pump)

Rhythmic contraction of leg muscles, working with **one-way venous valves**, drives blood toward the heart:

- **Contraction** → compresses veins (**upstream/proximal valve opens, downstream valve closes**) →
  **facilitates VR**; also raises interstitial pressure → **facilitates lymph flow (↓edema)**.
- **Relaxation** → venous pressure (≈ PVP) falls → **↓ venous-end capillary pressure** → two consequences:
  **↑ capillary driving pressure → ↑ perfusion/recruitment**, and **↓ venous-end NFP → ↑ absorption
  (↓edema)**; the distal valve opens so the segment refills from below.

See [[Skeletal Muscle Pump]]. This is why venous return climbs steeply in exercise even before other
changes.

#### 4) Abdominal–thoracic pump (respiratory pump)

**Inspiration** expands the thoracic cavity → **↓ intrathoracic pressure → ↓ CVP (RAP)** → larger gradient →
**↑VR** (superior vena cava flow rises, e.g. **5.2 → 11 mL/sec** on Fig 19.15). Expiration reverses it.
You can read the phase off the RAP/JVP tracing: **RAP falls during inspiration**. See
[[Respiratory Effects on Venous Return]].

#### 5) Changes in TPR (act through PVP)

Arteriolar tone sets how much pressure survives to the venous side (**PVP**), which is the local driving
pressure for VR:

$$\text{Vasoconstriction} \rightarrow \downarrow PVP \rightarrow \downarrow VR \qquad \text{Vasodilation} \rightarrow \uparrow PVP \rightarrow \uparrow VR$$

- **Vasoconstriction** also **↓ precapillary/capillary BP → ↓ filtration**, and **↑ afterload → ↓CO**.
- **Vasodilation** does the reverse — **↑ capillary BP → ↑ filtration**, and **↓ afterload → ↑CO**.

> [!important] The two-curve summary (Guyton plot)
> **↑TPR shifts BOTH curves down.** Arteriolar constriction (i) **↑afterload → ↓CO → the cardiac function
> curve falls**, and (ii) **↓PVP → the venous return curve rotates counterclockwise/down**. The new
> equilibrium sits at **lower CO and lower VR**. The exam trap is to think only about afterload — you must
> also account for the fall in PVP-driven venous return. See [[Guyton Plot]].

![[CV Function Curve Increased Contractility.webp]]
*Increased contractility shifts the cardiac function curve, moving the intersection with the venous return curve.*

### Jugular venous pressure (JVP) — background only

- The **external jugular vein** is superficial; its distension is easy to see.
- The **internal jugular vein** lies over the right atrium, and the internal jugular venous pulse is the
  **gold-standard non-invasive bedside estimate of RAP**.

![[Tricupsid Regurgitation JVP Waveform.webp]]
*Tricuspid regurgitation — a giant fused CV wave.*

> [!note] Explicitly off-exam
> *"JVP is not required for my part of physiology CV exam!"* — and slide 2 lists the JVP section greyed out.
> Kept here for completeness and linked to the cardiac-cycle treatment in [[Jugular Venous Pulse]].

### First Aid cross-reference

> Page pointers only — the body above is lecture-sourced.

- **Cardiac output variables / preload / afterload** — p. 289
- **Starling curves** (preload → SV, the mechanism behind ↑VR → ↑CO) — p. 290
- **Cardiac and vascular function curves** (the operating point; how ↑TPR shifts both curves) — **p. 291**
- **Capillary fluid exchange & edema** (the muscle-pump and TPR filtration asides) — p. 301
- **Jugular venous pulse** — treated with the cardiac cycle; see [[Jugular Venous Pulse]] (off Dr. Sun's exam)

### Related

- Module: [[Cardiovascular/Lecture/C8 Venous System - Detailed Notes|Venous System MOC]]
- Previous: [[Cardiovascular/Lecture/C8 Venous System - Detailed Notes|C8-1 - Venous System - Features of the Venous System]]
- Practice: Venous System Practice Questions
- Concepts: [[Venous Return]] · [[Mean Circulatory Pressure]] · [[Peripheral Venous Pressure]] ·
  [[Central Venous Pressure]] · [[Venoconstriction and Venodilation]] · [[Vascular Compliance]] ·
  [[Skeletal Muscle Pump]] · [[Respiratory Effects on Venous Return]] · [[Total Peripheral Resistance]] ·
  [[Guyton Plot]] · [[Vascular Function Curve]] · [[Preload]] · [[Ventricular Volumes and Reserves]]

![[Estimating CVP.webp]]
*Bedside CVP estimation from the JVP.*

![[CV Function Curve Decreasing Venous Return.webp]]
*A downward shift of the venous return curve — decreased venous return.*

![[CV Function Curve Exercise or Upward-Shift.webp]]
*Transfusion/venoconstriction raises MSFP, shifting the venous return curve upward in parallel.*

![[PV Loop Increased Preload.webp]]
*Increased preload widens the loop (↑EDV, ↑SV)*

`C8 - Venous System (slides).pdf`

---

## Navigation

- [[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] · [[Cardiovascular/Lecture/Cardiovascular - Lecture Index|Cardiovascular - Lecture Index]] · [[Cardiovascular/Study Material/Study Guide/Cardiovascular - Lectures in One Minute|Lectures in One Minute]] · [[Cardiovascular/Study Material/Study Guide/Cardiovascular - Comprehensive Study Guide|Comprehensive Study Guide]]
