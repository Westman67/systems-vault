---
title: C5 Hemodynamics - Detailed Notes
lecture_id: C5
module: Cardiovascular
system: Cardiovascular
exam_unit: Unit 1 - Physiology and Foundations
lecturer: Dong Sun, MD, PhD (Professor of Physiology, BSB629, 914-594-4402, dong_sun@nymc.edu)
type: detailed-lecture-note
status: complete
source_manifest: Cardiovascular/Other/Production/C5 - Hemodynamics/lecture-manifest.json
cssclasses:
- study-guide
---

# C5 — Hemodynamics

> [!summary] Lecture in one minute
> Blood flows down pressure gradients (`Q = ΔP/R`) across series and parallel circuits where arteriolar radius⁴ dominates Poiseuille resistance, continuity (`v = Q/A`) slows velocity in capillaries, Reynolds number predicts turbulence, and large-artery compliance converts pulsatile ejection into continuous flow.

## C5-1 — General Information and Flow / Velocity

> [!info] About this note
> Part 1 of four. Synthesised from **slides 1–7** of the *Hemodynamics* deck, pp. 1–12 of the matching
> **Lecture Notes**, and the **spoken-lecture transcript**, all by **Dong Sun, MD, PhD**. Assigned reading:
> **Berne & Levy Physiology (7th Edition), Chapters 15, 17, 18.**

> [!note] Where C5 sits in the course
> **Hemodynamics is section 5**, taught by Dr. Sun **before** the microcirculation and lymphatic lectures
> (C6, C7) that build on it. It supplies the physical foundation — Ohm's law, Poiseuille, pressure forms —
> that C4 (Rota) and C6 both lean on. The transcript opens: *"You have seen this figure yesterday in Dr.
> Rota's lecture… I'm going to use this concept in the following discussions."*

### Lecture objectives (Lecture notes, pp. 1–2)

Fifteen APS objectives (**C 1–C 15**), covering: the pressure–flow–resistance relationship (bulk-flow
law); series vs. parallel resistance; **Poiseuille's law** and the components of resistance; the effect of
**hematocrit on viscosity**; **flow vs. velocity**; **laminar vs. turbulent flow and Reynolds number**;
**intravascular vs. transmural pressure**; **vascular compliance and pulse pressure**; the **total fluid
energy** of blood and **postural** pressure changes; vessel types; the **series/parallel organisation** of
the circulation; **SP / DP / PP / MAP**; **blood-pressure measurement**; and the pressure/velocity/area/
volume **profiles** across the vascular tree. This part covers the general-information objectives (C 5, C 11,
C 12, C 15).

### Lecture topics (slide 2)

1. **General information** — CO = VR, properties of blood vessels, blood distribution, flow and velocity *(this note)*
2. **Interrelationship of flow, pressure and resistance** → [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-2 - Hemodynamics - Ohms Law, Blood Flow and Blood Pressure]]
3. **Series and parallel arrangement** → [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-3 - Hemodynamics - Flow Resistance and Vessel Arrangement]]
4. **Compliance and pulse pressure** → [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-4 - Hemodynamics - Compliance and Pulse Pressure]]

---

### 1. The cardiovascular system (slide 3)

**Two circulations in series**, linked by the heart chambers:

- **Systemic:** left heart → body → right heart
- **Pulmonary:** right heart → lungs → left heart

Each has a **series arrangement** (arteries → capillaries → veins) and **parallel branching within organs**
(kidney, brain, liver each get their own arterial branch with independent flow control).

**Pressure gradient sets flow direction:** aorta → artery → arteriole → capillary → venule → vein → vena cava.

**Gas content:**

| | Arteries | Venous vessels |
|---|---|---|
| **PO₂** | **100 mmHg** | **40 mmHg** |
| **PCO₂** | **40 mmHg** | **46 mmHg** |

#### The organising concept: CO = VR (and its extension)

> [!important] The single idea that recurs through the whole lecture
> In the **steady state**:
> - **CO = VR** (cardiac output = venous return)
> - **CO_LV = CO_RV** (the two ventricles match)
> - **BF_sys = BF_pul** (systemic and pulmonary blood flow are equal)
> - ***"Blood flow is the same across all cross-sectional areas of the cardiovascular system."***
>
> That last clause is the workhorse. **The total flow through the aorta = through all systemic arteries =
> through all capillaries = CO.** Almost every "why" question in this lecture is answered by holding **F
> constant** and reasoning about pressure or velocity. See [[Cardiac Output]].

![[Cardiac Output.webp]]
*Determinants of cardiac output*

*"The heart cannot pump more than it receives, nor can blood accumulate in the periphery indefinitely"* —
maintained by the **[[Frank-Starling Law of the Heart|Frank-Starling mechanism]]**, vascular tone, and
right–left coordination. The lecturer defers the details: *"please refer to Dr. Rota's lectures"* (C4).

---

### 2. Properties of blood vessels (slide, notes p. 6)

*Figure 15.2 — internal diameter, wall thickness, and wall composition across vessel types.*

> [!important] Two structural facts that drive two functions
> - **The aorta and large arteries have the highest proportion of elastic tissue** → **distensibility →
>   [[Vascular Compliance|arterial compliance]] → buffers pulse pressure** (developed in
>   [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-4 - Hemodynamics - Compliance and Pulse Pressure]]).
> - **Terminal arterioles have the highest percentage of smooth muscle** → **contraction/relaxation
>   controls diameter → [[Total Peripheral Resistance|vascular resistance]] and flow distribution**
>   (developed in [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-3 - Hemodynamics - Flow Resistance and Vessel Arrangement]]).
>
> **Elastic recoil is an arterial job; resistance control is an arteriolar job.** The whole lecture hangs
> off that division of labour.

---

### 3. Volume distribution (slides 4–5)

#### As a percent of circulating blood volume (slide 4)

> [!important] Circulating blood volume ≈ 7% of body weight
> For a **70 kg** person: **70,000 g × 7% × 1 g/mL ≈ 5,000 mL = 5 L.**
>
> **Worked examples the lecturer drills:**
> - **50 kg** → 50,000 × 7% = **3.5 L**
> - **100 kg** → **7 L** *(practice bank Q2)*
>
> *"It is important to understand the calculation method."*

| Compartment | % of CBV |
|---|---|
| **Systemic circulation** | **84%** |
| — aorta + large arteries | 6% |
| — small arteries + arterioles | 8% |
| — capillaries | 6% |
| — **small + large veins** | **46 + 18 = ~65%** |
| **Pulmonary circulation** | **8.8%** (arteries 2.6, capillaries 2.2, veins 4.0) |
| **Heart (end-diastole)** | **7.2%** |

> [!danger] The venous 65% is the highest-yield number here
> **Venous vessels hold ~65% of the circulating blood volume** — the venous system is the body's
> **reservoir**. *"That is a big volume; must have some physiological significance behind it."*
>
> **[[Venoconstriction and Venodilation|Venoconstriction]] decreases venous capacity → ↑VR → ↑preload →
> ↑SV → ↑CO** (Frank-Starling). *"The physiological effect of venoconstriction on VR is like an increase in
> circulating blood volume."* See [[Blood Volume Distribution]].
>
> **The clinical corollary the lecturer stresses (transcript):** in **CHF**, controlling CBV is central —
> *"if you give IV to a 50-kg vs a 100-kg patient, the injection speed to the 50-kg has to be much slower,"*
> because ↑CBV → ↑VR → ↑preload → ↑SV → ↑CO → **↑myocardial O₂ consumption**, which a failing heart cannot
> afford.

#### As a percent of cardiac output (slide 5)

