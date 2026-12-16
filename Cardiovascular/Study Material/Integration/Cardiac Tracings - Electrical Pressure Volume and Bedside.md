---
title: Cardiac Tracings — Electrical, Pressure, Volume, and Bedside Alignment
type: integration
tags:
  - integration
  - cardiac-cycle
  - hemodynamics
  - electrocardiography
modules:
  - Cardiac Electrical Activity
  - Cardiac Cycle
  - Electrocardiography
  - Clinical Cardiology
status: active
system: Cardiovascular
cssclasses:
  - study-guide
---
# Cardiac Tracings — Electrical, Pressure, Volume, and Bedside Alignment

> [!summary]
> ECG, Wiggers, pressure–volume loop, JVP, arterial pressure, and wedge pressure are not separate
> memorization tasks. They are different views of the same sequence: **electrical activation changes
> chamber pressure; pressure gradients move valves; valve state changes volume; those events create
> pulses, sounds, and catheter waveforms.**

## Mental model

Read every tracing with the same questions:

1. What chamber was electrically activated?
2. Which pressure just crossed another pressure?
3. Which valve opened or closed?
4. Is volume changing or fixed?
5. What bedside sound, JVP wave, or catheter feature should appear?

## One cycle aligned across representations

| Electrical event | Mechanical phase | Valve event | LV pressure/volume | PV-loop segment | Sound/pulse consequence |
|---|---|---|---|---|---|
| **P wave** | Atrial systole completes filling | Mitral open, aortic closed | Small late rise in LV volume/pressure | End of filling | JVP **a wave**; S4 if atrium fills a stiff ventricle |
| **QRS** | Isovolumic contraction begins | Mitral closes when LV > LA | Pressure rises rapidly at fixed EDV | Vertical upstroke | **S1**; JVP c wave from tricuspid bulging/ventricular systole |
| Ventricles fully depolarized / ST segment | Ejection | Aortic opens when LV > aorta | Volume falls; LV and aortic pressures rise then fall together | Leftward ejection limb | Arterial systolic upstroke; JVP x descent then v-wave filling |
| **T wave** | Relaxation begins | Aortic closes when aorta > LV | Pressure falls rapidly at fixed ESV | Vertical downstroke | **S2** and dicrotic notch |
| Electrical diastole | Rapid filling → diastasis | Mitral opens when LA > LV | Volume rises at low pressure | Rightward filling limb | JVP y descent; S3 with rapid volume loading |

![[clincard-wiggers-jvp-heartsounds.webp]]
*Wiggers, JVP, and heart sounds share one time axis; the pressure crossings explain the valves and sounds.*

## Valve logic generates the whole cycle

| Phase | Mitral valve | Aortic valve | Volume behavior |
|---|---|---|---|
| Filling | Open | Closed | LV volume increases |
| Isovolumic contraction | Closed | Closed | EDV fixed while pressure rises |
| Ejection | Closed | Open | LV volume decreases |
| Isovolumic relaxation | Closed | Closed | ESV fixed while pressure falls |

No valve opens because of an electrical command. Leaflets move passively when the pressure gradient
reverses. The ECG therefore precedes the mechanical event it initiates.

## What each representation makes easiest to see

| Representation | Best for | What it hides |
|---|---|---|
| **ECG** | Activation sequence, rate, rhythm, conduction, injury vectors | Pressure, valve state, actual mechanical output |
| **Wiggers diagram** | Timing among ECG, chamber/aortic pressure, volume, valves, and sounds | Stroke work and load-dependent loop geometry |
| **Pressure–volume loop** | Preload, afterload, contractility, compliance, SV, stroke work | Explicit time and right-sided events |
| **Arterial waveform** | Systolic/diastolic pressure, pulse contour, dicrotic notch | Filling pressure and chamber source of low output |
| **JVP/RA waveform** | Right-atrial contraction, relaxation, filling, and emptying | Left-sided filling pressure |
| **PA/PCWP tracing** | Pulmonary pressure and a surrogate for left-atrial filling pressure | Direct LV volume and coronary anatomy |

## The JVP waveform is a right-sided Wiggers diagram

| Wave/descent | Event | What exaggerates or removes it |
|---|---|---|
| **a wave** | Right-atrial contraction | Large with resistance to RA emptying; cannon with AV dissociation; absent in AF |
| **c wave** | Early ventricular systole/tricuspid bulging | Often difficult to see clinically |
| **x descent** | Atrial relaxation and downward movement during systole | Part of normal systolic fall |
| **v wave** | Venous filling of a closed tricuspid valve | Large/merged cv wave in tricuspid regurgitation |
| **y descent** | Tricuspid opening and RV filling | Represents early diastolic emptying of the atrium |

