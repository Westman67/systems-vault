---
title: C2 Cardiac Electrical Activity - Detailed Notes
lecture_id: C2
module: Cardiovascular
system: Cardiovascular
exam_unit: Unit 1 - Physiology and Foundations
lecturer: 'Marcello Rota, PhD (BSB #617)'
type: detailed-lecture-note
status: complete
source_manifest: Cardiovascular/Other/Production/C2 - Cardiac Electrical Activity/lecture-manifest.json
cssclasses:
- study-guide
---

# C2 — Cardiac Electrical Activity

> [!summary] Lecture in one minute
> IK1 stabilizes ventricular resting potential while fast Na⁺ (Phase 0), Ca²⁺ plateau (Phase 2), and delayed K⁺ (Phase 3) shape ventricular action potentials; SA/AV slow Phase 0 (Ca²⁺) and I_f funny current govern automaticity, refractory protection against tetanus/reentry, and surface ECG inscription.

## Part 1 — Introduction and Excitability of Cardiac Cells

> [!info] About this note
> Synthesised from the Part 1 video transcript, slides 1–22 of the *Cardiac Electrical Activity
> (Physiology)* deck, and the *Electrical Properties of Cardiac Muscle* lesson notes (adapted from
> Francis L. Belloni, PhD). Sources are embedded at the bottom.

> [!quote] Sources feeding this note
> - Slides: *Cardiac Electrical Activity, Part 1: Introduction and Excitability of Cardiac Cells*, slides 1–22
> - Transcript of the matching video lecture (7 pages)
> - Handout: *Electrical Properties of Cardiac Muscle — Lesson Notes and Study Guide*, pp. 5–11
> - Assigned reading given on the title slide: **Berne & Levy Ch. 16**; **Costanzo Ch. 4**

### Overall learning objectives for the series

Stated on the second slide of every part. At the conclusion of the series, participants will be able to:

1. describe ionic currents underlying the five phases of the cardiac action potential;
2. discuss the diversity of the action potential in the heart;
3. define the refractory periods and their implications;
4. explain mechanisms underlying the spontaneous rhythmicity of the heart (automaticity or pacemaker activity);
5. report the pathway of conduction of the electrical excitation in the heart during a normal heartbeat;
6. discuss information provided by the electrocardiogram.

Part 1 focuses on objective 1.

---

### 1. Orientation — what the heart does

The function of the heart is to pump blood around the body. Oxygenated blood returns from the lungs
to the left atrium, passes into the left ventricle (partly by passive filling, partly by atrial
contraction), and is ejected into the arterial circulation. Deoxygenated blood is collected by the
venous circulation, returns to the right atrium, moves into the right ventricle, and is pumped to the
lungs to be re-oxygenated.

Two phases of the heartbeat, as defined on the slides:

- **Diastole** — the phase when the heart muscle relaxes and allows the chambers to fill with blood.
- **Systole** — the phase when the heart muscle contracts and pumps blood from the chambers into the arteries.

**Atrial systole precedes ventricular systole.** The lecturer stresses this: blood can only be pushed
from atrium into ventricle while the ventricle is still in diastole, so contraction must follow a
coordinated sequence — atria first, then ventricles. The slides illustrate a cardiac cycle in a mouse
heart imaged by magnetic resonance imaging.

### 2. Excitation-contraction coupling

Cardiac myocytes are **excitable** and **contractile**. The link between the two is
[[Excitation-Contraction Coupling|excitation-contraction coupling]]:

1. Myocyte excitation involves a change in transmembrane potential — the [[Cardiac Action Potential|action potential (AP)]].
2. During the AP, Ca²⁺ enters the cell (through L-type Ca²⁺ channels) and triggers translocation of
   Ca²⁺ from the sarcoplasmic reticulum into the cytoplasm.
3. Cytosolic Ca²⁺ binds the myofilaments, promoting contraction.

> [!example] The demonstration used on the slide
> A mouse ventricular myocyte is loaded with a Ca²⁺ indicator and stimulated electrically every
> second (1 Hz). Brightness of the fluorescent signal is proportional to cytoplasmic Ca²⁺ levels, and
> each rise in fluorescence is coupled with contraction of the cell.

### 3. The four properties of cardiac cells

The series is organised around these, and they recur as the framing device in every part:

| Property | Meaning | Covered in |
|---|---|---|
| [[Excitability]] | Depolarization above threshold triggers an AP | Part 1 |
| [[Automaticity]] | Spontaneous, time-dependent depolarization leading to an AP | Part 3 |
| [[Conductivity]] | Ability to propagate the impulse from cell to cell | Part 4 |
| Contractility | Ability to generate force (see [[Excitation-Contraction Coupling]]) | Not developed in this series |

![[Non-Pacemaker Action Potential.webp]]
*The working-myocyte (fast-response) action potential.*

![[Conducting System of the Heart.webp]]
*SA → AV → His → bundles → Purkinje — the anatomy conductivity depends on.*

The anatomical structures highlighted alongside are the [[Cardiac Conduction System|sinoatrial (SA) node, the atrioventricular (AV) node, and the conduction system]].

---

### 4. Excitability and the action potential

![[elec-ventricular-ap-phases.webp]]
*The ventricular action potential and its five phases (0–4).*

> [!abstract] Definitions as given on the slide
> **Electrical excitability**: the property of cells in which depolarization of the membrane above a
> certain threshold triggers an action potential.
> **Action potential (AP)**: a rapid, all-or-none change in the membrane potential followed by a
> return to the resting membrane potential.

#### Membrane potential

**Membrane (transmembrane) potential, V<sub>m</sub>**, is the difference in electric potential between
the interior and the exterior of a cell:

$$V_m = V_{in} - V_{out}$$

It is measured experimentally with the **patch-clamp technique** — one electrode in contact with the
intracellular space, a reference electrode in the extracellular bath.

**At rest, the transmembrane resting potential of a ventricular cardiomyocyte ≈ −88 mV**
(slide 5). See [[Cardiovascular/Lecture/C2 Cardiac Electrical Activity - Detailed Notes|Resting Membrane Potential]].

#### The five phases

The [[Cardiac Action Potential|ventricular AP]] is conventionally divided into five phases:

| Phase | Name |
|---|---|
| **0** | Rapid depolarization (upstroke) |
| **1** | Partial (early) repolarization |
| **2** | Plateau |
| **3** | Repolarization |
| **4** | Resting (diastolic) potential |

The lesson notes add that in cells where phase 4 is not flat, phase 4 is instead called the
**diastolic depolarization** or **[[Pacemaker Potential|pacemaker potential]]** (developed in Part 3).

![[Pacemaker Action Potential.webp]]
*The SA/AV nodal (slow-response) action potential*

---

### 5. What generates the AP: ionic fluxes

Transmembrane **ionic fluxes** generate the AP. They depend on two things:

1. **Opening of voltage-gated ion channels** (which sets the resistance, *R*)
2. **Existence of a driving force** for ion movement across the membrane

#### Behaviour of ion channels

[[Voltage-Gated Ion Channels|Ion channels]] have three biophysical properties, per the slide:

- **Voltage-gated** — opening depends on membrane potential
- **Time-dependent** — opening and closing are time-dependent (*with some exceptions* — see [[Inward Rectifier Potassium Current (IK1)|IK1]])
- **Selective** — permeable to specific species of ions

Opening/closing determines the channel's **conductance**, the reciprocal of resistance *R* to that ion.

#### Driving force

The driving force has two components:

- **Electrical gradient** — negative charges inside the cell attract positive ions (represented by V<sub>m</sub>)
- **Chemical gradient** — ions diffuse from high to low concentration (represented by the [[Equilibrium Potential|equilibrium potential]], E<sub>x</sub>)

#### Ohm's law

$$I_x = \frac{V_m - E_x}{R}$$

where *I* is the current (flux of ions), (V<sub>m</sub> − E<sub>x</sub>) is the **driving force**, and
*R* is the resistance (i.e. the opening of the channel). See [[Ohms Law and Driving Force]].

> [!important] Electrophysiological sign convention
> **Flow of positive ions *into* the cell = NEGATIVE current value = downward deflection** of a
> current trace. Outward positive current is positive/upward.

#### Equilibrium potential and the Nernst equation

The **[[Equilibrium Potential|Nernst equation]]** predicts the equilibrium membrane potential for any
concentration gradient of an ion X across the membrane. The lesson notes give it for K⁺ as:

$$E_K = -61.5 \, \log \frac{[K^+]_{in}}{[K^+]_{out}}$$

with the general form dividing by the valence *z* of the ion.

> The **equilibrium potential** for an ion is the potential at which electrical and chemical gradients
> are equal and opposite. It is also called the **reversal potential**.

**Ion concentrations and equilibrium potentials used throughout the series** (slides 11–15):

| Ion | [X]<sub>in</sub> | [X]<sub>out</sub> | E<sub>x</sub> |
|---|---|---|---|
| Na⁺ | 10 mM | 145 mM | **+72 mV** |
| K⁺ | 120 mM | 4.5 mM | **−88 mV** |
| Ca²⁺ | 0.0001 mM (0.1 µM) | 1 mM | **+123 mV** |

Because their extracellular concentrations exceed intracellular, both **E<sub>Na</sub> and E<sub>Ca</sub>
are inside-positive**, in contrast to **E<sub>K</sub>**, which is inside-negative.

#### Worked examples given in the lecture

| Scenario | Calculation | Result |
|---|---|---|
| Na⁺ channel open, cell held at −60 mV | (−60 − (+72)) / R = −132 / R | Negative → **inward** Na⁺ current |
| Na⁺ channel open, cell held at +72 mV | (+72 − (+72)) / R = 0 | **No net current** — cell sits at E<sub>Na</sub> |
| Ca²⁺ channel open, cell at −10 mV | (−10 − (+123)) / R = −133 / R | Negative → **inward** Ca²⁺ current |
| K⁺ (IK1) channel open, cell at −88 mV | (−88 − (−88)) / R = 0 | **No net K⁺ flux** at rest |
| K⁺ (IK) channel open, cell at +10 mV | (+10 − (−88)) / R = +98 / R | Positive → **outward** K⁺ current |