> [!important] The round numbers (notes p. 11), easy to recall at the bedside
> | Organ | % CO at rest |
> |---|---|
> | **Splanchnic (gut)** | **25%** |
> | **Kidneys** | **25%** |
> | **Cerebral + coronary** | **20%** (brain 15%, heart 5%) |
> | **Skeletal muscle** | **20%** (at rest) |
> | **Skin** | **5%** |
> | **Others** | **5%** |
>
> Two vital organs (brain + heart) = **20%**; add muscle → 40%; add gut + kidneys → 90%; skin 5%; others 5%.

> [!danger] The lungs receive 100% of CO — always
> **Q: Which organ receives the greatest fraction of CO at rest? During exercise?**
> **A (both): the pulmonary circulation / lungs — 100%.**
>
> *"No matter how you increase cardiac output, the lungs still receive 100%."* At rest CO ≈ 5 L/min, all
> 5 through the lungs. In exercise CO → ~20 L/min (skeletal muscle 1 → 16 L/min, its share rising from ~20%
> to ~80%), and **the lungs still get the whole 20 L/min.** This is **CO = VR** again — the systemic organs
> divide the *systemic* output, but the entire output returns through the lungs.
>
> Practice-bank Q for "greatest fraction at rest AND during exercise" → **pulmonary circulation.**

---

### 4. Flow, velocity and cross-sectional area (slides 6–7)

![[hemo-flow-velocity.webp]]
*Velocity is inversely related to total cross-sectional area (F = v·A) — slowest in the capillaries.*

> [!abstract] Two different quantities
> **Flow (F or Q):** volume per unit time (mL/s, L/min).
> **Velocity (v):** distance per unit time (cm/s).
> **They are not the same thing** — and confusing them is the trap this section exists to prevent.

$$\boxed{F = v \cdot A} \qquad v = \frac{F}{A} \qquad A = \frac{F}{v}$$

Given any two, calculate the third. See [[Blood Flow Velocity and Cross-Sectional Area]].

#### Reading the profile (slide 7)

The classic figure — cross-sectional area (top) and velocity (bottom) across aorta → arteries → arterioles
→ capillaries → venules → veins → vena cava:

| | Cross-sectional area | Velocity |
|---|---|---|
| **Aorta** | **Smallest** | **Highest** |
| **Capillaries** | **Largest (aggregate)** | **Lowest** |

> [!important] Velocity and area are INVERSELY related — but only because flow is constant
> **Q: Is there a correlation between velocity and cross-sectional area? → Yes. What kind? → Inverse.
> What is the primary condition for that correlation? → Flow is the same in all segments (CO = VR).**
>
> The capillaries' low velocity is not incidental — it is **essential for exchange** (time for diffusion),
> and it follows directly from their enormous aggregate area at constant flow.
>
> **The everyday consequence:** *"partial constriction of an artery causes an increase in blood velocity"*
> — narrow the tube (↓A) at constant F and v must rise. That is the basis of the aortic-stenosis jet, and
> of the Bernoulli pressure drop developed in
> [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-2]].

**Two non-correlations the notes flag (slide, p. 10):**
- **Pressure vs. velocity? → No correlation.**
- **Pressure vs. cross-sectional area? → No correlation.**

*(Pressure is set by resistance and flow — a separate story, taken up in C5-2. The aggregate flow is
constant at ~**5 L/min** (≈ 83 mL/s) throughout.)*

---

> [!info] Cardio Pictures supplement
> Visual reinforcement for this section; professor slides and lecture wording above remain first-line.

![[Blood flow velocity vs cross sectional area.webp|900]]
*Supplemental Cardio Pictures — Inverse relationship between total cross-sectional area and blood-flow velocity.*

### Key numbers

| Quantity | Value | Source |
|---|---|---|
| **PO₂ arterial / venous** | **100 / 40 mmHg** | Slide 3 |
| **PCO₂ arterial / venous** | **40 / 46 mmHg** | Slide 3 |
| **Circulating blood volume** | **~7% of body weight** (70 kg → **5 L**) | Slide 4 |
| **Venous share of CBV** | **~65%** | Slide 4 |
| Systemic / pulmonary / heart share of CBV | **84% / 8.8% / 7.2%** | Slide 4 |
| %CO: gut / kidney / brain / heart / muscle / skin | **25 / 25 / 15 / 5 / 20 / 5** | Slide 5 |
| **%CO to lungs** | **100% (always)** | Slide 5 |
| Exercise: CO / muscle flow | **5 → 20 L/min** / **1 → 16 L/min** | Notes p. 8 |
| **F = v · A** | | Slide 6 |
| Aggregate flow, all segments | **~5 L/min (≈ 83 mL/s)** | Notes p. 10 |

---

### Key points

- **CO = VR, and flow is the same through every cross-section of the circulation.** This one fact answers
  most of the lecture's "why" questions.
- **The two ventricles have equal output; systemic and pulmonary flow are equal.**
- **PO₂ 100 → 40; PCO₂ 40 → 46** across the systemic capillaries.
- **CBV ≈ 7% of body weight** (70 kg → 5 L), and **~65% sits in the veins** — the reservoir.
- **The lungs receive 100% of CO under all conditions**; systemic organs divide only the systemic output.
- **Aorta: smallest area, fastest. Capillaries: largest aggregate area, slowest** — inverse, *because flow
  is constant*. Slow capillary flow is what makes exchange possible.
- **Elastic recoil is arterial; resistance control is arteriolar.**

---

### First Aid cross-reference

> [!note] Page pointers only — *First Aid for the USMLE Step 1* (2023), Section III, Cardiovascular.
>
> | First Aid topic | Page |
> |---|---|
> | Cardiac output equations (CO = SV × HR) | **290** |
> | **Resistance, pressure, flow** | **291** |
>
> ### What First Aid actually says — p. 291
>
> *Summarised from the source, not quoted.* First Aid states this note's two profile facts in one line:
> ***"Capillaries have the highest total cross-sectional area and the lowest flow velocity"*** — the same
> inverse relationship, for the same reason (constant flow). It also gives **"veins provide most of blood
> storage capacity"** (this note's 65%) and **"arterioles account for most of TPR"** (developed in C5-3).
>
> **Topics with no direct First Aid Cardiovascular entry:** the **CBV = 7% body-weight** calculation, the
> **detailed %CO distribution table**, the **PO₂/PCO₂ values**, and **F = v·A** as an equation.
> **Follow the lecture for these.**

---

### Sources

#### Slides (Part 1, slides 1–7)
`C5 - Hemodynamics (slides).pdf`

#### Spoken lecture transcript
`C5 - Hemodynamics (transcript).pdf`

#### Lecture notes
`Hemodynamics - Lecture Notes (Sun).pdf`

> [!note] Why the deck is not split by part
> The 35 slides are **one per page**, but the notes cross-reference slide numbers throughout, so the
> **whole deck is embedded in all four notes** with the relevant slide range named at the top.

### Related

- Module index: [[Cardiovascular/Study Material/Topics/Completed/Cardiovascular - Physiology - Completed|Hemodynamics MOC]]
- **Next:** [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-2 - Hemodynamics - Ohms Law, Blood Flow and Blood Pressure]]
- Study guide: [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|Hemodynamics Lecture Notes and Study Guide]]
- Practice: Hemodynamics Practice Questions
- Builds on: [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-1 - Cardiac Output and Venous Return - Basic Concepts and Measurements]] (CO = VR)
- Feeds: [[Cardiovascular/Lecture/C6 Microcirculation and Local Flow Control - Detailed Notes|Microcirculation MOC]] and [[Cardiovascular/Lecture/C7 Lymphatics and Edema - Detailed Notes|Lymphatic System MOC]] — both cite "the hemodynamics lecture" for
  Poiseuille and the pressure gradient
- **New concepts:** [[Blood Volume Distribution]] · [[Blood Flow Velocity and Cross-Sectional Area]]
- **Carried forward:** [[Cardiac Output]] · [[Venous Return]] · [[Frank-Starling Law of the Heart]] ·
  [[Venoconstriction and Venodilation]] · [[Vascular Compliance]] · [[Total Peripheral Resistance]] ·
  [[Arterioles and Arteriolar Tone]]