![[clincard-jvp-waveform-labeled.webp]]
*The a–c–x–v–y sequence can be derived from atrial pressure and tricuspid valve state.*

## Arterial, PA, and wedge tracings

| Signal | Typical information | Normal range in the C15 note | Key clue |
|---|---|---:|---|
| **Systemic arterial pressure** | LV ejection into the arterial tree | Context-dependent | Dicrotic notch marks aortic closure; pulse pressure reflects SV/compliance |
| **RA pressure** | Right-sided preload | Mean **2–6 mmHg** | Tracks JVP clinically |
| **RV pressure** | RV systolic work and filling pressure | **15–30 / 2–8 mmHg** | Large systolic–diastolic swing without a dicrotic notch |
| **PA pressure** | Pulmonary arterial load | **15–30 / 8–15 mmHg**; mean ~10–20 | Dicrotic notch from pulmonic closure |
| **PCWP** | Pulmonary venous/left-atrial filling-pressure surrogate | **~6–12 mmHg** | High wedge = left-sided congestion; large systolic V wave suggests MR |

![[Pulmonary artery Catheter Waveform.webp]]
*Sequential catheter waveforms reflect the chamber and vessel the catheter tip occupies.*

## Wedge pressure converts congestion into mechanism

- **Low PCWP + low CO** can mean inadequate preload rather than primary contractile failure.
- **High PCWP + low CO** indicates a congested pump that still cannot move blood forward.
- **Very high PCWP with a large V wave** points toward systolic regurgitant filling of the left atrium,
  as in severe mitral regurgitation.
- RA and PCWP together distinguish predominantly right-sided, left-sided, or biventricular congestion.

The C15 worked cases make the rule concrete:

| Pattern | Hemodynamic interpretation | Immediate reasoning direction |
|---|---|---|
| Low RA/PCWP, low CO after aggressive diuresis | Underfilled circulation | Restore preload rather than reflexively adding inotropy |
| High RA/PCWP, low CO, very slow paced HR | Congested low-output state with a rate limitation | Remove congestion and correct the inappropriate rate |
| PCWP 38 with V wave 45, low CO and hypotension | Severe MR with pulmonary congestion and shock | Support pressure/output and address the valve lesion |

## PV-loop changes predict bedside tracings

| Lesion/state | PV-loop change | Pressure/sound consequence |
|---|---|---|
| **Aortic stenosis** | High systolic LV pressure; increased afterload; narrowed ejection | LV–aortic systolic gradient, delayed weak pulse, systolic ejection murmur |
| **Aortic regurgitation** | Loss of true isovolumic phases; high EDV/volume work | Rapid diastolic aortic-pressure fall, wide pulse pressure, diastolic murmur |
| **Mitral stenosis** | Impaired filling and reduced LV preload | Persistent diastolic LA–LV gradient, elevated LA/PCWP, diastolic rumble |
| **Mitral regurgitation** | Systolic LV volume escapes into LA | Large LA/PCWP V wave, holosystolic murmur, volume-loaded LV |
| **HFrEF/DCM** | Depressed ESPVR, ↑ESV, often ↑EDV | Low forward SV with elevated filling pressure; S3/volume-overload pattern |
| **HFpEF/HCM/RCM** | EDPVR shifts up/left; pressure rises at lower volume | Elevated filling pressure despite preserved EF; S4/stiff-ventricle pattern |

## ECG-to-mechanics boundaries

- A normal electrical sequence does not guarantee normal contraction or output.
- A wide QRS can create mechanical dyssynchrony because ventricular activation no longer follows the
  rapid His–Purkinje sequence.
- Atrial fibrillation removes organized atrial contraction: no consistent P wave, no JVP a wave, and
  loss of the atrial contribution to late ventricular filling.
- Complete AV block dissociates atrial and ventricular timing, creating cannon a waves when the atrium
  contracts against a closed tricuspid valve.
- Ischemic ST/T changes identify electrical injury; catheter and pressure signals determine whether the
  same patient is congested, underfilled, or in shock.

## Common confusions and exceptions

- **The PV loop has no explicit time axis.** Match its corners to valve events before aligning it with ECG.
- **JVP is right-sided; PCWP is left-sided.** They may diverge.
- **S1/S2 are valve closure sounds, not opening sounds.**
- **S3 and S4 are filling sounds:** S3 follows rapid filling; S4 requires organized atrial contraction.
- **A pressure number without its waveform can mislead.** Large V waves, respiratory variation, rhythm,
  and catheter position matter.
