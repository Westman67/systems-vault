---
title: Heart Failure — From Hemodynamics to Drug Targets
type: integration
tags:
  - integration
  - heart-failure
  - hemodynamics
  - pharmacology
modules:
  - Cardiac Output and Venous Return
  - Cardiovascular Pathology
  - Clinical Cardiology
  - Blood Pressure Control
  - Cardiovascular Pharmacology
status: active
system: Cardiovascular
cssclasses:
  - study-guide
---
# Heart Failure — From Hemodynamics to Drug Targets

> [!summary]
> Heart-failure therapy becomes predictable when each intervention is matched to the failing
> variable: **congestion → preload**, **resistance to ejection → afterload**, **low forward flow →
> contractility/rate**, and **progressive deterioration → maladaptive SNS/RAAS/remodeling**. The key
> is not to maximize or minimize any variable universally, but to move the patient's actual
> hemodynamic state toward adequate flow at tolerable filling pressure.

## Mental model

The pathology definition supplies the central tension: the heart cannot meet metabolic demand, or
can do so only at elevated filling pressures.

$$CO = HR \times SV \qquad SV = f(\text{preload, afterload, contractility})$$

The failing-heart feedback loop is:

**↓pump performance → ↓CO/renal perfusion → ↑SNS + ↑RAAS/ADH → tachycardia + vasoconstriction +
Na⁺/water retention → ↑afterload + ↑preload → dilation/hypertrophy/fibrosis/apoptosis → further
↓pump performance**

The same compensation that temporarily maintains pressure and perfusion therefore accelerates
failure when sustained. This explains why long-term treatment often blocks a response that was
initially helpful.

![[Heart Failure CV Fucntion.webp]]
*As cardiac function declines, adequate output requires progressively higher filling pressure.*

## Master synthesis — identify the dominant problem before choosing the lever

| Hemodynamic state | What the bedside/RHC pattern means | Dominant problem | Useful lever in the supplied modules | Major danger if the lever is overused |
|---|---|---|---|---|
| **High filling pressure, output preserved enough** | Congestion/orthopnea/edema; RA or PCWP elevated | Excess **preload** | [[Diuretics in Heart Failure]]; venodilation with [[Organic Nitrates]] in the indicated acute/chronic context | Volume depletion, hypotension, electrolyte loss, reduced SV |
| **Low filling pressure + low output** | “Tank” is underfilled; C15 Case A has PCWP 2 and low CO after several days of diuresis | Too little **preload**, not necessarily weak contractility | Stop/reduce diuresis and restore volume in the case's approach | Reflexively adding an inotrope treats the number rather than the cause |
| **High filling pressure + low output** | Pump cannot convert abundant preload into forward flow; C15 Case B has high RA/PCWP and low CO | Congestion plus impaired pump/rate | Diurese the excess; correct an inappropriately slow rate; add contractile support only when indicated | More preload worsens congestion; excessive rate or inotropy raises demand/arrhythmia risk |
| **Low output + low pressure/malperfusion** | Cardiogenic-shock end of forward failure; C15 Case C also has severe MR and very high wedge/V-wave | Contractility and perfusion, sometimes a structural lesion | Pressor/inotrope and mechanical/structural intervention in the case's acute framework | Routine chronic inotropy increases O₂ demand, tolerance and arrhythmia/mortality risk |
| **High resistance to ejection** | Elevated afterload increases work and lowers effective emptying | **Afterload** | ACEI/ARB/ARNI; hydralazine; carvedilol's α₁ action | Excess vasodilation can lower organ perfusion |
| **Tachyarrhythmia/short filling** | HR rises but diastolic filling time falls; especially harmful in a stiff ventricle | **Rate/rhythm** | Evidence-based beta blocker; selected acute nodal/antiarrhythmic therapy; [[Ivabradine]] or low-dose [[Digoxin]] in the lecture's indicated settings | Negative inotropy or excessive bradycardia can worsen output |

> [!important] The unifying rule
> A low cardiac output is an **observation**, not yet a treatment target. First decide whether it came
> from low preload, high afterload, weak contractility, or an inappropriate rate. C15's RHC cases show
> that the same low-CO number leads to fluid, diuresis/rate adjustment, or inotropic/mechanical support
> depending on the rest of the profile.

