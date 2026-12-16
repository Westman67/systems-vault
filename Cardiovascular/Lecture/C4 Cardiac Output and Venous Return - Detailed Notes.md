---
title: C4 Cardiac Output and Venous Return - Detailed Notes
lecture_id: C4
module: Cardiovascular
system: Cardiovascular
exam_unit: Unit 1 - Physiology and Foundations
lecturer: 'Marcello Rota, PhD (BSB #617)'
type: detailed-lecture-note
status: complete
source_manifest: Cardiovascular/Other/Production/C4 - Cardiac Output and Venous Return/lecture-manifest.json
cssclasses:
- study-guide
---

# C4 — Cardiac Output and Venous Return

> [!summary] Lecture in one minute
> Measured via Fick O₂ consumption or thermodilution, steady-state cardiac output equals venous return at the Guyton intersection of the Starling cardiac function curve and the vascular return curve (MSFP minus RAP divided by venous resistance).

![[SV and cO Determinants.webp]]
*Preload, contractility and afterload converging on SV, then CO.*

## C4-1 — Basic Concepts and Measurements

> [!info] About this note
> Part 1 of four. Synthesised from **slides 1–33** of the *Control of Cardiac Output and Venous Return*
> deck (**Marcello Rota, PhD**), the transcript of the in-person session, and the *Lesson Notes and Study
> Guide* adapted from **Francis L. Belloni, PhD**. Sources are embedded at the bottom.

> [!quote] Sources feeding this note
> - Slides **1–33**, *Control of Cardiac Output and Venous Return: Basic Concepts and Measurements*
> - Transcript of the in-person lecture (20 pp.)
> - Handout: *Lesson Notes and Study Guide*, adapted from Francis L. Belloni, PhD, pp. 1–11
> - Assigned reading on the title slide: **Berne & Levy Chs. 18, 19**; **Costanzo Ch. 4**;
>   **Boron and Boulpaep Chs. 23, 25**

### Learning objectives (slide 2)

At the conclusion of this presentation, participants will be able to:

- **Define some basic concepts about cardiac output (CO) and venous return (VR)**
- **Report how cardiac output (CO) is measured**

---

### 1. Why blood moves at all — the pressure gradient (slides 3–6)

