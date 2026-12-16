---
title: Cardiovascular Management Decision Flowchart
type: integration
status: active
course: Cardiovascular
tags:
  - cardiovascular
  - clinical-reasoning
  - flowcharts
  - arrhythmia
  - acs
  - heart-failure
  - hypertension
  - shock
system: Cardiovascular
cssclasses:
  - study-guide
---
# Cardiovascular Management Decision Flowchart

> [!warning] Supplemental visual framework
> This diagram organizes retrieval across four presentations (arrhythmia, ischemia/ACS, HF/HTN, acute
> shock); it does **not** replace the professor lectures or establish new diagnostic thresholds. Every
> branch below is cross-checked against a specific lecture note — see .
> Follow the linked C lecture when a branch is incomplete or conflicts with current course language.

## Diagram

```mermaid
%%{init: {"flowchart": {"curve": "linear", "nodeSpacing": 25, "rankSpacing": 40}}}%%
flowchart TB

  A0([Start])
  A1{Primary problem?}

  B0[Arrhythmia]
  C0[Ischemia / ACS]
  D0[HF / HTN / BP]
  E0[Acute shock]

  B1{"SVT vs<br/>Ventricular?"}
  C1{"Chronic<br/>or acute?"}
  D1{"HFrEF / HFpEF<br/>/ HTN?"}
  E1{Shock type?}

  B2[SVT / AF / AFL]
  B10[VT / VF]

  C2[Chronic ASCVD]
  C3["Acute coronary<br/>syndrome"]

  D2[HFrEF]
  D10[HFpEF]
  D20[Isolated HTN]

  E2[Cardiogenic]
  E3["Septic /<br/>distributive"]
  E4[Hypovolemic]

  B2a{"AVNRT/AVRT vs<br/>AF/AFL?"}
  B20["PSVT: vagal maneuvers →<br/>adenosine (or IV non-DHP<br/>CCB/esmolol)"]
  B3{"AF/AFL:<br/>rate or rhythm?"}
  B3w["⚠ Pre-excited AF (WPW):<br/>avoid AV-nodal blockers →<br/>procainamide / cardioversion"]
  B3s["Stroke prevention:<br/>CHA₂DS₂-VASc →<br/>anticoagulate if indicated"]

  C4["Aspirin + statin + BP control<br/>+ antianginal (BB/nitrate/CCB);<br/>PCI only after 2 antianginals<br/>fail (COURAGE)"]
  C5{Reperfusion?}

  D3["HFrEF core meds (Big 4):<br/>ACEI/ARB/ARNI + BB<br/>+ MRA + SGLT2i"]
  D11["HFpEF: control BP + volume<br/>(no therapy proven to<br/>reduce mortality)"]
  D21["First-line HTN:<br/>ACEI/ARB, thiazide,<br/>DHP CCB"]

  E5["Inotrope: dobutamine,<br/>milrinone, or epinephrine<br/>(no beta blocker in shock)"]
  E7["Norepinephrine<br/>first-line"]
  E9["Fluids /<br/>blood products"]

  B4[Rate control]
  B7[Rhythm control]
  B11q{"Pulse and<br/>hemodynamically stable?"}

  C6["Primary PCI<br/>(goal door-to-balloon<br/>90 min)"]
  C7["Thrombolytic (tPA) if PCI<br/>not achievable in<br/>90–120 min → transfer"]

  D4{"Volume<br/>overloaded?"}
  D7["Add-on: hydralazine + nitrate<br/>(Class I — NYHA III–IV Black<br/>patients; IIa otherwise)"]
  D8["AF in HFrEF: BB ± digoxin,<br/>amiodarone (Class III);<br/>avoid non-DHP CCB"]
  D12["HFpEF meds: diuretic (I),<br/>SGLT2i (IIa), spironolactone (IIb),<br/>ACEI/ARB/ARNI (IIb)"]

  D22{"HTN<br/>comorbidities?"}

  D26["Resistant HTN (confirm<br/>technique/adherence + screen<br/>secondary causes first):<br/>MRA, α1 blocker, α2 agonist,<br/>hydralazine/minoxidil"]

  D27["Pregnancy HTN:<br/>labetalol, nifedipine,<br/>methyldopa, hydralazine<br/>(never ACEI/ARB)"]

  D28["HTN emergency IV:<br/>nicardipine, nitroprusside,<br/>labetalol, nitroglycerin"]

  E6["Add norepinephrine<br/>vasopressor"]
  E8["Add vasopressin,<br/>then angiotensin II<br/>(not epinephrine — C10)"]
  E10["Temporary norepinephrine<br/>support if refractory"]

  B5{"HFrEF or structural<br/>heart disease?"}
  B8{"HFrEF or structural<br/>heart disease?"}

  B11p["Pulseless VT/VF:<br/>defibrillation + ACLS"]
  B11u["Unstable VT with pulse:<br/>synchronized cardioversion"]
  B11s{"Stable VT:<br/>post-MI/ischemic<br/>or torsades?"}

  C8["ACS meds: aspirin + P2Y12<br/>(ticagrelor preferred) +<br/>anticoagulant (heparin/LMWH)<br/>± BB (if not hypotensive) +<br/>high-intensity statin;<br/>add ACEI/ARB/ARNI+MRA+SGLT2i<br/>if HFrEF"]

  D5["Loop diuretic<br/>if overloaded"]
  D6["Optimize core meds ± digoxin<br/>(symptom/hospitalization<br/>benefit only — no mortality<br/>benefit)"]

  D24["CAD/HFrEF/AF:<br/>BB + ACEI/ARB/ARNI<br/>+ statin ± antiplatelet"]

  D25["Black patient, no CKD/HFrEF:<br/>thiazide or DHP CCB<br/>(historical JNC8 guidance —<br/>lecture flags as controversial)"]

  B6["Beta blocker only<br/>(avoid non-DHP CCB —<br/>negative inotropy)"]
  B6b["Beta blocker or non-DHP CCB<br/>(verapamil/diltiazem)"]
  B9["Class III (amiodarone,<br/>sotalol) — IC avoided<br/>(structural disease)"]
  B9b["Class IC (flecainide,<br/>propafenone) — safe only<br/>without structural/<br/>ischemic disease"]

  B12["Post-MI/ischemic VT:<br/>Class IB<br/>(lidocaine, mexiletine)"]
  B12t["Torsades: magnesium<br/>(± pacing/isoproterenol<br/>if bradycardia-dependent)"]
  B13["Recurrent VT:<br/>Class III<br/>(amiodarone, sotalol)"]

  %% CONNECTIONS

  A0 --> A1

  A1 -- Arrhythmia --> B0
  A1 -- Ischemia / ACS --> C0
  A1 -- HF / HTN / BP --> D0
  A1 -- Acute shock --> E0

  B0 --> B1
  C0 --> C1
  D0 --> D1
  E0 --> E1

  B1 -- SVT / AF / AFL --> B2
  B1 -- VT / VF --> B10

  C1 -- Chronic --> C2
  C1 -- Acute --> C3

  D1 -- HFrEF --> D2
  D1 -- HFpEF --> D10
  D1 -- HTN --> D20

  E1 -- Cardiogenic --> E2
  E1 -- Septic / distributive --> E3
  E1 -- Hypovolemic --> E4

  B2 --> B2a
  B2a -- AVNRT / AVRT --> B20
  B2a -- AF / AFL --> B3
  B3 --> B3w
  B3 --> B3s
  B10 --> B11q

  C2 --> C4
  C3 --> C5

  D2 --> D3
  D10 --> D11
  D20 --> D21

  E2 --> E5
  E3 --> E7
  E4 --> E9

  B3 -- Rate --> B4
  B3 -- Rhythm --> B7
  B11q -- Pulseless --> B11p
  B11q -- Unstable, pulse --> B11u
  B11q -- Stable --> B11s
  B11s -- Post-MI / ischemic --> B12
  B11s -- Torsades --> B12t
  B12 --> B13

  C5 --> C6
  C5 --> C7
  C6 --> C8
  C7 --> C8

  D3 --> D4
  D3 --> D7
  D3 --> D8

  D11 --> D12

  %% HTN
  D21 --> D22

  D22 -- CAD / HFrEF / AF --> D24
  D22 -- Black, no CKD/HFrEF --> D25
  D22 -- Resistant --> D26
  D22 -- Pregnancy --> D27
  D22 -- Emergency --> D28

  E5 --> E6
  E7 --> E8
  E9 --> E10

  B4 --> B5
  B7 --> B8

  D4 -- Yes --> D5
  D4 -- No --> D6

  B5 -- Yes --> B6
  B5 -- No --> B6b

  B8 -- Yes --> B9
  B8 -- No --> B9b

  %% COLORS

  classDef start fill:#263238,stroke:#111111,stroke-width:2px,color:#ffffff

  classDef decision fill:#fff2b2,stroke:#c79500,stroke-width:2px,color:#332600

  classDef warning fill:#ffe0e0,stroke:#b3001b,stroke-width:2px,color:#4d0000

  classDef arrhythmia fill:#d9eaff,stroke:#3b6fb6,stroke-width:1.5px,color:#102a43
  classDef arrhythmiaDrug fill:#e8ddff,stroke:#7950b3,stroke-width:1.5px,color:#32165c

  classDef ischemia fill:#ffdede,stroke:#c94b4b,stroke-width:1.5px,color:#641e1e
  classDef ischemiaDrug fill:#ffdbea,stroke:#c94c7c,stroke-width:1.5px,color:#641b38

  classDef hf fill:#dcf5df,stroke:#40964b,stroke-width:1.5px,color:#174d20
  classDef hfDrug fill:#d5f3e7,stroke:#368a69,stroke-width:1.5px,color:#15513e

  classDef shock fill:#ffe4c7,stroke:#c87525,stroke-width:1.5px,color:#61320d
  classDef shockDrug fill:#fff0c9,stroke:#b98b24,stroke-width:1.5px,color:#59420c

  %% START
  class A0 start

  %% DECISION DIAMONDS
  class A1,B1,B2a,B3,B5,B8,B11q,B11s,C1,C5,D1,D4,D22,E1 decision

  %% WARNINGS
  class B3w warning

  %% ARRHYTHMIA
  class B0,B2,B10,B4,B7,B11p,B11u arrhythmia
  class B6,B6b,B9,B9b,B20,B3s,B12,B12t,B13 arrhythmiaDrug

  %% ISCHEMIA / ACS
  class C0,C2,C3,C6,C7 ischemia
  class C4,C8 ischemiaDrug

  %% HF / HTN
  class D0,D2,D10,D20,D11 hf
  class D3,D5,D6,D7,D8,D12,D21,D24,D25,D26,D27,D28 hfDrug

  %% SHOCK
  class E0,E2,E3,E4 shock
  class E5,E6,E7,E8,E9,E10 shockDrug
```