> [!info] Cardio Pictures supplement
> These visuals reinforce the course-controlled synthesis; use professor figures and finalized C-lecture wording for conflicts.

![[Left-sided heart failure.webp|900]]
*Supplemental Cardio Picture — Left-sided heart failure.*

![[Measurement of pulmonary capillary wedge pressure (PCWP) during right heart catheterization.webp|900]]
*Supplemental Cardio Picture — Measurement of pulmonary capillary wedge pressure (PCWP) during right heart catheterization.*

## From compensatory mechanism to therapeutic interruption

| Compensation/pathology | Short-term benefit | Long-term cost | Therapy that interrupts the cost | What changes |
|---|---|---|---|---|
| **SNS activation** | ↑HR, ↑contractility, vasoconstriction preserve CO/BP | β₁ downregulation, Ca²⁺-handling failure, tachycardia, O₂ demand, apoptosis/necrosis, fibrosis and sudden-arrhythmia risk | [[Beta Blockers]] | Chronic partial blockade slows rate and remodeling while preserving useful reserve |
| **RAAS/ADH activation** | Retains volume and sustains vascular tone when renal perfusion falls | Congestion, ↑preload/afterload, trophic remodeling and fibrosis | [[ACE Inhibitors]], [[Angiotensin Receptor Blockers]], [[Sacubitril-Valsartan]], [[Aldosterone Receptor Antagonists]] | Less vasoconstriction/retention and less maladaptive remodeling; monitor renal function and K⁺ |
| **Starling dilation** | More fiber stretch can transiently raise SV | Larger radius raises wall stress; excessive EDV moves the ventricle beyond its useful reserve | Diuresis/venodilation when congested; disease-modifying therapy to slow remodeling | Lower filling pressure and wall stress without emptying the tank too far |
| **Hypertrophy/remodeling** | Initially normalizes wall stress or preserves ejection | Stiffness, fibrosis, ischemia, lusitropic failure or progressive dilation | RAAS/SNS blockade and the C22 disease-modifying regimen | Slower progression rather than immediate inotropic rescue |
| **Natriuretic-peptide release** | Opposes volume/pressure overload through cGMP, vasodilation and natriuresis | Endogenous response may be insufficient; recombinant BNP lacked survival benefit in C22 | Neprilysin inhibition within ARNI prolongs endogenous peptide action | ↑natriuretic-peptide signaling plus AT₁ blockade |

![[c22-beta-blockade-remodeling.webp]]
*The chronic beta-blocker paradox: blocking excessive stimulation preserves rather than simply suppresses long-term function.*

## Drug effects by physiologic axis

**Legend:** `↓` lowers the axis · `↑` raises it · `↔` no primary direct goal · `context` depends on
dose, timing, or patient state.

| Class | Preload/congestion | Afterload | Rate | Contractility | Remodeling/outcomes in the supplied lectures | High-yield limitation |
|---|---:|---:|---:|---:|---|---|
| **Loop/thiazide diuretics** | **↓** | Indirect/context | ↔ | ↔ | Symptom/volume control | Overdiuresis → low filling/SV; hypo-K⁺ |
| **MR antagonist** | ↓ | ↔ | ↔ | ↔ | Blocks aldosterone-mediated remodeling; mortality evidence carried from C19/C22 | Hyper-K⁺; spironolactone endocrine effects |
| **Nitrates** | **↓** through venous capacitance | ↓ at higher dose | Reflex/context | ↔ | Acute unloading; with hydralazine, chronic benefit in the population highlighted by C22 | Hypotension/low organ perfusion; tolerance from C18 |
| **ACEI/ARB** | ↓ through less venoconstriction/aldosterone | **↓** | ↔ | ↔ | Anti-remodeling and mortality benefit | GFR fall, hyper-K⁺; ACEI cough/angioedema |
| **Sacubitril/valsartan** | ↓ through natriuresis/vasodilation | ↓ | ↔ | ↔ | PARADIGM comparison favored ARNI over enalapril in C22 | Inherits need to monitor pressure, renal function and K⁺ from pathway logic |
| **Evidence-based beta blocker** | Context | Carvedilol ↓ | **↓** | Acute ↓; chronic function preserved | ↓SNS toxicity, remodeling and mortality | Start low/titrate; bronchospasm and excessive bradycardia/negative inotropy |
| **SGLT2 inhibitor** | ↓ through glycosuria/osmotic water loss | Context | ↔ | ↔ | C22 shows benefit even without diabetes | Exact broader prescribing details are outside this lecture |
| **Ivabradine** | ↔ | ↔ | **↓ I<sub>f</sub>** | No direct beta blockade | Benefit in the C22 population not taking beta blockers | Not presented as a substitute when beta blockade is tolerated |
| **Digoxin** | ↔ | ↔ | ↓ at low vagomimetic dose | **↑** at higher myocardial dose | Symptoms/exercise/hospitalization, not mortality | Narrow index, renal accumulation, interactions and arrhythmias |
| **Dobutamine/dopamine/milrinone** | Context | Context | Often ↑/context | **↑** | Acute/selected severe support, not chronic disease modification | O₂ demand, tolerance and tachyarrhythmia; milrinone mortality signal |