---
*Content drawn only from the supplied C5 lecture materials. First Aid entries are page pointers only,
except where a clearly-labelled summary block says otherwise.*

---

## C5-2 — Ohm's Law, Blood Flow and Blood Pressure

> [!info] About this note
> Part 2 of four. Synthesised from **slides 8–21** of the *Hemodynamics* deck, pp. 13–25 of the matching
> **Lecture Notes**, and the **spoken-lecture transcript**, all by **Dong Sun, MD, PhD**.

### Section structure (slide 8)

**2. Interrelationship of flow, pressure and resistance:** 1) Ohm's law · 2) Blood flow (laminar/turbulent)
· 3) Blood pressure · 4) Flow resistance *(→ [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-3 - Hemodynamics - Flow Resistance and Vessel Arrangement]])*

---

### 1. Ohm's law of hydrodynamics (slides 9–10)

$$\text{Electrical: } I = \frac{V}{R} \qquad\qquad
\text{Hydrodynamic (bulk-flow law): } \boxed{F(Q) = \frac{\Delta P}{R}}$$

*"If ΔP is 0, there is no flow. Only in the presence of a pressure gradient can we generate a flow."*
**ΔP also sets the flow direction.** See [[Ohms Law and Driving Force]].

> [!important] Pressure and flow are measured; resistance is calculated
> *"Pressure and flow can be measured; the resistance is the value that needs to be calculated."* You never
> measure resistance directly — you rearrange **R = ΔP / F**. Objective **C 1** is being able to compute any
> one of the three from the other two.

#### Applied to the systemic circulation (slide 10)

$$F = CO = HR \cdot SV \qquad \Delta P = MABP - CVP \qquad R = TPR$$

$$CO = \frac{MABP - CVP}{TPR} \;\Longrightarrow\; MABP - CVP = CO \cdot TPR$$

> [!important] The equation to memorise — and where it comes from
> Because **CVP is low (~2–6 mmHg) compared with MABP (~90–100 mmHg)**, CVP is often neglected:
> $$\boxed{MABP = CO \cdot TPR = HR \cdot SV \cdot TPR}$$
>
> *"This equation is very important for your future clinical practice. You need to understand it, and where
> it comes from."* **MABP rises with ↑HR, ↑SV, or ↑TPR** — the three antihypertensive targets. See
> [[Mean Arterial Pressure]].

![[Blood Pressure.webp]]
*The arterial pressure waveform and its components*

> [!warning] The CVP-neglect approximation breaks down in disease
> *"In right heart failure or volume overload, CVP may rise to **10–20 mmHg** or more."* Then the true
> driving pressure **MABP − CVP** falls even if MABP is unchanged, and estimating perfusion from
> **MABP = HR·SV·TPR** alone **overestimates** it. **For a critically-ill patient, use both arterial and
> venous pressures.**

> [!danger] The pulmonary version has a *high* venous term you cannot neglect
> $$MPAP - LAP = CO \cdot PVR$$
> **MPAP ~9–15 mmHg; LAP ~6–12 mmHg** (higher than RAP). Because **LAP is relatively high and variable**,
> the pulmonary driving pressure is **far more sensitive to LAP** than the systemic circuit is to CVP.
>
> *"In left heart failure or mitral stenosis, elevated LAP reduces the pressure gradient for pulmonary flow
> → pulmonary venous congestion and edema, even when MPAP is modest."* This is the C7 pulmonary-edema
> mechanism, seen from the resistance equation. See [[Pulmonary Edema]] and [[Total Peripheral Resistance]].

---

### 2. Blood flow: laminar and turbulent (slides 11–13)

![[hemo-turbulent-reynolds.webp]]
*Laminar vs. turbulent flow and the Reynolds number (↑velocity, ↑diameter, ↓viscosity favour turbulence).*

#### Laminar (streamline) flow

**All particles flow in the same direction, in parallel layers**, giving a **parabolic velocity profile**:
**maximal velocity on the central axis, zero at the wall.** See [[Laminar and Turbulent Flow]].

> [!important] Two consequences the lecturer emphasises
> **1. Efficiency:** laminar flow *"needs less energy (smaller pressure gradient) to create a given flow."*
> **2. Shear stress → endothelial function.** *"Laminar flow generates shear stress; shear stress
> stimulates endothelial cells to generate nitric oxide."* — *"the part we really need to emphasise for
> medical education."*
>
> **Shear stress → eNOS → NO → endothelial health.** Impaired endothelial function underlies many
> cardiovascular diseases; **exercise increases shear stress → improves endothelial function.** This is the
> same axis as [[Flow-Induced Dilation]] in C6 — introduced here at the level of *flow pattern*.

#### Turbulent flow

**Particles constantly change direction; higher energy required.** *"Turbulent flow facilitates the
formation of atherosclerosis"* — hence plaques at **curvatures and bifurcations** (disturbed flow), and it
produces the **murmurs and bruits** of objective C 7.

#### Reynolds number (slide, notes p. 17)

Predicts the flow pattern. **Positively related to velocity, vessel diameter, and blood density; inversely
to viscosity.** **Re > 2000 → turbulence** possible even in a straight vessel. See [[Reynolds Number]].

> [!important] Where turbulence appears — and the anemia link
> The **aorta** has the **highest velocity and the largest diameter**, so it has the **highest Reynolds
> number** — yet *"even in the aorta, Re is well below 2000 under resting conditions."* Turbulence appears:
> - during **↑CO (exercise)** — higher velocity
> - with **↓viscosity (anemia)** — *"anemia promotes turbulent flow"* → flow murmurs
> - at **curvatures and bifurcations**
>
> So **most of the normal circulation is laminar**; turbulence is the exception, and a physiologic **flow
> murmur in anemia** is one of its signatures.

---

### 3. Blood pressure (slides 14–21)

![[hemo-pressure-profile.webp]]
*The systemic and peripheral pressure profile along the vascular tree.*

![[hemo-three-pressures.webp]]
*The three forms of pressure (hydrostatic/driving, transmural, and hydrostatic gravitational).*

#### a) Pressure units (notes p. 18)

> [!important] The one conversion to burn in
> $$\boxed{1\ mmHg = 1333\ dyne/cm^2}$$
> Also: **1 mmHg = 0.133 kPa = 1.36 cmH₂O = 13.6 mmH₂O = 1.28 cm blood**; **1 atm = 760 mmHg ≈ 100 kPa**.
>
> Derived from a mercury column: **1 mmHg = ρgh = 13.6 g/cm³ × 980 cm/s² × 0.1 cm = 1333 dyne/cm².**
> *"Remembering 1 mmHg = 1333 dyne/cm² helps when converting ρgh to mmHg."*

**Worked example (notes p. 18):** hydrostatic pressure at the bottom of a **100 cm blood column** (density
1.06 g/cm³): **(1.06 × 980 × 100) / 1333 ≈ 78 mmHg.** See [[Blood Pressure Measurement]].

#### b) Measurement (slides, notes p. 19)

- **Direct:** catheter + transducer → the full pressure waveform
- **Indirect:** **sphygmomanometer** — cuff occludes the brachial artery; releasing pressure, the clinician
  hears **Korotkoff sounds** — **first appearance = systolic**, **disappearance = diastolic**
- **Five BP categories** on the slide are the **American Heart Association** recommendations

#### c) SP, DP, PP, MAP (notes p. 20)

| Term | Definition |
|---|---|
| **Systolic pressure (SP)** | Highest aortic pressure during ventricular **systole** |
| **Diastolic pressure (DP)** | Lowest aortic pressure during ventricular **diastole** |
| **Pulse pressure (PP)** | **SP − DP** |
| **Mean arterial pressure (MABP)** | **DP + ⅓ PP** |