## Lecture sourcing by branch

### Arrhythmia

| Branch | Lecture support |
|---|---|
| SVT vs. ventricular split (narrow/wide, stable/unstable framework) | C30-1 - Clinical Cardiology - Arrhythmias — "too fast or too slow; narrow or wide; regular or irregular; stable or unstable" |
| AVNRT/AVRT vs. AF/AFL split; PSVT vagal → adenosine (or IV CCB/esmolol) | C30-1 - Clinical Cardiology - Arrhythmias (AVNRT/AVRT acute treatment); C22-1 - Pharmacologic Treatment of Heart Failure (IV adenosine, non-DHP CCB, or esmolol in the acute setting) |
| Pre-excited AF (WPW) warning | C30-1 - Clinical Cardiology - Arrhythmias — "AV-nodal blockade can leave the accessory pathway as the dominant route during AF... identify pre-excitation before treating the tracing as ordinary narrow-complex AF" |
| Stroke prevention (CHA₂DS₂-VASc) as one of AF's three parallel decisions | C30-1 - Clinical Cardiology - Arrhythmias — "three parallel decisions: stability, rate/rhythm, stroke prevention" |
| Rate control: BB alone if HFrEF, avoid non-DHP CCB | C32-1 - Pharmacologic Treatment of Arrhythmias (Class IV negative-inotropy caution); C22-1 - Pharmacologic Treatment of Heart Failure — "avoid verapamil/diltiazem in markedly reduced EF" |
| Rhythm control: Class III if structural disease, Class IC only if none | C32-1 - Pharmacologic Treatment of Arrhythmias — "[Class IC] proarrhythmic risk makes structural/ischemic heart disease an important exclusion" |
| VT/VF stability-first triage (pulseless → defib; unstable → cardioversion; stable → antiarrhythmic) | C30-1 - Clinical Cardiology - Arrhythmias — "Unstable VT with a pulse: synchronized cardioversion. Pulseless VT/VF: defibrillation... Stable VT: antiarrhythmic therapy" |
| Post-MI/ischemic VT → Class IB | C32-1 - Pharmacologic Treatment of Arrhythmias — lidocaine/mexiletine "preferential effects in depolarized or ischemic ventricular tissue" |
| Torsades → magnesium | C32-1 - Pharmacologic Treatment of Arrhythmias — "Magnesium: emphasized for torsades/triggered ventricular activity" |
| Recurrent VT → Class III | C32-1 - Pharmacologic Treatment of Arrhythmias (amiodarone/sotalol); C30-1 - Clinical Cardiology - Arrhythmias ("antiarrhythmic loading" for recurrent VT) |