- **EF is a fraction, not flow.** A preserved EF can coexist with low SV and very high filling pressure.

## Cardio Pictures supplement

> [!info]
> Supplemental visuals from `Other/Cardio Pictures`; lecture/source claims remain in the linked canonical notes.

![[Complete Wiggers.webp|900]]
*Complete Wiggers integration of pressure, volume, ECG, sounds, and JVP.*

![[Jugular venous pressure tracings.webp|900]]
*JVP waveform pattern comparison.*

![[Pressure-volume loops and valvular disease.webp|900]]
*Valvular-disease pressure-volume patterns.*

![[ECG localization of STEMI.webp|900]]
*Lead-to-territory STEMI localization.*

![[Abnormalities of the PR interval .webp|900]]
*Course-aligned supplemental visual — Abnormalities of the PR interval.*

![[Abnormalities of the ST segment.webp|900]]
*Course-aligned supplemental visual — Abnormalities of the ST segment.*

![[Auscultation in valvular defects.webp|900]]
*Course-aligned supplemental visual — Auscultation in valvular defects.*

![[Deviation of the cardiac axis.webp|900]]
*Course-aligned supplemental visual — Deviation of the cardiac axis.*

![[ECG interpretation algorithm EKG.webp|900]]
*Course-aligned supplemental visual — ECG interpretation algorithm.*

![[EKG Intervals.webp|900]]
*Course-aligned supplemental visual — EKG Intervals.*

![[Extra heart sounds (gallops).webp|900]]
*Course-aligned supplemental visual — Extra heart sounds (gallops).*

![[Grading of murmur intensity.webp|900]]
*Course-aligned supplemental visual — Grading of murmur intensity.*

![[JVD changes.webp|900]]
*Course-aligned supplemental visual — JVD changes.*

![[JVP waves and abnormalities.webp|900]]
*Course-aligned supplemental visual — JVP waves and abnormalities.*

![[Normal heart sounds.webp|900]]
*Course-aligned supplemental visual — Normal heart sounds.*

![[Phonocardiogram of diastolic murmurs.webp|900]]
*Course-aligned supplemental visual — Phonocardiogram of diastolic murmurs.*

![[Phonocardiogram of systolic heart murmurs.webp|900]]
*Course-aligned supplemental visual — Phonocardiogram of systolic heart murmurs.*

![[Premature beats EKG.webp|900]]
*Course-aligned supplemental visual — Premature beats.*

![[Right vs left bundle branch block EKG.webp|900]]
*Course-aligned supplemental visual — RBBB vs LBBB.*

![[Splitting of heart sounds.webp|900]]
*Course-aligned supplemental visual — Splitting of heart sounds.*

![[T Wave variations EKG.webp|900]]
*Course-aligned supplemental visual — T Wave variations.*

![[Timing of heart murmurs.webp|900]]
*Course-aligned supplemental visual — Timing of heart murmurs.*

## Retrieval prompts

1. Starting from the QRS complex, derive the next valve event, heart sound, PV-loop segment, and arterial change.
2. Why is there no JVP a wave in atrial fibrillation, and why can complete heart block create cannon a waves?
3. How does severe MR appear simultaneously on the PV loop, wedge tracing, and auscultation?
4. Distinguish low-output underfilling from low-output congestion using RA pressure and PCWP.
5. Why can HFpEF have a preserved EF but an abnormal wedge pressure?

## Sources

- C2-4 - Conduction of the Electrical Impulse and Basis of the ECG — electrical activation and ECG timing
- C3-1 - Events of the Cardiac Cycle - Wiggers Diagram — pressure crossings, valves, sounds, JVP, and Wiggers timing
- C3-2 - Events of the Cardiac Cycle - Pressure-Volume Loop — PV-loop corners, loads, work, and valve lesions
- C11-1 - Introduction to EKG - Fundamentals, Leads and Intervals — ECG intervals and lead framework
- C11-2 - Introduction to EKG - Rhythms, Ectopy and AV Block — rhythm effects on atrial and ventricular timing
- C20-1 - EKG 2 - Chamber Enlargement, Conduction Blocks and Ischemia — chamber/conduction changes and mechanical implications
- C13-1 - Clinical Cardiology - Bedside Cardiac and Peripheral Vascular Exam — JVP, sounds, murmurs, and pulse findings
- C15-1 - Clinical Cardiology - Introduction and Pathophysiology of Heart Failure — invasive hemodynamics, wedge pressure, and worked cases
