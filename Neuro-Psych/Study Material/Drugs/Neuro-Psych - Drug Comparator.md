---
title: Neuro-Psych - Drug Comparator
type: drug-comparator
system: Neuro-Psych
status: active
cssclasses:
  - study-guide
---

# Neuro-Psych Drug Comparator

[[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]] · [[Neuro-Psych/Study Material/Drugs/Neuro-Psych Drug Index|Neuro-Psych Drug Index]] · [[Neuro-Psych/Study Material/Conditions/Comparator/Neuro-Psych - Condition Comparators|Condition Comparators]] · [[Neuro-Psych/Study Material/Conditions/Neuro-Psych - Conditions Quick HY Review|Quick HY Review]] · [[Cardiovascular/Study Material/Drugs/Cardiovascular - Drug Comparator|Cardio Drug Comparator]] · [[Endo/Study Material/Drugs/Endo - Drug Comparator|Endo Drug Comparator]] · [[Renal/Study Material/Drugs/Renal - Drug Comparator|Renal Drug Comparator]]

> [!info] How to use this comparator
> - Unifies all **Neuro-Psych pharmacotherapy** across **Exam 1 (`NP1.4`, `NP1.7`–`NP1.10`)** and **Exam 2 (`NP2.2`–`NP2.3`, `NP2.11`, `NP2.13`, `NP2.20`–`NP2.22`, `NP2.24`–`NP2.26`, `NP2.32`–`NP2.33`)**: receptor kinetics, antidepressants, mood stabilizers, antipsychotics & EPS, Parkinson/HD/dementia drugs, antiseizure medications, opioids & anesthetics, SUD treatments, and hyperthermic toxidromes
> - Links directly to all **7 class-level drug cards** in `Neuro-Psych/Study Material/Drugs/`

## 1. Emergency CNS drug toxidromes & antidotes at a glance