### Ischemia / ACS

| Branch | Lecture support |
|---|---|
| Chronic ASCVD: meds first, PCI only after 2 antianginals fail | C17-1 - Clinical Cardiology - Ischemia and Coronary Artery Disease — COURAGE trial: "current guidelines require documented failure of TWO anti-anginal medications before an elective stenting procedure" |
| Reperfusion: primary PCI (90 min) vs. thrombolytic | C17-1 - Clinical Cardiology - Ischemia and Coronary Artery Disease — "Goal door-to-balloon time: 90 minutes... Primary PCI is preferred if achievable within 90 minutes (or 120 minutes for a hospital transfer)" |
| ACS meds: aspirin + P2Y12 + anticoagulant ± BB (if not hypotensive) + statin | C17-1 - Clinical Cardiology - Ischemia and Coronary Artery Disease — "anticoagulant... + antiplatelet... ± beta blocker (only if not hypotensive/in shock)"; P2Y12 ladder (clopidogrel → prasugrel → ticagrelor preferred); PROVE-IT high-dose statin |

> [!question] Removed from the original diagram
> The prior version included a node reading *"Stroke pattern: tPA if eligible → antiplatelet ± AC"*
> branching directly off ACS. No lecture in this course's Clinical Cardiology or Cardiovascular
> Pharmacology modules teaches ischemic-stroke thrombolysis as part of ACS management — this looks
> like a stray/erroneous node from a different source, so it was removed rather than reconciled.