> [!tip] Rule of thumb the lecturer gives
> During the AP, V<sub>m</sub> never reaches E<sub>Na</sub> or E<sub>Ca</sub>, so **Na⁺ and Ca²⁺
> currents are always inward** whenever their channels are open. Because E<sub>K</sub> is negative and
> the cell depolarizes above it, **K⁺ current is outward** during the AP. Getting Na⁺ and Ca²⁺ back
> out requires transporters — the [[Sodium-Potassium ATPase]], the sarcolemmal Ca²⁺ pump, and the
> [[Sodium-Calcium Exchanger (NCX)]].

![[Digoxin Summary.webp]]
*Digoxin's mechanism — inhibiting the Na⁺/K⁺-ATPase it targets.*

---

> [!info] Cardio Pictures supplement
> Visual reinforcement for this section; professor slides and lecture wording above remain first-line.

![[Action potential and ion flux in myocardial contractile cells.webp|900]]
*Supplemental Cardio Pictures — Contractile-cell action-potential phases paired with their dominant ion fluxes.*

### 6. Ionic currents underlying the ventricular AP

![[elec-ionic-currents-ap.webp]]
*The ionic currents that build each phase of the ventricular action potential.*

The AP is the **end result of the interplay of ionic currents** generated by the opening and closing
of ion channels; that interplay determines the AP's shape.

| Phase | Dominant currents |
|---|---|
| **0** — rapid depolarization | [[Fast Sodium Current (INa)]] |
| **1** — partial repolarization | [[Transient Outward Potassium Current (Ito)]], plus rapidly decaying I<sub>Na</sub> |
| **2** — plateau | [[L-type Calcium Current (ICa)]] balanced against [[Delayed Rectifier Potassium Current (IK)]] — *nearly equal Ca²⁺ influx and K⁺ efflux* |
| **3** — repolarization | [[Delayed Rectifier Potassium Current (IK)\|I<sub>K</sub>]] plus returning [[Inward Rectifier Potassium Current (IK1)\|I<sub>K1</sub>]] |
| **4** — resting potential | [[Inward Rectifier Potassium Current (IK1)\|I<sub>K1</sub>]] — net K⁺ flux is zero because V<sub>m</sub> ≈ E<sub>K</sub> |

The lesson notes add nuance the slides don't: during phase 2, g<sub>Na</sub> has not returned
completely to baseline — this is **not** residual fast Na⁺ current but reflects the fact that the slow
(Ca²⁺) channels also allow some Na⁺ to enter, although Ca²⁺ influx is greater. They also note that
I<sub>K</sub> has at least two components, **I<sub>Kr</sub>** and **I<sub>Ks</sub>** (rapid and slow
activation kinetics), but that for now it is sufficient to distinguish I<sub>K1</sub>, I<sub>to</sub>
and I<sub>K</sub>.

#### Why IK1 must rectify

The lecture builds this by contrast. A *hypothetical* K⁺ channel **without** voltage dependency would
give a straight ohmic current–voltage relationship, whose **slope is the conductance** and is
proportional to how open the channels are (maximally open → low resistance; half open → intermediate
slope; closed → infinite resistance, no current at any voltage).

Real **[[Inward Rectifier Potassium Current (IK1)|I<sub>K1</sub>]]** does not behave this way:

- At very negative potentials (~−80 to −120 mV) the channels remain open and the I–V relationship is
  relatively straight.
- As the membrane depolarizes, the channels undergo **voltage-dependent inward rectification** —
  current falls as channels become progressively blocked/closed — and **by about −20 mV they
  contribute little current**.
- I<sub>K1</sub> is most important during **phase 4** and **late phase 3**, where it restores and
  stabilises the membrane potential near E<sub>K</sub>, **about −85 to −90 mV**.
- **Unlike most cardiac channels, I<sub>K1</sub> channels are not time-dependent** — activity depends
  mainly on voltage.

The lesson notes give the functional reason: if I<sub>K1</sub> did *not* close on depolarization, the
enormous electrochemical gradient for K⁺ during the plateau would drive such a large efflux that
**a plateau could not be sustained**.

#### Restoring ionic balance

| Transporter | Stoichiometry | Note |
|---|---|---|
| [[Sodium-Potassium ATPase\|Na⁺/K⁺ ATPase]] | 3 Na⁺ out : 2 K⁺ in | ATP-dependent; net **outward** current |
| [[Sodium-Calcium Exchanger (NCX)\|Na⁺/Ca²⁺ exchanger (NCX)]] | 3 Na⁺ : 1 Ca²⁺ | Not ATP-dependent; **electrogenic**, works in either direction |

The slide's NCX block spells this out: in **forward mode** it extrudes 1 Ca²⁺ in exchange for 3 Na⁺
entering; in **reverse mode** it brings 1 Ca²⁺ in as 3 Na⁺ exit. Because it exchanges 3 positive
charges for 2, there is a **net movement of one positive charge**, which generates a current and
contributes to the membrane potential — hence *electrogenic*.

#### Channels, clones and genes

The summary slide maps each current to its channel clone and gene. **Caveat:** this slide is a small
image and the table was read optically — the currents and clones are clear, but the **gene symbols sit
at the edge of legibility**, so verify them on the embedded PDF before relying on them.

| Current | Clone | Gene |
|---|---|---|
| I<sub>Na</sub> | Na<sub>v</sub>1.5 | SCN5A |
| I<sub>Ca,L</sub> | Ca<sub>v</sub>1.2 | CACNA1C |
| I<sub>K1</sub> (inward rectifier) | Kir2.1 / 2.2 | KCNJ2 |
| I<sub>to</sub> (transient outward) | K<sub>v</sub>4.2 / 4.3 | KCND2/3 |
| I<sub>Kr</sub> (delayed rectifier, rapid) | HERG | KCNH2 |
| I<sub>Ks</sub> (delayed rectifier, slow) | K<sub>v</sub>LQT1 | KCNQ1 |

---

### Key points

- Resting ventricular V<sub>m</sub> ≈ **−88 mV**, set by K⁺ permeability through **I<sub>K1</sub>**, and
  therefore close to **E<sub>K</sub> = −88 mV**.
- Current = driving force ÷ resistance: **I = (V<sub>m</sub> − E<sub>x</sub>) / R**. Everything else
  in this lecture is an application of that one equation.
- **Inward positive current is plotted as a negative (downward) deflection.**
- Phase 0 = I<sub>Na</sub>; phase 1 = I<sub>to</sub>; phase 2 = I<sub>Ca</sub> ≈ I<sub>K</sub>;
  phase 3 = I<sub>K</sub> + I<sub>K1</sub>; phase 4 = I<sub>K1</sub>.
- **I<sub>K1</sub> rectifies and is not time-dependent.** Without rectification there would be no plateau.

### Discrepancies between sources

> [!warning] Flagged
> **The value used for "threshold" shifts between parts.** In Part 1 the transcript and slide 10–12
> describe depolarization from −88 mV **to −60 mV** as reaching "the famous threshold" that opens Na⁺
> channels. In Part 2 (slide 28) the same experiment is drawn with a resting potential of **−85 mV** and
> a **threshold around −40 mV**, with −60 mV used instead as a *partially depolarized* holding
> potential. Both are the lecturer's own figures; they are illustrative rather than a single fixed
> number, but do not memorise one as *the* threshold.
>
> **Resting potential is quoted three ways** across the series: **−88 mV** (slide 5, Part 1),
> **−85 to −90 mV** (I<sub>K1</sub> slide 20), and **~−90 mV** (Part 2 fast-vs-slow table). These are
> consistent in spirit; no single value is authoritative.

### First Aid cross-reference

> [!note] Page pointers only — *First Aid for the USMLE Step 1* (2023), Section III, Cardiovascular
> - **Myocardial action potential** — p. 297
>
> No direct First Aid Cardiovascular entry for: the Nernst/equilibrium potential, Ohm's law and driving
> force, ion-channel biophysics, the channel-clone/gene table, or NCX and the Na⁺/K⁺ ATPase as such.
> Follow the lecture for these.


#### What First Aid actually says — p. 297, *Myocardial action potential*

*Summarised from the source, not quoted.*

The five phases, in First Aid's wording:

| Phase | Event | Current |
|---|---|---|
| **0** | Rapid upstroke and depolarization — **voltage-gated Na⁺ channels open** | **I<sub>Na</sub>** |
| **1** | Initial repolarization — **inactivation of voltage-gated Na⁺ channels**; voltage-gated K⁺ channels begin to open | ↑**I<sub>K</sub>** |
| **2** | **Plateau ("pla*two*")** — Ca²⁺ influx through voltage-gated Ca²⁺ channels **balances** K⁺ efflux; Ca²⁺ influx triggers SR Ca²⁺ release and contraction | **I<sub>Ca</sub> and I<sub>K</sub>** |
| **3** | Rapid repolarization — **massive K⁺ efflux** via slow delayed-rectifier K⁺ channels + closure of Ca²⁺ channels | **I<sub>K</sub>** |
| **4** | Resting potential — **high K⁺ permeability** | Dominated by **I<sub>K</sub>** |

Axis values on the figure: **0 mV to −85 mV**, with the **effective refractory period** spanning phases
0–3 and a **200 msec** scale bar. *"Occurs in all cardiac myocytes **except** those in the SA and AV
nodes."*

> [!tip] The "pla**two**" mnemonic
> Phase **2** = the **plateau**. First Aid spells it *"pla**two**"* to lock the number to the phase — the
> one place the chapter offers a memory hook for the action potential.

