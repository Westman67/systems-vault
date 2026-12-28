---
title: Physiology
type: completed-topic
tags:
  - cardiovascular
  - physiology
  - hemodynamics
  - exam-review
status: complete
system: Cardiovascular
bucket: Physiology
source_scope: C1-C39
cssclasses:
  - study-guide
aliases:
  - "Cardiovascular - Physiology - Completed"
---
# Physiology

> [!summary]
> Build every physiology question from **electrical activation → calcium/cross-bridge behavior →
> pressure → valve state → volume/flow → reflex or local correction**. Most calculation questions are
> rearrangements of conservation of mass, Ohm's law, or pressure–volume relationships.

## C1 — muscle mechanics

### Cardiac versus vascular smooth muscle

**[OBJECTIVE] [DISCRIMINATOR]**

| Axis | Cardiac muscle | Vascular smooth muscle |
|---|---|---|
| Structural unit | Sarcomere; striated | No sarcomere; dense bodies anchor thin filaments |
| Calcium sensor | Troponin C on thin filament | Ca²⁺–calmodulin activates MLCK on thick filament |
| Main release logic | L-type Ca²⁺ entry triggers RyR/CICR | Voltage/receptor entry plus IP₃-mediated SR release |
| Relaxation | SERCA, NCX and membrane extrusion lower cytosolic Ca²⁺ | Lower Ca²⁺ plus MLCP dephosphorylates myosin light chain |
| Recruitment | Functional syncytium; effectively fixed recruitment | Graded and region-specific |
| Sustained force | Cannot tetanize because of long refractory period | Latch state sustains tone with low ATP use |

> [!important] **[LECTURER] [RLS-RED]**
> The C1 VSM RLS explicitly flags the **latch mechanism**: persistent vascular tone can be maintained
> with fewer phosphorylated myosin light chains and slower cross-bridge detachment.

### Preload, afterload, and contractility

| Variable | Best compact definition | If increased in isolation |
|---|---|---|
| **Preload** | Fiber/chamber stretch before contraction; approximated by EDV/EDP | Moves along Frank–Starling relation and generally raises SV until the useful range is exceeded |
| **Afterload** | Load opposing shortening/ejection; related to aortic pressure and wall stress | Slows shortening, raises ESV, and lowers SV |
| **Contractility** | Load-independent inotropic state | Shifts ESPVR up/left, lowers ESV, and raises SV/EF |
| **Compliance** | ΔV/ΔP | Lower compliance raises filling pressure for the same volume |

- **Laplace:** wall stress rises with pressure and radius and falls with wall thickness.
- β₁ stimulation → Gs/cAMP/PKA → more L-type Ca²⁺ entry, SR cycling, contraction, and lusitropy.
- Stretch increases force through overlap plus length-dependent Ca²⁺ sensitivity; preserve the
  C1 source discrepancy rather than memorizing one percentage split.

![[muscle-ec-coupling.webp|1050]]
*Professor-derived C1 visual: L-type Ca²⁺ entry triggers RyR-mediated Ca²⁺ release, then Ca²⁺ binds
troponin C to couple the action potential to contraction.*

> [!info] Cardio Pictures supplement
> High-yield visual reinforcement; professor material above remains first-line.

![[Frank-Starling law.webp|900]]
*Supplemental Cardio Pictures — Frank–Starling relation between filling and stroke volume.*

## C2 — action potentials, automaticity, and conduction

### Fast-response ventricular action potential

**[OBJECTIVE]**

| Phase | Dominant current/event | Retrieval anchor |
|---:|---|---|
| 0 | Fast Na⁺ influx | Upstroke/conduction in atrial, ventricular, Purkinje tissue |
| 1 | Transient outward K⁺ | Early notch |
| 2 | L-type Ca²⁺ influx balanced by K⁺ efflux | Plateau and trigger for EC coupling |
| 3 | Delayed rectifier K⁺ efflux | Repolarization |
| 4 | I<sub>K1</sub> stabilizes resting potential | Ventricular resting V<sub>m</sub> near −88 mV in C2 |

**[LECTURER]** I<sub>K1</sub> is emphasized as the stabilizer of the ventricular resting membrane
potential. A depolarized resting potential inactivates fast Na⁺ channels, slows conduction, and can
convert a fast response toward slow-response behavior.

> [!info] Cardio Pictures supplement
> High-yield visual reinforcement; professor material above remains first-line.

![[Action potential and ion flux in myocardial contractile cells.webp|900]]
*Supplemental Cardio Pictures — Contractile-cell action-potential phases and dominant ion fluxes.*

### Nodal automaticity

- Phase 4 depolarization reflects I<sub>f</sub>, Ca²⁺ entry, and declining K⁺ conductance.
- Nodal phase 0 is Ca²⁺-dependent, not fast-Na⁺-dependent.
- Sympathetic stimulation steepens phase 4 and reaches threshold sooner; vagal input does the reverse.
- Pacemaker hierarchy in C2: SA > AV/junctional > Purkinje; overdrive suppression normally keeps
  subsidiary pacemakers quiet.