### HF / HTN

| Branch | Lecture support |
|---|---|
| HFrEF "Big 4" (ACEI/ARB/ARNI + BB + MRA + SGLT2i) | C24-1 - Clinical Cardiology - Heart Failure Management — "You need to know these four classes of medicines"; C22-1 - Pharmacologic Treatment of Heart Failure |
| Hydralazine + nitrate add-on, Class I in NYHA III–IV Black patients | C24-1 - Clinical Cardiology - Heart Failure Management — "Class 2A option... for patients who are not African American (the standard regimen is Class I in NYHA III–IV African American patients)" |
| HFrEF + AF: BB ± digoxin, amiodarone, avoid non-DHP CCB | C22-1 - Pharmacologic Treatment of Heart Failure — "amiodarone acts at the sinus/AV nodes... avoid verapamil/diltiazem in markedly reduced EF" |
| HFpEF meds graded by class (diuretic I, SGLT2i IIa, spironolactone IIb, ACEI/ARB/ARNI IIb) | C24-1 - Clinical Cardiology - Heart Failure Management — explicit recommendation-grade table |
| First-line HTN (ACEI/ARB, thiazide, DHP CCB) | C35-1 - Practical Management of Hypertension; C25-1 - Antihypertensive Drugs 1 - Foundations Diuretics and RAAS |
| Compelling indications: CAD/HFrEF/AF → BB + ACEI/ARB/ARNI + statin | C35-1 - Practical Management of Hypertension — "Coronary disease: beta blockers gain a compelling role" |
| Race-based first-line drug guidance, flagged as historical/controversial | C35-1 - Practical Management of Hypertension — "reviews older JNC8 race-based initial-drug recommendations while also noting controversy... not treated as an immutable biologic rule" |
| Resistant HTN: confirm technique/adherence first, then MRA/α1/α2/vasodilator | C35-1 - Practical Management of Hypertension ("resistant hypertension" requires confirmation, not just three elevated readings); C26-1 - Antihypertensive Drugs 2 - Combination Therapy and Safety (MRA as later-line) |
| Pregnancy and hypertensive-emergency drug lists | Supported by supplemental figures referenced in C26-1 - Antihypertensive Drugs 2 - Combination Therapy and Safety and C35-1 - Practical Management of Hypertension; not spelled out drug-by-drug in lecture prose — see flag below |