## HFrEF and HFpEF — why the same lever can help one moment and harm the next

| Feature | HFrEF emphasis across C12/C15/C22 | HFpEF emphasis across C12/C15/C22 |
|---|---|---|
| Primary abnormality | Reduced contractility with ↑ESV/EDV and chronic LV dilation | Impaired relaxation/compliance with elevated filling pressure despite preserved EF |
| PV-loop intuition | ↓ESPVR; incomplete emptying; volume-overload pattern | Stiff diastolic pressure-volume relationship; small volume changes can cause large pressure changes |
| Why tachycardia hurts | Demand rises and filling time falls | Shortened diastole directly worsens the defining filling problem |
| Diuretic tradeoff | Relieves congestion, but too much can make output preload-limited | Relieves congestion, but a stiff ventricle may be especially dependent on adequate filling pressure |
| Inotropic logic | Selected acute/severe support can raise output, but chronic stimulation is hazardous | C22 states positive inotropes have no benefit because contractility is not the primary defect |
| Rate-control logic | Can reduce demand and increase filling time, provided output is maintained | Longer diastole can improve filling, especially with AF/flutter |
| Disease-modifying therapy | C15/C22 emphasize ACEI/ARB/ARNI, beta blocker, MRA, SGLT2 inhibitor, plus congestion control | C15 includes diuretic if congested and SGLT2 inhibitor, with ARB/ARNI/MRA considered; C22 emphasizes congestion and rate control |

> [!warning] Do not merge the EF cutoffs
> C12 uses **EF ≤50%** for its pathology systolic-failure category. C15 uses HFrEF **≤40%**,
> HFmrEF **41–49%**, and HFpEF **≥50%**. These are different source frameworks, not numbers to
> average or silently normalize.

![[path-hf-systolic-pvloop.webp]]
*HFrEF: reduced contractility shifts the end-systolic relation and increases residual volume.*

![[path-hf-diastolic-pvloop.webp]]
*HFpEF: reduced compliance raises diastolic pressure at a given volume.*

> [!info] Cardio Pictures supplement
> These visuals reinforce the course-controlled synthesis; use professor figures and finalized C-lecture wording for conflicts.

![[Indications for cardiac resynchronization therapy in patients with heart failure.webp|900]]
*Supplemental Cardio Picture — Indications for cardiac resynchronization therapy in patients with heart failure.*

![[Indications for implantable cardioverter-defibrillator placement.webp|900]]
*Supplemental Cardio Picture — Indications for implantable cardioverter-defibrillator placement.*

## Common confusions and exceptions

- **“More preload is better” fails after the optimum.** Starling recruitment helps an underfilled
  ventricle, but persistent volume retention in an already congested/dilated heart raises pressure
  and wall stress.
- **“Low CO means add an inotrope” is unsafe reasoning.** C15 Case A corrects low preload instead;
  Case B combines congestion relief with rate correction.