**The three contrasts with skeletal muscle** it draws are the same three this lecture draws: the **plateau**
(Ca²⁺ influx balancing K⁺ efflux), the requirement for **extracellular Ca²⁺ to trigger SR release**
([[Calcium-Induced Calcium Release|CICR]]), and **electrical coupling via
[[Gap Junctions and Connexins|gap junctions]]**.

### Sources

#### Slides (Part 1, slides 1–22)
`C2-1 - Excitability (slides).pdf`

#### Spoken lecture transcript
`C2-1 - Excitability (transcript).pdf`

#### Lesson notes and study guide
`Electrical Properties of Cardiac Muscle - Lesson Notes and Study Guide.pdf`

### Related

- Module index: [[Cardiovascular/Study Material/Topics/Completed/Cardiovascular - Physiology - Completed|Cardiac Electrical Activity MOC]]
- Next lecture: [[Cardiovascular/Lecture/C2 Cardiac Electrical Activity - Detailed Notes|C2-2 - Properties of the Action Potential]]
- Objectives: [[Cardiovascular/Lecture/C2 Cardiac Electrical Activity - Detailed Notes|Cardiac Electrical Activity Learning Objectives and Study Guide]]
- Practice: Cardiac Electrophysiology Practice Questions
- Core concepts: [[Excitability]] · [[Cardiac Action Potential]] · [[Cardiovascular/Lecture/C2 Cardiac Electrical Activity - Detailed Notes|Resting Membrane Potential]] ·
  [[Equilibrium Potential]] · [[Ohms Law and Driving Force]] · [[Voltage-Gated Ion Channels]] ·
  [[Fast Sodium Current (INa)]] · [[L-type Calcium Current (ICa)]] ·
  [[Inward Rectifier Potassium Current (IK1)]] · [[Transient Outward Potassium Current (Ito)]] ·
  [[Delayed Rectifier Potassium Current (IK)]] · [[Sodium-Potassium ATPase]] ·
  [[Sodium-Calcium Exchanger (NCX)]] · [[Excitation-Contraction Coupling]] ·
  [[Cardiac Conduction System]]

---
*Content drawn only from the supplied C2 lecture materials. First Aid entries are page pointers only.*

---

## Part 2 — Properties of the Action Potential

> [!info] About this note
> Synthesised from the Part 2 video transcript, slides 22–34 of the *Cardiac Electrical Activity
> (Physiology)* deck, and the *Electrical Properties of Cardiac Muscle* lesson notes (adapted from
> Francis L. Belloni, PhD), pp. 8–13. Sources are embedded at the bottom.

> [!quote] Sources feeding this note
> - Slides: *Cardiac Electrical Activity, Part 2: Properties of the Action Potential*, slides 22–34
> - Transcript of the matching video lecture (3 pages)
> - Handout: *Electrical Properties of Cardiac Muscle — Lesson Notes and Study Guide*, pp. 8–13
> - Assigned reading on the title slide: **Berne & Levy Ch. 16**; **Costanzo Ch. 4**

### What this part covers

1. The **diversity** of the action potential in the heart — fast vs. slow responses.
2. Two properties of the cardiac AP with functional implications:
   - the **[[Refractory Period|refractory period]]**
   - the **reverse rate-dependency of AP duration** ([[Action Potential Duration and Rate Adaptation]])

---

### 1. Two main types of AP in the heart

> [!info] User-supplied reference figure (UWorld) — not from the lecture deck
> ![[ext-pacemaker-vs-nonpacemaker-currents.webp]]
> *Pacemaker vs. nonpacemaker action potentials with their driving ionic currents, side by side.*

![[elec-slow-vs-fast-ap.webp]]
*Slow-response (SA/AV nodal) vs. fast-response (atrial/ventricular/Purkinje) action potentials.*

| | **[[Slow Response Action Potential\|Slow response AP]]** | **[[Fast Response Action Potential\|Fast response AP]]** |
|---|---|---|
| Upstroke | Slow | Fast |
| Found in | **SA node**, **AV node** | **Purkinje fibres**, **ventricular** and **atrial myocytes** |

The lesson notes are explicit that the fast/slow distinction is made on the basis of **the speed of
depolarization (dV/dt) of phase 0** — and adds an emphatic caution:

> [!warning] Common trap
> "Fast" and "slow" refer to the **rate of rise of phase 0**, ***not*** to the frequency of
> depolarization (APs per minute). A slow-response SA nodal cell fires *most often* of all.

#### The comparison table built across slides 24–26

| Property | SA node cells | Mechanism | Ventricular myocytes | Mechanism |
|---|---|---|---|---|
| **Maximum diastolic potential** | ~ **−65 mV** | **Lack of I<sub>K1</sub>** | ~ **−90 mV** | I<sub>K1</sub> |
| **Diastolic potential** | Diastolic **depolarization** | Due to "pacemaker" currents | **Resting** diastolic potential (stable) | No pacemaker currents |
| **Phase 0** | Low amplitude, slow depolarization | Due to **I<sub>Ca</sub>**; lack of I<sub>Na</sub> | Large amplitude, fast depolarization | Due to **I<sub>Na</sub>** |

The slide's own summary of the mechanism: fast-response cells express **[[Inward Rectifier Potassium Current (IK1)|I<sub>K1</sub>]]**,
which holds the resting membrane potential near E<sub>K</sub>. Slow-response cells **lack significant
I<sub>K1</sub>**, so their maximum diastolic potential is less negative *and* unstable — instead they
undergo gradual phase 4 diastolic depolarization driven by pacemaker currents, especially the
**[[Funny Current (If)|funny current, I<sub>f</sub>]]**, which is what gives them [[Automaticity|automaticity]].

The lesson notes add the other cell types: atrial myocyte APs resemble ventricular ones except the
**plateau (phase 2) is less prolonged**; there is heterogeneity among ventricular cells too,
explained by differing numbers and kinetics of the various K⁺ channels. **Purkinje fibres** are
muscle cells specialised as conductance fibres, found in the **bundle of His and the endomyocardium
of both ventricles**; their AP resembles the ventricular myocyte but may be **slightly longer** and,
most importantly, shows a **slowly depolarizing phase 4**.

> [!note] From the five-cell figure (lesson notes p. 10)
> Longest AP = **Purkinje fibre**; shortest = **SA and AV node**. Atrial muscle AP is not as long as
> ventricular. Spontaneous phase 4 depolarization appears in SA node, AV node **and** Purkinje fibres —
> but the Purkinje slope is **much shallower** than the nodal cells'. Atrial and ventricular muscle
> have flat phase 4.

---

### 2. Two experiments converting a fast AP into a slow AP

Both make the same point: **I<sub>Na</sub> is the critical component of the fast AP.**

#### (a) Pharmacological block — [[Tetrodotoxin]]

Purkinje fibres exposed to increasing doses of **tetrodotoxin (TTX)**, a blocker of I<sub>Na</sub>,
show progressive loss of the upstroke: a **slower upstroke with smaller amplitude**. High doses
inhibit the upstroke outright.

#### (b) Depolarizing the resting potential with high [K⁺]<sub>o</sub>