- Long action potential/refractory period prevents tetanus and limits immediate re-excitation;
  conduction block plus recovered tissue creates the substrate for re-entry.

![[elec-slow-vs-fast-ap.webp|1050]]
*Professor-derived C2 comparison: fast-response working/Purkinje tissue versus slow-response nodal
tissue. Rehearse the different phase-0 ion and phase-4 behavior before reading the labels.*

## C3 — one cardiac cycle across representations

| Electrical/mechanical event | Valves | Volume | Bedside/tracing consequence |
|---|---|---|---|
| P wave → atrial systole | Mitral open, aortic closed | Final filling toward EDV | JVP a wave; S4 if filling a stiff ventricle |
| QRS → isovolumic contraction | Both closed after AV-valve closure | Fixed EDV | S1; vertical PV upstroke |
| LV pressure > aorta → ejection | Aortic open | LV volume falls | Arterial upstroke; leftward PV limb |
| T wave/relaxation → aortic closure | Both closed initially | Fixed ESV | S2/dicrotic notch; vertical PV downstroke |
| LA pressure > LV → filling | Mitral open | LV volume rises | Rapid filling; S3 if abnormal volume loading |

**[LECTURER]** EDV is important because preload sets the initial fiber length and strongly determines
the force available for the following beat.

![[clincard-wiggers-jvp-heartsounds.webp|1100]]
*Professor-derived integrated Wiggers/JVP/heart-sound alignment.*

### PV-loop perturbations

**[DISCRIMINATOR]**

| Change | EDV | ESV | SV | Loop signature |
|---|---:|---:|---:|---|
| ↑Preload | ↑ | ~same | ↑ | Rightward filling with wider loop |
| ↑Afterload | ~same initially | ↑ | ↓ | Higher pressure, narrower loop |
| ↑Contractility | ~same | ↓ | ↑ | ESPVR up/left |
| ↓Compliance | ↓/variable | ~same | ↓/variable | EDPVR up/left; higher pressure at a given volume |

> [!info] Cardio Pictures supplement
> High-yield visual reinforcement; professor material above remains first-line.

![[Cardiac chamber pressures.webp|900]]
*Supplemental Cardio Pictures — Chamber and great-vessel pressures across the cardiac cycle.*

## C4/C8 — cardiac output, venous return, and Guyton curves

$$CO = HR \times SV$$

$$CO = \frac{\text{arterial pressure} - \text{right atrial pressure}}{TPR}$$

$$VR = \frac{MSFP - RAP}{RVR}$$

### Fick principle

**[LECTURER]**

Conservation of mass gives:

$$CO = \frac{\dot V O_2}{C_{aO_2}-C_{vO_2}}$$

The C4 lecturer explicitly identifies Fick as a measurement principle to know. For an exercise or
oxygen-delivery problem, ask whether the change is in flow, arterial content, venous extraction, or
all three.

### Curve rules

| Perturbation | Cardiac function curve | Vascular function curve |
|---|---|---|
| ↑Contractility | Shifts upward | No direct shift |
| ↓Contractility/HF | Shifts downward | No direct shift initially |
| ↑Blood volume or venoconstriction | No direct cardiac shift | Parallel/right shift via ↑MSFP |
| Hemorrhage or venodilation | No direct cardiac shift | Parallel/left shift via ↓MSFP |
| ↑RVR/TPR | No direct cardiac shift | Flattens slope; pressure-axis intercept/MSFP unchanged if volume/compliance unchanged |

![[CV Function Curve Shifts.webp|1050]]
*[SUPPLEMENTAL] Cardio Pictures summary of cardiac-function shifts and venous-return shifts. Use the
course table above for the exam wording and remember that changing resistance pivots rather than
parallel-shifts the venous-return curve.*

> [!important] **[LECTURER]**
> C4 says its exam questions focus on the **cardiac function curve**, even when a vascular-function
> curve is present. The lecturer explicitly says a vascular-function-only question is not his exam
> focus. Still understand MSFP, slope, and the equilibrium point because they explain the cardiac
> curve's operating point.

### Venous system

- Veins hold **>60%** of blood volume and are roughly **20–30×** more compliant than arteries in C8.
- Volume or venoconstriction lowers venous capacitance, raises MSFP, and increases the VR gradient.
- RAP/CVP is the downstream pressure; MSFP is the no-flow equilibrated pressure; PVP is upstream.
- Skeletal-muscle and respiratory pumps move blood through one-way valves toward the thorax.
- C8 explicitly marks its JVP material off-exam for the physiology portion; JVP remains important in
  the clinical C13 material.

## C5 — hemodynamics

$$Q = \frac{\Delta P}{R} \qquad R = \frac{8\eta L}{\pi r^4}$$