> [!important] MABP is NOT the average of SP and DP
> It is **weighted toward diastole** because the heart spends more of the cycle there:
> $$MABP = \overline{P_a} = \frac{1}{T}\int_{t_1}^{t_2} P\,dt \approx DP + \tfrac{1}{3}PP$$
>
> **Worked (notes p. 20 / practice bank): BP 120/90** → **PP = 30**, **MABP = 90 + 30/3 = 100 mmHg.**
>
> The lecturer's memory trick: *"repeat DP + ⅓PP three times — tonight before bed, tomorrow when you wake,
> and before lecture — then you'll remember it forever."*

#### d) The pressure profile (slide 17)

Pulsatile pressure appears in the **ventricles and the great arteries directly attached to them**:

| Chamber / vessel | Pressure profile (mmHg) |
|---|---|
| **Left ventricle** | **120 / 0** (rises to ~120 in systole, falls to ~0 in diastole) |
| **Aorta** | **120 / ~90** (or 12→90 on the animal trace) |
| **Right ventricle** | **25 / 0** |
| **Pulmonary artery** | **25 / 10** |

> [!tip] The catheter-advance logic — a favourite exam scenario
> Advancing a catheter tells you where the tip is from the **waveform change**:
> - Aorta **120/90** → cross aortic valve → LV: profile jumps to **120/0** (diastolic drops to zero)
> - Vena cava (CVP ≈ 0) → RA (small pulsations) → cross tricuspid → RV **25/0** → cross pulmonic → PA
>   **25/10** (diastolic *rises* off zero)
>
> **The diastolic value is the tell:** LV and RV fall toward 0; the great arteries hold a diastolic floor.

> [!important] Why is pulmonary artery pressure lower than aortic?
> **A: low pulmonary resistance.** *"Flow is the same (CO = VR); for a given flow, the pressure needed to
> drive it is proportional to resistance (Ohm's law). PA pressure is low because PVR is low."*
>
> And **why is the pressure gradient across small arteries/arterioles the greatest?** Same logic reversed:
> flow is constant, so a **large ΔP means high resistance** — **arterioles are the major component of TPR.**
> See [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-3 - Hemodynamics - Flow Resistance and Vessel Arrangement]].

#### e) Three forms of pressure (slide 18)

| Form | Axis | Definition |
|---|---|---|
| **Driving pressure** | **Axial** (along the vessel) | ΔP driving flow — e.g. **MABP − CVP** |
| **[[Transmural Pressure\|Transmural pressure (TMP)]]** | **Radial** (across the wall) | Intravascular − extravascular pressure; ≈ **intravascular** since tissue pressure ≈ 0 |
| **Hydrostatic pressure** | **Height** (vertical) | **ρgh**, from gravity; reference point = **the heart** |

See [[Transmural Pressure]] — TMP is the pressure that determines vessel distension and drives the
**[[Myogenic Response|myogenic response]]** (C6).

#### f) Wall tension and Laplace's law (slides 19–20)

$$\boxed{T = \Delta P \cdot r} \quad (\Delta P = TMP) \qquad\qquad \sigma = \frac{T}{h}$$

**Wall tension (T)** is the circumferential force the wall generates **opposing the distending TMP.**

> [!danger] The capillary-vs-vena-cava paradox — and its resolution
> | | Pressure | Radius | Wall thickness | **Wall tension** |
> |---|---|---|---|---|
> | **Capillary** | **25 mmHg** | 3 µm | 1 µm | **≈ 10 dyne/cm** |
> | **Vena cava** | **5 mmHg** | 15 mm | 1 mm | **≈ 10,000 dyne/cm** |
>
> The capillary has **5× the pressure** but a **1000× thinner wall** — which "doesn't make sense" until you
> compute **T = ΔP·r**: the vena cava's huge **radius** gives it **1000× the wall tension**, so it *needs*
> a 1000× thicker wall. Dividing by thickness, **wall stress σ ≈ 100,000 dyne/cm² for both** — *"vessel
> structure compensates for hemodynamic load."*
>
> **The lesson: a thin-walled capillary survives high pressure because its radius is tiny.** T = ΔP·r.
> See [[Law of Laplace]].

> [!important] The aneurysm question the lecturer says students get wrong (slide 20) — answer **E**
> **Abdominal aortic aneurysm: which is increased at the aneurysm site?** A. Flow · B. Velocity · C. TMP ·
> D. Driving pressure · **E. Wall tension** ✅
>
> Reasoning by **CO = VR** and **T = ΔP·r**:
> - **Flow** — unchanged (CO = VR; the dilated segment is if anything lower-resistance) ✗
> - **Velocity** — *decreased* (larger area, constant flow: v = F/A) ✗
> - **TMP / driving pressure** — unchanged (the aorta is a low-resistance conduit; no significant ΔP across
>   the dilated segment) ✗
> - **Wall tension** — **increased**, because **radius is much larger** and T = ΔP·r ✓
>
> **The increased wall tension is why aneurysms enlarge and rupture** — a positive feedback: ↑r → ↑T →
> further weakening → ↑r. **Clinical adaptations** (notes): pressure overload → concentric hypertrophy to
> normalise wall stress; dilated cardiomyopathy → ↑ both tension and stress → decompensation.

#### g) Postural effect on pressure (slide 21)

Reference point = the heart. **Arterial pressure at heart level = 95 mmHg; CVP = 2 mmHg**, in *any* posture.

| Location & posture | Driving P | Transmural P | Hydrostatic P |
|---|---|---|---|
| **Toe, recumbent** | 85 | **90** | **0** (toe level with heart) |
| **Toe, upright** | **85** (unchanged) | **185** | **95** (ρgh over 130 cm) |
| **Head, upright** | — | **53** | **−37** (above heart → negative) |

> [!important] Standing changes hydrostatic and transmural pressure — but NOT driving pressure
> Upright, **ρgh = (1 × 980 × 130)/1333 ≈ 95 mmHg** is added at the toe. **Artery TMP: 90 → 185; vein: 5 →
> 100.** But the **same 95 mmHg is added to both arterial and venous sides**, so **the driving pressure
> (artery − vein) stays at 85** — *"driving pressure by changing body position is not changing."*
>
> **This is why standing does not stop leg perfusion, but does cause venous distension, pooling, and
> ↑capillary filtration** (→ dependent edema, the C7 standing question). Above the heart, hydrostatic
> pressure is **negative** (head TMP = 90 + (−37) = 53).
>
> **Practice trap (bank Q12): which is NOT altered on standing? → the DRIVING pressure in the foot.** Both
> hydrostatic and transmural pressures change; the driving pressure does not.

---

### Key numbers

| Quantity | Value |
|---|---|
| **MABP = HR·SV·TPR** (CVP ≈ 0); **MABP = DP + ⅓ PP** | |
| **Systemic:** MABP − CVP = CO·TPR | CVP normally **2–6 mmHg**, MABP **90–100** |
| **Pulmonary:** MPAP − LAP = CO·PVR | MPAP **9–15**, LAP **6–12 mmHg** |
| **1 mmHg** | **1333 dyne/cm²** = 0.133 kPa = 1.36 cmH₂O |
| 100 cm blood column | **≈ 78 mmHg** |
| **Reynolds > 2000** | Turbulence |
| Pressure profiles: LV / aorta / RV / PA | **120/0 · 120/90 · 25/0 · 25/10** |
| BP 120/90 | PP **30**, MABP **100** |
| **T = ΔP·r**; capillary / vena cava T | **≈ 10 / ≈ 10,000 dyne/cm** |
| Wall stress σ = T/h (both) | **≈ 100,000 dyne/cm²** |
| Upright toe: hydrostatic / artery TMP / vein TMP / driving | **95 / 185 / 100 / 85 mmHg** |

---

### Key points