Raising extracellular K⁺ (the slide's experiment runs 3 mM → 10 mM → 16 mM) makes E<sub>K</sub> less
negative, which **depolarizes the resting membrane potential**. As the membrane becomes progressively
less negative, many fast Na⁺ channels become **voltage-inactivated**, so fewer are available for phase
0. The result is an AP with a slower upstroke and smaller amplitude — a slow response.

#### [[Voltage Inactivation of Sodium Channels|Voltage inactivation of I_Na]] — the channel-state logic

Na⁺ channels cycle between three states: **C = closed, O = open, I = inactivated.**

| Starting V<sub>m</sub> | Channel state | Step to ~−40 mV gives |
|---|---|---|
| ~ **−85 mV** (normal rest) | Closed **but available** to open | Many channels open → **large I<sub>Na</sub>**, rapid high-amplitude phase 0 |
| ~ **−60 mV** (partially depolarized) | Many are **voltage-inactivated** — closed and *not* available | Few channels open → **small I<sub>Na</sub>**, slower low-amplitude AP |

> [!important] Clinical bridge the lecturer draws
> **Ischemia raises local [K⁺]<sub>o</sub> and depolarizes the resting membrane potential.** This
> inactivates I<sub>Na</sub>, which converts fast APs into slow APs — and slow APs conduct slowly.
> See [[Ischemia and Hyperkalemia in the Myocardium]].

---

### 3. The refractory period

![[elec-refractory-period.webp]]
*The effective (absolute) and relative refractory periods mapped onto the action potential.*

> [!abstract] Definition from the slide
> **Refractory period**: the interval during the AP in which a second or multiple APs cannot be
> induced. After the onset of the AP, the depolarized cell is not able to initiate another AP until it
> has *partly repolarized*.

**Ionic basis:** during the first AP, Na⁺ channels open and then close *with time* by inactivation.
**Repolarization is needed to return them to the closed-but-available state.** So refractoriness is
Na⁺-channel availability, and the *long* refractory period of cardiac muscle follows directly from the
*long* duration of the cardiac AP.

| Term | Definition (slide 32) |
|---|---|
| **Effective (absolute) refractory period — ERP** | Phase in which a **new AP cannot be induced** |
| **Relative refractory period — RRP** | Phase in which a new AP **can** be generated, but only with a **larger-than-normal stimulus** |

The lesson notes locate them: the absolute refractory period persists during **phases 0, 1, 2 and the
initial portion of phase 3**; the relative refractory period begins during phase 3 and ends as V<sub>m</sub>
returns to baseline. Excitation during the RRP produces APs that are **smaller and slower to rise — in
fact, they look like slow APs.**

> [!important] Slow APs behave differently
> In slow-response **SA and AV nodal cells**, the refractory period can **persist beyond the visible
> duration of the AP** — i.e. beyond the return of V<sub>m</sub> to its resting level. The slide
> attributes this to **prolonged Ca²⁺ channel inactivation**.

#### Functional implications

1. **Prevents tetanization.** The long refractory period of the cardiac AP prevents summation or
   tetanization of contractions — a condition not compatible with the rhythmic beating of the heart.
   The slide overlays the AP on a cardiac muscle twitch: the muscle contracts, reaches peak tension,
   and relaxes *within* the refractory period, so relaxation always follows contraction and the
   chambers can refill.
2. **The AV node as a frequency filter.** The lesson notes: the long refractory period of AV nodal
   cells lets them serve as a *"frequency filter"* during **atrial fibrillation, atrial flutter or
   atrial tachycardia**, limiting transmission of APs from atria to ventricles.
3. **Protects against [[Reentry|re-entry]]** (developed in Part 4).
4. **But** — the notes flag the flip side: because slow APs also *propagate* slowly, the persistence of
   the relative refractory period in slow-AP cells is itself **a potential source of slow conduction**,
   which under some circumstances leads to dangerous conduction problems.

---

### 4. Rate adaptation of AP duration (reverse rate-dependency)

> [!abstract] Definition from the slide
> **Reverse rate-dependency of AP duration**: increasing the frequency of excitation (fast heart rate)
> leads to **shortening** of the AP duration.

**Mechanism (slide 33):** at higher frequencies of stimulation, the repolarizing K⁺ current
**I<sub>K</sub>** is increased — a larger outward deflection at shorter cycle length — promoting faster
repolarization and shortening the AP.

The lesson notes give the current thinking more precisely: at shorter cycle length, **I<sub>K</sub>
from the previous cycle persists into the subsequent cycle**, raising net g<sub>K</sub> during phase 2
so the balance of inward and outward current reaches the phase-3 transition sooner. A second possible
mechanism: greater Ca²⁺ influx over several cycles raises residual cytosolic [Ca²⁺], which may activate
**Ca²⁺-gated K⁺ channels, I<sub>K(Ca)</sub>**, adding to K⁺ efflux during the plateau.

> [!tip] Converting cycle length to heart rate
> **HR (bpm) = 60,000 ÷ CL (ms).** The notes' worked examples: CL 2000 ms → 30 bpm; CL 630 ms → 95 bpm;
> CL 400 ms → 150 bpm. The slides use CL 1000 ms, CL 500 ms → 120 bpm, and CL 120 ms → 500 bpm.

**Why it matters:** shortening of the AP at high rate **shortens systolic time and preserves diastolic
time for ventricular filling.** Without it, at high rates there would be no meaningful diastolic phase.

---

### Key points

- Fast vs. slow is about **dV/dt of phase 0**, not firing frequency.
- SA node MDP ≈ **−65 mV** because it **lacks I<sub>K1</sub>**; ventricular ≈ **−90 mV** because it has it.
- Slow-AP phase 0 is **I<sub>Ca</sub>**; fast-AP phase 0 is **I<sub>Na</sub>**.
- Refractoriness = **Na⁺ channel availability**, recovered only by repolarization.
- ERP = no AP possible; RRP = AP possible with a **stronger-than-normal** stimulus, and it looks like a slow AP.
- Nodal (slow) cells stay refractory **past the end of the AP**.
- Faster rate → **more I<sub>K</sub>** → **shorter APD** → diastolic filling time is preserved.

### Discrepancies between sources

> [!warning] Flagged
> **Rate-adaptation figures differ between sources.** The transcript describes recordings at
> **95 bpm vs 240 bpm**; slide 34's figure is labelled **95 bpm**; slide 33's cycle-length examples are
> **1000 / 500 / 120 ms**; the lesson notes' figure uses **CL 2000 / 630 / 400 ms**. These are different
> illustrative datasets, not conflicting claims about the same experiment — but do not treat any one
> pair of numbers as *the* canonical example.
>
> **Threshold / resting potential values** — see the same flag in [[Cardiovascular/Lecture/C2 Cardiac Electrical Activity - Detailed Notes|C2-1 - Introduction and Excitability of Cardiac Cells]].
> Part 1 uses −88 mV rest and −60 mV threshold; slide 28 here uses **−85 mV** rest, **−60 mV** as a
> partially depolarized state, and **−40 mV** as the test/threshold potential.
>
> **One slide bullet mis-states the fast-response MDP.** The typed bullet block on slide 24 reads
> "a stable, very negative MDP of about ~80 mV", whereas the table on the same slide and the transcript
> both give **~−90 mV**. Treat **−90 mV** as intended.

### First Aid cross-reference

> [!note] Page pointers only — *First Aid for the USMLE Step 1* (2023), Section III, Cardiovascular
> - **Myocardial action potential** — p. 297
> - **Pacemaker action potential** — p. 297 *(for the slow-response / SA-AV nodal AP)*
> - **Ischemic heart disease manifestations / Myocardial infarction** — p. 308 *(for the ischemia → raised [K⁺]ₒ → fast-to-slow AP conversion; compare, the lecture's point is electrophysiological)*
> - **Narrow complex tachycardias — atrial fibrillation, atrial flutter, PSVT** — p. 311 *(for the AV node as a "frequency filter")*
>
> No direct First Aid Cardiovascular entry for: the effective vs. relative refractory period as such,
> reverse rate-dependency of APD, tetrodotoxin, or the high-[K⁺]ₒ conversion experiment.


#### What First Aid actually says

*Summarised from the source, not quoted.*

**p. 297** marks the **effective refractory period** on the myocardial AP figure as spanning **phases 0–3**
— the period during which no new AP can be triggered regardless of stimulus strength. See
[[Refractory Period]].

**p. 312 — *Hereditary channelopathies***, which is where the AP's properties become disease:

- **Brugada syndrome** — autosomal dominant, most commonly a **loss-of-function mutation of Na⁺ channels**
  (i.e. **phase 0**). ↑prevalence in **Asian males**. ECG: **pseudo-right bundle branch block with
  ST elevation in V1–V3**. Risk of **sudden cardiac death**; treatment is an **ICD**.
- **Congenital long QT** — prolonged **repolarization** (phase 3), predisposing to **torsades de pointes**.

**Acquired long QT** is worth having as a list, since it is the same phase-3 physiology pharmacologically
induced — First Aid's mnemonic is **ABCDEF + NO**: anti-**A**rrhythmics (class **Ia and III**), **A**rsenic ·
anti-**B**iotics (macrolides, fluoroquinolones) · anti-p**C**ychotics (haloperidol), **C**hloroquine ·
anti-**D**epressants (TCAs), **D**iuretics (thiazides) · anti-**E**metics (ondansetron) · anti-**F**ungals
(fluconazole) · **N**avir (protease inhibitors) · **O**pioids (methadone).

Torsades is also precipitated by **↓K⁺, ↓Mg²⁺, ↓Ca²⁺**; treatment is **magnesium sulfate** if stable,
**defibrillation** if unstable.

> [!important] Why this belongs with *this* lecture
> Everything above is a **phase-specific** failure: Brugada is **phase 0** (Na⁺), long QT is **phase 3**
> (K⁺). Knowing which phase a channel serves tells you which arrhythmia its mutation produces — which is
> the payoff of learning the AP by phase rather than as a shape. See [[Cardiac Action Potential]] and
> [[Action Potential Duration and Rate Adaptation]].

### Sources

#### Slides (Part 2, slides 22–34)
`C2-2 - Properties of the AP (slides).pdf`

#### Spoken lecture transcript
`C2-2 - Properties of the AP (transcript).pdf`

#### Lesson notes and study guide
`Electrical Properties of Cardiac Muscle - Lesson Notes and Study Guide.pdf`

### Related

- Module index: [[Cardiovascular/Study Material/Topics/Completed/Cardiovascular - Physiology - Completed|Cardiac Electrical Activity MOC]]
- Previous lecture: [[Cardiovascular/Lecture/C2 Cardiac Electrical Activity - Detailed Notes|C2-1 - Introduction and Excitability of Cardiac Cells]]
- Next lecture: [[Cardiovascular/Lecture/C2 Cardiac Electrical Activity - Detailed Notes|C2-3 - Automaticity]]
- Objectives: [[Cardiovascular/Lecture/C2 Cardiac Electrical Activity - Detailed Notes|Cardiac Electrical Activity Learning Objectives and Study Guide]]
- Practice: Cardiac Electrophysiology Practice Questions
- Core concepts: [[Fast Response Action Potential]] · [[Slow Response Action Potential]] ·
  [[Refractory Period]] · [[Action Potential Duration and Rate Adaptation]] ·
  [[Voltage Inactivation of Sodium Channels]] · [[Tetrodotoxin]] ·
  [[Ischemia and Hyperkalemia in the Myocardium]] · [[Fast Sodium Current (INa)]] ·
  [[L-type Calcium Current (ICa)]] · [[Inward Rectifier Potassium Current (IK1)]] ·
  [[Delayed Rectifier Potassium Current (IK)]] · [[Cardiac Action Potential]] · [[Reentry]]

![[Non-Pacemaker Action Potential.webp]]
*The working-myocyte (fast-response) action potential*

![[Pacemaker Action Potential.webp]]
*The SA/AV nodal (slow-response) action potential.*

---
*Content drawn only from the supplied C2 lecture materials. First Aid entries are page pointers only.*

---

## Part 3 — Automaticity

> [!info] About this note
> Synthesised from the Part 3 video transcript, slides 35–43 of the *Cardiac Electrical Activity
> (Physiology)* deck, and the *Electrical Properties of Cardiac Muscle* lesson notes (adapted from
> Francis L. Belloni, PhD), pp. 14–18. Sources are embedded at the bottom.

> [!quote] Sources feeding this note
> - Slides: *Cardiac Electrical Activity, Part 3: Automaticity*, slides 35–43
> - Transcript of the matching video lecture (3 pages)
> - Handout: *Electrical Properties of Cardiac Muscle — Lesson Notes and Study Guide*, pp. 14–18
> - Assigned reading on the title slide: **Berne & Levy Ch. 16**; **Costanzo Ch. 4**

### What this part covers

- Ionic basis of the diastolic depolarization in the sinoatrial node
- Mechanisms underlying alterations in firing rate
- Neural control of heart rate
- Intrinsic pacemaker rate; dominant and subsidiary pacemakers

---

### 1. Definitions

> [!abstract] From the slide
> **[[Automaticity]] (pacemaker activity)**: the ability to undergo a spontaneous, time-dependent
> depolarization of the cell membrane that leads to an action potential — i.e. self-excitation.
> **Rhythmicity**: the regularity of pacemaker activity.
> **Dominant and subsidiary pacemakers**: anatomical structures that present hierarchical pacemaker
> activity.

Cells of the SA node have a **diastolic depolarization** of the membrane that can reach the **threshold
potential** for the upstroke of the AP, resulting in spontaneous firing.

> **Phase 4 = diastolic depolarization = [[Pacemaker Potential|pacemaker potential]]**

![[Pacemaker Action Potential.webp]]
*The SA/AV nodal (slow-response) action potential*

The lesson notes contrast this with skeletal muscle, which **requires motor neuron activation**;
automaticity means cardiac cells fire *without the necessity of neural input*.

**Three cell types show pacemaker potentials under ordinary conditions:** sinoatrial nodal cells,
atrioventricular nodal cells, and **Purkinje fibres**.

---

### 2. The "classical" model of the pacemaker potential — I<sub>f</sub>, I<sub>Ca</sub>, I<sub>K</sub>

![[elec-pacemaker-potential.webp]]
*The pacemaker potential — phase-4 diastolic depolarization to threshold.*

The lecturer is explicit that other factors contribute to diastolic depolarization but are beyond the
scope of the lecture. Three currents act **in synergy**:

#### [[Funny Current (If)|I_f — the "funny" current]]

- Carried by **HCN channels** — **h**yperpolarization-activated **c**yclic **n**ucleotide-gated.
- "Funny" in the sense of *unusual*, not humorous: the channels **activate upon hyperpolarization** of
  V<sub>m</sub> rather than on depolarization, so they switch on **during repolarization** at the end of
  phase 3.
- HCN channels conduct **both Na⁺ and K⁺**, but the dominant net effect is **inward Na⁺ movement**,
  producing a slow inward current.
- **Most important towards the beginning of phase 4.**

#### [[L-type Calcium Current (ICa)|I_Ca]]

- Activated as the cell depolarizes, so it matters **more towards the latter stages of phase 4**.
- The slides specify **T-type and L-type Ca²⁺ channels activate later in phase 4**, and once enough are
  open, **L-type Ca²⁺ influx produces the phase 0 upstroke** — because SA nodal cells **lack the fast
  Na⁺-mediated upstroke** seen in ventricular myocytes.

> [!important] Stated directly on the slide
> Cells of the SA node have **no I<sub>Na</sub>** (the fast sodium current), which is present in cells
> with fast-response APs.

#### [[Delayed Rectifier Potassium Current (IK)|I_K]]

- The delayed rectifier K⁺ current responsible for **phase 3 repolarization**.
- It remains activated into phase 4 but **progressively turns off**. As this outward (hyperpolarizing)
  current decays, the net current becomes inward — so **the decay of I<sub>K</sub> itself contributes to
  phase 4 depolarization**.

> [!abstract] The synthesis on slide 39
> The internal rhythmicity of SA nodal cells resides in the **interaction among the voltage-gated,
> time-dependent currents I<sub>f</sub>, I<sub>Ca</sub> and I<sub>K</sub>.**

**Purkinje fibres** also have an I<sub>f</sub>, which is **primarily responsible** for their pacemaker
potential; decay of I<sub>K</sub> may also contribute, but **I<sub>Ca</sub> is not important in Purkinje
phase 4** because the voltages there are too negative to activate those channels at that time (they
activate later, during phase 2 of the Purkinje AP). *(Lesson notes p. 16.)*

---

### 3. Three mechanisms that change firing rate

Firing rate is modulated by **the duration of the diastolic depolarization** — the longer phase 4 takes
to reach threshold, the **lower** the firing rate.

| # | Mechanism | Effect that slows firing |
|---|---|---|
| **1** | **Slope of the diastolic depolarization** | A **flatter** slope prolongs phase 4 |
| **2** | **Maximum diastolic potential (MDP)** | A **more negative** MDP means the cell starts farther from threshold |
| **3** | **Threshold potential for the upstroke** | A **less negative** threshold means the cell must depolarize farther |

All three lengthen diastolic depolarization and reduce firing rate. The lesson notes add that **nerve
stimulation does not typically alter firing threshold**, although certain drugs — **quinidine** and
**procainamide** — shift the firing threshold to **less negative** levels, making pacemakers less likely
to fire, and thus act as antiarrhythmic or rhythm-stabilising agents.

---

> [!info] Cardio Pictures supplement
> Visual reinforcement for this section; professor slides and lecture wording above remain first-line.

![[Suppressors of the pacemaker action potential.webp|900]]
*Supplemental Cardio Pictures — Ways pacemaker firing can slow by changing threshold, phase-4 slope, or maximum diastolic potential.*

### 4. Neural control of heart rate

![[elec-autonomic-hr.webp]]
*Autonomic modulation of the pacemaker — sympathetic steepens, vagal flattens phase-4 depolarization.*

> [!important] Innervation pattern (slide 41)
> **Parasympathetic (vagus) → SA node and AV node only.**
> **Sympathetic → the entire rest of the heart** (atria and ventricles).
>
> The lesson notes make the consequence explicit: **Purkinje fibres are not innervated by either type
> of autonomic nerve**, so their firing frequency stays constant — though it may rise slightly with
> very high levels of circulating epinephrine.

#### Acetylcholine reduces heart rate

Parasympathetic vagus nerve releases **acetylcholine (ACh)**, acting on **muscarinic receptors**
(G-protein-coupled, per the lesson notes). Three effects:

| Action | Consequence |
|---|---|
| **Reduces I<sub>f</sub>** | Reduces the slope of diastolic depolarization *(mechanism 1)* |
| **Reduces I<sub>Ca</sub>** | Reduces the slope of DD *(1)* **and** shifts the threshold of I<sub>Ca</sub> activation / the upstroke to **less negative** potentials *(3)* |
| **Activates ACh-gated K⁺ channels, I<sub>K(ACh)</sub>** | An outward (repolarizing) current that makes the **MDP more negative** *(2)* |

#### Catecholamines increase heart rate

**Norepinephrine** (sympathetic nerve activity) and circulating **epinephrine**, acting on
**β₁-adrenergic receptors** → intracellular **cyclic AMP** → **protein kinase A**-dependent
phosphorylation *(lesson notes p. 16)*:

| Action | Consequence |
|---|---|
| **Increase I<sub>f</sub>** | Increases the slope of DD *(1)* |
| **Increase I<sub>Ca</sub>** | Increases the slope of DD *(1)* **and** shifts the threshold for the upstroke to **more negative** potentials *(3)* |

See [[Autonomic Control of Heart Rate]].

---

### 5. Intrinsic heart rate

> [!abstract] Definition from the slide
> **[[Intrinsic Heart Rate|Intrinsic heart rate]]**: the rate at which the heart beats when **all
> cardiac neural and hormonal inputs are removed**.

**Complete autonomic blockade reveals it.** The experiment on slide 42 uses:

- **Atropine** — a muscarinic receptor antagonist (blocks parasympathetic effects)
- **Propranolol** — a β-adrenergic receptor antagonist (blocks sympathetic effects)

Blocking both **raises** heart rate substantially — which is the proof that, at rest, the heart is under
net **parasympathetic restraint**.

The lesson notes develop the physiology: under resting conditions in man there is **tonic
parasympathetic activity** at both the SA and AV nodes, and **very little sympathetic drive**. Heart
rate is therefore raised **first by withdrawing parasympathetic activity**, and only then by **adding
sympathetic activity**, with some overlap in the 100–120 bpm range.

> [!tip] The lecturer's analogy (lesson notes p. 15)
> Imagine driving in gear, slightly downhill, foot off the accelerator and lightly on the brake. Easing
> off the **brake** (parasympathetic withdrawal) speeds the car up to the engine's un-boosted setting;
> pressing the **accelerator** (sympathetic activity) speeds it further.

**Maximum heart rate** is similar across humans but **age-dependent**. Rule of thumb from the notes:
**maximum HR ≈ 220 − age in years** (20 y/o ≈ 200; 40 y/o ≈ 180; 60 y/o ≈ 160 bpm).

Also from the notes: individuals who are more cardiovascularly **fit** tend to have **more cardiac
parasympathetic tone at rest** and therefore a **lower resting heart rate**.

---

### 6. Pacemaker hierarchy, ectopic pacemakers, and overdrive suppression

#### [[Pacemaker Hierarchy|The hierarchy]]

| Site | Role | Intrinsic firing rate |
|---|---|---|
| **Sinoatrial (SA) node** | **Dominant** pacemaker | **100–120 bpm** (notes: *about 110*) |
| **Atrioventricular (AV) node** | Subsidiary | **70–90 bpm** (notes: *about 80*) |
| **Purkinje fibres** | Subsidiary | **30–40 bpm** (notes: *about 35*) |

Because cardiac cells are **electrically coupled**, once the fastest cell reaches threshold and fires,
conducted depolarization brings the others to threshold — so **the heart beats at the rate of the
fastest pacemaker.**

> [!tip] The lecturer's analogy (lesson notes p. 14)
> Three drummers on a stage banging steady beats at different rates: the crowd claps along with the
> **fastest** one.

#### [[Ectopic Pacemaker|Ectopic pacemakers]]

Potentially **any** cardiac cell might, under the right conditions, develop a depolarizing phase 4 and
become a pacemaker — if only for a single beat. That beat is an **ectopic beat** and the pacemaker
responsible an **ectopic pacemaker**. *Ectopic* means "out of place": the origin is not the normal SA
nodal locus.

The notes give the clinical routes by which a subsidiary pacemaker takes over:

- **Sick sinus syndrome** — damage to the SA node makes its firing frequency abnormally low.
- **Conduction block** may prevent SA node depolarization spreading beyond its origin — the next
  fastest region takes over, usually the **AV node**.
- **Conduction block at the AV node** — depolarizing signals cannot enter the ventricle, so one or more
  **Purkinje fibre** regions assume the pacemaker role (at 30–40 bpm, and *not* autonomically
  innervated, so the rate does not rise).

#### [[Overdrive Suppression|Overdrive suppression]]

The fast firing of the SA node **suppresses the automaticity of other pacemakers**:

1. Rapid pacing drives repeated depolarization of the subsidiary pacemaker → **Na⁺ influx** →
   cytoplasmic Na⁺ accumulation.
2. Na⁺ is extruded by the **[[Sodium-Potassium ATPase|Na⁺/K⁺ ATPase]]** — **3 Na⁺ out for every 2 K⁺ in**.
3. That unequal exchange is a **net outward current**, which **hyperpolarizes** the cell.
4. Driven further from threshold, the subsidiary pacemaker becomes **quiescent**.

![[Digoxin Summary.webp]]
*Digoxin's mechanism — inhibiting the Na⁺/K⁺-ATPase it targets.*

---

### Key points

- Phase 4 diastolic depolarization = pacemaker potential; it exists in **SA node, AV node and Purkinje fibres**.
- The classical model = **I<sub>f</sub> (early phase 4) + I<sub>Ca</sub> (late phase 4 and the upstroke) + decaying I<sub>K</sub>**.
- **SA nodal cells have no I<sub>Na</sub>** — their phase 0 is L-type Ca²⁺.
- Rate is set by **how long phase 4 takes to reach threshold**; three ways to change it: slope, MDP, threshold.
- **ACh** ↓I<sub>f</sub>, ↓I<sub>Ca</sub>, ↑I<sub>K(ACh)</sub> → slower. **NE/Epi** ↑I<sub>f</sub>, ↑I<sub>Ca</sub> → faster.
- Resting HR is **below** the SA node's intrinsic rate because of **tonic vagal tone**; atropine +
  propranolol unmask the intrinsic rate.
- Hierarchy **SA > AV > Purkinje**; the fastest wins, and enforces its win by **overdrive suppression**
  via the Na⁺/K⁺ ATPase.

### Discrepancies between sources

> [!warning] Flagged
> **Intrinsic SA node rate.** The **transcript** states the SA node's intrinsic firing rate is
> **120 bpm**. The **slides** give **100–120 bpm**, the **lesson notes** give *"about 110 beats/min
> (range 100–120)"*, and the **practice-question answer key** gives *"~100–120 bpm"*. Use **100–120 bpm
> (≈110)**; the transcript's flat "120" is the top of the range, not a separate claim.
>
> **Resting heart rate and the effect of blockade.** The **transcript** works through an example of
> **~65 bpm** rising to **~100 bpm** after atropine + propranolol. The **lesson notes** give resting HR
> as **60–80 bpm**, say parasympathetic withdrawal alone raises HR to **~110 bpm**, and elsewhere
> (p. 23) describe normal resting HR as **~70–75 bpm**; the practice questions use **70–80 bpm**. These
> are different illustrative figures for the same phenomenon — the *direction* is what is examinable.
>
> **AV nodal intrinsic rate.** Slides and transcript: **70–90 bpm**. Lesson notes: *"about 80 b/min
> (70–90)"*. Practice-question answer 4: *"AV nodal cell rate is normally ~85 bpm"*. The **85** appears
> only in the answer key.

### First Aid cross-reference

> [!note] Page pointers only — *First Aid for the USMLE Step 1* (2023), Section III, Cardiovascular
> - **Pacemaker action potential** — p. 297
> - **Sick sinus syndrome** — p. 312
> - **Conduction blocks (1st-degree, Mobitz I/II, 3rd-degree, bundle branch block)** — p. 313
> - **Premature beats (PAC, PVC)** — p. 313 *(for ectopic beats)*
>
> No direct First Aid Cardiovascular entry for: overdrive suppression, intrinsic heart rate / autonomic
> blockade with atropine and propranolol, the I<sub>f</sub>–I<sub>Ca</sub>–I<sub>K</sub> pacemaker model
> as such, or the three mechanisms of firing-rate modulation. Follow the lecture for these.


#### What First Aid actually says — p. 297, *Pacemaker action potential*

*Summarised from the source, not quoted.* First Aid frames the nodal AP as **differences from the
ventricular one** — the same approach this lecture takes.

| Phase | Nodal cells |
|---|---|
| **0** | Upstroke — **opening of voltage-gated Ca²⁺ channels**. Fast Na⁺ channels are **permanently inactivated** because of the **less negative resting potential**. Gives a **slow conduction velocity**, used by the AV node to **prolong transmission from atria to ventricles** |
| **1 and 2** | **Absent** |
| **3** | Repolarization — Ca²⁺ channel inactivation + **↑K⁺ channel activation → K⁺ efflux** |
| **4** | **Slow spontaneous diastolic depolarization due to I<sub>f</sub> ("funny current")** |

On **[[Funny Current (If)|I_f]]**: *responsible for a **slow, mixed Na⁺ inward / K⁺ outward current**;
different from I<sub>Na</sub> in phase 0 of the ventricular AP. **Accounts for automaticity of the SA and AV
nodes.*** And the sentence that is this lecture's whole thesis:

> ***"The slope of phase 4 in the SA node determines HR."***

**Autonomic modulation**, exactly as taught: **ACh/adenosine ↓ the rate of diastolic depolarization → ↓HR**;
**catecholamines ↑ depolarization → ↑HR**; *sympathetic stimulation **increases the chance that I<sub>f</sub> channels
are open**, and thus ↑HR.*

The figure also names **I<sub>Ca</sub>(T-type)** alongside I<sub>f</sub> in phase 4 — a current the lecture treats more briefly.

**p. 298 adds the pacemaker hierarchy:** **SA > AV > bundle of His / Purkinje / ventricles** — see
[[Pacemaker Hierarchy]] and [[Intrinsic Heart Rate]].

### Sources

#### Slides (Part 3, slides 35–43)
`C2-3 - Automaticity (slides).pdf`

#### Spoken lecture transcript
`C2-3 - Automaticity (transcript).pdf`

#### Lesson notes and study guide
`Electrical Properties of Cardiac Muscle - Lesson Notes and Study Guide.pdf`

![[Non-Pacemaker Action Potential.webp]]
*The working-myocyte action potential, starting from its resting membrane potential.*

### Related

- Module index: [[Cardiovascular/Study Material/Topics/Completed/Cardiovascular - Physiology - Completed|Cardiac Electrical Activity MOC]]
- Previous lecture: [[Cardiovascular/Lecture/C2 Cardiac Electrical Activity - Detailed Notes|C2-2 - Properties of the Action Potential]]
- Next lecture: [[Cardiovascular/Lecture/C2 Cardiac Electrical Activity - Detailed Notes|C2-4 - Conduction of the Electrical Impulse and Basis of the ECG]]
- Objectives: [[Cardiovascular/Lecture/C2 Cardiac Electrical Activity - Detailed Notes|Cardiac Electrical Activity Learning Objectives and Study Guide]]
- Practice: Cardiac Electrophysiology Practice Questions
- Core concepts: [[Automaticity]] · [[Pacemaker Potential]] · [[Funny Current (If)]] ·
  [[L-type Calcium Current (ICa)]] · [[Delayed Rectifier Potassium Current (IK)]] ·
  [[Pacemaker Hierarchy]] · [[Ectopic Pacemaker]] · [[Overdrive Suppression]] ·
  [[Autonomic Control of Heart Rate]] · [[Intrinsic Heart Rate]] · [[Sodium-Potassium ATPase]] ·
  [[Slow Response Action Potential]] · [[Cardiac Conduction System]]

![[Conducting System of the Heart.webp]]
*SA → AV → His → bundles → Purkinje*

---
*Content drawn only from the supplied C2 lecture materials. First Aid entries are page pointers only.*

---

## Part 4 — Conduction of the Electrical Impulse and Basis of the ECG

> [!info] About this note
> Synthesised from the Part 4 video transcript, slides 44–58 of the *Cardiac Electrical Activity
> (Physiology)* deck, and the *Electrical Properties of Cardiac Muscle* lesson notes (adapted from
> Francis L. Belloni, PhD), pp. 19–22. Sources are embedded at the bottom.

> [!quote] Sources feeding this note
> - Slides: *Cardiac Electrical Activity, Part 4: Conduction of the Electrical Impulse and basis of the ECG*, slides 44–58
> - Transcript of the matching video lecture (5 pages)
> - Handout: *Electrical Properties of Cardiac Muscle — Lesson Notes and Study Guide*, pp. 19–22
> - Assigned reading on the title slide: **Berne & Levy Ch. 16**; **Costanzo Ch. 4**
> - The lesson notes also list an internet resource: a brief history of electrocardiography and
>   abnormal EKG examples at `ecglibrary.com/ecghist.html` *(link given in the handout; not visited)*

### What this part covers

- The myocardium as a **functional syncytium**
- Mechanisms underlying **conduction** in the myocardium
- **Extracellular currents** and the electrical vector associated with propagation
- **Heterogeneous conduction velocity** in the heart
- Main waveforms of the **electrocardiogram (ECG)**

---

### 1. Conductivity and the conduction system

> [!abstract] Definition from the slide
> **[[Conductivity]]**: the ability to propagate an electrical impulse from one cell to another.
> Specialized cardiac cells form the **conduction system**.

![[Conducting System of the Heart.webp]]
*SA → AV → His → bundles → Purkinje — the anatomy conductivity depends on.*

**[[Cardiac Conduction System|The pathway]]:** SA node → AV node → **bundle of His** → **left and right
bundle branches** → **Purkinje fibres**.

Four properties of the heart, listed on slide 45:

1. Cells are **electrically coupled** — a **[[Functional Syncytium|functional syncytium]]**
2. The **plane of the valves is electrically inert except for the AV node** — the mitral and tricuspid
   valve plane separates atria from ventricles, so **the only normal electrical route from atria to
   ventricles is the AV node**
3. The "normal" conduction path is **the same for each beat**
4. **Conduction velocity varies significantly along the route**

---

> [!info] Cardio Pictures supplement
> Visual reinforcement for this section; professor slides and lecture wording above remain first-line.

![[Cardiac Conduction system.webp|900]]
*Supplemental Cardio Pictures — Anatomic conduction pathway from the sinoatrial node through the His–Purkinje system.*

### 2. The functional syncytium: gap junctions

- **Intercalated disks**: transverse bands that separate adjacent myocytes.
- **[[Gap Junctions and Connexins|Gap junctions]]**: intercellular communication channels between
  neighbouring cells, located at the intercalated disks, made of proteins called **connexins**.
- Different connexin types give gap junctions different properties.

#### Propagation of excitation, cell to cell

1. Depolarization of **cell A** (Na⁺ channels open, positive charges enter) originates a flow of
   positive charges **from cell A to cell B via gap junctions** — this is the **intracellular current**.
2. Those positive charges depolarize cell B and cause release of **extracellular** positive charges
   (the membrane acts as a **capacitor**, accumulating charge proportional to the voltage across it).
3. Release of extracellular positive charges originates an **extracellular current from cell B to cell A**.
4. **Intracellular and extracellular currents are equal and opposite.**

> [!important] Why this matters for the ECG
> The flow of **extracellular** currents is what allows us to detect propagation of excitation in
> cardiac muscle from outside the heart — i.e. with the **electrocardiogram**.

---

### 3. The two-cell model — building an electrogram from first principles

Two cells, A and B, coupled by a gap junction, with two extracellular electrodes.
ΔV is measured between the two points.

| Stage | State of cell A | State of cell B | ΔV | Trace |
|---|---|---|---|---|
| 1 | Resting | Resting | Equal extracellular charge on both sides → **0** | Isoelectric |
| 2 | **Depolarized** (plateau) | Resting | Extracellular charge lost over A, retained over B → **large deflection** | **Positive** deflection |
| 3 | Depolarized (plateau) | **Depolarized** (plateau) | Both alike → **0** | Isoelectric |
| 4 | **Repolarized** (back to rest) | Still depolarized (plateau) | Reversed asymmetry | **Negative** deflection |
| 5 | Resting | Resting | **0** | Isoelectric |

> [!abstract] The generalisation on slide 50
> Flow of extracellular currents associated with intracellular currents (due to cell-to-cell coupling)
> results in an **electrical vector**, which can be measured by extracellular electrodes.

Scaling up: the same measurement made across the whole heart — experimentally with electrodes at the
base and apex of a perfused heart, and in a person with **electrodes placed on the limbs** — yields the
electrocardiogram.

> [!abstract] Definition from the slide
> The **[[Electrocardiogram|electrocardiogram]]** is the recording of the changes of potential **at the
> skin surface** resulting from the depolarization and repolarization of heart muscle.
>
> The size of the potential differences at the surface depends on the size of the **cardiac
> extracellular current**, which in turn depends on **the mass of myocardium being activated**.

![[Normal EKG.webp]]
*A normal 12-lead EKG.*

That mass dependence is why atrial activation gives the **small P wave** while ventricular activation —
a much larger mass — gives the **much bigger QRS complex**.

---

### 4. Heterogeneous conduction velocity

![[elec-conduction-velocities.webp]]
*Conduction velocities through the heart — slowest at the AV node, fastest in the Purkinje system.*

> [!abstract] [[Conduction Velocity|Conduction velocity]] is influenced by three factors (slide 51)
> 1. **Diameter of cells**
> 2. **Gap junctions** (cell-to-cell coupling)
> 3. **Amplitude and slope of phase 0** of the AP
>
> The lesson notes state the same three with their directions: **larger diameter → faster; more gap
> junctions → faster; bigger and steeper phase 0 → faster.**

#### Factor 1 — cell morphology

**Conductivity of the cytosol of a cell depends on its cross-sectional area.** A larger cross-sectional
area creates **less internal resistance** to ion flow, so current spreads more easily and conduction
velocity increases; a smaller cross-section increases resistance and slows conduction.

Ranking from the slide: **SA and AV node — small** · **atrial and ventricular myocytes — large** ·
**Purkinje fibres — largest**.

#### Factor 2 — gap junctions

The intracellular current also depends on the **junctional resistance (R<sub>AB</sub>)**, which is
influenced by gap-junction **density** and **connexin composition**:

| Region | Gap-junction properties |
|---|---|
| **SA and AV node** | Small and sparse, mainly **Cx45** |
| **Purkinje fibres** | **Highest permeability**, mainly **Cx40** |
| **Atrial and ventricular myocytes** | Mainly **Cx43 and Cx40** |

#### Factor 3 — amplitude and slope of phase 0

The intracellular current is proportional to the **difference of potential between an activated cell and
its not-yet-activated neighbour** — which is essentially **the amplitude of the AP upstroke**.

| Region | Amplitude and slope of phase 0 (dV/dt<sub>max</sub>) |
|---|---|
| **SA and AV node** | **Low** amplitude, **slow** depolarization *(transcript: roughly −60 mV to 0 mV, ~60 mV amplitude)* |
| **Purkinje fibres** | **Largest** amplitude, **fastest** depolarization *(transcript: roughly −90 mV to +40 mV)* |
| **Atrial and ventricular myocytes** | **Large** amplitude, **fast** depolarization |

#### The resulting velocities

| Region | Conduction velocity |
|---|---|
| **SA and AV node** | **0.05 m/s** |
| **Purkinje fibres** | **4 m/s** |
| **Atrial and ventricular muscle** | **1 m/s** |

> [!tip] The shape of it
> Conduction is **remarkably slow in the AV node**, **strikingly rapid in the Purkinje system**, and
> rapid in atrial and ventricular muscle. The practice-question answer key adds the exam consequence:
> because ventricular *muscle* conducts more slowly than the His-Purkinje system, beats that originate
> in ventricular muscle (ventricular tachycardia, ectopic ventricular beats) produce
> **wider-than-normal QRS complexes**.

#### Conduction times

From the lesson notes (p. 19), for the worked example figure:

| Interval | Time |
|---|---|
| SA node → AV node | **30 ms** |
| SA node → bundle of His (**PR interval**) | **160 ms** |
| Total atrial depolarization time | **90 ms** |
| Total ventricular depolarization time (**QRS interval**) | **60 ms** |

Most of the SAN→His delay occurs **in the AV node**, allowing the atria to contract and complete
ventricular filling before ventricular contraction begins. The slide notes the **PR interval is
normally about 120–200 ms** (≈160 ms in this example).

---

> [!info] Cardio Pictures supplement
> Visual reinforcement for this section; professor slides and lecture wording above remain first-line.

![[Cardiac Tissue Conduction Velocity.webp|900]]
*Supplemental Cardio Pictures — Relative conduction velocities across cardiac tissues.*

### 5. The electrocardiogram

![[elec-ap-ecg-relationship.webp]]
*How the cellular action potentials across the heart sum into the surface ECG.*

> [!abstract] Three main deflections per cardiac cycle
> **P wave** — atrial depolarization
> **QRS complex** — ventricular depolarization
> **T wave** — ventricular repolarization
>
> Shape and timing parameters of ECG deflections provide information on the electrical activation of
> the heart.

#### The sequence, as narrated on slide 55

1. **Atrial activation** begins in the SA node and spreads through atrial tissue → the **P wave**.
2. After atrial depolarization, conduction **slows through the AV node** → the **PR interval**, which
   mainly reflects AV nodal delay and allows time for ventricular filling.
3. The impulse enters the **His bundle, bundle branches and His-Purkinje system**; ventricular
   depolarization occurs rapidly through the surrounding ventricular myocardium → the **QRS complex**.
4. As more ventricular tissue is activated the QRS progresses; **by the end of the S wave the
   ventricles are fully depolarized.**
5. The **ST segment is isoelectric** because ventricular cells are all in the **plateau phase**, so
   there is little to no voltage difference across the myocardium.
6. Ventricular repolarization begins in some cells and spreads → the **T wave**.

#### Relationship between APs and ECG intervals

| Wave / interval | Begins | Ends |
|---|---|---|
| **P wave** | With the **first atrial AP** | At the depolarization phase of the **last atrial AP** |
| **QRS interval** | At the depolarization phase of the **first ventricular AP** (bundle of His) | At the depolarization phase of the **last ventricular AP** |
| **QT interval** | At the **beginning (depolarization) of the first ventricular AP** | At the **end (repolarization) of the last ventricular AP** |

> [!important] Why the T wave is "upside-down-looking" in logic
> **Repolarization of the ventricles occurs in the opposite direction to ventricular depolarization**,
> because the cells that depolarize *first* have the **longer AP duration**. The lesson notes add that
> the QRS interval counts **only the rising phases (phase 0)** of the APs because it reflects the spread
> of depolarization, whereas the QT interval measures from the first ventricular phase 0 to the last
> ventricular phase 3.
>
> In the lecturer's cartoon, the first ventricular AP is in the **septum** (bundle of His region) and the
> last is at the **epicardium**; the lesson notes label the final QRS territory as the **basal, posterior,
> epicardial left ventricle**, and note that **endocardial** cells with long APs repolarize before
> cells activated later.

---

### 6. Conduction block and [[Reentry|re-entry]]

**Conduction in the myocardium may be blocked if the intracellular current fails to activate the
neighbouring tissue.** In a bundle of cells containing dead/damaged cells, current arriving from one
side may be insufficient to depolarize across the damaged zone, while current arriving from the other
side — where more cells are contributing — succeeds. That asymmetry is **unidirectional block**.

#### The four-panel scenario (slides 57–58 and lesson notes p. 22)

A single bundle of cardiac fibres splits into two branches:

| Panel | Situation | Outcome |
|---|---|---|
| **A** | Normal | Both branches conduct; the two wavefronts meet and **halt**, because the tissue each has just excited is refractory. No re-entry. |
| **B** | Conduction block on **both** pathways | Impulse cannot pass; downstream tissue is not activated. No re-entry. |
| **C** | Permanent **bidirectional** block on one pathway | The loop is depolarized via the good branch, but re-entry is blocked at the bidirectional block. |
| **D** | **Unidirectional** block on one pathway | The impulse is blocked going forward through the damaged region, but after travelling round the other branch it **returns retrogradely** through the previously blocked pathway once that tissue has recovered — and can **re-excite the whole piece of myocardium**. |

> [!warning] Why re-entry is dangerous
> The lesson notes: re-entry means the ventricle is being re-excited **much earlier** than a sinus
> rhythm would allow → **ventricular tachycardia**. Worse, **multiple re-entry loops** would have
> different pieces of ventricle beating at their own uncoordinated tachycardic rates — this is
> **fibrillation**, and is associated with **ineffective ventricular pumping**.

#### What normally protects against it

The **long AP and long [[Refractory Period|refractory period]]**. Normal ventricular conduction time is
about **60 ms**, while the absolute refractory period of ventricular cells is generally **≥ ~200 ms** —
so there is normally no opportunity for re-excitation until the next AP arrives from the AV node.

The slide adds what defeats that protection: **slowed conduction, shortened action potentials, or
shortened refractory periods** allow the returning impulse to propagate and sustain the circuit.
Unidirectional block can also arise *functionally* — when a piece of tissue is refractory as the initial
AP arrives but has recovered (or is only *relatively* refractory) by the time the wave coming round the
other branch reaches it.

---

> [!info] Cardio Pictures supplement
> Visual reinforcement for this section; professor slides and lecture wording above remain first-line.

![[Cardiac reentry mechanism.webp|900]]
*Supplemental Cardio Pictures — Course-aligned supplemental visual — Cardiac reentry mechanism.*

### Key points

- The atria and ventricles are electrically insulated by the valve plane; **the AV node is the only
  normal electrical connection.**
- Cell-to-cell conduction = intracellular current through **gap junctions** + an **equal and opposite
  extracellular current** — and it is the extracellular current the ECG records.
- **ECG amplitude ∝ mass of myocardium activated** — hence small P, large QRS.
- Conduction velocity: **AV/SA node 0.05 m/s « atrial and ventricular muscle 1 m/s « Purkinje 4 m/s.**
- Three determinants: **cell diameter, gap junctions (Cx45 vs Cx40/Cx43), phase 0 amplitude and slope.**
- **PR ≈ 160 ms** in the example (normal 120–200 ms), **QRS ≈ 60 ms**, atrial depolarization **90 ms**.
- ST segment is isoelectric because everything is in **plateau**.
- **Unidirectional block is the requirement for re-entry**; the long refractory period is the defence.

### Discrepancies between sources

> [!warning] Flagged
> **Conduction times: transcript vs. lesson notes.** The transcript narrates "ten milliseconds" for
> early atrial activation and then **90 ms** for complete atrial activation and **160 ms** to reach the
> ventricles — consistent with the notes' figure (SAN→AVN 30 ms, atrial depolarization 90 ms, PR 160 ms).
> The transcript's "ten milliseconds" does not correspond to any labelled value in the notes and is
> most likely a garbled reading of the figure; **follow the lesson notes' table.**
>
> **Purkinje conduction velocity wording.** The transcript says Purkinje conduction is "maximally four
> metres per second"; the slide table and the practice-question key give **4 m/s** flatly. Minor, but
> the slide value is the one to quote.
>
> **Atrial/ventricular muscle velocity is not on the transcript.** The **1 m/s** figure comes from the
> slide 54 table and the practice-question answer key (answer 8); the transcript only says atrial
> conduction "is fast, but not as fast as Purkinje fibres."

### First Aid cross-reference

> [!note] Page pointers only — *First Aid for the USMLE Step 1* (2023), Section III, Cardiovascular
> - **Electrocardiogram (conduction pathway, intervals, waves)** — p. 298
> - **ECG localization of STEMI** — p. 310 *(context only; not covered in this lecture)*
> - **Narrow complex tachycardias — atrial fibrillation, multifocal atrial tachycardia, atrial flutter, PSVT** — p. 311
> - **Wide complex tachycardias (VT, torsades de pointes, VF)** — p. 312 *(for the re-entry endpoint)*
> - **Conduction blocks (1st-degree, Mobitz I/II, 3rd-degree, bundle branch block)** — p. 313
>
> No direct First Aid Cardiovascular entry for: the functional syncytium, gap junctions and connexins,
> the two-cell electrogram model, the extracellular-current/electrical-vector derivation, or the table of
> regional conduction velocities. Follow the lecture for these.


#### What First Aid actually says

*Summarised from the source, not quoted.*

**p. 298 — *Electrocardiogram*.** The conduction pathway as First Aid gives it: **SA node → atria → AV node
→ bundle of His → right and left bundle branches → Purkinje fibers → ventricles**, with the **left bundle
branch dividing into anterior and posterior fascicles**.

| Feature | Normal value / meaning |
|---|---|
| **P wave** | Atrial depolarization |
| **PR interval** | Start of atrial → start of ventricular depolarization, **120–200 msec** |
| **QRS complex** | Ventricular depolarization, **< 100 msec** |
| **QT interval** | Depolarization + mechanical contraction + repolarization |
| **T wave** | Ventricular repolarization; **inversion may indicate ischemia or recent MI** |
| **J point** | Junction of QRS end and ST segment |
| **ST segment** | Isoelectric; ventricles depolarized |
| **U wave** | Prominent in **hyp"U"kalemia** and bradycardia |

**Anatomy the lecture does not give:** the **SA node** sits in the upper **crista terminalis** near the SVC
opening; the **AV node** in the **interatrial septum near the coronary sinus opening**, with blood supply
**usually from the RCA**. The **100 msec AV delay allows time for ventricular filling**.

> [!tip] Two mnemonics from this page
> **Speed of conduction: His-Purkinje > Atria > Ventricles > AV node** — *"**He Parks At Ventura
> Avenue**."*
> **Pacemaker rates: SA > AV > bundle of His / Purkinje / ventricles.**

**p. 313 — *Conduction blocks***, which the lecture introduces and First Aid tabulates:

| Block | ECG | Treatment |
|---|---|---|
| **First-degree** | PR **> 200 msec**, every beat conducted | **None** (benign) |
| **Mobitz I (Wenckebach)** | **Progressive PR lengthening until a beat drops**; regularly irregular | Usually none |
| **Mobitz II** | **Dropped beats with no PR change**; may progress to third-degree; usually structural (ischemia, fibrosis) | **Pacemaker** |
| **Third-degree (complete)** | **P waves and QRS rhythmically dissociated**; atrial rate > ventricular | **Pacemaker** |
| **Bundle branch block** | Affected ventricle depolarizes by slow myocyte-to-myocyte conduction | — |

**Third-degree block may be caused by Lyme disease** (First Aid writes it **Lym³**).

### Sources

#### Slides (Part 4, slides 44–58)
`C2-4 - Conduction and the ECG (slides).pdf`

#### Spoken lecture transcript
`C2-4 - Conduction and the ECG (transcript).pdf`

#### Lesson notes and study guide
`Electrical Properties of Cardiac Muscle - Lesson Notes and Study Guide.pdf`

### Related

- Module index: [[Cardiovascular/Study Material/Topics/Completed/Cardiovascular - Physiology - Completed|Cardiac Electrical Activity MOC]]
- Previous lecture: [[Cardiovascular/Lecture/C2 Cardiac Electrical Activity - Detailed Notes|C2-3 - Automaticity]]
- Objectives: [[Cardiovascular/Lecture/C2 Cardiac Electrical Activity - Detailed Notes|Cardiac Electrical Activity Learning Objectives and Study Guide]]
- Practice: Cardiac Electrophysiology Practice Questions
- Core concepts: [[Conductivity]] · [[Functional Syncytium]] · [[Gap Junctions and Connexins]] ·
  [[Conduction Velocity]] · [[Cardiac Conduction System]] · [[Electrocardiogram]] · [[Reentry]] ·
  [[Refractory Period]] · [[Fast Response Action Potential]] · [[Slow Response Action Potential]] ·
  [[Ischemia and Hyperkalemia in the Myocardium]]

![[Non-Pacemaker Action Potential.webp]]
*The working-myocyte (fast-response) action potential*

![[Pacemaker Action Potential.webp]]
*The SA/AV nodal (slow-response) action potential.*

---
*Content drawn only from the supplied C2 lecture materials. First Aid entries are page pointers only.*

---


## Mnemonics

> Added from external reference libraries (First Aid 2023, GuruPrep); not part of the lecture. Trust the lecture where they differ. Full lists: [[Cardiovascular - Mnemonics]].

- **Ca opens firsT** (Pacemaker action potential): T-type calcium channels contribute to early pacemaker depolarization; L-type channels drive phase 0. *(GuruPrep p.176, Cardiology)*

## Navigation

- [[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] · [[Cardiovascular/Lecture/Cardiovascular - Lecture Index|Cardiovascular - Lecture Index]] · [[Cardiovascular/Study Material/Study Guide/Cardiovascular - Lectures in One Minute|Lectures in One Minute]] · [[Cardiovascular/Study Material/Study Guide/Cardiovascular - Comprehensive Study Guide|Comprehensive Study Guide]]