> [!question] Sourcing caveat — D27 and D28
> The pregnancy (labetalol, nifedipine, methyldopa, hydralazine) and hypertensive-emergency IV
> (nicardipine, nitroprusside, labetalol, nitroglycerin) drug lists are accurate and match the
> supplemental Cardio Pictures figures these lectures reference, but the lecture **prose** only says
> "pregnancy-compatible alternatives from the course" and doesn't name each drug narratively. Flagged
> as one level indirect rather than a direct quote.

### Acute shock

| Branch | Lecture support |
|---|---|
| Cardiogenic: inotrope (dobutamine, milrinone, or epinephrine), no beta blocker | C10-1 - Autonomic Pharmacology of the Cardiovascular System (dobutamine mechanism); C22-1 - Pharmacologic Treatment of Heart Failure (milrinone, 28% mortality caution); C24-1 - Clinical Cardiology - Heart Failure Management — "a cold patient in cardiogenic shock... should not receive a beta blocker"; "epinephrine is called out as the strongest combined vasopressor and inotrope" |
| Septic/distributive: norepinephrine first-line | C10-1 - Autonomic Pharmacology of the Cardiovascular System — "often the first-line vasopressor specifically for septic/distributive shock" |
| Add vasopressin, then angiotensin II (not epinephrine) | C10-1 - Autonomic Pharmacology of the Cardiovascular System — "vasopressin and angiotensin II... the next-line agents when norepinephrine fails in septic shock" |
| Hypovolemic: fluids/blood products | C10-1 - Autonomic Pharmacology of the Cardiovascular System (shock differential lists hypovolemic among norepinephrine's indications) |

> [!question] Sourcing caveat — E10
> "Temporary norepinephrine support" as a bridge during hypovolemic-shock volume resuscitation is
> reasonable critical-care practice but isn't stated explicitly in C10 or C24. Flagged as extrapolated
> rather than a direct lecture citation.

## Related

- CX Cardiovascular Clinical Flowcharts — presentation-first companion (chest discomfort, dyspnea,
  murmur timing, pulse abnormalities, hypertension) this diagram extends into full management detail.
- [[Clinical Cardiology - Presentation to Testing and Management]]
- [[Arrhythmia - Tracing to Drug and Device]]
- [[Hypertension - Measurement to Mechanism and Drug Selection]]
- [[Heart Failure - From Hemodynamics to Drug Targets]]
- [[Cardiovascular Pharmacology - Mechanism to Clinical Selection]]
- Integration MOC

---
*Every branch cross-checked against the specific lecture note it draws from; sourcing caveats above
mark the few nodes supported one level indirectly (a referenced supplemental figure) or by general
critical-care practice rather than a direct lecture sentence.*