- **F = ΔP/R.** Resistance is always *calculated*, never measured.
- **MABP = HR·SV·TPR** (systemic, CVP ≈ 0) — the three antihypertensive targets. **But CVP matters in
  RHF/volume overload**, and **LAP matters greatly in the pulmonary circuit.**
- **Laminar flow: parabolic, efficient, shear-stress → NO.** Turbulent flow: bifurcations, exercise,
  **anemia** (↓viscosity) → murmurs. **Re > 2000.**
- **1 mmHg = 1333 dyne/cm².** **MABP = DP + ⅓PP**, not the SP/DP average.
- **Diastolic value identifies the catheter location** — great arteries hold a diastolic floor; ventricles
  fall to zero.
- **PA pressure is low because PVR is low; the arteriolar ΔP is large because arteriolar R is high** — both
  from constant flow + Ohm's law.
- **Three pressures: driving (axial), transmural (radial ≈ intravascular), hydrostatic (ρgh, ref = heart).**
- **T = ΔP·r; σ = T/h.** The vena cava needs a thick wall because its *radius* gives huge tension.
  **Aneurysm ↑ wall tension** (↑r) → the answer to that question, and the reason aneurysms rupture.
- **Standing changes hydrostatic and transmural pressure but not driving pressure** — perfusion preserved,
  pooling and edema promoted.

---

### First Aid cross-reference

> [!note] Page pointers only — *First Aid for the USMLE Step 1* (2023), Section III, Cardiovascular.
>
> | First Aid topic | Page |
> |---|---|
> | **Cardiac oxygen demand** — wall tension = pressure × radius; wall stress = Pr/2h | **289** |
> | Cardiac output equations — **MAP = CO × TPR = ⅔ DBP + ⅓ SBP** | **290** |
> | **Resistance, pressure, flow** | **291** |
> | Heart murmurs (turbulence) | **296** |
> | Hypertension | **304** |
> | **Aortic aneurysm** (abdominal) | **306** |
>
> ### What First Aid actually says
>
> *Summarised from the source, not quoted.*
>
> **p. 290** gives **MAP = CO × TPR** and **MAP ≈ ⅔ DBP + ⅓ SBP** — the same MABP the lecture derives from
> Ohm's law (its DP + ⅓PP is algebraically identical). See [[Mean Arterial Pressure]].
>
> **p. 289** gives Laplace as **wall tension = pressure × radius** and **wall stress = (pressure × radius) /
> (2 × wall thickness)** — i.e. **σ = PR/2h**. The lecture writes **σ = T/h** without the factor of 2; for a
> **thin-walled cylinder** (a blood vessel) the two agree once T = ΔP·r is substituted, and First Aid's ÷2
> is the *spherical/ventricular* correction. **For vessel wall tension use T = ΔP·r; for the ventricle use
> σ = PR/2h.** See [[Law of Laplace]].
>
> **p. 306 — abdominal aortic aneurysm:** associated with **smoking, age, male sex, atherosclerosis**;
> risk of **rupture** rises with **diameter** — the clinical face of this note's *↑radius → ↑wall tension*.
>
> **Topics with no direct First Aid Cardiovascular entry:** the **three-forms-of-pressure** scheme;
> **postural (hydrostatic) pressure** calculations; **Reynolds number** as an equation; and the
> **pressure-unit conversions**. **Follow the lecture for these.**

---

### Sources

#### Slides (Part 2, slides 8–21)
`C5 - Hemodynamics (slides).pdf`

#### Spoken lecture transcript
`C5 - Hemodynamics (transcript).pdf`

#### Lecture notes
`Hemodynamics - Lecture Notes (Sun).pdf`

### Related

- Module index: [[Cardiovascular/Study Material/Topics/Completed/Cardiovascular - Physiology - Completed|Hemodynamics MOC]]
- **Previous:** [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-1 - Hemodynamics - General Information and Flow-Velocity]]
- **Next:** [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-3 - Hemodynamics - Flow Resistance and Vessel Arrangement]]
- **New concepts:** [[Laminar and Turbulent Flow]] · [[Reynolds Number]] · [[Blood Pressure Measurement]] ·
  [[Transmural Pressure]]
- **Carried forward:** [[Ohms Law and Driving Force]] · [[Mean Arterial Pressure]] · [[Pulse Pressure]] ·
  [[Total Peripheral Resistance]] · [[Law of Laplace]] · [[Flow-Induced Dilation]] · [[Nitric Oxide]] ·
  [[Myogenic Response]] · [[Pulmonary Edema]] · [[Central Venous Pressure]] · [[Heart Murmurs]]

---
*Content drawn only from the supplied C5 lecture materials. First Aid entries are page pointers only,
except where a clearly-labelled summary block says otherwise.*

---

## C5-3 — Flow Resistance and Vessel Arrangement

> [!info] About this note
> Part 3 of four. Synthesised from **slides 22–30** of the *Hemodynamics* deck, pp. 27–36 of the matching
> **Lecture Notes**, and the **spoken-lecture transcript**, all by **Dong Sun, MD, PhD**.

Covers **section 2 part 4** (flow resistance) and **section 3** (series/parallel arrangement).

---

### 1. Resistance and conductance (slides 23–24)

$$R = \frac{\Delta P}{F} \qquad\qquad C = \frac{1}{R}$$

**Units of resistance:** mmHg/(mL/min) = **mmHg·min·mL⁻¹**. **Conductance is the reciprocal** — *"the greater
the conductance, the smaller the resistance"*; the two are used interchangeably. See
[[Total Peripheral Resistance]].

#### Systemic vs. pulmonary resistance — the 10× rule

$$TPR = \frac{MAP - RAP}{CO} = \frac{100 - 0}{5} = \mathbf{20\ mmHg\cdot min\cdot L^{-1}}$$
$$PVR = \frac{MPAP - LAP}{CO} = \frac{15 - 5}{5} = \mathbf{2\ mmHg\cdot min\cdot L^{-1}}$$

> [!important] Why pulmonary pressure is low, quantified
> **Flow is identical** (CO = VR), yet the systemic ΔP (100) is **10× the pulmonary ΔP (10)**. By Ohm's
> law, **TPR must be 10× PVR.** The low pulmonary pressure is a *consequence of low resistance*, not low
> flow — the answer to the C5-2 question, now with numbers. **Practice-bank Q13/Q14** test exactly this.

---

### 2. Poiseuille's law and the fourth-power law (slides 25–26)

![[hemo-poiseuille-viscosity.webp]]
*Poiseuille's fourth-power law and the effect of viscosity/hematocrit on resistance.*

$$\boxed{F = \frac{\pi \Delta P\, r^4}{8\eta l}} \qquad\Longrightarrow\qquad R = \frac{8\eta l}{\pi r^4}$$

*Idealised conditions: Newtonian, laminar, steady flow in a rigid, straight, uniform cylinder.*

**Resistance ∝ viscosity (η) and length (l); inversely ∝ the fourth power of radius (r⁴).** See
[[Poiseuilles Law]].

> [!important] Radius is the only variable that matters physiologically
> *"Viscosity and length remain relatively constant. The primary determinant of vascular resistance is the
> radius."* And because of **r⁴**, a small diameter change is enormously amplified:
>
> **The fourth-power law (slide 26):** at constant ΔP,
> | Diameter | Flow |
> |---|---|
> | d = 1 | 1 mL/min |
> | **d = 2** | **16 mL/min** (2⁴) |
> | d = 4 | 256 mL/min |
>
> **Double the diameter → flow ×16. Halve the radius → resistance ×16, flow ÷16.**
> *(Mathematically: R<sub>after</sub> = 8ηl/π(r/2)⁴ = 16 · R<sub>before</sub>.)*
>
> *"That is the beauty of our system — just by slightly changing arteriolar diameter you can affect all
> tissue perfusion, all TPR, afterload, and blood pressure."* See [[Arterioles and Arteriolar Tone]].