- **“Beta blockers weaken the heart” describes the acute effect, not the chronic heart-failure
  mechanism.** Partial blockade reduces the sustained catecholamine injury that progressively
  weakens the myocardium.
- **Diuretics and RAAS blockers are complementary but share renal/electrolyte tradeoffs.** Diuresis
  can lower perfusion; ACEI/ARB remove efferent arteriolar support; MR blockade adds hyperkalemia risk.
- **Preserved EF does not mean normal filling or benign disease.** HFpEF can maintain the fraction
  while requiring abnormally high pressure and carries poor prognosis in C15.
- **Congestion relief and disease modification are not the same endpoint.** Loop diuretics directly
  relieve volume overload; RAAS/SNS/ARNI/SGLT2 strategies are emphasized for longer-term outcomes in
  the supplied lectures.

## Cardio Pictures supplement

> [!info]
> Supplemental visuals from `Other/Cardio Pictures`; lecture/source claims remain in the linked canonical notes.

![[Heart Failure Treatment Pathway.webp|900]]
*Acute-to-chronic heart-failure treatment pathway.*

![[Heart Failure BNP.webp|900]]
*Natriuretic peptides versus RAAS in heart failure.*

![[Starling Curves.webp|900]]
*Starling-curve shifts with contractility and failure.*

![[Stress response.webp|900]]
*Neurohormonal compensation and remodeling loop.*

![[ACC:AHA stages of heart failure.webp|900]]
*Course-aligned supplemental visual — ACC:AHA stages of heart failure.*

![[Initial pharmacotherapy for HErEF.webp|900]]
*Course-aligned supplemental visual — Initial pharmacotherapy for HErEF.*

![[Mechanism of action- drugs used in heart failure .webp|900]]
*Course-aligned supplemental visual — Mechanism of action- drugs used in heart failure.*

![[NYHA functional classification.webp|900]]
*Course-aligned supplemental visual — NYHA functional classification.*

![[Pathophysiology of heart failure.webp|900]]
*Course-aligned supplemental visual — Pathophysiology of heart failure.*

![[Pressure-volume loops of the left ventricle in systolic and diastolic dysfunction.webp|900]]
*Course-aligned supplemental visual — Pressure-volume loops of the left ventricle in systolic and diastolic dysfunction.*

## Retrieval prompts

1. A patient has low CO after aggressive diuresis and a very low PCWP. Why is an inotrope the wrong first inference?
2. Reconstruct the maladaptive loop from low renal perfusion to congestion and remodeling, then place ACEI/ARB, MRA, beta blocker and diuretic on it.
3. Why can both too much and too little preload reduce stroke volume?
4. Explain the acute-versus-chronic beta-blocker paradox without using a memorized drug list.
5. Which interventions primarily relieve congestion, and which primarily slow remodeling?
6. Why is aggressive preload reduction especially hazardous in a stiff HFpEF ventricle?

## Sources

- C4-4 - Cardiac Output and Venous Return - Integrated Examples — cardiac/vascular function curves, heart-failure equilibrium and preload dependence
- C12-1 - Cardiovascular Pathology - Heart Failure — HFrEF/HFpEF mechanics, PV loops and maladaptive compensation
- C15-1 - Clinical Cardiology - Introduction and Pathophysiology of Heart Failure — clinical EF framework, RHC variables and worked hemodynamic cases
- C9-3 - Blood Pressure Control - Vasovagal Syncope, Cerebral Circulation, and Long-Term Regulation — RAAS/volume regulation
- C19-1 - RAAS Pharmacology — RAAS interruption, mineralocorticoid evidence and hyperkalemia logic
- C22-1 - Pharmacologic Treatment of Heart Failure — treatment targets, drug classes, newer agents and HFrEF/HFpEF therapy distinctions
- [[Heart Failure]] · [[Heart Failure Pharmacotherapy]] · [[Preload]] · [[Afterload]] · [[Contractility]] · [[Cardiac Output]]

## Related integration

- [[RAAS Blockade - Integrated Drug Comparison]] — class-by-class hormonal effects and adverse-effect logic
- [[Exercise - Integrated Cardiovascular Response]] — contrasts physiologic sympathetic recruitment with chronic HF sympathetic toxicity
