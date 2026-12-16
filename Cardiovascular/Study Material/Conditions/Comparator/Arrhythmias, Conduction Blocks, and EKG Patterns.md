---
title: Arrhythmias, Conduction Blocks, and EKG Patterns
type: condition-comparator
system: Cardiovascular
topic: arrhythmias and electrocardiography
status: active
cssclasses:
  - study-guide
---

# Arrhythmias, Conduction Blocks, and EKG Patterns

[[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] · [[Cardiovascular/Study Material/Conditions/Comparator/Cardiovascular - Condition Comparators|Condition Comparators]] · [[Cardiovascular/Study Material/Conditions/Cardiovascular - Conditions Quick HY Review|Conditions Quick HY Review]] · [[Cardiovascular/Study Material/Integration/Arrhythmia - Tracing to Drug and Device|Arrhythmia Integration]] · [[Cardiovascular/Study Material/Drugs/Antiarrhythmic Drugs|Antiarrhythmic Drugs]]

> [!info] How to use this note
> - Standardizes the fixed ECG reading sequence (`C11.2`, `C20`, `C40`) and separates supraventricular, pre-excitation, ventricular, AV nodal block, and bundle-branch patterns (`C30`, `C32`, `C36`, `C40`)
> - Source-backed course comparisons, not clinical guidance

## 1. Fixed ECG interpretation order & rapid rules (`C11.2`, `C20`, `C40`)

1. **Standardization & calibration:** **25 mm/s** (`1 small box = 0.04 s = 40 ms`; `1 large box = 0.20 s = 200 ms`; `5 large boxes = 1 s`), **10 mm/mV**; **positive `aVR`** usually signals **limb-lead reversal** before assuming extreme axis.
2. **Rate (`300 / large boxes` if regular; `beats in 6 s × 10` if irregular)** → **Rhythm & P before every QRS** (normal sinus P upright in I, II, aVF and inverted in aVR) → **PR interval (`120–200 ms`)** → **QRS (`<120 ms` narrow vs. `≥120 ms` wide)** → **Axis (`Lead I` vs. `aVF/II`)** → **ST segment / T waves / Q waves / QT (`QTc` normal <450 ms men, <470 ms women)**.

## 2. Tachyarrhythmias compared (`C30`, `C32`, `C36`, `C40`)

| Rhythm | Mechanism & ECG signature | Hemodynamic & stroke rule | Acute vs. chronic management |
|---|---|---|---|
| **Sinus Tachycardia** | Accelerated normal SA nodal firing (**P upright I/II** preceding every narrow QRS, `>100 bpm`, physiological response) | Search secondary trigger (**fever, pain, anemia, hypovolemia, hyperthyroidism, PE, hypoxia**) | **Treat the underlying driver**, not primary rate suppression |
| **[[Cardiovascular/Study Material/Concepts/Atrial Fibrillation\|Atrial Fibrillation (AF)]]** | Chaotic pulmonary-vein microreentry; **irregularly irregular R–R**, **no distinct P waves**, fibrillatory baseline (`C40` hyperthyroid AF) | **Two parallel questions:** (1) Ventricular rate/rhythm control AND (2) **Thromboembolic stroke prevention (`CHA₂DS₂-VASc`)** — **cardioversion does NOT remove stroke risk!** | Unstable → **synchronized DC cardioversion**; Stable → **β-blocker or non-DHP CCB** rate control (`Class IC flecainide / III` if structurally normal or amiodarone/ablation) + **[[Cardiovascular/Study Material/Drugs/Direct Oral Anticoagulants\|DOAC]] / warfarin** |
| **Atrial Flutter (AFL)** | Counter-clockwise **cavotricuspid isthmus macroreentry** (~300 bpm atrial); **sawtooth `F` waves** (inferior II/III/aVF), often 2:1 or variable block (`~150 bpm`) | Same stroke anticoagulation framework as AF (`CHA₂DS₂-VASc`) | **Rate control / cardioversion**; definitive **CTI catheter ablation** (`>90%` cure) |
| **AVNRT (Paroxysmal SVT)** | **Dual AV nodal pathways** (fast + slow AV nodal reentry); **regular narrow QRS (`150–250 bpm`)**, **P hidden in QRS** or retrograde pseudo-`r'` / pseudo-`S` | Sudden onset/offset palpitations | **Vagal maneuvers** → **IV adenosine** (stops AV node conduction transiently); chronic β-blocker/CCB or slow-pathway ablation |
| **WPW Syndrome (Accessory Pathway)** | Congenital **Bundle of Kent** bypassing AV node; baseline **short PR (`<120 ms`) + delta wave** (slurred QRS upstroke); **orthodromic (narrow)** vs. **antidromic (wide)** AVRT | **CRITICAL TRAP: In AF + WPW (pre-excited irregularly irregular wide tachycardia), AV-nodal blockers (`adenosine, β-blockers, CCBs, digoxin`) funnel all atrial impulses down the fast accessory pathway → `VF`!** | Unstable → **synchronized cardioversion**; Stable pre-excited AF → **IV procainamide (or ibutilide)**; definitive **catheter ablation** |
| **Monomorphic Ventricular Tachycardia (`VT`, `C30`, `C36`, `C40`)** | Scar-mediated ventricular reentry (post-MI); **wide QRS (`≥120 ms`)**, **AV dissociation**, **fusion/capture beats**, **concordance** across V1–V6 | **Default treat wide-complex tachycardia as VT until proven otherwise (`C30`)** | Unstable → **synchronized cardioversion (pulseless → defibrillation)**; Stable → **amiodarone/procainamide/lidocaine** → **scar ablation + ICD** |
| **Torsades de Pointes (Polymorphic VT)** | Early afterdepolarizations (**`EADs` Phase 2/3**) from **prolonged QT** (drugs: **Class IA/III, macrolides, haloperidol**, ↓K⁺, ↓Mg²⁺, congenital LQTS) | "Twisting of the points" undulating QRS axis; degenerates to **VF** | **IV magnesium sulfate (`MgSO4`)** first-line (stable); defibrillation if pulseless; correct K⁺/stop offending QT drug |

## 3. Bradyarrhythmias, AV blocks, and bundle branch patterns (`C11.2`, `C20`, `C37`, `C40`)

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    B{"Slow rhythm or prolonged PR / conduction block"}
    B -->|"PR >200 ms, every P conducted 1:1"| AV1["1° AV Block<br/>Usually nodal, benign"]
    B -->|"Progressive PR lengthening →<br/>dropped QRS (group beating)"| AV2A["2° Mobitz I (Wenckebach)<br/>AV node block; atropine-responsive"]
    B -->|"Constant PR before sudden<br/>dropped QRS ± wide QRS"| AV2B["2° Mobitz II (Infra-Hisian)<br/>High progression risk → Pacemaker"]
    B -->|"Complete AV dissociation:<br/>atrial P march independently of escape QRS"| AV3["3° Complete Heart Block<br/>Atropine temporary → Permanent Pacemaker"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class B dec
    class AV1,AV2A,AV2B,AV3 out
```

| Pattern | ECG signature | Anatomical site & key clinical implication |
|---|---|---|
| **Right Bundle Branch Block (RBBB)** | `QRS ≥120 ms` + **`rSR'` ("bunny ears") in V1–V2** + **wide slurred `S` wave in I, V5–V6** (**`MaRRoW`**: `M` in V1, `W` in V6) | Can occur with normal heart, RV strain (PE!), ASD, or ischemia; **ST-segment localization for MI remains interpretable** |
| **Left Bundle Branch Block (LBBB)** | `QRS ≥120 ms` + **broad monophasic `R` (or notched `M`) in I, aVL, V5–V6** + **deep `QS`/`rS` (`W`) in V1–V2** (**`WiLLiaM`**: `W` in V1, `M` in V6) | Almost always signals structural heart disease (HTN, AS, CAD, CMP); **new LBBB obscures standard ST-elevation rules (`Sgarbossa` criteria / clinical urgency)**; with `QRS ≥150 ms` + `EF ≤35%` → **CRT** |
| **Pacemaker vs. ICD (`C30`, `C37`, `C40`)** | Atrial/ventricular pacing spikes (`pacemaker`) vs. shock/anti-tachycardia therapy (`ICD`) | **Pacemaker** treats symptomatic bradycardia / **Mobitz II / 3° complete block**; **ICD** prevents sudden arrhythmic death (`EF ≤35%`, prior VT/VF arrest) |

## 4. Related

[[Cardiovascular/Lecture/C11.2 Introduction to EKG - Detailed Notes|C11.2 Intro EKG]] · [[Cardiovascular/Lecture/C20 EKG 2 - Chamber Enlargement, Conduction Blocks and Ischemia - Detailed Notes|C20 EKG 2]] · [[Cardiovascular/Lecture/C30 Clinical Arrhythmias - Detailed Notes|C30 Arrhythmias]] · [[Cardiovascular/Lecture/C32 Pharmacologic Treatment of Arrhythmias - Detailed Notes|C32 Antiarrhythmics]] · [[Cardiovascular/Lecture/C40 EKG Practice Interactive Review - Detailed Notes|C40 EKG Practice]] · [[Cardiovascular/Study Material/Concepts/AV Block|AV Block]] · [[Cardiovascular/Study Material/Concepts/Bundle Branch Block|Bundle Branch Block]]