> [!danger] The capillary-resistance paradox — resolved by *parallel arrangement*
> **Q: Which single vessel has the highest resistance — aorta, arteriole, or capillary? → the capillary**
> (smallest radius).
>
> **But if capillaries have the highest individual resistance, why is the arteriolar ΔP larger than the
> capillary ΔP?** *"The total number of arterioles is only **1/1000th** of the number of capillaries. All
> capillaries are in **parallel**. Although each capillary's resistance is higher, the **combined
> resistance of all parallel capillaries is much lower** than that of the arterioles."*
>
> **A single capillary has the highest resistance; the capillary bed has low resistance** — because there
> are so many in parallel. **Arterioles are the major component of TPR.** This is the reconciliation the
> whole lecture builds toward, and it depends on §4 below.

---

### 3. Blood viscosity (slide 27)

$$R = \frac{8\eta l}{\pi r^4} \;\Rightarrow\; R \propto \eta$$

**Viscosity = internal friction of a fluid** (honey ≫ water). Blood viscosity is affected by **five
factors**: **hematocrit · fibrinogen · vessel radius · flow velocity · temperature.** See
[[Blood Viscosity]].

> [!important] Hematocrit is the dominant clinical determinant
> **Normal hematocrit ≈ 40%** (no units — a percent). On the viscosity-vs-hematocrit curve:
> - **Water ≈ 1 cP** (0.7 cP at 37 °C); **plasma** slightly higher; **normal blood ≈ 4 cP at 37 °C**
> - **↓ hematocrit 40 → 20 → viscosity 4 → 2 → resistance R → R/2** → **↑flow and ↑velocity**
> - **Anemia:** ↓viscosity → ↑velocity → **turbulent flow** (murmurs), especially at valves/curvatures
> - **Polycythemia:** ↑hematocrit → ↑viscosity → ↑resistance → **↑TPR, ↑BP**, impaired microcirculation

> [!note] Two subtler points from the transcript
> **1. Fåhraeus–Lindqvist effect.** In the microcirculation, **vessels < ~200–300 µm** show **reduced
> apparent viscosity** — *"reduce diameter reduces viscosity"* — which helps preserve capillary perfusion.
> So **blood viscosity is not a constant** in the body.
> **2. Fibrinogen vs. albumin — don't confuse the two roles.** **Fibrinogen** (a large protein, ~340 kD)
> **raises viscosity** but contributes **little to plasma oncotic pressure**; **albumin** (~65 kD) is far
> more numerous and is the **principal determinant of [[Starling Forces|oncotic pressure]]**. *"Blood
> viscosity and blood oncotic pressure are two totally different concepts."*
> **3. Temperature.** ↑T → ↓viscosity. Clinically, **therapeutic hypothermia** lowers metabolism but
> **raises viscosity** → must be balanced.

---

### 4. Series and parallel arrangement (slides 28–30)

![[hemo-series-parallel.webp]]
*Series vs. parallel resistances — organs in parallel lower total peripheral resistance.*

#### Series (slide 29)

$$R_t = R_1 + R_2 + R_3 \qquad F = \frac{P_i - P_o}{R_t} \qquad P_i - P_o = \sum \Delta P_i$$

- **Total resistance = sum of individual resistances**
- **Flow is the same** through every element (CO = VR)
- **Pressure drops after each element; the drops sum to the total gradient**
- Increasing any one element raises R<sub>t</sub> and lowers flow

See [[Series and Parallel Resistance]] for the worked examples (the notes drill several).

> [!important] The coronary example — series resistance meets flow reserve
> Coronary vessels are **in series**: large artery + arterioles + venous vessels. In coronary artery
> disease a plaque raises **R₁** (large artery). *In theory* this ↓coronary flow → ischemia. **But at rest,
> flow is preserved** up to a point, because **downstream arterioles (R₂) dilate to compensate:**
> - **~50% narrowing:** resting flow maintained (arterioles partly dilated)
> - **~70% narrowing:** arterioles **maximally dilated → flow reserve exhausted** → ischemia/angina on
>   exertion
> - **> 70–90%:** even resting flow falls → **angina at rest**
>
> This is exactly the [[Coronary Flow Reserve|coronary flow reserve]] ladder from C6-3 — here derived from
> **series resistance + the r⁴ law**. *"When R₁ increases, R₂ can be reduced because those arterioles have
> vascular tone."*

#### Parallel (slide 30)

$$\frac{1}{R_t} = \frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3} \qquad Q_t = Q_1 + Q_2 + Q_3$$

- **Total resistance < any individual branch**
- If branches are equal, flow divides equally; the **lowest-resistance branch carries the most flow**
- **Adding a parallel branch lowers R<sub>t</sub> (↑flow); removing/blocking one raises R<sub>t</sub> (↓flow)**

> [!important] Two clinical mirror-images the lecturer works
> **Pulmonary AV shunt — *adding* a low-resistance parallel path.** Blood bypasses the pulmonary
> capillaries → **↓PVR, ↑flow** → ↑venous return to the left heart → ↑LV preload, ↑CO, **↑myocardial O₂
> demand** — *while* the bypassed blood is **poorly oxygenated** (↓arterial O₂ sat). ↑demand + ↓supply →
> **myocardial ischemia → right heart failure.** *(Numeric feel from the transcript: if R₁,R₂,R₃ = 10 each
> and R₁ suddenly drops to 1, R<sub>t</sub> falls sharply — parallel effects are large.)*
>
> **Pulmonary embolism — *removing* a parallel path.** A thrombus (usually from **deep vein thrombosis**)
> lodges in a pulmonary artery branch → that parallel pathway is lost → **↑PVR → ↑RV afterload → acute
> right heart failure.** *"I take aspirin before a long flight to prevent deep vein thrombosis."*
>
> **The general principle:** *adding parallel pathways lowers total resistance; losing them raises it.* See
> [[Series and Parallel Resistance]].

> [!note] Why this section carries exam weight
> *"For the coming exams you will have this type of calculation."* The notes contain multiple worked
> series–parallel networks (Examples 1–3 and practice Qs 24). The **calculation matters for the exam even
> though the clinical bedside rarely needs it** — his words.

---

### Key numbers

| Quantity | Value |
|---|---|
| **R = ΔP/F**; **C = 1/R**; units **mmHg·min·mL⁻¹** | |
| **TPR = (100−0)/5 = 20**; **PVR = (15−5)/5 = 2** → **TPR = 10 × PVR** | |
| **Poiseuille:** F = πΔPr⁴/8ηl; **R = 8ηl/πr⁴** | |
| **Fourth-power law:** ×2 diameter → **×16 flow**; ÷2 radius → **×16 resistance** | |
| Normal hematocrit / blood viscosity | **~40%** / **~4 cP at 37 °C** |
| Water viscosity | **1 cP (20 °C), 0.7 cP (37 °C)** |
| Hct 40 → 20 | Viscosity **4 → 2**, R → **R/2** |
| Fåhraeus–Lindqvist threshold | Vessels **< ~200–300 µm** |
| Arterioles : capillaries (number) | **~1 : 1000** |
| **Series:** R<sub>t</sub> = ΣR · **Parallel:** 1/R<sub>t</sub> = Σ(1/R) | |
| Coronary stenosis: reserve exhausted / rest ischemia | **~70% / >70–90%** |

---

### Key points

- **R = ΔP/F**, calculated not measured; **conductance = 1/R**.
- **TPR = 20, PVR = 2 — pulmonary resistance is 10× lower**, which is why pulmonary pressure is low at the
  same flow.
- **Poiseuille: R ∝ η·l / r⁴.** **Radius is the only physiologically variable term**, and r⁴ makes it
  powerful: **×2 diameter → ×16 flow.**