$$\text{Blood flow} = Q = \frac{P\ \text{gradient}}{\text{Resistance}} = \frac{\Delta P}{R}
\qquad\qquad \text{Ohm's law: } I = \frac{\Delta V}{R}$$

The slides put these side by side deliberately — see [[Ohms Law and Driving Force]]. The same relation you
met for ionic current in C2 governs bulk blood flow here.

**The heart's job is to create that gradient.** Slide 4: *increase in P in the LV creates a gradient of P
(ΔP) allowing blood to flow to the arteries.* Rota's analogy is the **Panama Canal** — a ship raised to a
higher level so it can cross.

#### What makes a gradient possible: sealed compartments (slide 5)

- **Ventricular chambers act as compartments** where pressure can be raised or lowered, creating gradients
  between adjacent compartments (LA↔LV, LV↔aorta)
- **Valves allow the creation of "sealed" compartments**, so pressure can change **independently** of
  adjacent compartments
- **The orientation of the cardiac valves is responsible for the unidirectional flow** of blood
- Valve leaflets move **passively** — opening and closing are driven by pressure gradients alone

> [!tip] Slide 6's cartoon
> **Valves open in one direction, like a door.** The door opens only if the gradient pushes it. *"The
> aortic valve will open if pressure in the LV is greater than pressure in the aorta."*
>
> Lecturer's margin note on slide 5: **"LV creates the pressure to move blood around."**

**Blood distribution across the systemic beds** (slide 3, Costanzo): cerebral **15%**, coronary **5%**,
renal **25%**, gastrointestinal **25%**, skeletal muscle **25%**, skin **5%**.

---

### 2. The cardiac cycle and the PV loop, recapped (slides 7–18)

This section re-derives C3 in preparation for using the loop as a tool. If it is already secure, skip to
§3 — but note the **numbers on slide 18 differ from the C3 examples**.

#### The four phases (slides 9–17)

Built up one phase at a time from a real experimental-animal recording, with LV pressure and LV volume
against time on the left and the PV loop on the right:

| Phase | Loop segment | Valve event at its start |
|---|---|---|
| **[[Ventricular Filling\|Filling]]** | Volume rises, pressure barely changes | **Mitral valve opens** |
| **[[Isovolumic Contraction\|Isovolumic contraction]]** | Vertical, pressure rises | **Mitral valve closes** (S₁) |
| **[[Ventricular Ejection\|Ejection]]** | Volume falls | **Aortic valve opens** |
| **[[Isovolumic Relaxation\|Isovolumic relaxation]]** | Vertical, pressure falls | **Aortic valve closes** (S₂) |

> [!note] A caveat printed on the tracing slide
> *"Values of P are not accurate (~5 mmHg should be added to the recorded values due to catheter offset)."*

The Wiggers slide (slide 7) restates the C3 material with the **A/B/C/D** labelling: filling begins at
**A** when P<sub>LA</sub> > P<sub>LV</sub>; the mitral valve closes at **B**; ejection begins at **C** when P<sub>LV</sub> > P<sub>Ao</sub>; the
aortic valve closes at **D**, producing the **incisura (notch)** on the aortic pressure curve and **S₂**.

#### What the loop tells you (slide 18)

> [!important] The slide's own numbers — note they differ from C3's
> The worked loop is labelled **A–F** with **LVESV = 50 mL**, point **B ≈ 70 mL**, and **LVEDV = 120 mL**
> on the volume axis; LV pressure runs to **140 mmHg** with aortic diastolic at **80**.
>
> **SV = 120 − 50 = 70 mL.** Compare C3's three different examples (135/50/85; 150/70/80; 140/70/70) —
> this is a **fourth** worked set. Different illustrative figures, not competing claims. See
> [[Stroke Volume]].

![[PV Loop Normal.webp]]
*SV = EDV − ESV, read directly off the normal pressure-volume loop.*

- **[[Preload]]** — the force that stretches the relaxed muscle fibres, increasing resting length.
  Measures: **LVEDV** and **LVEDP**, at **point C**
- **[[Afterload]]** — the pressure the LV must develop during ejection, **best measured as the average
  pressure during segment DF**. First experienced at **point D**, when the aortic valve opens
- **Aortic pressure** — in the absence of aortic stenosis, **AoP_sys ≈ LVP_sys (point E)**
- **[[Stroke Volume|Stroke volume]]** — volume ejected on a single beat. **SV = EDV − ESV**
- **[[Stroke Work|Stroke work]]** — ventricular work per beat ≈ SV × mean aortic pressure; **the area of
  the loop**
- Also carries information about **contractility** and **valve function**, and **can be used for the right
  ventricle**

> [!quote] The lecturer's own margin notes under slide 18
> **"Preload is the load the muscle has before contraction starts."**
> **"Afterload is the weight that the heart has to lift when contracting."**

---

### 3. Cardiac output and venous return (slides 19–23)

#### The definitions

**[[Cardiac Output|Cardiac output (CO)]]** — *the total flow of blood out of the heart during a period of
time.* It equals the blood ejected during systole in a single (average) cycle times the number of cycles
per unit time:

![[Cardiac Output.webp]]
*Determinants of cardiac output*

$$\boxed{CO = SV \times HR}$$

Usually **L/min**. **CO is not a fixed value** — it varies significantly across a day. *"The primary
determinant of the CO is the metabolic demand of the body (V̇O₂)"*, with **temperature regulation** and
**digestion of a meal** as secondary influences.

**[[Venous Return|Venous return (VR)]]** — *the total flow of blood returning to the heart during a period
of time.* Also L/min.

![[CV Function Curve Decreasing Venous Return.webp]]
*A downward shift of the venous return curve — decreased venous return.*

$$\text{In the steady state: } \boxed{CO = VR}$$

> [!abstract] Slide 20's framing
> **Starling's Law: the heart pumps out what returns to it.**

#### The circuit model (slide 21)

The systemic circulation collapsed to a single loop: pump → aorta → **peripheral resistance of the
systemic vascular beds (TPR)** → vena cava → RAP.

$$CO = VR = Q = \frac{P\ \text{gradient}}{R} = \frac{\Delta P}{R} = \frac{AoP - RAP}{TPR}$$

**[[Total Peripheral Resistance|TPR]]** is *"the combined resistance to blood flow through the peripheral
circulation."* Rota's extreme case: close the arterioles completely and TPR → ∞, so **CO and VR → zero.**

#### Why the two ventricles match (slide 22)

**Because the two sides of the heart operate in series, CO of the LV equals CO of the RV in the steady
state.** The guide's argument: if one ventricle consistently out-pumped the other, blood volume would
progressively shift into the circulation it serves. [[Frank-Starling Law of the Heart|Starling's Law]]
prevents that — the ventricle receiving more VR raises its own output to match.

> [!tip] Fig. 18.13 in the guide — the atrial pressures are *not* equal
> If **LAP = RAP**, the two outputs would be **unequal**. For **CO_LV = CO_RV**, **LAP must be slightly
> higher than RAP** — *"exactly what is commonly observed."*

**Exception (guide, p. 3):** with an **incompetent valve**, total ejected volume can exceed the **forward
cardiac output** by the regurgitant amount. See [[Valve Insufficiency]].

#### The transition state (slide 23)

> [!important] CO = VR only in the steady state
> *"In transient situations (**transition state**), VR might differ from the CO, and such changes might
> result in corresponding changes in CO such that the steady state of CO = VR is re-achieved."*

The slide's paired figure — **Supine vs. Standing**:

| Supine | Standing |
|---|---|
| Blood distributed toward the thorax | **Blood accumulates in the lower extremities** (gravity) |
| VR maintained | **↓VR → ↓CO → ↓MAP** |

*"…so that the existing level of CO is not sustained **without reflex adjustments**."* Conversely,
**venoconstriction** or the **[[Skeletal Muscle Pump|skeletal muscle pump]]** can transiently **increase
VR and boost CO**. Rota adds the clinical endpoint: *"if you do not adjust this, you may faint."*

---

> [!info] Cardio Pictures supplement
> Visual reinforcement for this section; professor slides and lecture wording above remain first-line.

![[Cardiac output equations.webp|900]]
*Supplemental Cardio Pictures — Cardiac-output equations and measurement relationships.*

### 4. Measuring cardiac output (slides 24–27)

See [[Measurement of Cardiac Output]].

| Method | Principle |
|---|---|
| **Flow Doppler echocardiography** | *Common, non-invasive.* Multiplies **blood velocity in the ascending aorta** by the **cross-sectional area of the aorta**, both measured by ultrasound |
| **Indicator dilution** | Dye injected as a bolus into the **right atrium**; concentration measured by a probe in the **aorta**. Amount injected = concentration over time × flow |
| **Thermodilution** | *Conservation of thermal energy.* **Cold fluid** injected near the entrance of the right atrium; the dilution curve is detected in the **pulmonary artery** |
| **[[Fick Principle\|Fick principle]]** | *Conservation of mass.* **Considered the gold standard.** |

#### The Fick principle in full (slide 25)

In a steady state, O₂ consumption by the body (V̇_O₂) equals the quantity of oxygen entering the pulmonary
capillaries from the alveoli. **The total uptake of oxygen equals the product of cardiac output and the
arterial-venous oxygen content difference:**

$$\dot{V}_{O<sub>2</sub>} = CO \times \left([O<sub>2</sub>]_{pv} - [O<sub>2</sub>]_{pa}\right)
\qquad\Longrightarrow\qquad
CO = \frac{\dot{V}_{O<sub>2</sub>}}{[O<sub>2</sub>]_{pv} - [O<sub>2</sub>]_{pa}}$$

**The substitutions that make it practical:**

- V̇_O₂ is computed from **the volume and O₂ content of expired air** over an interval
- **Pulmonary vein samples are difficult to obtain.** But O₂ concentration of **peripheral arterial blood**
  is *"essentially identical to that in the pulmonary veins"*: **[O₂]art ≈ [O₂]pv**, obtained by
  **needle puncture**
- **[O₂]pa ≈ [O₂] of the right atrium** or **mixed systemic venous blood**

$$\boxed{CO = \frac{\dot{V}_{O_2}}{[O_2]_{art} - [O_2]_{RA}}}$$

The slide's schematic gives the textbook figures: **O₂ consumption 250 mL/min**, pulmonary artery
**0.15 mL O₂/mL blood**, pulmonary vein **0.20 mL O₂/mL blood**.

> [!danger] The exam trick — choose the right venous sample
> Questions supply **jugular** and **femoral** vein values as distractors. **Only the right atrium holds
> properly mixed venous blood**; a jugular or femoral value reflects one regional bed's extraction. Both
> the guide's Example 1 and practice **Q1** turn on this. See [[Fick Principle]].

#### The in-class question (slides 26–27) ✅ **A**

> V̇_O₂ = **300 mL O₂/min**; [O₂]art = **0.2 mL O₂/mL**; [O₂]RA = **0.14 mL O₂/mL**
>
> A. 5,000 mL/min B. 4,286 mL/min C. Cannot be calculated

$$CO = \frac{300}{0.20 - 0.14} = \frac{300}{0.06} = \mathbf{5{,}000\ mL/min}$$

*(Distractor B is 300/0.07 — the arithmetic you get by using 0.13, a femoral-type value.)*

**Worked examples across the sources:**

| Source | V̇_O₂ | [O₂]art | [O₂]RA | CO |
|---|---|---|---|---|
| **Slide 26** | 300 | 0.20 | **0.14** | **5,000 mL/min** |
| Guide, Example 1 | 250 | 0.20 | 0.15 | 5,000 mL/min |
| Guide, Example 2 | 800 | 0.20 | 0.12 | 10,000 mL/min |
| Practice **Q1** | 270 | 0.20 | 0.15 | **5,400 mL/min** |

> [!tip] What Example 2 quietly teaches
> V̇_O₂ **triples** (250 → 800) while CO only **doubles**. The difference is absorbed by a **widening a-v
> O₂ difference** (0.05 → 0.08) — tissues extract more oxygen per unit of blood delivered. Confirmed
> directly by the exercise data in [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-4 - Cardiac Output and Venous Return - Integrated Examples]].

#### [[Cardiac Index]] (slide 28)

*"Normal, resting cardiac output differs among individuals of different size."* Clinically, CO is expressed
per **body surface area**, estimated from weight and height:

$$CI = \frac{CO}{BSA} \qquad\qquad BSA = \sqrt{\frac{h_{(cm)} \times wt_{(kg)}}{3600}}$$

> [!warning] Three different normal ranges appear across the sources
> **Slide 28: 2.6–4.2 L/min/m².** Guide p. 9: **2.5–4.0**. Guide p. 4: **2.2–4**.
> **Prefer the slide's 2.6–4.2 for this lecture** — but see the Discrepancies section below; none has been
> silently adopted.

The guide's three worked people (all at CI = 2.69):

| | Height / weight | BSA | CO |
|---|---|---|---|
| **A** | 5′10″, 154 lb (178 cm, 70 kg) | **1.86 m²** | 5.0 L/min |
| **B** | 5′4″, 110 lb (163 cm, 50 kg) | **1.50 m²** | 4.0 L/min |
| **C** | 5′9″, 220 lb (175 cm, 100 kg) | **2.20 m²** | 5.9 L/min |

**CO from 4.0 to 5.9 L/min for one and the same cardiac index** — that is the point. Rota: *"a smaller
person will have a reduced cardiac output. That doesn't mean that one person is in failure."* Values also
differ in **children and pregnancy**.

---

### 5. The in-class PV-loop questions (slides 29–32)

> [!danger] A **fifth** letter scheme — read the letters off the figure in front of you
> Slide 29 labels a PV loop **V, W, X, Y, Z** with **M–N** as the ESPVR line. This is *not* the A–F scheme
> of slide 18, nor any of the three schemes catalogued in
> [[Cardiovascular/Lecture/C3 Events of the Cardiac Cycle - Detailed Notes|C3-2 - Events of the Cardiac Cycle - Pressure-Volume Loop]].
>
> | Valve event | Slide 29 | Slide 18 |
> |---|---|---|
> | **Mitral opens** — filling begins | **V** | A |
> | Mitral closes — isovolumic contraction | W | C |
> | Aortic opens — ejection begins | X | D |
> | Aortic closes | Z | F |

**Q (slides 29–30): Which point of the PV loop reflects opening of the mitral valve?** ✅ **A — Point V.**
The mitral valve lies between LA and LV; when it opens, blood flows LA → LV, so this is the **start of the
filling phase**, where **volume has reached its minimum**. Axes: volume 0–180 mL, pressure 0–160 mmHg.

**Q (slides 31–32): Ventricular ejection occurs at:** ✅ **B — DE**, on an **A–G** pressure tracing
(0–0.8 s, up to 120 mmHg). Ejection runs from **aortic valve opening (D)** to **peak systolic pressure (E)**.

> [!note] Rota's steer on what gets examined
> *"There will be questions at the exam — maybe where is end-diastolic pressure, or where is the filling
> phase, or where is isovolumic contraction. And that question can be asked on this type of slide or on
> this one."* **Both the PV loop and the pressure-vs-time tracing are fair game.**

He also flags the **premature ventricular contraction** case: an early QRS ends diastole prematurely, so
the ventricle never fills completely — *"here is where diastole finishes."*

---

### Key points (slide 33)

- In the steady state, **Cardiac Output (CO) = Venous Return (VR)**
- In the steady state, **the CO of the right ventricle equals the CO of the left ventricle**
- **Cardiac output is generally evaluated using Doppler ultrasound measurements**
- **CO can be calculated using the Fick principle**, based on the fact that in the steady state the rate of
  O₂ consumption by the body equals the amount of O₂ leaving the lungs in the pulmonary vein **minus** the
  amount returning to the lungs in the pulmonary artery

---

### Key numbers

| Quantity | Value | Source |
|---|---|---|
| **CO = HR × SV** · **CO = (AoP − RAP)/TPR** · **CI = CO/BSA** | | Slides 19–21, 28 |
| Slide 18 loop: LVESV / point B / LVEDV | **50 / 70 / 120 mL** → SV **70 mL** | Slide 18 |
| Slide 18 loop: LV pressure axis / aortic diastolic | To **140** / **80 mmHg** | Slide 18 |
| Catheter offset on the animal tracing | Add ~**5 mmHg** | Slide 8 |
| Fick schematic: O₂ consumption, pv, pa | **250 mL/min**, **0.20**, **0.15 mL O₂/mL** | Slide 25 |
| In-class Fick question | 300 / (0.20 − 0.14) = **5,000 mL/min** | Slides 26–27 |
| **Normal cardiac index** | **2.6–4.2 L/min/m²** *(slide)* | Slide 28 |
| BSA examples: A / B / C | **1.86 / 1.50 / 2.20 m²** | Guide p. 9 |
| Blood distribution: cerebral / coronary / renal / GI / muscle / skin | **15 / 5 / 25 / 25 / 25 / 5 %** | Slide 3 |

---

### Discrepancies between sources

> [!warning] Flagged
> **Cardiac index has three different normal ranges.** **Slide 28: 2.6–4.2** L/min/m². **Guide p. 9:
> 2.5–4.0.** **Guide p. 4: 2.2–4.** All three are in the supplied materials. **Follow the slide (2.6–4.2)
> for this lecture**, since it is what was presented, but be aware the handout you may be quizzed from says
> otherwise. → [[Cardiac Index]]
>
> **The Fick worked example is consistent once the slide is available.** The transcript says
> *"V̇O₂ = 300"* and gives the answer **5,000** — which looked like an arithmetic error against the guide's
> concentrations (0.20 / 0.15). **The slide resolves it: [O₂]RA is 0.14, not 0.15**, and 300/0.06 = 5,000
> exactly. *(An earlier version of this note flagged the transcript as garbled here. It was not — the
> guide and the slide simply use different worked examples.)*
>
> **The slide-18 PV loop is a fourth set of chamber volumes.** 50 / 120 mL (SV 70) against C3's
> 135/50/85, 150/70/80 and 140/70/70. **Different illustrative examples, not competing claims** — but do
> not mix numbers between them. → [[Stroke Volume]]
>
> **A fifth PV-loop letter scheme.** Slide 29 uses **V/W/X/Y/Z/M/N**; slide 18 uses **A–F**; C3's sources
> use three further schemes. **The physiology is identical — only the letters move.** Always read the
> letters off the figure in front of you. → [[Pressure-Volume Loop]]
>
> **Afterload segment naming.** Slide 18 says afterload is best measured as the average pressure during
> **segment DF**; the C3 handout says **segment CD**. These are **the same segment** — the ejection limb —
> under two labelling schemes.

---

### First Aid cross-reference

> [!note] Page pointers only — *First Aid for the USMLE Step 1* (2023), Section III, Cardiovascular.
> The textbook itself is **not** included in this vault.
>
> | First Aid topic | Page |
> |---|---|
> | Heart anatomy | **288** *(slides 3–6, chamber and valve orientation)* |
> | Cardiac output variables (stroke volume, contractility, preload, afterload) | **289** |
> | Cardiac output equations (SV, EF, CO, pulse pressure, MAP) | **290** |
> | Resistance, pressure, flow | **291** |
> | Pressure-volume loops and cardiac cycle | **292** |
> | Normal resting cardiac pressures | **300** |
>
> **Topics with no direct First Aid Cardiovascular entry:** the **Fick principle**; **Doppler/VTI,
> indicator dilution and thermodilution**; **cardiac index and the BSA formula**; the **transition-state /
> supine-to-standing** analysis; and **stroke work as the area of the loop**.
> **Follow the lecture for these.**

---


#### What First Aid actually says — p. 290, *Cardiac output equations*

*Summarised from the source, not quoted.* Every equation in this lecture, on one page:

| | First Aid's form |
|---|---|
| **Stroke volume** | **SV = EDV − ESV** |
| **Ejection fraction** | **EF = SV/EDV = (EDV − ESV)/EDV** — *"an index of ventricular contractility (↓ in systolic HF; **usually normal in diastolic HF**)"* |
| **Cardiac output** | **CO = SV × HR** |
| **[[Fick Principle\|Fick]]** | **CO = rate of O₂ consumption / (arterial O₂ content − venous O₂ content)** |
| **Pulse pressure** | **PP = SBP − DBP**; ∝ SV, inversely ∝ arterial compliance |
| **Mean arterial pressure** | **MAP = CO × TPR**, and **MAP ≈ ⅔ DBP + ⅓ SBP = DBP + ⅓ PP** |

> [!important] First Aid's Fick is the *simplified* form — the one this lecture ends at
> It writes the denominator as **arterial − venous O₂ content**, without specifying the sampling sites. The
> lecture is more careful: **[O₂]art substitutes for pulmonary vein, [O₂]RA for pulmonary artery** — and the
> whole exam trick is choosing **right atrial over jugular or femoral**. **First Aid will not save you on
> that question; the lecture will.**

**The exercise line** worth carrying forward: *"In early stages of exercise, CO maintained by ↑HR **and**
↑SV. In later stages, CO maintained by **↑HR only** (SV plateaus)."* And: *"Diastole is shortened with ↑HR
(e.g. ventricular tachycardia) → ↓diastolic filling time → ↓SV → ↓CO"* — the same trade-off developed in
[[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-2]].

**Pulse pressure changes**, which the practice questions use: **↑PP** in **aortic regurgitation, aortic
stiffening** (isolated systolic hypertension in older adults), **obstructive sleep apnea**, **high-output
states (anemia, hyperthyroidism)**, exercise. **↓PP** in **aortic stenosis, cardiogenic shock, cardiac
tamponade, advanced HF**. See [[Pulse Pressure]].

> [!note] First Aid gives no cardiac index
> **CI = CO/BSA** and the BSA formula appear nowhere in the chapter — nor do the CO-measurement methods
> (Doppler/VTI, indicator dilution, thermodilution). **The lecture is the only source for those.**

### Sources

#### Slides (Part 1, slides 1–33)
`C4 - Control of Cardiac Output and Venous Return (slides).pdf`

#### Spoken lecture transcript
`C4 - Control of Cardiac Output and Venous Return (transcript).pdf`

#### Lesson notes and study guide
`Cardiac Output and Venous Return - Lesson Notes and Study Guide (Belloni).pdf`

> [!note] Why the deck is not split by part
> The 84 slides are laid out **two per page**, and the four parts begin **mid-page** (slide 34 shares a
> page with slide 33). Splitting would either duplicate or truncate a slide, so the **whole deck is
> embedded in all four notes** with the relevant slide range named at the top.

![[Blood Pressure.webp]]
*The arterial pressure waveform and its components*

### Related

- Module index: [[Cardiovascular/Study Material/Topics/Completed/Cardiovascular - Physiology - Completed|Cardiac Output and Venous Return MOC]]
- **Next:** [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-2 - Cardiac Output and Venous Return - Factors Affecting Cardiac Output]]
- Previous block: [[Cardiovascular/Study Material/Integration/Cardiac Tracings - Electrical Pressure Volume and Bedside|Cardiac Cycle MOC]] — this part recaps
  [[Cardiovascular/Lecture/C3 Events of the Cardiac Cycle - Detailed Notes|C3-2 - Events of the Cardiac Cycle - Pressure-Volume Loop]]
- Study guide: [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|Cardiac Output and Venous Return Lesson Notes and Study Guide]]
- Practice: Cardiac Output and Venous Return Practice Questions
- Concepts: [[Cardiac Output]] · [[Venous Return]] · [[Cardiac Index]] · [[Fick Principle]] ·
  [[Measurement of Cardiac Output]] · [[Total Peripheral Resistance]] ·
  [[Ohms Law and Driving Force]] · [[Frank-Starling Law of the Heart]] · [[Stroke Volume]] ·
  [[Stroke Work]] · [[Preload]] · [[Afterload]] · [[Pressure-Volume Loop]] · [[Cardiac Cycle]] ·
  [[Ventricular Filling]] · [[Isovolumic Contraction]] · [[Ventricular Ejection]] ·
  [[Isovolumic Relaxation]] · [[Cardiac Valves]] · [[Heart Sounds]] · [[Valve Insufficiency]] ·
  [[Ventricular Volumes and Reserves]] · [[Skeletal Muscle Pump]]

---
*Content drawn only from the supplied C4 lecture materials. First Aid entries are page pointers only.*

---

## C4-2 — Factors Affecting Cardiac Output

### Quick navigation