![[Neuro-Psych/Other/Media/SS-vs-NMS-drugs.webp|740]]

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    T{"Acute CNS Drug Emergency?"}
    T -->|"SSRI + MAOI/Linezolid/Tramadol:<br/>Hyperreflexia + Ankle Clonus"| SS["Serotonin Syndrome<br/>Stop drug + Benzos + Cyproheptadine"]
    T -->|"Haloperidol / Stopped L-DOPA:<br/>Lead-pipe Rigidity + Hyporeflexia + ↑↑CK"| NMS["Neuroleptic Malignant Syndrome<br/>Stop D2 blocker + Hydration + Dantrolene + Bromocriptine"]
    T -->|"Sevoflurane / Succinylcholine:<br/>↑EtCO2 + Masseter Spasm + ↑Temp"| MH["Malignant Hyperthermia (RYR1)<br/>Stop volatile + 100% O2 + IV Dantrolene NOW"]
    T -->|"Pinpoint pupils + ↓↓RR (<8)"| OP["Opioid Overdose<br/>Naloxone (re-dose for fentanyl/methadone!)"]
    T -->|"Wide QRS (>100 ms) + Seizures + Dry Flushed"| TCA["TCA Cardiotoxicity<br/>IV Sodium Bicarbonate (NaHCO3!)"]
    T -->|"Lithium >1.5–2.5 + Coarse Tremor/Ataxia/AKI"| LI["Lithium Toxicity (esp. w/ NSAID/Thiazide/ACEI)<br/>IV 0.9% NS · Hemodialysis if severe (>2.5 / neuro)"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class T dec
    class SS,NMS,MH,OP,TCA,LI out
```

## 2. The seven class-level drug cards

| Class card | Core agents & mechanisms covered | Signature exam pearls & traps |
|---|---|---|
| **[[Neuro-Psych/Study Material/Drugs/CNS Neurotransmitters, Receptor Pharmacology, and Toxidromes\|CNS Neurotransmitters, Receptor Pharmacology & Toxidromes]]** | Potency vs. efficacy (**full/partial/inverse agonist, competitive vs noncompetitive antagonist**), DA/5-HT/NE/ACh/GABA/glutamate pathways, autonomic `α/β` & **SS vs NMS vs MH vs Anticholinergic** | **Efficacy = max `Emax`** (`slope/plateau`), **Potency = `EC50` shift**; **GABA-A**: benzos **`↑frequency`**, barbiturates **`↑duration`** |
| **[[Neuro-Psych/Study Material/Drugs/Antidepressants, Anxiolytics, and Mood Stabilizers\|Antidepressants, Anxiolytics & Mood Stabilizers]]** | **SSRIs, SNRIs, TCAs, MAOIs, Bupropion, Mirtazapine, Trazodone**, **Benzos (`OTL`), Buspirone**, **Lithium (`ENaC` nephrogenic DI + Ebstein), Valproate, Lamotrigine, Carbamazepine** | **TCAs (`Na⁺` block → QRS `>100 ms` → `NaHCO₃`)**; **Bupropion** = **CI in seizures/eating disorders**; **Lithium + Thiazide/NSAID/ACEI = ↑Li toxicity** |
| **[[Neuro-Psych/Study Material/Drugs/Antipsychotics, EPS, NMS, and Movement Disorder Pharmacology\|Antipsychotics, EPS, NMS & Movement Disorder Pharm]]** | **FGAs** (`haloperidol, fluphenazine, chlorpromazine`), **SGAs** (`clozapine, olanzapine, risperidone, quetiapine, aripiprazole`), **EPS timeline**, **L-DOPA/Carbidopa, Pramipexole, MAO-Bi, COMTi**, **`VMAT2` (`tetrabenazine`)** | **Acute dystonia (`diphenhydramine/benztropine`)**, **akathisia (`propranolol`)**, **tardive dyskinesia (`stop/clozapine/VMAT2i`)**; **Clozapine → `ANC`, seizures, myocarditis**; **L-DOPA + nonselective MAO-A/B = hypertensive crisis** |
| **[[Neuro-Psych/Study Material/Drugs/Antiseizure Medications and Status Epilepticus Pharmacology\|Antiseizure Medications & Status Epilepticus Pharm]]** | **Phenytoin (`zero-order`), Carbamazepine (`CYP` autoinduction + `HLA-B*1502`), Valproate (`NTD`), Lamotrigine (`SJS`), Levetiracetam (`SV2A`), Ethosuximide (`T-Ca²⁺`), Topiramate, Vigabatrin** | **Absence (`3 Hz`) = `Ethosuximide`** (**CBZ/phenytoin worsen!**); **Childbearing age** (`avoid valproate!`); **Status**: `Lorazepam → Levetiracetam/Fosphenytoin/Valproate` |
| **[[Neuro-Psych/Study Material/Drugs/Opioids, Non-Opioid Analgesics, and General Anesthetics\|Opioids, Analgesics & General Anesthetics]]** | **`μ/κ/δ` opioids** (`morphine, fentanyl, methadone, codeine, tramadol, meperidine, loperamide, naloxone`), **`Suzetrigine` (`NaV1.8`), Gabapentin/SNRI/TCA**, **MAC & Blood-Gas Partition (`N₂O` vs Halothane/Sevoflurane)**, **Propofol, Etomidate, Ketamine** | **Blood-gas solubility inversely sets onset** (**N₂O = fastest, halothane = slowest**); **MAC inversely sets potency**; **Meperidine (`SS` + no miosis)**; **Codeine `CYP2D6` (<12 yr CI)** |
| **[[Neuro-Psych/Study Material/Drugs/Substance Use Disorder Pharmacotherapy and Toxicology Antidotes\|SUD Pharmacotherapy & Toxicology Antidotes]]** | **Alcohol (`Disulfiram, Naltrexone, Acamprosate`, `OTL` benzos in cirrhosis, `B1` before glucose)**, **Opioid (`Methadone, Buprenorphine/Naloxone, Naltrexone`)**, **Nicotine (`Varenicline, Bupropion`)**, Stimulant/PCP/Benzo acute care | **Suboxone injected → naloxone precipitates immediate withdrawal**; **Naltrexone blocks opioids** (wait `7–10 d`); **avoid Flumazenil in chronic benzo users (`seizures!`)** |
| **[[Neuro-Psych/Study Material/Drugs/Neurodegenerative, Headache, and Sleep Pharmacotherapy\|Neurodegenerative, Headache & Sleep Pharm]]** | **AD (`Donepezil, Rivastigmine, Galantamine, Memantine, Lecanemab`)**, **ALS (`Riluzole`)**, **Triptans & `Gepants`/CGRP mAbs**, **GCA Steroids & IIH `Acetazolamide`**, **Narcolepsy (`Modafinil, Sodium Oxybate`) & Insomnia (`Ramelteon, Suvorexant, Zolpidem`)** | **Triptans (`5-HT1B/1D`) CI in CAD/HTN/hemiplegic migraine**; **Verapamil** prevents Cluster; **Carbamazepine** 1st-line Trigeminal Neuralgia; **`100% O₂`** aborts Cluster |

## 3. High-yield CYP450 & pregnancy teratogen rules (`NP1.10`, `NP2.13`, `NP2.22`)

![[Neuro-Psych/Other/Media/Cytochrome-P450-II.webp|720]]

- **Major CYP Inducers (`CRAP GPS` — lower warfarin, OCPs, lamotrigine, protease inhibitors):** **Carbamazepine** *(auto-induces own clearance!)*, **Phenytoin**, **Phenobarbital**, St. John's wort *(also triggers Serotonin Syndrome w/ SSRIs!)*.
- **Major CYP Inhibitors (`raise lamotrigine → SJS risk!`):** **Valproate** *(halve lamotrigine starting dose!)*, **Fluoxetine / Paroxetine (`CYP2D6`)**, **Fluvoxamine (`CYP1A2` → ↑clozapine toxicity!)**.
- **Teratogen watch:** **Valproate** (`neural tube defects` — folate!), **Carbamazepine/Phenytoin** (`fetal hydantoin / NTD`), **Lithium** (`Ebstein anomaly` tricuspid valve), **Paroxetine** (`cardiac septal defects` — use **sertraline** if antidepressant needed in pregnancy!).

## 4. Related

[[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]] · [[Neuro-Psych/Study Material/Drugs/Neuro-Psych Drug Index|Drug Index]] · [[Neuro-Psych/Study Material/Integration/From Agitation, Rigidity, or Autonomic Storm to Toxidrome, Withdrawal, and Emergency Reversal|Toxidrome Integration]] · [[Neuro-Psych/Study Material/Integration/From Seizure Semiology and EEG Pattern to Age-Specific ASM Selection|Epilepsy Integration]]