- **A single capillary has the highest resistance, but the capillary *bed* has low resistance** (1000× more
  vessels, all in parallel) — so **arterioles, not capillaries, are the major TPR component.**
- **Hematocrit is the main determinant of viscosity.** Anemia → ↓viscosity → turbulence/murmurs;
  polycythemia → ↑viscosity → ↑TPR, ↑BP. **Fibrinogen raises viscosity but not oncotic pressure.**
- **Series: R adds, flow constant, ΔP sums.** The **coronary flow-reserve ladder** is series resistance +
  r⁴ compensation.
- **Parallel: 1/R adds, R<sub>t</sub> < any branch.** **AV shunt lowers R (adds a path); pulmonary embolism raises R
  (removes a path) → acute RV failure.**

---

### First Aid cross-reference

> [!note] Page pointers only — *First Aid for the USMLE Step 1* (2023), Section III, Cardiovascular.
>
> | First Aid topic | Page |
> |---|---|
> | **Resistance, pressure, flow** | **291** |
> | Ischemic heart disease (coronary stenosis / angina) | **308** |
>
> ### What First Aid actually says — p. 291
>
> *Summarised from the source, not quoted.* **This page is C5-3 in a third of a page.** First Aid gives:
> - **Q ∝ r⁴ and R ∝ 1/r⁴** — the fourth-power law, and **"R = driving pressure (ΔP)/Q = 8η(viscosity)×
>   length / πr⁴"** — Poiseuille exactly as the lecture has it
> - **"Arterioles account for most of TPR"** — this note's conclusion
> - **Series:** R<sub>total</sub> = R₁ + R₂ + R₃; **Parallel:** 1/R<sub>total</sub> = 1/R₁ + 1/R₂ + … — the two formulas,
>   verbatim
> - **"Viscosity depends mostly on hematocrit"** — ↑ in **hyperproteinemic states (multiple myeloma),
>   polycythemia**; ↓ in **anemia** — this note's viscosity section
> - **"Capillaries have the highest total cross-sectional area and lowest flow velocity"**
>
> **p. 308 — the coronary consequence:** *stable angina, usually 2° to atherosclerosis, **≥ 70% occlusion***
> — the same 70% threshold at which this note's flow reserve is exhausted. See [[Coronary Flow Reserve]].
>
> **Topics with no direct First Aid Cardiovascular entry:** the **Fåhraeus–Lindqvist effect**;
> **conductance** as a named term; the **AV-shunt** and **pulmonary-embolism** worked resistance examples;
> and the **series/parallel numeric problems**. **Follow the lecture for these.**

---

### Sources

#### Slides (Part 3, slides 22–30)
`C5 - Hemodynamics (slides).pdf`

#### Spoken lecture transcript
`C5 - Hemodynamics (transcript).pdf`

#### Lecture notes
`Hemodynamics - Lecture Notes (Sun).pdf`

### Related

- Module index: [[Cardiovascular/Study Material/Topics/Completed/Cardiovascular - Physiology - Completed|Hemodynamics MOC]]
- **Previous:** [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-2 - Hemodynamics - Ohms Law, Blood Flow and Blood Pressure]]
- **Next:** [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-4 - Hemodynamics - Compliance and Pulse Pressure]]
- **New concepts:** [[Poiseuilles Law]] · [[Blood Viscosity]] · [[Series and Parallel Resistance]]
- **Carried forward:** [[Total Peripheral Resistance]] · [[Arterioles and Arteriolar Tone]] ·
  [[Ohms Law and Driving Force]] · [[Coronary Flow Reserve]] · [[Reactive Hyperemia]] ·
  [[Starling Forces]] · [[Ischemia and Hyperkalemia in the Myocardium]]

---
*Content drawn only from the supplied C5 lecture materials. First Aid entries are page pointers only,
except where a clearly-labelled summary block says otherwise.*

---

![[Physiologic age CV changes.webp]]
*Age-related cardiovascular changes — aortic stiffening, LVH, baroreceptor desensitization.*

## C5-4 — Compliance and Pulse Pressure

> [!info] About this note
> Part 4 of four. Synthesised from **slides 31–35** of the *Hemodynamics* deck, pp. 37–41 of the matching
> **Lecture Notes**, and the **spoken-lecture transcript**, all by **Dong Sun, MD, PhD**.

---

### 1. Compliance (slide 31)

$$\boxed{C = \frac{\Delta V}{\Delta P}} \quad \text{(mL/mmHg)}$$

**Compliance = the distensibility of a vessel** — how much volume it accepts per unit pressure rise. See
[[Vascular Compliance]].

> [!important] Veins are far more compliant than arteries
> This lecture studies **arterial** compliance; the venous side comes in C8. But the contrast underlies the
> whole reservoir story of C5-1: **veins hold ~65% of blood volume at low pressure precisely because they
> are ~20× more compliant** than arteries.

---

### 2. The physiological role of aortic compliance (slide 32, the Windkessel)

*Berne & Levy Fig. 17.11 — systole and diastole side by side.*

> [!important] The two-stroke buffer
> - **Systole:** the LV ejects the stroke volume into the aorta; **the elastic aorta and large arteries
>   distend**, storing part of the SV. **This buffers the systolic pressure rise** and reduces LV
>   **[[Afterload|afterload]]**.
> - **Diastole:** the stretched arteries **recoil**, propelling the stored blood forward. **This maintains
>   aortic pressure and drives continuous capillary flow** even while the ventricle is refilling.
>
> **Compliance converts the heart's intermittent output into continuous peripheral flow** — the
> *Windkessel* function. Without it, flow would stop dead in diastole and systolic pressure would spike.

---

### 3. Effect of compliance on pulse pressure (slide 33)

![[hemo-compliance-pulse-pressure.webp]]
*Low aortic compliance widens pulse pressure for the same stroke volume.*

$$PP = SP - DP$$

> [!danger] For a given stroke volume, LOW compliance → HIGH pulse pressure
> The pressure–volume plot (aortic volume vs. aortic pressure): the **same ΔV (stroke volume)** produces a
> **larger ΔP (pulse pressure)** when the curve is **flatter** (stiffer, less compliant).
>
> - **Normal compliance** (young): steep P–V slope → SV produces a **modest** rise → **normal PP**
> - **Low compliance** (aged, atherosclerosis, aortic calcification): flat slope → same SV produces a
>   **large** rise → **wide PP, high SP**
>
> **A stiff aorta cannot cushion the stroke volume, so systolic pressure and pulse pressure both climb.**
> This is the mechanism of **isolated systolic hypertension** in the elderly. See [[Pulse Pressure]].

---

### 4. Determinants of PP and MAP (slide 34) — the master diagram

![[hemo-pp-map-determinants.webp]]
*The determinants diagram: PP ← SV & compliance; MAP ← CO & TPR.*

> [!important] Two physical determinants of PP; two physiological determinants of MAP
> $$PP \leftarrow \begin{cases} \textbf{stroke volume (SV)} \\ \textbf{arterial compliance (C)} \end{cases}
> \qquad\qquad
> MAP = \begin{cases} \textbf{cardiac output (CO)} \\ \textbf{total peripheral resistance (TPR)} \end{cases}$$

**The three clinical indices this diagram licenses** — the highest-yield idea in the note:

| Index | Estimates | Why |
|---|---|---|
| **PP** (short term) | **Stroke volume** | Compliance is ~constant over minutes, so **PP ∝ SV** |
| **PP** (over months–years) | **Arterial compliance** | At stable SV, a widening PP signals **stiffening** |
| **DP** | **Total peripheral resistance** | DP reflects how fast blood **runs off** into the periphery in diastole |