| Principle | Exam consequence |
|---|---|
| Flow requires a pressure gradient, not simply high absolute pressure | Rearrange the equation before inserting values |
| Resistance varies inversely with radius⁴ | Arterioles dominate controllable TPR |
| Resistance in series adds; parallel beds lower total resistance | Organ beds behave as parallel circuits |
| Compliance = ΔV/ΔP | Reduced arterial compliance raises pulse pressure |
| Reynolds number rises with diameter, velocity, and density and falls with viscosity | High velocity, large caliber, or low viscosity promotes turbulence |
| Hematocrit is the major blood-viscosity determinant emphasized in C5 | Polycythemia raises resistance; anemia favors turbulence |

> [!important] **[LECTURER] [RED-SLIDE]**
> C5 explicitly identifies circulating blood volume as approximately **7% of body weight**, says it
> is highlighted red, and expects conversion between body mass and blood volume.

## C6/C7 — microcirculation, Starling forces, and edema

### Local flow control

**[LECTURER]**

The C6 lecturer says the three summaries are testable:

1. **Metabolic/functional hyperemia:** increased tissue metabolism lowers O₂/raises metabolites and
   dilates local resistance vessels.
2. **Myogenic response:** increased intravascular pressure stretches smooth muscle and triggers
   constriction, stabilizing flow.
3. **Flow-mediated dilation:** increased shear stimulates endothelial NO and dilation.

Coronary flow is predominantly diastolic on the left. Because myocardial O₂ extraction is already
high at rest, increased demand requires increased coronary flow.

$$NFP = (P_c-P_i) - (\pi_c-\pi_i)$$

$$Q_f = K_{fc}\times NFP$$

| Edema type | Broken mechanism |
|---|---|
| Venous | ↑Capillary hydrostatic pressure |
| Inflammatory | ↑Permeability/K<sub>fc</sub> and interstitial protein |
| Hypoalbuminemic | ↓Plasma oncotic pressure |
| Lymphatic | Drainage failure; the lesion is outside the basic Starling equation |

**C7 anchor:** approximately **20 L/day filtered, 17 L reabsorbed, and 2–4 L returned by lymphatics**.

> [!info] Cardio Pictures supplement
> High-yield visual reinforcement; professor material above remains first-line.

![[Myocardial perfusion during the cardiac cycle.webp|900]]
*Supplemental Cardio Pictures — Phasic myocardial perfusion across systole and diastole.*

## C9 — reflex and exercise integration

| Reflex | Trigger/sensor | Afferent | Dominant response |
|---|---|---|---|
| Baroreceptor | Carotid sinus/aortic arch stretch | CN IX/X → NTS | Acute BP buffering through HR, contractility, arterioles, and veins |
| Chemoreceptor | Low O₂/high CO₂/low pH; severe hypotension | CN IX/X → NTS | Ventilation plus pressor rescue when pressure is profoundly low |
| Bainbridge | RA/venoatrial stretch from increased VR | Vagal afferent | Tachycardia to clear central volume |
| Cushing | Increased ICP threatening cerebral perfusion | Central ischemic response | Hypertension; secondary baroreflex bradycardia |
| Muscle metaboreflex | Metabolites in working muscle | Muscle afferent/CNS | Sympathetic support of CO and redistribution |

> [!important] **[LECTURER]**
> The lecturer calls the integrated **baroreceptor-reflex response slide** the most important slide
> in that section. Know receptor location, CN IX versus X, NTS integration, and the full pressor and
> depressor effector pattern—not merely “HR changes.”

![[bp-pressor-depressor.webp|1050]]
*Professor-derived C9 visual: increased arterial pressure drives the depressor response; decreased
pressure drives the coordinated pressor response across heart, arterioles, and veins.*

During dynamic exercise: HR, SV, CO and systolic pressure rise; TPR often falls because active-muscle
vasodilation outweighs constriction elsewhere. Local metabolites can override sympathetic tone in
active muscle while sympathetic venoconstriction and the muscle/respiratory pumps support VR.

## Retrieval prompts

1. Predict the PV-loop change produced independently by increased preload, afterload, contractility,
   and reduced compliance.
2. Explain why venoconstriction raises VR without increasing total blood volume.
3. Starting with an increased arteriolar radius, predict resistance, flow, capillary pressure, and
   possible edema consequences.
4. Derive the baroreflex response to acute hemorrhage through receptor firing, autonomic output, HR,
   contractility, arterioles, and veins.
5. Compare cardiac and smooth-muscle contraction at the calcium sensor and phosphorylation step.
6. Explain why tachycardia can increase CO initially yet reduce coronary supply and ventricular filling.

## Sources

- Cardiac and Vascular Muscle MOC · Cardiac Electrical Activity MOC · Cardiac Cycle MOC
- Cardiac Output and Venous Return MOC · Hemodynamics MOC · Microcirculation MOC
- Lymphatic System MOC · Venous System MOC · Blood Pressure Control MOC
- [[Cardiac Tracings - Electrical Pressure Volume and Bedside]]
- [[Cardiovascular Reflexes - Integrated Comparison]] · [[Exercise - Integrated Cardiovascular Response]]