- [Learning objective (slide 35)](#Learning%20objective%20%28slide%2035%29)
- [1. The organising diagram (slide 36)](#1.%20The%20organising%20diagram%20%28slide%2036%29)
- [2. Heart rate (slides 37–41)](#2.%20Heart%20rate%20%28slides%2037%E2%80%9341%29)
- [3. Contractility (slides 42–43)](#3.%20Contractility%20%28slides%2042%E2%80%9343%29)
- [4. Preload (slides 44–45)](#4.%20Preload%20%28slides%2044%E2%80%9345%29)
- [5. Afterload (slides 46–49)](#5.%20Afterload%20%28slides%2046%E2%80%9349%29)
- [6. The Law of Laplace and wall stress (slide 50)](#6.%20The%20Law%20of%20Laplace%20and%20wall%20stress%20%28slide%2050%29)
- [Key points (slide 51)](#Key%20points%20%28slide%2051%29)
- [The examinable grid](#The%20examinable%20grid)
- [Key numbers](#Key%20numbers)
- [Discrepancies between sources](#Discrepancies%20between%20sources)
- [First Aid cross-reference](#First%20Aid%20cross-reference)
- [Sources](#Sources)
- [Related](#Related)

> [!info] About this note
> Part 2 of four. Synthesised from **slides 34–51** of the *Control of Cardiac Output and Venous Return*
> deck (**Marcello Rota, PhD**), including the lecturer's typed bullet blocks under slides 36, 41, 42, 43
> and 50; the transcript of the in-person session; and the *Lesson Notes and Study Guide* adapted from
> **Francis L. Belloni, PhD**, pp. 12–17.

### Learning objective (slide 35)

- **Discuss factors determining CO: HR, contractility, preload, afterload**

---

### 1. The organising diagram (slide 36)

$$CO = HR \times SV$$

| | Factor | Definition on the slide |
|---|---|---|
| **Cardiac factors** | **Heart rate** | *Depend upon the function of the heart only.* |
| | **Myocardial [[Contractility\|contractility]]** | **Both are largely controlled by neural and humoral mechanisms (*extrinsic* elements).** |
| **Coupling factors** | **[[Preload]]** | *Dependent on function of the heart **and** the vasculature* — a **functional coupling between heart and blood vessels**. |
| | **[[Afterload]]** | *Preload and afterload are themselves determined by cardiac output and by certain vascular characteristics.* |

![[PV Loop Increased Preload.webp]]
*Increased preload widens the loop (↑EDV, ↑SV)*

![[PV Loop Decreased Afterload.webp]]
*Decreased afterload (↓ESV, ↑SV)*

> [!important] Why "coupling" — this is objective 2 and is examinable directly
> Preload and afterload are **not properties of the heart alone**. They emerge from the interaction between
> the heart and the circulation it is plumbed into. That is precisely why they cannot be analysed on a PV
> loop alone, and why [[Guyton Plot|Guyton plots]] exist — see
> [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-3 - Cardiac Output and Venous Return - Vascular and Cardiac Function Curves]].

> [!quote] Lecturer's margin note under slide 36
> **Cardiac muscle exhibits two types of contraction:**
> 1. During **isovolumetric (isometric)** contraction, the ventricles develop tension while both the AV and
>    semilunar valves are closed, so ventricular pressure rises but **muscle fibre length and ventricular
>    volume remain essentially unchanged**.
> 2. Once ventricular pressure exceeds arterial pressure and the semilunar valves open, the heart enters
>    **isotonic** contraction, during which **muscle fibres shorten and blood is ejected**, decreasing
>    ventricular volume.
>
> *"Thus, cardiac contraction begins with an isovolumetric (isometric) phase that builds pressure, followed
> by an isotonic phase that produces ventricular ejection."* See [[Types of Muscle Contraction]].

---

### 2. Heart rate (slides 37–41)

#### The neural machinery (slide 37)

Sympathetic **NE → β receptor → G<sub>s</sub> → adenylyl cyclase → cAMP → PKA**; parasympathetic **ACh → M receptor
→ G<sub>i</sub> →** inhibition of the same cascade. See [[Beta-Adrenergic Receptor Signaling]].

**PKA's targets differ by cell type** — the slide separates them explicitly:

| Target tissue | What PKA (or ACh) acts on |
|---|---|
| **Cardiomyocytes** | **LTCC**, **RyR**, **SERCA/phospholamban (PLN)**, **cMyBP-C**, **troponin I** |
| **Sinoatrial node** | **HCN channels (I<sub>f</sub>)** via PKA phosphorylation; **Ca²⁺ channels (I<sub>Ca</sub>)** via PKA; **K<sub>ACh</sub> channels** via opening by ACh |

See [[Funny Current (If)]], [[L-Type Calcium Channel]], [[Ryanodine Receptor]], [[SERCA]],
[[Phospholamban]], [[Troponin Complex]].

#### Intrinsic vs. extrinsic modifiers (slides 38–39)

> [!note] The slides list intrinsic modifiers that the transcript waves away
> Rota said *"there are intrinsic modifiers, but you don't need to know those."* **The slides name them
> anyway:**
> - Changes in **[K⁺]ₒ and [Ca²⁺]ₒ**, which influence the ionic currents responsible for SA node pacemaker
>   activity. *"These changes are not part of any cardiovascular feedback loops."*
> - Changes in **temperature** and **stretching of the tissue**
>
> **Extrinsic:** *"The autonomic nervous system is the principal means by which the heart rate is
> controlled."*

**Parasympathetic tone usually predominates in healthy, resting individuals.** Therefore:

> [!important] The order matters
> **Increases in HR from resting level are due to parasympathetic tone withdrawal *followed by* effects of
> increased sympathetic tone.**

**The blockade experiment (slide 39)** — HR axis 40–120 bpm, given as **Drug 1 → Drug 2** in both orders:

- **Control ≈ 60 bpm**
- **Atropine** (muscarinic blocker) → **≈ 110–120 bpm** — inhibiting parasympathetic input **increases** HR
- **Propranolol** (β-adrenergic blocker) → **≈ 50 bpm** — inhibiting sympathetic input **slightly
  decreases** HR
- **Combined blockade → ≈ 100 bpm**, in **either order** — this is the **[[Intrinsic Heart Rate|intrinsic
  heart rate]]**

Rota's framing: *"Parasympathetic tone slows heart rate to 60–65. The advantage is that if you want to
speed up your heart, you just withdraw the parasympathetic tone."*

#### The kinetics slide — marked **FYI** (slide 40)

> [!note] Flagged "FYI" on the slide itself — read for understanding, not memorisation
> **The effects of parasympathetic and sympathetic activation have different kinetics on heart rate.**
>
> **Vagal stimulation: brief latency and rapid decay**, allowing **beat-to-beat control of HR**. Because:
> - ACh released quickly activates **K<sub>ACh</sub>** channels, which open quickly because the **muscarinic receptor
>   is coupled directly to the K<sub>ACh</sub> channel by a guanine nucleotide-binding protein**
> - The SA and AV nodes are **rich in acetylcholinesterase**, which rapidly hydrolyses ACh
> - Figure: 7 Hz for 22 s and 10 Hz for 20 s produce **immediate, square-edged** drops in HR
>
> **Sympathetic stimulation: slow onset and slow decay.** Because:
> - **Slow release of NE** from sympathetic nerve terminals
> - Effects mediated by a **relatively slow second-messenger system involving cAMP**
> - Slow decay partly because nerve terminals **take up ~70% of the NE released**; the remainder is
>   **carried away by the bloodstream**
> - Figure: 20 Hz for 30 s produces a **gradual rise and gradual fall**
>
> This is the mechanistic reason vagal control is used for **beat-to-beat** regulation and sympathetic
> control for **sustained** adjustment. See [[Autonomic Control of Heart Rate]].

#### Why raising HR does not simply raise CO (slide 41)

> [!danger] **Heart rate and CO are not linearly correlated, because changes in HR affect SV**
> **Atrial pacing** isolates the effect — HR is changed with no autonomic accompaniment:
>
> - *"Increases in HR are associated with reduced stroke volume, possibly because shorter cardiac cycles
>   reduce the time available for ventricular filling, resulting in reduced preload."*
> - **Especially at very high pacing rates, further increases lead to reduced CO.**
>
> The figure (pacing rate **50–250 bpm**): **stroke volume falls monotonically** across the whole range,
> while **cardiac output rises, peaks around ~150 bpm, then falls** — an inverted U.

The guide supplies the timing that explains it:

| HR (bpm) | Cycle (ms) | Systole (ms) | **Diastole (ms)** |
|---|---|---|---|
| **60** | 1000 | 400 | **600** |
| **120** | 500 | 350 | **150** |
| **180** | 333 | 280 | **53** |

**60 → 120 bpm doubles the rate but cuts diastolic filling time by 75%.**

Two things soften the trade-off (guide, p. 15): filling is **not linear** — most occurs early in diastole
— and **atrial systole** contributes proportionally more at short cycle lengths.

> [!important] The crucial qualifier, printed in italics on the slide
> *"**Normally, changes in HR are mediated by the Autonomic Nervous System (not by atrial pacing)**, which
> can also affect contractility and the peripheral vasculature."*
>
> *"The increase in cardiac output during exercise is attributed to pronounced reduction in peripheral
> vascular resistance (afterload) because of the vasodilation in the active skeletal muscles and the
> increased contractility of cardiac muscle associated with the generalized increase in sympathetic neural
> activity. **Nevertheless, the increase in heart rate is still an important factor.**"*

Rota's clinical corollary: *"Why is ventricular fibrillation bad? If it were just a few extra beats per
minute it would not be a problem. The problem is that the heart has no time to fill."*

---

### 3. Contractility (slides 42–43)

#### Sympathetic stimulation increases contractility (slide 42)

**Stellate ganglion (sympathetic) stimulation** increases developed pressure and enhances **both**:

- **dP/dt_max** — maximal rate of contraction (**inotropic**)
- **dP/dt_min** — maximal rate of relaxation (**[[Lusitropy|lusitropic]]**)

*"Combined inotropic and lusitropic effects."* The figure shows LV pressure 0–100 mmHg over 0–0.6 s,
before and during stimulation.

**The second panel** — LV stroke work vs. **LV end-diastolic pressure (cm H₂O)**: *"With the same preload,
norepinephrine shifts the ventricular function curve to higher stroke work."* Control rises to ~35 g·m;
norepinephrine to ~50 g·m. **This plot is a [[Cardiac Function Curve|cardiac function curve]] in
miniature**, with stroke work as the output variable.

> [!quote] Lecturer's margin note under slide 42
> *"Starling's law of the heart states that the force of ventricular contraction is directly proportional
> to the initial length of the muscle fibers."*

#### On the PV loop (slide 43)

**INCREASED CONTRACTILITY:**

- **The slope of the End-Systolic Pressure Volume relation (ESPVR) is steeper with increased
  contractility**
- **Increase in stroke volume (SV) with unchanged end-diastolic volume (EDV)**
- *"If HR and afterload remain constant, changes in SV will determine alterations in CO and SW."*

Volume axis marked **50** and **120 mL**; loop shifts up and to the left (A→A′, B→B′, C→C′, D→D′, E→E′,
F→F′). See [[End-Systolic Pressure-Volume Relationship]] — the C4 study guide calls this same line
**E<sub>max</sub>**.

![[PV Loop Increased Contractility .webp]]
*Increased contractility steepens the ESPVR (↓ESV, ↑SV).*

**The muscle-level counterpart**, shown alongside:

| Preparation | Effect of NE |
|---|---|
| **Isometric contraction** | Greater **peak isometric tension** at the same starting length |
| **Afterloaded contraction** | **More shortening** against the same afterload |

> [!quote] Lecturer's margin note under slide 43
> Norepinephrine increases myocardial contractility, or **positive inotropy** — the muscle generates more
> force **at the same preload or initial muscle length**.
> - In **isometric/isovolumetric** contraction, where length is fixed, NE produces **greater active tension
>   for the same starting length**
> - In **isotonic/afterloaded** contraction, increased contractility lets the muscle **overcome the same
>   afterload more effectively and shorten more**
> - *"For the same preload and afterload, this greater force generation and fiber shortening **increases
>   stroke volume and lowers end-systolic volume**."*

---

> [!info] Cardio Pictures supplement
> Visual reinforcement for this section; professor slides and lecture wording above remain first-line.

![[Stroke volume.webp|900]]
*Supplemental Cardio Pictures — Supplemental stroke-volume determinants summary.*

### 4. Preload (slides 44–45)

**PRELOAD: the force that stretches the relaxed muscle fibres, increasing their resting length.** In other
words, **the load placed upon the cardiac muscle at resting state (diastole), before — hence *PRE-* —
contraction is activated.**

*"As the ventricle fills with blood, the **compliance of the ventricle** will determine the **pressure**
and **volume** that result from filling."*

**Indices of preload: EDV, EDP, and RAP.**

**INCREASED PRELOAD (FILLING):** *"End diastolic volume (EDV) is increased, leading to increased stroke
volume (SV) because of the **[[Frank-Starling Law of the Heart|Frank-Starling mechanism]] intrinsic to
cardiac muscle**."* If HR and afterload remain constant, changes in SV determine alterations in **CO and
SW**. The inset shows the classic **systolic and diastolic** curves against **initial myocardial fibre
length / ventricular end-diastolic volume**.

#### What changes preload (slide 45)

| **Ventricular preload is increased by** | **Ventricular preload is decreased by** |
|---|---|
| **Increased venous return via inspiration** (decreased intrathoracic pressure). *"Overall, respiratory activity promotes venous return"* | **Reduced venous return when standing upright from supine position (gravity)** |
| **Reduced heart rate**, which increases ventricular filling time | **Increased heart rate** (e.g. **atrial tachycardia**), which reduces filling time |
| **Pathological conditions such as [[Aortic Stenosis\|aortic stenosis]] — *this increases afterload too*** | **Pathological conditions such as mitral (or tricuspid) valve stenosis** |
| **[[Aortic Regurgitation\|Aortic regurgitation]]**; **pulmonary valve stenosis and regurgitation have similar effects on right ventricular preload** | |

> [!important] Two things the slide adds that the transcript did not
> **Aortic stenosis raises preload as well as afterload** — the parenthetical *"(this increase also
> afterload)"* is easy to miss and makes stenosis a two-lever lesion.
> **Pulmonary valve stenosis and regurgitation do the same thing on the right side.** The logic is
> symmetric; the slide says so explicitly.

Rota's caveat on the stenoses: *"this is something that happens over time. It cannot happen from one beat
to the next one."*

See [[Ventricular Volumes and Reserves]] — raising preload consumes the **diastolic reserve volume**, which
is why the cardiac function curve plateaus rather than rising forever.

---

> [!info] Cardio Pictures supplement
> Visual reinforcement for this section; professor slides and lecture wording above remain first-line.

![[Starling Curves.webp|900]]
*Supplemental Cardio Pictures — Supplemental Frank-Starling curve comparison.*

![[Frank-Starling law.webp|900]]
*Supplemental Cardio Pictures — Frank–Starling relationship between filling and stroke volume.*

### 5. Afterload (slides 46–49)

**AFTERLOAD: the force against which ejection from the ventricle occurs** — in other words, **the pressure
the LV must develop in order to generate the pressure needed for ejection.**

> [!important] More precisely — and this is objective 4
> *"More precisely, afterload is the **tension** the myocardium must develop in order to generate the
> pressure needed for ejection (**see law of Laplace**)."*
>
> *"In a **normal** heart, the pressure gradient between ventricle and aorta is very small such that the
> **aortic pressure during mechanical systole is a good measure of afterload**. **This is not the case with
> pathologies, such as aortic stenosis.**"*

The slide pairs **Normal** and **Aortic stenosis** pressure tracings: in stenosis a **large shaded gradient
opens between aortic pressure and LV pressure** during systole — the LV climbs far higher than the aorta
ever sees. Rota's analogy: *"blowing air out of my mouth is easy; blowing through a straw is harder — the
pressure inside my mouth increases."*

**INCREASED AFTERLOAD:** *"Increase in afterload decreases SV **without effects on stroke work**."*
The loop grows taller and narrower; **LVESV rises**.

| **Afterload is increased by** | **Afterload is decreased by** |
|---|---|
| Increase in **aortic pressure and systemic vascular resistance (systemic hypertension)** | **Interventions that lower blood pressure** |
| **Aortic stenosis** | *(transcript adds: beta-blockers, calcium channel blockers)* |

#### Review of the afterloaded contraction (slides 47–49)

The lever preparation, step by step — *Pappano, Cardiovascular Physiology, 2019*:

| Step | What happens |
|---|---|
| **a** | A strip of cardiac muscle attached to a lever with a **fixed point** |
| **b** | The opposite end is loaded with a weight — the **preload** — which **stretches** the muscle |
| **c** | A **stop** placed against the lever prevents further lengthening when an additional weight is added |
| **d** | The additional weight loads the muscle **only after contraction would begin** — *"hence, the term **afterload**"* |
| **e** | On stimulation the muscle contracts **isometrically**, generating force. **Initially the muscle does not shorten** |
| **f** | **When active force is sufficient to lift the afterload, shortening can occur** |

**The velocity of shortening is the slope of the initial length change** — see
[[Force-Velocity Relationship]].

On the **tension-length relationship** panel, **preload sets the starting point on the resting-tension
curve** and **afterload sets the height at which shortening begins** (point e), with **isotonic**
shortening carrying the muscle to point f on the peak-isometric-tension curve.

**Slide 49 makes the payoff explicit:** raise the afterload and **point e moves up**, so **less shortening
remains** — the muscle-level origin of "↑afterload → ↓SV". The PV loop beside it shows the same thing at
chamber scale.

> [!note] Where afterload is "chosen" to be unliftable
> *"Here, afterload was chosen to be so large that the muscle will not be able to shorten and lift the
> weight, **resulting in a forced isometric contraction**."* That is the limiting case Rota illustrated by
> trying to lift a table.

---

### 6. The Law of Laplace and wall stress (slide 50)

$$\text{Thin-walled cylinder (blood vessels): } T = PR
\qquad
\text{Thin-walled sphere: } T = \frac{PR}{2}$$

**Because the heart is not "thin-walled", wall stress (σ) rather than wall tension is measured:**

$$\boxed{\sigma = \frac{PR}{2h}}$$

*"Left ventricular wall stress is **directly proportional to the product of cavity pressure (P) and radius
(R)** and **inversely proportional to wall thickness (h)**."*

> [!warning] The slide and the study guide write this differently
> **Slide 50: σ = PR/2h** — the *spherical* form, T = PR/2, divided by h.
> **Guide, p. 14: σ = T/h**, left generic, after giving both T = PR and T = PR/2.
> **They agree**: substitute the spherical tension into the guide's σ = T/h and you get the slide's PR/2h.
> **Use σ = PR/2h for the left ventricle.** → [[Law of Laplace]]

#### Myocardial compensation — the figure (*Nadruz, 2015*)

*"Elevations in LV cavity pressure (as with aortic stenosis or hypertension) or cavity volume (aortic
regurgitation) cause increases in wall stress. Increases in wall stress are associated with myocardial
hypertrophy."*

| Overload | Wall stress change | Adaptation | Resulting geometry |
|---|---|---|---|
| **Pressure** | ↑σ = **↑P**·r / 2h | **Concentric hypertrophy** | **↑h**, ↓r → σ = ↑P·↓r / ↑2h |
| **Volume** | ↑σ = P·**↑r** / 2h | **Eccentric hypertrophy** | **↑h**, ↑r → σ = P·↑r / ↑2h |

> [!quote] Lecturer's margin note under slide 50
> Laplace's law states that ventricular wall stress is proportional to pressure times radius divided by
> wall thickness: **wall stress = P × r / h**.
> - Wall stress increases when **ventricular pressure rises or chamber radius increases**, and decreases
>   when **wall thickness increases**
> - *"This is why a high-pressure container needs thick walls or a small radius to avoid excessive stress"*
> - In **pressure overload** (aortic stenosis, chronic hypertension), the heart compensates with
>   **concentric hypertrophy**, increasing wall thickness and sometimes decreasing chamber radius
> - In **volume overload** (chronic valvular regurgitation), the ventricle **dilates** and radius
>   increases; over time the heart responds with **eccentric hypertrophy**, increasing myocardial mass and
>   wall thickness to offset the larger chamber
> - *"These remodeling responses are compensatory mechanisms that allow the heart to adapt dynamically to
>   pressure or volume stress and maintain cardiac function over time."*

Rota's engineering intuition: an **oxygen cylinder** holds high pressure with a small radius and thick
wall; a **tanker truck** holds atmospheric pressure with a large radius and thin wall. *"If you put the
pressure that you find in a gas tank into a truck transporting oil, it's going to explode."*

See [[Myocardial Compensation]].

![[Athlete Heart Adaptation.webp]]
*Physiologic vs. pathologic cardiac remodeling*

---

### Key points (slide 51)

- **CO is determined by HR, myocardial contractility, ventricular preload, and afterload.**
- **HR affects ventricular filling time.** Thus, an increase in HR tends to reduce SV, **unless other
  factors (preload and/or contractility) intervene.**
- **The effects of preload, contractility, and afterload can be represented on ventricular Pressure-Volume
  (PV) loops.**

---

### The examinable grid

| Isolated change | LVESV | SV | Stroke work | ESPVR / E<sub>max</sub> | Reserve consumed |
|---|---|---|---|---|---|
| ↑ **Preload** | Unchanged | **↑** | ↑ | Unchanged | **Diastolic** |
| ↑ **Contractility** | **↓** | **↑** | ↑ | **Steeper** | **Systolic** |
| ↑ **Afterload** | **↑** | **↓** | **Unchanged** | Unchanged | — |

---

### Key numbers

| Quantity | Value | Source |
|---|---|---|
| Blockade experiment: control / atropine / propranolol / both | **~60 / ~110–120 / ~50 / ~100 bpm** | Slide 39 |
| Vagal stimulation figure | **7 Hz, 22 s** and **10 Hz, 20 s** | Slide 40 |
| Sympathetic stimulation figure | **20 Hz, 30 s** | Slide 40 |
| NE taken back up by nerve terminals | **~70%** | Slide 40 |
| Atrial pacing range; CO peak | **50–250 bpm**; CO peaks ~**150 bpm** | Slide 41 |
| Cycle / systole / diastole at HR 60, 120, 180 | **1000/400/600**, **500/350/150**, **333/280/53 ms** | Guide p. 14 |
| Diastolic filling time lost, 60 → 120 bpm | **75%** | Guide p. 14 |
| PV loop volume axis (contractility, preload, afterload slides) | **50** and **120 mL** | Slides 43–46 |
| LV stroke work, control vs. norepinephrine | ~**35** → ~**50 g·m** | Slide 42 |
| **σ = PR/2h** · **T = PR** (cylinder) · **T = PR/2** (sphere) | | Slide 50 |

---

### Discrepancies between sources

> [!warning] Flagged
> **Wall-stress formula.** **Slide 50: σ = PR/2h.** **Guide p. 14: σ = T/h**, with T given generically.
> These are consistent once the spherical T = PR/2 is substituted — but only the slide gives the
> **LV-specific** form. **Use σ = PR/2h.** *(The lecturer's own margin note under slide 50 writes
> "wall stress = P × r / h", omitting the 2 — a third rendering. The 2 belongs there for a sphere.)*
> → [[Law of Laplace]]
>
> **Intrinsic modifiers of heart rate.** The **transcript** says *"there are intrinsic modifiers, but you
> don't need to know those."* **Slides 38–39 list them** — [K⁺]ₒ, [Ca²⁺]ₒ, temperature, tissue stretch.
> **Both are recorded above**; treat the slide list as the examinable one and Rota's aside as a steer on
> emphasis.
>
> **Intrinsic heart rate value.** **Slide 39's figure: combined blockade ≈ 100 bpm** (from a control of
> ~60). The **transcript** says *"approximately 100, 110."* The **C2 materials** give the SA node's
> intrinsic rate as **100–120 bpm**. Different illustrative figures for the same phenomenon —
> see [[Intrinsic Heart Rate]].
>
> **Slide 40 is marked "FYI."** Its detail on vagal vs. sympathetic kinetics is flagged by the lecturer as
> background. Recorded here in full, but weight it accordingly.

---

### First Aid cross-reference

> [!note] Page pointers only — *First Aid for the USMLE Step 1* (2023), Section III, Cardiovascular.
> The textbook itself is **not** included in this vault.
>
> | First Aid topic | Page |
> |---|---|
> | Cardiac output variables (stroke volume, contractility, preload, afterload) | **289** |
> | Cardiac oxygen demand | **289** |
> | Cardiac output equations (SV, EF, CO, pulse pressure, MAP) | **290** |
> | Starling curves | **290** |
> | Pressure-volume loops and cardiac cycle | **292** |
> | Pacemaker action potential | **297** *(the I<sub>f</sub> / K<sub>ACh</sub> targets of slide 37)* |
> | Hypertension | **304** *(the afterload example)* |
> | Cardiomyopathies (dilated, hypertrophic, restrictive) | **315** *(compare with concentric/eccentric compensation)* |
> | Heart failure (HFrEF vs HFpEF) | **316** |
>
> **Topics with no direct First Aid Cardiovascular entry:** the **cardiac vs. coupling factor** split; the
> **atrial-pacing** dissociation of HR from CO; the **vagal vs. sympathetic kinetics** of slide 40; the
> **afterloaded-contraction lever** preparation and velocity of shortening; **diastolic and systolic
> reserve volumes**; and **concentric vs. eccentric myocardial compensation** as such.
> **Follow the lecture for these.**

---


#### What First Aid actually says — p. 289, *Cardiac output variables* and *Cardiac oxygen demand*

*Summarised from the source, not quoted.* This page is the four determinants, compressed.

**Stroke volume** — the mnemonic **SV CAP**: SV is affected by **C**ontractility, **A**fterload,
**P**reload. **↑SV** with **↑contractility (anxiety, exercise)**, **↑preload (early pregnancy)**,
**↓afterload**. *"A failing heart has ↓SV (systolic and/or diastolic dysfunction)."*
**Stroke work ∝ SV × MAP** — compare [[Stroke Work]].

**Contractility ↑ with** catecholamines via **β₁** (PKA → phospholamban phosphorylation → ↑SR Ca²⁺ storage;
PKA → Ca²⁺ channel phosphorylation → ↑Ca²⁺ entry → ↑CICR), **↓extracellular Na⁺**, and **digoxin**.
**Contractility ↓ with β₁-blockade (↓cAMP), HF with systolic dysfunction, acidosis, hypoxia/hypercapnia,
non-dihydropyridine Ca²⁺ channel blockers.**

**Preload** ≈ **EDV**, depends on **venous tone and circulating blood volume**; **↓ by venous vasodilators
(nitroglycerin)**.

**Afterload** ≈ **MAP**. *"↑pressure → ↑wall tension per Laplace's law → ↑afterload."* **↓ by arterial
vasodilators (hydralazine)**; **ACE inhibitors and ARBs ↓ both preload and afterload**. And the
compensation: ***"LV compensates for ↑afterload by thickening (hypertrophy) in order to ↓wall stress"***;
**chronic hypertension (↑MAP) → LV hypertrophy** — [[Myocardial Compensation|concentric hypertrophy]].

**Cardiac oxygen demand** is ↑ by: **↑contractility · ↑afterload · ↑heart rate · ↑ventricular diameter**
(via ↑wall tension). Laplace given as:

$$\text{Wall tension} = \text{pressure} \times \text{radius}
\qquad
\text{Wall stress} = \frac{\text{pressure} \times \text{radius}}{2 \times \text{wall thickness}}$$

> [!important] First Aid's wall-stress formula settles the C4 discrepancy
> **σ = PR/2h** — matching **slide 50** exactly, and confirming that the study guide's generic **σ = T/h**
> and the lecturer's margin note **"P × r / h"** are the incomplete renderings. **Use PR/2h.**
> See [[Law of Laplace]].

**p. 290 — Starling curves** gives the family of curves this lecture's preload section builds: **rest →
walking → running** on the normal curve, with **HF** and **HF + positive inotrope** below. Contractility ↑
with **catecholamines, dobutamine, milrinone, digoxin**; ↓ with **loss of functional myocardium (MI),
β-blockers acutely, non-dihydropyridine CCBs, HF**.

> [!note] What First Aid does not have
> The **atrial-pacing dissociation** of HR from CO, the **cycle/systole/diastole timing table**, the
> **vagal-vs-sympathetic kinetics**, and the **afterloaded-contraction lever** are all absent.
> **The lecture is the only source for those.**

### Sources

#### Slides (Part 2, slides 34–51)
`C4 - Control of Cardiac Output and Venous Return (slides).pdf`

#### Spoken lecture transcript
`C4 - Control of Cardiac Output and Venous Return (transcript).pdf`

#### Lesson notes and study guide
`Cardiac Output and Venous Return - Lesson Notes and Study Guide (Belloni).pdf`

### Related

- Module index: [[Cardiovascular/Study Material/Topics/Completed/Cardiovascular - Physiology - Completed|Cardiac Output and Venous Return MOC]]
- **Previous:** [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-1 - Cardiac Output and Venous Return - Basic Concepts and Measurements]]
- **Next:** [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-3 - Cardiac Output and Venous Return - Vascular and Cardiac Function Curves]]
- Study guide: [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|Cardiac Output and Venous Return Lesson Notes and Study Guide]]
- Practice: Cardiac Output and Venous Return Practice Questions
- Concepts: [[Preload]] · [[Afterload]] · [[Contractility]] · [[Autonomic Control of Heart Rate]] ·
  [[Intrinsic Heart Rate]] · [[Law of Laplace]] · [[Myocardial Compensation]] ·
  [[Ventricular Volumes and Reserves]] · [[Stroke Volume]] · [[Stroke Work]] · [[Ejection Fraction]] ·
  [[End-Systolic Pressure-Volume Relationship]] · [[Frank-Starling Law of the Heart]] ·
  [[Length-Tension Relationship]] · [[Force-Velocity Relationship]] · [[Types of Muscle Contraction]] ·
  [[Beta-Adrenergic Receptor Signaling]] · [[Funny Current (If)]] · [[Lusitropy]] ·
  [[Respiratory Effects on Venous Return]] · [[Aortic Stenosis]] · [[Aortic Regurgitation]] ·
  [[Mitral Stenosis]] · [[Cardiac Output]]

![[Cardiac Output.webp]]
*Determinants of cardiac output*

![[PV Loop Normal.webp]]
*SV = EDV − ESV, read directly off the normal pressure-volume loop.*

---
*Content drawn only from the supplied C4 lecture materials. First Aid entries are page pointers only.*

---

![[CV Function Curve Increased VR.webp]]
*Increased venous return shifts the vascular curve up.*

![[CV Function Curve Decreased VR.webp]]
*Decreased venous return shifts the vascular curve down.*

![[CV Function Curve Decreased Contractility copy.webp]]
*Decreased contractility shifts the cardiac curve down.*

## C4-3 — Vascular and Cardiac Function Curves

### Quick navigation

- [Learning objectives (slide 53)](#Learning%20objectives%20%28slide%2053%29)
- [1. The cardiac function curve (slides 54–55)](#1.%20The%20cardiac%20function%20curve%20%28slides%2054%E2%80%9355%29)
- [2. The vasculature (slide 56)](#2.%20The%20vasculature%20%28slide%2056%29)
- [3. The vascular function curve (slides 57–59)](#3.%20The%20vascular%20function%20curve%20%28slides%2057%E2%80%9359%29)
- [4. Guyton plots (slides 60–61)](#4.%20Guyton%20plots%20%28slides%2060%E2%80%9361%29)
- [5. The four interventions (slides 62–68)](#5.%20The%20four%20interventions%20%28slides%2062%E2%80%9368%29)
- [The summary table](#The%20summary%20table)
- [Key points (slide 69)](#Key%20points%20%28slide%2069%29)
- [In-class questions (slides 70–75)](#In-class%20questions%20%28slides%2070%E2%80%9375%29)
- [Key numbers](#Key%20numbers)
- [Discrepancies between sources](#Discrepancies%20between%20sources)
- [First Aid cross-reference](#First%20Aid%20cross-reference)
- [Sources](#Sources)
- [Related](#Related)

> [!info] About this note
> Part 3 of four, and **the core of the module**. Synthesised from **slides 53–75** of the *Control of
> Cardiac Output and Venous Return* deck (**Marcello Rota, PhD**), including the lecturer's typed bullet
> blocks under slides 55, 58, 60, 66 and 68; the transcript of the in-person session; and the *Lesson Notes
> and Study Guide* adapted from **Francis L. Belloni, PhD**, pp. 18–23.

### Learning objectives (slide 53)

At the conclusion of this presentation, participants will be able to:

- **Define the cardiac function curve**
- **Define the vascular function (or venous return) curve**
- **Discuss Guyton plots and show how they can be used to analyze CO and VR regulation**

![[CV Function Curve Normal.webp]]
*The normal baseline Guyton plot.*

![[CV Function Curve Decreasing Venous Return.webp]]
*A worked Guyton equilibrium shift — venodilation lowering venous return.*

![[CV Function Curve Increased Contractility copy.webp]]
*Increased contractility shifts the cardiac curve up.*

---

### 1. The cardiac function curve (slides 54–55)

**A plot of the relationship between cardiac output of the left ventricle and right atrial pressure**,
*"based on the Frank-Starling relationship for the left ventricle."*

> [!important] Why RAP is on the x-axis
> *"As right atrial pressure increases, **end-diastolic volume and end-diastolic fibre length increase**, a
> factor that produces increases in stroke volume and cardiac output."*
>
> **RAP or [[Central Venous Pressure|CVP]] are used for the x axis** — printed under both figures. The two
> are interchangeable because there is little or no resistance between the large intrathoracic veins and
> the RA.

**Axes on slide 54:** RAP **−2 to +10 mmHg**; CO **0 to 10 L/min**, with the curve **plateauing at ~9 L/min**
above about +4 mmHg.

> [!quote] Lecturer's margin note under slide 54
> **"If I increase the preload, my cardiac output is going to be increased."**

#### What moves it (slide 55)

*"The cardiac function curves are altered by conditions affecting CO, such as **heart rate, contractility
and afterload**."*

| Intervention | Shift |
|---|---|
| **Positive inotropic effect** | **Up** |
| **Negative inotropic effect** | **Down** |
| ↑ Afterload | Down |
| ↑ Heart rate | Either way — see [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes\|C4-2 - Cardiac Output and Venous Return - Factors Affecting Cardiac Output]] |

> [!quote] Lecturer's margin note under slide 55
> An **inotropic effect** refers to a change in the force or speed of the heart's muscular contractions.
> - **Positive inotropes** increase contraction strength to boost cardiac output — *"commonly used for
>   heart failure"*
> - **Negative inotropes** decrease contraction strength to rest the heart — *"used for hypertension or
>   chest pain"*
>
> And on the four determinants:
> - Increasing HR can initially increase CO, but if the rate becomes too high, diastolic filling time
>   shortens, EDV falls, SV decreases, and **CO can eventually drop**
> - Increasing contractility increases SV and CO at the same preload because the ventricle ejects more
>   effectively
> - **In contrast, increasing afterload decreases CO at the same preload**, because the ventricle must
>   generate more pressure to overcome arterial resistance, *"leaving less effective force or energy
>   available for blood ejection and reducing stroke volume"* — annotated *"(not for me ;))"*

---

### 2. The vasculature (slide 56)

*Guyton and Hall*, with the blood-volume distribution that makes the rest of this part make sense:

| Compartment | % of total blood volume |
|---|---|
| **Pulmonary circulation** | **9%** |
| **Heart** | **7%** |
| **Systemic circulation** | **84%** |
| — arteries | 13% |
| — arterioles and capillaries | 7% |
| — **veins, venules, and venous sinuses** | **64%** |

**Functions, by vessel class:**

- **Arteries** — transport blood under high pressure to the tissues
- **Arterioles** — *"the last small branches of the arterial system; they act as **control conduits**
  through which blood is released into the capillaries."* Strong muscular walls that can **close the
  arterioles completely** or, by relaxing, **dilate the vessels severalfold**. **Arterioles greatly
  contribute to total peripheral resistance (TPR).**
- **Capillaries** — exchange of fluid, nutrients, electrolytes, hormones and other substances
- **Venules** — collect blood from capillaries and coalesce into larger veins
- **Veins** — conduits back to the heart, and **a major reservoir of extra blood**. *"Because the pressure
  in the venous system is low, the venous walls are thin. Even so, they are muscular enough to contract or
  expand and thereby serve as a **controllable reservoir** for the extra blood, either a small or a large
  amount, depending on the needs of the circulation."*

Rota's image for the 64%: *"the venous system is the reservoir — like the basement, where you can put stuff
and accumulate things, and if you need them, take them out."*

See [[Total Peripheral Resistance]] and [[Venoconstriction and Venodilation]].

---

### 3. The vascular function curve (slides 57–59)

![[CV Function Curve Shifts.webp]]
*Vascular function curve shifts, and what drives each.*

**Depicts the relationship between venous return and right atrial pressure.**

$$CO = VR = \frac{AoP - RAP}{TPR}$$

> [!abstract] The logic, from the slide
> *"Venous return is blood flow through the systemic circulation and back to the right heart. Venous return
> is driven by a pressure gradient. **The lower the pressure in the right atrium, the higher the pressure
> gradient** between the systemic arteries and the right atrium, **and the greater the venous return**."*

**Axes:** RAP **−2 to +10 mmHg**; VR **0 to 10 L/min**. The line falls from ~**7 L/min** at RAP 0 to zero at
about **+7 mmHg**.

> [!quote] Lecturer's margin note under slide 58
> Venous return is **inversely related** to right atrial pressure because blood flows down a pressure
> gradient from the systemic veins into the right atrium.
> - When RAP is **high**, it **opposes** blood flow back to the heart and reduces the gradient, so venous
>   return **decreases**
> - When RAP is **lower**, the gradient is greater, **promoting venous return and increasing cardiac
>   filling**

#### The flat portion (slide 58)

> [!important] Why the curve goes flat at negative RAP
> *"The flat portion of the vascular function curve occurs when **RAP becomes negative**. At negative
> values **veins collapse**, preventing any further increase in venous return."*
>
> Rota's shorthand, written as a margin note on the slide: **"Negative pressure = sucking = no blood
> flow"** — annotated *"(again…not for me ;)"*.
>
> **Practical use:** on a [[Guyton Plot|Guyton plot]], **the curve with the flat portion is the vascular
> one.** That is how you tell the two apart under exam pressure.

![[CV Function Curve Increased Contractility.webp]]
*Increased contractility shifts the cardiac function curve, moving the intersection with the venous return curve.*

#### Mean circulatory pressure (slide 59)

**The slide's figure puts a red ✗ through the pump** — the circulation stopped.

> [!abstract] Definition, verbatim
> **Mean circulatory pressure (mean systemic filling pressure): right atrial pressure when venous return is
> zero.**
>
> *"Mean circulatory pressure is the pressure that would be measured throughout the cardiovascular system
> **if the heart were stopped**. When pressures are equal throughout the vasculature, there is no blood
> flow, and therefore venous return is zero (there is no pressure gradient or driving force)."*

On this curve it is the **x-intercept**, at about **+7 mmHg**. See [[Mean Circulatory Pressure]].

![[CV Function Curve Exercise or Upward-Shift.webp]]
*Transfusion/venoconstriction raises MSFP, shifting the venous return curve upward in parallel.*

The study guide adds the derivation: veins are **~19–20× more compliant** than arteries, so as blood shifts
arteries → veins, **P<sub>v</sub> rises 1 mmHg for every 19 mmHg P<sub>a</sub> falls** — converging at 7 mmHg. Formally
**P<sub>mc</sub> = V/C**. See [[Vascular Compliance]].

---

### 4. Guyton plots (slides 60–61)

**Both curves on one graph.** *"The cardiac function and venous function curves are useful for
understanding the complex interactions that occur in the intact cardiovascular system."*

> [!important] The equilibrium point, defined on the slide
> *"When the cardiovascular system is represented by a given pair of cardiac and vascular function curves,
> **the intersection of these two curves defines the equilibrium point of that system**. The coordinates of
> this equilibrium point represent the values of cardiac output and central venous pressure at which the
> system tends to operate."*
>
> Callout on the figure: *"In the steady state, the volume of blood the left ventricle ejects as cardiac
> output equals the volume it receives in venous return. **CO = VR**."*

**Axes:** CVP **−2 to +10 mmHg**; CO or VR **0 to 10 L/min**. Equilibrium at about **CO 5 L/min, CVP +2 mmHg**.

> [!note] The axes are the *same* on a Guyton plot — which is the point
> Both curves are drawn with **CVP on x and CO/VR on y**. Note that the standalone vascular function curve
> in the study guide (Fig. 19.3) is drawn the *other* way round, with CO as the independent variable —
> so **P<sub>mc</sub> is the y-intercept there and the x-intercept here**. Same quantity, two orientations.
> The guide flags this explicitly; the slides use the Guyton orientation throughout.

#### Response to a sudden change (slide 61)

> [!abstract] The stability argument
> *"If CVP increases to point A, this will increase cardiac output (point B), resulting in a small
> reduction of CVP from **B to C** (because additional blood is transferred from **veins to arteries**).
> Reduced CVP will lead to gradual reduction in CO in subsequent beats **till the equilibrium point is
> reached**."*
>
> *"The equilibrium point (intersect of the two curves) satisfies the requirements of the cardiac and
> vascular function curves **simultaneously**. At the equilibrium point, cardiac output equals venous
> return, and the system is stable."*

**Any displacement self-corrects back to the intersection.** The guide's numbers: displace CVP to 4 mmHg,
CO jumps to 7 L/min, and the point walks back to CO 5, CVP 2.

---

> [!info] Cardio Pictures supplement
> Visual reinforcement for this section; professor slides and lecture wording above remain first-line.

![[Cardiac and vascular function curves.webp|900]]
*Supplemental Cardio Pictures — Supplemental Guyton-style function-curve shifts.*

### 5. The four interventions (slides 62–68)

#### Increased contractility — positive inotropy (slide 62)

*"Positive inotropic agents produce an increase in contractility resulting in an increase in stroke volume
and an increase in cardiac output for any level of right atrial pressure. Thus, the cardiac function curve
shifts upward. **Changes in contractility do not affect the vascular function curve.**"*

**A → B → C:**

1. From equilibrium **A**, increased contractility raises CO at the same RAP → **B**
2. *"Because **more blood is transferred from veins to arteries** with the increased CO, RAP is slightly
   reduced"*
3. *"Reduced preload (RAP) leads to a **reduction in CO**. The system moves from **B to C**, the new
   equilibrium point."*

> [!important] Cardiac stimulation is self-limiting
> The heart pumping harder **drains the very reservoir that supplies its preload**. Net CO is higher than
> baseline but **lower than the initial jump**, and **CVP ends up lower than it started**. This is why
> exercise requires vascular changes too — see
> [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-4 - Cardiac Output and Venous Return - Integrated Examples]].

#### Decreased contractility — negative inotropy (slide 63)

The mirror image. *"Because **less** blood is transferred from veins to arteries with the decreased CO,
**RAP is slightly increased**. Increased preload (RAP) leads to an increase in CO. The system moves from
**B to C**."*

**Net: lower CO at a higher CVP.** That combination — **CO down, CVP up** — is the signature of a
**depressed cardiac function curve**.

> [!quote] Lecturer's margin note under slide 60
> Increasing contractility, such as with norepinephrine, shifts the cardiac function curve upward because
> the heart becomes a stronger pump.
> - *"This changes the cardiac function curve **but not the vascular function curve**"*
> - Initially CO increases while the vascular curve remains unchanged, *"but the new equilibrium does not
>   remain at the same right atrial pressure"*
> - *"Because the stronger heart pumps more blood out of the right atrium, right atrial pressure gradually
>   falls until a new equilibrium is reached at a **higher cardiac output and a lower right atrial
>   pressure**"*

#### Increased blood volume — hypervolemia (slide 64)

*"The vascular function curve is affected by variations in total blood volume. **The cardiac function curve
is not.**"*

- **P<sub>mc</sub>** — *"the pressure measured throughout the cardiovascular system during cardiac standstill
  (CO = VR = 0), is increased with increase in blood volume. The increase in P<sub>mc</sub> depends **only on total
  vascular compliance and blood volume** (P<sub>mc</sub> = V/C)."*
- *"With changes in blood volume, **slope of the vascular function curve is not affected**. Slope of the
  vascular function curve is affected with changes in total peripheral resistance (TPR)."*

**A → B → C → D:** increased volume raises RAP (**B**) → increased CO (**C**) → more blood shifted veins to
arteries slightly reduces RAP → new equilibrium **D**, *"where both cardiac output and right atrial pressure
are increased."*

#### Decreased blood volume — hypovolemia (slide 65)

Symmetric: P<sub>mc</sub> **decreases** (hypovolemia, e.g. **hemorrhage**), slope unaffected, and *"in the new steady
state, the cardiac and vascular function curves intersect at a new point at which **both cardiac output and
right atrial pressure are reduced**."*

#### Venoconstriction and venodilation (slide 66)

> [!important] Venoconstriction ≡ transfusion; venodilation ≡ hemorrhage
> **Venoconstriction** *"has the same effect as adding blood volume. Instead of more blood in the same
> capacity container, you would have the **same amount of blood in a smaller container**."* Result:
> **(a) an increase in P<sub>mc</sub>**, and **(b) a parallel upward shift in the vascular function curve.**
>
> **Venodilation** *"would have the same effect as reducing blood volume… the same amount of blood in a
> **larger container**."* Result: **(a) a decrease in P<sub>mc</sub>**, and **(b) a parallel downward shift.**

> [!warning] The assumption behind "parallel", stated in italics on the slide
> *"It is important to note that we are **assuming** here that changes in venous vascular tone
> (venoconstriction or venodilation) have **no effect on the TPR** (the 'parallel' nature of the shifts in
> the vascular function curve)."*
>
> *"Veins **do**, of course, contribute to the TPR, but their contribution is relatively small. It is the
> **arterioles** that are mostly responsible for TPR or, rather, responsible for most of the TPR. So, as a
> simplifying assumption for the purpose of understanding this vascular function analysis, we can ignore
> the contribution of veins to the TPR **even though we know that their contribution is not zero**."*
>
> This is exactly what practice **Q3** tests.

> [!quote] Lecturer's margin note under slide 66
> Venoconstriction and vasoconstriction **affect different vascular beds and therefore have different
> effects on circulation**.
> - **Venoconstriction** = constriction of **veins**, which **decreases venous capacitance** and pushes more
>   blood back toward the heart, **increasing venous return, preload, and cardiac output**
> - **Vasoconstriction** usually refers to constriction of **arterioles**, which **increases TPR and
>   afterload**, making it harder for blood to flow and harder for the heart to eject
> - **Arteriolar vasodilation decreases TPR**, allowing blood to flow more easily

#### Changes in TPR (slides 67–68)

> [!danger] TPR is the only intervention that moves **both** curves
> **"Both cardiac and vascular function curves are affected by variations in TPR."**
>
> **Increased TPR** (constriction of arterioles, **not veins**) — *"cause an increase in arterial pressure
> by 'holding' blood in the arteries":*
> 1. *"The increase in arterial pressure produces an **increase in afterload on the heart**, which
>    decreases cardiac output. Thus, with increased TPR, the **cardiac function curve shifts downward** as a
>    result of the increased afterload."*
> 2. *"The increase in TPR produces a **counterclockwise rotation** of the vascular function curve. This
>    rotation means that **less blood returns to the heart for a given right atrial pressure** — venous
>    return is decreased."*
>
> **Result: a new steady state at which both CO and VR are decreased.**
> **Note that P<sub>mc</sub> is *not* altered by changes in TPR.**
>
> **Decreased TPR** (dilation of arterioles) — arterial pressure and afterload fall, so the **cardiac
> function curve shifts upward**; the vascular curve rotates **clockwise**, so **venous return is
> increased**. New steady state with **both CO and VR increased**.
>
> *"The change in slope of the vascular function curve depends on the extent of the change in TPR."*

> [!note] Rotation direction depends on which orientation you are looking at
> On the **Guyton orientation used by the slides** (CVP on x), **↑TPR rotates counterclockwise**. The study
> guide notes this is *"opposite from the clockwise rotation we saw earlier"* on the standalone vascular
> function curve, *"because we have shifted the x- and y- axes."* **Same physiology, mirrored picture.**

---

### The summary table

| Intervention | Cardiac curve | Vascular curve | P<sub>mc</sub> | Final CO | Final CVP |
|---|---|---|---|---|---|
| ↑ **Contractility** (positive inotropy) | **Up** | Unchanged | Unchanged | **↑** | **↓** |
| ↓ **Contractility** (negative inotropy) | **Down** | Unchanged | Unchanged | **↓** | **↑** |
| **↑ Blood volume** / **venoconstriction** | Unchanged | **Parallel ↑ shift** | **↑** | **↑** | **↑** |
| **↓ Blood volume** / **venodilation** | Unchanged | **Parallel ↓ shift** | **↓** | **↓** | **↓** |
| **↑ TPR** (vasoconstriction) | **Down** | **Rotates CCW** | **Unchanged** | **↓** | ~unchanged |
| **↓ TPR** (vasodilation) | **Up** | **Rotates CW** | **Unchanged** | **↑** | ~unchanged |

> [!tip] Two rules that answer most graph questions
> 1. **Parallel shift = volume or venous tone. Rotation = TPR.** Check P<sub>mc</sub> (the x-intercept): moved →
>    volume/venous; unmoved → TPR.
> 2. **Contractility moves CO and CVP in *opposite* directions.** Volume moves them in the *same*
>    direction. Read both coordinates of the new equilibrium and you can name the intervention.

---

### Key points (slide 69)

- The cardiac function and venous function curves are useful for understanding **the complex interactions
  that occur in the intact cardiovascular system**
- The **cardiac function curve** is a plot of CO of the LV against right atrial (or central venous)
  pressure. Based on the **Frank-Starling mechanism**, and **modified by changes in heart rate,
  contractility, and afterload**
- The **vascular function curve** is a plot of venous return against right atrial (or central venous)
  pressure. **Modified by changes in blood volume, venoconstriction, and total peripheral resistance**
- **The intersection of the two curves (equilibrium point) determines the steady-state CO** for a given set
  of conditions — *"such as the baseline state, hemorrhage, exercise, and heart failure"*

---

### In-class questions (slides 70–75)

**Q (slides 70–71): Solid curves and equilibrium A represent a normal resting state. The dotted *cardiac*
function curve and new equilibrium **B** is most likely the result of:** ✅ **C — increased contractility
(inotropy).**

*Reasoning:* the **cardiac** curve moved (so it is not a volume or TPR change alone), it moved **up** (so
not heart failure), and B sits at a **higher CO and lower RAP** — the signature of positive inotropy. If it
were increased TPR, the **vascular** curve would have rotated as well.

**Q (slides 72–73): The dotted *vascular* function curve and new equilibrium **D** represent a change in:**
✅ **A — blood volume (transfusion).**

*Reasoning:* the vascular curve has shifted **parallel** and to the right — **P<sub>mc</sub> has increased** — with
the cardiac curve untouched. A TPR change would have **rotated** it and moved the cardiac curve too;
increased contractility would have moved the **cardiac** curve.

**Q (slides 74–75): The RED point identifies RAP and CO for a normal individual. An acute myocardial
infarction (reduced inotropy) *without alterations of vascular function* would be represented by which
point?** ✅ **A — Point A.**

*Reasoning, following Rota:* start from the red point. **The vascular function curve is unchanged**, so the
answer must lie **on the same vascular curve**. Reduced inotropy means a **lower CO for the same preload**,
so move **down** that curve. Axes: CO/VR 0–15 L/min, RAP 0–20 mmHg with the vascular curve intercepting
near **7 mmHg**.

- **Point E** is wrong — *"here you need to have an increase in contractility, and also you have a change in
  the vascular function curve"*
- **Point C** is wrong — it sits on the same cardiac function curve, but an infarction **must** produce a
  new (lower) cardiac curve; and C also sits on a changed vascular curve

> [!note] Rota's steer on what is examined
> *"All of the exam questions will be focused on the **cardiac function curve**, even though you will also
> have the vascular function curve."* And of a vascular-function question: *"those will not be on the exam
> — for my part."*
>
> **Treat the vascular function curve as necessary for understanding the Guyton plot, and the cardiac
> function curve as directly examinable.**

---

### Key numbers

| Quantity | Value | Source |
|---|---|---|
| Cardiac function curve axes; plateau | RAP **−2 to +10 mmHg**, CO **0–10 L/min**; plateau ~**9 L/min** | Slide 54 |
| Vascular function curve: max VR at RAP 0 | ~**7 L/min** | Slides 57–59 |
| **Mean circulatory pressure (x-intercept)** | ~**+7 mmHg** | Slide 59 |
| Equilibrium point | **CO 5 L/min, CVP +2 mmHg** | Slides 60–61, guide |
| Blood volume: pulmonary / heart / systemic | **9% / 7% / 84%** | Slide 56 |
| Systemic: arteries / arterioles+capillaries / **veins** | **13% / 7% / 64%** | Slide 56 |
| Venous : arterial compliance | **19–20 : 1** | Guide pp. 5, 18 |
| Model TPR; ΔP required for CO 5 | **20 mmHg/L/min**; **100 mmHg** | Guide p. 18 |
| MI question axes | CO/VR **0–15 L/min**, RAP **0–20 mmHg** | Slide 74 |
| **P<sub>mc</sub> = V/C** · **CO = VR = (AoP − RAP)/TPR** | | Slides 59, 57 |

---

### Discrepancies between sources

> [!warning] Flagged
> **The vascular function curve is drawn with opposite axes in the two sources.** The **slides** use the
> **Guyton orientation throughout** (CVP on x, VR on y), so **P<sub>mc</sub> is the x-intercept**. The **study
> guide** first builds the curve with **CO as the independent variable** (Fig. 19.3, P<sub>mc</sub> on the y-axis),
> then flips it for the Guyton plot and says so. **Both are correct; the quantity is the same.** The
> consequence is that **rotation directions reverse** between the two pictures — ↑TPR is *counterclockwise*
> on the slides' orientation. → [[Vascular Function Curve]]
>
> **Fig. 19.7 in the guide contradicts itself on the starting CVP.** Its text sets **Point A at
> CVP = 2 mmHg**, then describes the new equilibrium as *"slightly below 1 mmHg, reduced from the starting
> level of **4** mmHg."* **2 mmHg is consistent with the slides and with every other figure**, so read the
> starting CVP as 2. The physiological claim is unaffected. → [[Guyton Plot]]
>
> **The guide's baseline arterial pressure is internally inconsistent.** p. 18 sets CO = 5 and TPR = 20,
> *"therefore requiring a ΔP = 100 mmHg"*, then says *"assume P<sub>a</sub> = **120** mmHg and P<sub>v</sub> = 2 mmHg"* —
> but 120 − 2 = 118. The next paragraph works from **P<sub>a</sub> = 102**, which *is* consistent. **Read the
> baseline P<sub>a</sub> as 102 mmHg.** → [[Vascular Function Curve]]
>
> **Unit slips in the guide.** p. 19: *"for a CO = 1 **mmHg**"* — should be **1 L/min**. The transcript
> gives the equilibrium CO as *"5 milliliters per minute"* — it is **5 L/min** throughout.

---

### First Aid cross-reference

> [!note] Page pointers only — *First Aid for the USMLE Step 1* (2023), Section III, Cardiovascular.
> The textbook itself is **not** included in this vault.
>
> | First Aid topic | Page |
> |---|---|
> | Cardiac output variables (stroke volume, contractility, preload, afterload) | **289** |
> | Cardiac output equations (SV, EF, CO, pulse pressure, MAP) | **290** |
> | Starling curves | **290** |
> | Resistance, pressure, flow | **291** |
> | **Cardiac and vascular function curves** | **291** |
> | Normal resting cardiac pressures | **300** |
> | Hypertension | **304** *(the ↑TPR intervention)* |
> | Myocardial infarction | **308** *(the negative-inotropy question, slides 74–75)* |
>
> **Topics with no direct First Aid Cardiovascular entry:** **mean circulatory pressure**; the
> **construction** of the vascular function curve and the 19:1 compliance argument; the **Guyton plot** and
> its equilibrium analysis; the **flat portion** from venous collapse; **venoconstriction vs. venodilation**
> as distinct from vasoconstriction; and the **blood-volume distribution table**.
> **Follow the lecture for these.**

---


#### What First Aid actually says — p. 291, *Cardiac and vascular function curves*

*Summarised from the source, not quoted.* **This is the single closest page in the chapter to any lecture
in the vault** — it is this lecture, compressed to a third of a page.

First Aid draws **three panels** (Δinotropy, Δvolume/venous tone, ΔTPR) and states the equilibrium
principle in one line:

> ***"Intersection of curves = operating point of heart (i.e., venous return and CO are equal, as
> circulatory system is a closed system)."***

Its table of the three interventions, with clinical examples the lecture does not give:

| Graph | Effect | ⊕ Examples | ⊖ Examples |
|---|---|---|---|
| **Inotropy** | Δcontractility → Δ SV → altered CO/VR **and RAP** | Catecholamines, **dobutamine, milrinone, digoxin**, exercise | **HFrEF**, **narcotic overdose**, sympathetic inhibition |
| **Venous return** | Δcirculating volume → ΔRAP → ΔSV → ΔCO | Fluid infusion, sympathetic activity, **arteriovenous shunt** | **Acute hemorrhage**, **spinal anesthesia** |
| **Total peripheral resistance** | ΔTPR → ΔCO; **change in RAP unpredictable** | **Vasopressors** | **Exercise**, arteriovenous shunt |

> [!important] Two things First Aid adds
> **1. "Change in RAP unpredictable" for TPR.** The lecture says CVP *"changes little"* and that the end
> point *"depends on the relative effects on the two curves."* First Aid says the same thing more bluntly.
> It is the only one of the three interventions with an indeterminate CVP — because it is the only one that
> **moves both curves**. See [[Guyton Plot]].
>
> **2. Changes come in combinations, not singly.** *"Changes often occur in tandem, and may be
> **reinforcing** (e.g. exercise ↑inotropy and ↓TPR to maximize CO) or **compensatory** (e.g. HF ↓inotropy
> → fluid retention to ↑preload to maintain CO)."* That is exactly
> [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-4]]'s two scenarios, named as a
> general principle.
>
> Note also that First Aid labels the vascular curve's intercept **"mean systemic pressure"** where the
> lecture says **mean circulatory pressure / mean systemic filling pressure**. Same quantity — see
> [[Mean Circulatory Pressure]].

**p. 290 also gives MAP two ways:** **MAP = CO × TPR**, and **MAP ≈ ⅔ DBP + ⅓ SBP = DBP + ⅓ PP.**

### Sources

#### Slides (Part 3, slides 53–75)
`C4 - Control of Cardiac Output and Venous Return (slides).pdf`

#### Spoken lecture transcript
`C4 - Control of Cardiac Output and Venous Return (transcript).pdf`

#### Lesson notes and study guide
`Cardiac Output and Venous Return - Lesson Notes and Study Guide (Belloni).pdf`

### Related

- Module index: [[Cardiovascular/Study Material/Topics/Completed/Cardiovascular - Physiology - Completed|Cardiac Output and Venous Return MOC]]
- **Previous:** [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-2 - Cardiac Output and Venous Return - Factors Affecting Cardiac Output]]
- **Next:** [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-4 - Cardiac Output and Venous Return - Integrated Examples]]
- Study guide: [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|Cardiac Output and Venous Return Lesson Notes and Study Guide]]
- Practice: Cardiac Output and Venous Return Practice Questions
- Concepts: [[Cardiac Function Curve]] · [[Vascular Function Curve]] · [[Guyton Plot]] ·
  [[Mean Circulatory Pressure]] · [[Central Venous Pressure]] · [[Total Peripheral Resistance]] ·
  [[Vascular Compliance]] · [[Venoconstriction and Venodilation]] · [[Venous Return]] ·
  [[Cardiac Output]] · [[Ohms Law and Driving Force]] · [[Frank-Starling Law of the Heart]] ·
  [[Preload]] · [[Afterload]] · [[Contractility]] · [[Cardiovascular/Lecture/C1 Cardiac and Vascular Muscle - Detailed Notes|Types of Smooth Muscle]] ·
  [[Metabolic Regulation of Vascular Tone]]

![[CV Function Curve Decreased Contractility.webp]]
*Decreased contractility shifts it down*

![[Cardiac Output.webp]]
*Determinants of cardiac output*

![[CV Function Curve Decreasing Venous Return.webp]]
*A downward shift of the venous return curve — decreased venous return.*

![[PV Loop Increased Contractility .webp]]
*Increased contractility steepens ESPVR (↓ESV, ↑SV)*

![[PV Loop Increased Preload.webp]]
*Increased preload widens the loop (↑EDV, ↑SV)*

![[PV Loop Decreased Afterload.webp]]
*Decreased afterload (↓ESV, ↑SV)*

---
*Content drawn only from the supplied C4 lecture materials. First Aid entries are page pointers only.*

---

## C4-4 — Integrated Examples: Hemorrhage, Exercise and Heart Failure

> [!info] About this note
> Part 4 of four. Synthesised from **slides 76–84** of the *Control of Cardiac Output and Venous Return*
> deck (**Marcello Rota, PhD**), the transcript of the in-person session, and the *Lesson Notes and Study
> Guide* adapted from **Francis L. Belloni, PhD**, pp. 24–26.
>
> This part applies the [[Guyton Plot|Guyton plot]] built in
> [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-3 - Cardiac Output and Venous Return - Vascular and Cardiac Function Curves]] to three whole-body
> scenarios. **It is the highest-yield part of the module.**

![[CV Function Curve Increased Contractility.webp]]
*Increased contractility shifts the cardiac function curve, moving the intersection with the venous return curve.*

> [!note] The study guide hands this section back to you
> *"These three examples are discussed in lecture and in Chapter 19 of Berne and Levy. **Make your own
> notes** to explain the changes that occur with each cardiovascular challenge and compensatory response."*
> This note is that work, done from the slides, the guide's figures and the transcript.

### Learning objective (slide 77)

- **Report alterations of cardiac and venous function curves with hemorrhage, exercise, or heart failure**

---

### 1. Hemorrhage (slide 78)

*Mohrman and Heller, Cardiovascular Physiology.* Axes: **CVP −2 to +10 mmHg**, **CO 0–10 L/min**.

#### The sequence

| Step | What changes | Point | CO |
|---|---|---|---|
| **Baseline** | Normal cardiac and venous function curves intersect | **A** | **5 L/min**, CVP **2 mmHg** |
| **1. Blood loss** | Blood volume ↓ → **peripheral venous pressure falls** → venous function curve **shifts left** | **B** | **~3 L/min** — *"reduced CO because of reduced preload"* |
| **2. Cardiac compensation** | *"Subnormal CO evokes cardiovascular **compensatory mechanisms including increased cardiac sympathetic nerve activity**, which shifts the heart's operation to a cardiac function curve that is higher than normal"* | **C** | **~4 L/min** |
| **3. Vascular compensation** | *"Another compensatory mechanism evoked by blood loss is **increased activity of the sympathetic nerves leading to veins**, causing a **rightward shift of the venous function curve**"* | **D** | **~5 L/min** |

> [!important] The two crucial observations
> **1. From B to C, CO increases (3 → 4 L/min) but causes a *further decrease* in CVP.** The slide states
> the reason explicitly: **"cardiac sympathetic nerves do not affect the venous function curve."** The
> heart pumping harder drains the venous reservoir — exactly the self-limiting behaviour of
> [[Cardiac Function Curve|cardiac stimulation]] alone.
>
> **2. The final preload is LOWER than baseline.** *"Point D illustrates that **near normal cardiac output
> can be sustained in the face of blood loss** by the combined effect of peripheral and cardiac
> adjustments."* But CO is restored **at the cost of** a reduced CVP — the lost preload has been traded for
> increased [[Contractility|contractility]].

![[CV Function Curve Decreased Contractility.webp]]
*Decreased contractility shifts it down*

> [!warning] The slide's own caveat on the step-by-step presentation
> *"Note: separating the response to hemorrhage into distinct, progressive steps is a conceptualization for
> appreciating the individual effects of the different processes involved, **which occur simultaneously**.
> In reality, the actual course of a patient's net response to hemorrhage would follow **nearly a straight
> line from point A to point D**."*
>
> The study guide says the same, and adds: if the hemorrhage is severe enough, **↑TPR** is recruited to
> defend [[Mean Arterial Pressure|MAP]], which *would* change the **slope** of the vascular curve — not
> shown in this figure.

![[Blood Pressure.webp]]
*The arterial pressure waveform and its components*

**The guide's P<sub>mc</sub> values:** baseline **7 mmHg** → acute hemorrhage **4 mmHg** → after venoconstriction
**≈5.5 mmHg**. Its PV-loop panel uses **brown = control, green = uncompensated, red = after myocardial
compensation**.

#### On the wards — practice Q4–Q6

The ashen, cold, clammy patient with **HR 120, BP 80/60**. **Pulse pressure of only 20 mmHg ⇒ low stroke
volume** ([[Pulse Pressure]]). The answer key accepts **C or D**: D if you credit the sympathetic-enhanced
cardiac curve, C if her still-very-low BP means CO is more depressed than D suggests. Worked in
Cardiac Output and Venous Return Practice Questions.

---

### 2. Strenuous exercise (slides 79–81)

*Berne and Levy, Physiology 7th edition.* Axes: **CVP −4 to +24 mmHg**, **CO 0–25 L/min**.

#### The two limbs

> [!abstract] Cardiac response
> *"Cardiac responses to exercise are based on **sympathetic stimulation, resulting in increases in both
> heart rate and contractility**. The enhanced cardiac function curve (dashed line) reflects those
> changes."*

**Vascular changes** — three of them, listed on the slide:

- **(a) Arteriolar vasodilatation (reduced TPR)** in the **active muscles, heart and skin** circulations
- **(b) Venoconstriction** — *"same effects as hypervolemia on the vascular function curve"*
- **(c) Shifts in blood volume from the periphery towards the heart** due to the
  **[[Skeletal Muscle Pump|skeletal muscle pump]]** and **[[Respiratory Effects on Venous Return|respiratory
  activity]]**

*"All of this results in the altered vascular function curve (dashed line) with its **altered slope** (due
to reduced TPR) and **right-shifted P<sub>mc</sub>** (now = **20 mmHg** in this example, due to venoconstriction).
**CO is shifted from point A (5 L/min) to point B (~22 L/min)**. This is a significant increase."*

> [!important] Note which curve gets which change
> **Slope** ← reduced TPR. **P<sub>mc</sub>** ← venoconstriction. Exercise is the one scenario where the vascular
> curve is **both rotated and shifted**, which is why it can support so large a CO. Compare hemorrhage,
> where only the intercept moves.

#### The PV loop in exercise (slide 80)

Axes: **LV volume 0–150 mL**, **LV pressure 0–160 mmHg**. Red = exercise, dashed grey = control.

*"With respect to the Control PV loop, the red PV loop (Exercise) shows **greater preload** (increased LV
end-diastolic volume), **greater contractility** (slope of the end-systolic PV relationship, ESPVR),
**reduced end-systolic volume**, **greater stroke volume**, and **greater stroke work**."*

> [!danger] The counterintuitive line, printed on the slide
> *"Note also that, **despite the expected decrease in TPR, the afterload during exercise is increased**,
> concomitant with the increase in mean arterial pressure (**both systolic and diastolic in the aorta are
> increased**)."*
>
> So exercise raises **preload, contractility *and* afterload** simultaneously — and stroke volume rises
> anyway, because the first two outweigh the third. This is the standing counterexample to
> "↑afterload → ↓SV", which holds only for an **isolated** change.

#### Graded exercise — the variables (slide 81)

Effects of different levels of work (**0–900 kg·m/min**) on eight variables:

| Variable | Direction | Slide's reason |
|---|---|---|
| **Heart rate** | **↑** | To 180 bpm |
| **Stroke volume** | **↑** | *"because of increased contractility and increased preload"* |
| **Cardiac output** | **↑** | To ~25 L/min |
| **Arterial pressure** — systolic, diastolic **and mean** | **↑** | *"because the increase in CO influences more arterial pressure than the reduction in total TPR"* |
| **[[Pulse Pressure\|Pulse pressure]]** | **↑** | *"an indicator of the increased SV"* |
| **Total peripheral resistance** | **↓** | *"skeletal muscle, heart, skin"* |
| **Oxygen consumption (V̇_O₂)** | **↑** | To ~1600 mL/min |
| **Arteriovenous oxygen difference** | **↑** | *"O₂ extraction, mostly from skeletal muscle, which has very small extraction at rest"* |

> [!tip] This slide closes the loop on the [[Fick Principle|Fick principle]]
> The **a-v O₂ difference widens** during exercise. That is precisely why, in the guide's Fick Example 2,
> **V̇_O₂ triples while CO only doubles** — demand is met by *both* more flow *and* more extraction.
> Slide 81 is the physiological evidence for the arithmetic in
> [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-1 - Cardiac Output and Venous Return - Basic Concepts and Measurements]].

**Practice Q7** is this scenario: at peak stress the only listed parameter that **decreased** is **total
systemic vascular resistance**.

---

### 3. Heart failure (slide 82)

*Berne and Levy, Physiology 7th edition.* Titled: **"Heart failure: reduced cardiac function with
compensatory volume retention."** Axes: **CVP −2 to +10 mmHg**, **CO 0–10 L/min**.

#### The sequence

**Before any change in blood volume (normovolemia):**

| Point | State | CO |
|---|---|---|
| **A** | Control equilibrium | ~**5 L/min** |
| **B** | **Moderate** heart failure — cardiac curve depressed | ~**4 L/min**, CVP **rises** |
| **C** | **Serious** heart failure — depressed further | ~**3 L/min**, CVP rises further |

*"Before changes in blood volume (normovolemia), cardiac output decreases and central venous pressure rises
(from control equilibrium point A to point B or point C)."*

**After compensatory volume expansion (hypervolemia):**

*"After the increase in blood volume (hypervolemia) that usually occurs in heart failure, the vascular
function curve is shifted to the right. Hence, **central venous pressure may be elevated with no reduction
in cardiac output** (from point A to point **D**) or, in severe heart failure, with some reduction in
cardiac output (from point A to point **E**)."*

| Point | State | CO |
|---|---|---|
| **D** | Moderate failure, compensated | ~**5 L/min** — *no reduction from baseline* |
| **E** | Serious failure, compensated | ~**4 L/min** |

The guide adds the mechanism and the numbers: **renal retention of salt and water** (plus some
venoconstriction) raises **P<sub>mc</sub> from 7 to 9 mmHg**.

> [!important] Why it is called *congestive* heart failure
> *"**The expansion of the blood volume (hypervolemia) is the basis of the term congestive heart failure**,
> because of the vascular 'congestion' that occurs to compensate for the failing myocardium."*
>
> The congestion **is** the compensation. It is not incidental to the disease — it is the body trading
> venous pressure for cardiac output.

#### The etiologies (guide, p. 26)

Coronary artery disease; chronic pressure or volume overload (hypertension, aortic stenosis or
incompetence); **myocarditis — e.g. secondary to COVID-19**; cardiomyopathy (disease, alcohol, cocaine or
other drugs); abnormal rhythm (**atrial fibrillation** causing chronic tachycardia); congenital myocardial
abnormality; or systemic disease — diabetes, hyper- or hypothyroidism, HIV/AIDS, **hemochromatosis**
(excess iron), **amyloidosis** (excess protein).

The guide's closing caution: compensation *"works to an extent, but is not sufficient to compensate for
extreme cardiac failure. **Pharmacologic or surgical intervention would be needed** to supplement the
physiologic response at this point."* And the longer-term picture is complicated by
**[[Myocardial Compensation|cardiac remodeling]]**.

![[Athlete Heart Adaptation.webp]]
*Physiologic vs. pathologic cardiac remodeling*

---

### The mirror-image pair — the single highest-yield idea in the module

> [!important] Read the *final* preload and you can name the lesion
>
> | | Primary defect | Compensated by | **Final CVP vs. baseline** |
> |---|---|---|---|
> | **Hemorrhage** | ↓ **preload** (lost volume) | ↑ **contractility** (sympathetic) | **LOWER** |
> | **Heart failure** | ↓ **contractility** | ↑ **preload** (salt and water retention) | **HIGHER** |
>
> Both end with **CO near normal**. They are distinguished not by the output but by **what it cost** —
> which coordinate of the equilibrium point moved the wrong way.

**Exercise** is the third case, and the only one where **both** limbs improve at once: cardiac curve up
**and** vascular curve rotated and right-shifted. That is why it can more than quadruple cardiac output,
while cardiac compensation alone (hemorrhage, step B→C) buys only ~1 L/min.

---

### Key points (slides 83–84)

- The cardiac function and venous function curves are useful for understanding **the complex interactions
  that occur in the intact cardiovascular system**
- **Cardiac function and vascular function curves and their related equilibrium point (the intercept of the
  two curves) are altered in various physiological and pathological conditions including exercise,
  hemorrhage, and heart failure**

---

### Key numbers

| Scenario | Quantity | Value |
|---|---|---|
| **Baseline** | CO, CVP | **5 L/min, 2 mmHg**; P<sub>mc</sub> **7 mmHg** |
| **Hemorrhage** | CO at A → B → C → D | **5 → ~3 → ~4 → ~5 L/min** |
| | P<sub>mc</sub>, acute → compensated | **7 → 4 → ≈5.5 mmHg** |
| **Exercise** | CO at A → B | **5 → ~22 L/min** |
| | P<sub>mc</sub> | → **20 mmHg** |
| | CVP axis; PV loop axes | **−4 to +24 mmHg**; **0–150 mL, 0–160 mmHg** |
| | Work range; HR; V̇_O₂ | **0–900 kg·m/min**; to **180 bpm**; to ~**1600 mL/min** |
| **Heart failure** | CO at A → B → C (normovolemic) | **~5 → ~4 → ~3 L/min** |
| | CO at D / E (hypervolemic) | ~**5** / ~**4 L/min** |
| | P<sub>mc</sub> | **7 → 9 mmHg** |

---

### Discrepancies between sources

> [!warning] Flagged
> **The hemorrhage figures come from different textbooks and differ in detail.** The **slide** (Mohrman and
> Heller) gives **CO 5 → 3 → 4 → ~5 L/min** across points A–D. The **study guide** (p. 24, Berne & Levy)
> gives **~5 → ~3 → ~4 → ~5** with **P<sub>mc</sub> 7 → 4 → ≈5.5 mmHg**. **These agree on the physiology and the
> shape**; only the exact intermediate values and the labelled P<sub>mc</sub> differ. No reconciliation needed —
> but don't mix the numbers.
>
> **Order of compensations.** Both sources present hemorrhage as **cardiac compensation then vascular
> compensation**, and **both explicitly warn that this is a teaching device** — the two occur
> **simultaneously**, and the real trajectory is *"nearly a straight line from point A to point D."*
>
> **No discrepancy in the exercise or heart-failure figures** — the slides and the guide use the same
> Berne & Levy figures with the same values.

---

### First Aid cross-reference

> [!note] Page pointers only — *First Aid for the USMLE Step 1* (2023), Section III, Cardiovascular.
> The textbook itself is **not** included in this vault.
>
> | First Aid topic | Page |
> |---|---|
> | Cardiac output variables (stroke volume, contractility, preload, afterload) | **289** |
> | Cardiac output equations (SV, EF, CO, **pulse pressure**, MAP) | **290** |
> | Starling curves | **290** |
> | **Cardiac and vascular function curves** | **291** |
> | Pressure-volume loops and cardiac cycle | **292** *(the exercise loop, slide 80)* |
> | Myocardial infarction | **308** *(as a cause of the depressed cardiac curve)* |
> | Cardiomyopathies (dilated, hypertrophic, restrictive/infiltrative) | **315** *(the heart-failure etiology list — hemochromatosis, amyloidosis)* |
> | **Heart failure (HFrEF vs HFpEF; left- and right-sided features)** | **316** |
> | **Shock (hypovolemic, cardiogenic, obstructive, distributive)** | **317** *(hemorrhage; practice Q4–Q6)* |
> | Syncope | **318** *(orthostatic syncope; practice Q8)* |
>
> **Topics with no direct First Aid Cardiovascular entry:** the **Guyton-plot analysis** of any of the three
> scenarios; **mean circulatory pressure** and its values in each; the **skeletal muscle pump** and
> **respiratory** contributions to the exercise response; and the **graded-exercise variable table** of
> slide 81. **Follow the lecture for these.**

---


#### What First Aid actually says

*Summarised from the source, not quoted.*

**p. 291 names this lecture's two scenarios as a general principle.** Changes in the curves
*"may be **reinforcing** (e.g. exercise ↑inotropy and ↓TPR to maximize CO) or **compensatory** (e.g. HF
↓inotropy → fluid retention to ↑preload to maintain CO)."*

That is precisely the mirror-image pair this note is built around — **exercise reinforces, failure
compensates.** First Aid's ⊖ examples for venous return are also this lecture's: **acute hemorrhage** and
**spinal anesthesia**.

**p. 290 — exercise, in two lines:** *"In **early** stages of exercise, CO maintained by ↑HR **and** ↑SV. In
**later** stages, CO maintained by **↑HR only** (SV plateaus)."* And: *"Diastole is shortened with ↑HR →
↓diastolic filling time → ↓SV → ↓CO."*

> [!important] That early/late split is a refinement of the lecture's graded-exercise slide
> Slide 81 shows SV rising across the whole work range. First Aid says SV **plateaus** at higher intensity,
> leaving **HR alone** to carry further increases in CO — which matches the practice-question key's own
> wording (*"at higher levels of exercise, HR is predominantly responsible for most of the increase in
> CO"*). **The two agree; the slide's line just doesn't show the plateau.** See [[Stroke Volume]].

**p. 290 — pulse pressure**, which the shock patient turns on: **PP ∝ SV** and **inversely ∝ arterial
compliance**. ↑PP in **aortic regurgitation, aortic stiffening, obstructive sleep apnea, high-output states
(anemia, hyperthyroidism), exercise**; **↓PP in aortic stenosis, cardiogenic shock, cardiac tamponade,
advanced HF.** See [[Pulse Pressure]].

**p. 289 — preload and afterload, pharmacologically:** **venous vasodilators (nitroglycerin) ↓preload**;
**arterial vasodilators (hydralazine) ↓afterload**; **ACE inhibitors and ARBs ↓both**. And
**chronic hypertension (↑MAP) → LV hypertrophy**, the LV *"compensating for ↑afterload by thickening in
order to ↓wall stress"* — [[Myocardial Compensation|concentric hypertrophy]], in First Aid's words.

### Sources

#### Slides (Part 4, slides 76–84)
`C4 - Control of Cardiac Output and Venous Return (slides).pdf`

#### Spoken lecture transcript
`C4 - Control of Cardiac Output and Venous Return (transcript).pdf`

#### Lesson notes and study guide
`Cardiac Output and Venous Return - Lesson Notes and Study Guide (Belloni).pdf`

### Related

- Module index: [[Cardiovascular/Study Material/Topics/Completed/Cardiovascular - Physiology - Completed|Cardiac Output and Venous Return MOC]]
- **Previous:** [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|C4-3 - Cardiac Output and Venous Return - Vascular and Cardiac Function Curves]]
- Study guide: [[Cardiovascular/Lecture/C4 Cardiac Output and Venous Return - Detailed Notes|Cardiac Output and Venous Return Lesson Notes and Study Guide]]
- Practice: Cardiac Output and Venous Return Practice Questions
- Concepts: [[Guyton Plot]] · [[Cardiac Function Curve]] · [[Vascular Function Curve]] ·
  [[Mean Circulatory Pressure]] · [[Central Venous Pressure]] · [[Venoconstriction and Venodilation]] ·
  [[Skeletal Muscle Pump]] · [[Respiratory Effects on Venous Return]] ·
  [[Total Peripheral Resistance]] · [[Mean Arterial Pressure]] · [[Pulse Pressure]] ·
  [[Contractility]] · [[Preload]] · [[Afterload]] · [[Stroke Volume]] · [[Stroke Work]] ·
  [[Ejection Fraction]] · [[End-Systolic Pressure-Volume Relationship]] · [[Pressure-Volume Loop]] ·
  [[Myocardial Compensation]] · [[Cardiac Output]] · [[Venous Return]] · [[Fick Principle]]

![[CV Function Curve Decreasing Venous Return.webp]]
*Venodilation shifts the venous return curve down (↓MSFP).*

![[CV Function Curve Exercise or Upward-Shift.webp]]
*Transfusion/venoconstriction raises MSFP, shifting the venous return curve upward in parallel.*

![[PV Loop Increased Contractility .webp]]
*Increased contractility steepens the ESPVR (↓ESV, ↑SV).*

![[PV Loop Normal.webp]]
*Stroke work is the area enclosed by the pressure-volume loop.*

---
*Content drawn only from the supplied C4 lecture materials. First Aid entries are page pointers only.*

---

## Navigation

- [[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] · [[Cardiovascular/Lecture/Cardiovascular - Lecture Index|Cardiovascular - Lecture Index]] · [[Cardiovascular/Study Material/Study Guide/Cardiovascular - Lectures in One Minute|Lectures in One Minute]] · [[Cardiovascular/Study Material/Study Guide/Cardiovascular - Comprehensive Study Guide|Comprehensive Study Guide]]