> [!important] Diastolic pressure as an index of TPR — the clinical payoff
> *"DP reflects how much blood flows through the peripheral resistance during diastole."* **High TPR →
> slow runoff → high DP; low TPR → fast runoff → low DP.**
>
> **The transcript's teaching case (a real M-course discussion):** a 70-year-old post-MI patient, discharged
> on a **β₁-blocker** (+ aspirin), returns with BP **~154/90**. β₁-blockade lowered **SP more than DP**
> (it cuts HR and SV → CO). *"The students missed one physiological point: the still-high **DP** signals
> **high TPR**."* → add a **vasodilator** (ACE inhibitor / ARB / calcium channel blocker / α-blocker) to
> address the resistance component. **You can read the mechanism of a patient's hypertension off SP vs. DP.**

> [!note] What happens to DP in exercise — the nuance
> Metabolite-induced vasodilation in muscle **lowers TPR → tends to lower DP**. But exercise also raises HR,
> **shortening diastole**, which tends to *raise* DP (less runoff time). *"These opposing effects tend to
> balance, so in most aerobic exercise DP may not change significantly."* MAP and SP rise; PP widens (↑SV).

---

### 5. Effect of aging on arterial compliance (slide 35)

*Berne & Levy Fig. 17.12 — pressure–volume curves of aortas at autopsy, by age band.*

> [!important] Aging stiffens the aorta
> **Aging → ↓ elastic tissue, ↑ fibrous tissue → ↓ arterial compliance → ↑ pulse pressure and ↑ systolic
> pressure.** The autopsy curves fall from **20–24 y (highest compliance)** to **71–78 y (lowest)** —
> compliance (ΔV/ΔP) decreases monotonically with age.

Two distinct aging effects, which the notes separate:

| Aging effect | Pressure signature |
|---|---|
| **↓ arterial compliance** (elastic → fibrous) | **↑ SP, ↑ PP** (isolated systolic hypertension) |
| **↓ endothelial function** (impaired arteriolar dilation → ↑ TPR) | **↑ SP, ↑ DP, ↑ MAP** — resembles diabetes |

> [!tip] The practice-question that ties SV, compliance and age together (notes Q5)
> Two people, **both BP 120/70**: a **20-year-old** and a **70-year-old**. **SV is greater in the
> 20-year-old**, because the 70-year-old's **reduced compliance** would produce the *same* PP (50) from a
> *smaller* SV. **Equal pulse pressure at lower compliance implies lower stroke volume.**

#### Clinical significance of aging-induced stiffening

- **↑SP + ↑PP → ↑LV workload, ↑myocardial O₂ demand → LV hypertrophy, myocardial ischemia**
- **↑SP + ↑PP → independent risk factors for stroke, heart failure, atherosclerosis**
- The transcript raises **aortic dissection / rupture**: ↓compliance + ↑PP → **↑wall stress** → dissection
  (see [[Law of Laplace]] — *"one senator passed away from this"*)

> [!note] A textbook error the lecturer flags
> On the determinants figure, *"this Berne & Levy 7th edition has a mistake — it shows the mean as if it
> were the SP/DP average. **The correct MABP = DP + ⅓ PP.**"* The error has persisted across editions.

---

> [!info] Cardio Pictures supplement
> Visual reinforcement for this section; professor slides and lecture wording above remain first-line.

![[Age Related CV Changes.webp|900]]
*Supplemental Cardio Pictures — Age-related arterial stiffening and its hemodynamic consequences.*

### Key numbers

| Quantity | Value |
|---|---|
| **C = ΔV/ΔP** (mL/mmHg) | |
| **PP = SP − DP**; **MABP = DP + ⅓ PP** | |
| PP determinants | **SV and arterial compliance** |
| MAP determinants | **CO and TPR** |
| Index of SV / of compliance / of TPR | **PP / PP (long-term) / DP** |
| Aortic compliance curves (autopsy) | Highest **20–24 y** → lowest **71–78 y** |
| β₁-blocker on BP | Lowers **SP > DP** (cuts HR, SV → CO) |

---

### Key points

- **C = ΔV/ΔP.** Aortic compliance is the **Windkessel**: stores SV in systole (buffers SP, ↓afterload),
  recoils in diastole (maintains flow). **Intermittent pump → continuous flow.**
- **For a given SV, low compliance → high pulse pressure.** A stiff aorta cannot cushion the beat.
- **PP is set by SV and compliance; MAP by CO and TPR.**
- **PP indexes SV (short term) and compliance (long term); DP indexes TPR.** You can read a hypertensive's
  mechanism from SP vs. DP — a persistently high DP means high TPR and calls for a vasodilator.
- **Aging: elastic → fibrous → ↓compliance → ↑SP, ↑PP** (isolated systolic hypertension); **impaired
  endothelium → ↑TPR → ↑DP too.**
- **Equal PP at lower compliance implies lower SV** (the two-patient question).

---

### First Aid cross-reference

> [!note] Page pointers only — *First Aid for the USMLE Step 1* (2023), Section III, Cardiovascular.
>
> | First Aid topic | Page |
> |---|---|
> | Cardiac output equations — **pulse pressure**, MAP | **290** |
> | Resistance, pressure, flow — **compliance** | **291** |
> | Hypertension (isolated systolic in older adults) | **304** |
>
> ### What First Aid actually says — p. 290
>
> *Summarised from the source, not quoted.* First Aid states this note's central relationship in one line:
> ***"PP is directly proportional to SV and inversely proportional to arterial compliance."*** It lists
> **↑PP** in **aortic regurgitation, aortic stiffening (isolated systolic hypertension in older adults),
> obstructive sleep apnea, high-output states (anemia, hyperthyroidism), exercise**; and **↓PP** in **aortic
> stenosis, cardiogenic shock, cardiac tamponade, advanced HF** — the same SV-and-compliance logic worked
> through diseases. See [[Pulse Pressure]] and [[Vascular Compliance]].
>
> **p. 291** defines **compliance = ΔV/ΔP** and notes **veins have higher compliance than arteries** — this
> note's opening contrast.
>
> **Topics with no direct First Aid Cardiovascular entry:** the **Windkessel** function as such; **DP as an
> index of TPR** and the **hypertension-management reasoning**; and the **aging pressure–volume curves**.
> **Follow the lecture for these.**

---

### Sources

#### Slides (Part 4, slides 31–35)
`C5 - Hemodynamics (slides).pdf`

#### Spoken lecture transcript
`C5 - Hemodynamics (transcript).pdf`

#### Lecture notes
`Hemodynamics - Lecture Notes (Sun).pdf`

### Related

- Module index: [[Cardiovascular/Study Material/Topics/Completed/Cardiovascular - Physiology - Completed|Hemodynamics MOC]]
- **Previous:** [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|C5-3 - Hemodynamics - Flow Resistance and Vessel Arrangement]]
- Study guide: [[Cardiovascular/Lecture/C5 Hemodynamics - Detailed Notes|Hemodynamics Lecture Notes and Study Guide]]
- Practice: Hemodynamics Practice Questions
- **Carried forward:** [[Vascular Compliance]] · [[Pulse Pressure]] · [[Mean Arterial Pressure]] ·
  [[Total Peripheral Resistance]] · [[Afterload]] · [[Law of Laplace]] · [[Stroke Volume]] ·
  [[Autonomic Control of Heart Rate]] · [[Beta-Adrenergic Receptor Signaling]]

![[Blood Pressure.webp]]
*The arterial pressure waveform and its components*

---
*Content drawn only from the supplied C5 lecture materials. First Aid entries are page pointers only,
except where a clearly-labelled summary block says otherwise.*

---

## Navigation

- [[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] · [[Cardiovascular/Lecture/Cardiovascular - Lecture Index|Cardiovascular - Lecture Index]] · [[Cardiovascular/Study Material/Study Guide/Cardiovascular - Lectures in One Minute|Lectures in One Minute]] · [[Cardiovascular/Study Material/Study Guide/Cardiovascular - Comprehensive Study Guide|Comprehensive Study Guide]]
