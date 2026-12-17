---
title: From Seizure Semiology and EEG Pattern to Age-Specific ASM Selection
type: integration
system: Neuro-Psych
exam_unit: Exam 2 Unit 4 - Motor Systems, Neurodegeneration, Epilepsy, and Special Senses
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From Seizure Semiology and EEG Pattern to Age-Specific ASM Selection

[[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]] · [[Neuro-Psych/Study Material/Conditions/Comparator/Epilepsy, Headaches, Neuralgias, Pain, and Sleep Disorders|Epilepsy & Sleep Comparator]] · [[Neuro-Psych/Study Material/Drugs/Antiseizure Medications and Status Epilepticus Pharmacology|ASM Pharmacology]] · [[Neuro-Psych/Study Material/Study Guide/Neuro-Psych - Comprehensive Study Guide|Comprehensive Study Guide]]

> [!summary] Core reasoning chain (`NP2.12`, `NP2.13`, `NP2.14`)
> First **confirm a true epileptic seizure vs. syncope or `PNES`** (`postictal confusion/CK/prolactin vs rapid recovery/forced eye closure`), then classify **Focal vs. Generalized (`EEG` spike-wave)** and **age-specific pediatric syndrome**, and match **channel mechanism (`Na⁺` vs `T-Ca²⁺` vs `SV2A` vs `GABA-T`)** while avoiding fatal worsening (`CBZ/phenytoin` worsen Absence/JME) and pregnancy teratogens (`valproate`).

## 1. End-to-end seizure semiology to first-line drug flowchart

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    S["Paroxysmal Event"] --> R{"Syncope or Psychogenic (PNES)<br/>vs True Epileptic Seizure?"}
    R -->|"Convulsion >5 min OR Non-Recovery"| SE["STATUS EPILEPTICUS<br/>0–5m: IV Lorazepam / IM Midazolam<br/>10–20m: Levetiracetam / Fosphenytoin / Valproate"]
    R -->|"Focal Onset (Aura: Rising Epigastric,<br/>Automatisms, Unilateral Motor)"| FOC["Focal Epilepsy<br/>Levetiracetam · Lamotrigine ·<br/>Carbamazepine / Oxcarbazepine"]
    R -->|"Childhood Staring + Hyperventilation<br/>+ 3 Hz Generalized Spike-Wave"| ABS["Absence (Petit Mal)<br/>1st Line: Ethosuximide (T-Ca2+)<br/>(NEVER Carbamazepine/Phenytoin!)"]
    R -->|"Teen AM Myoclonic Jerks + GTC<br/>+ 4–6 Hz Polyspike-Wave"| JME["Juvenile Myoclonic Epilepsy<br/>Males: Valproate<br/>Females (Childbearing): Levetiracetam / Lamotrigine"]
    R -->|"Infant Flexor Salaam Spasms<br/>+ Hypsarrhythmia (± TSC)"| INF["Infantile Spasms (West Syndrome)<br/>Vigabatrin (esp. TSC) or ACTH"]
    classDef act fill:#fde8e8,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class SE act
    class R dec
    class FOC,ABS,JME,INF out
```

![[Neuro-Psych/Other/Media/ASM-MoA.webp|680]]

## 2. Age, comorbidity, EEG & ASM safety checkpoints (`NP2.12`–`NP2.14`)

| Clinical presentation | Pathophysiology & EEG lock | Choice & absolute trap |
|---|---|---|
| **Febrile seizure (`6 mo–5 yr`)** | **Simple**: `<15 min`, **generalized**, **1/24 h**, baseline normal child · **Complex**: `≥15 min`, **focal**, or `>1/24 h` | Simple febrile → **antipyretics + parental reassurance** (`NO chronic ASMs`, LP only if meningeal signs or `<12 mo` unvaccinated!) |
| **Childhood Absence (`3 Hz`) vs. Focal Impaired (`Temporal`)** | Both feature "staring," **YET** Absence (`5–15 s`, provoked by **hyperventilation**) has **NO aura, NO automatisms, and NO postictal state** (`3 Hz` GSW) | **Absence**: **`Ethosuximide`** (note: add valproate/lamotrigine if concurrent GTCs!); **Carbamazepine/Phenytoin paradoxically worsen absence!** |
| **Tuberous Sclerosis (`hypopigmented ash-leaf, shagreen`) + Jackknife spasms** | **`TSC1/TSC2`** hyperactivates `mTOR` → cortical tubers + **West syndrome** (**`hypsarrhythmia`**) | **`Vigabatrin`** (`irreversible GABA-T` inhibitor — check concentric **visual fields!**) or **`ACTH`** |
| **Woman of reproductive age needing ASM (`JME` or Focal)** | **`Valproate`** causes highest rate of **neural tube defects + neurodevelopmental drop**; **`Carbamazepine/Phenytoin`** induce `CYP450` **causing OCP failure!** | Choose **`Levetiracetam`** or **`Lamotrigine`** + pre-conception **folic acid**; if switching to lamotrigine from valproate, **halve lamotrigine starting dose (`SJS risk!`)** |
| **Asian descent focal epilepsy (`Carbamazepine`)** | **`HLA-B*1502`** allele strongly predisposes to fatal **`SJS/TEN`** | Screen **`HLA-B*1502`** before starting **carbamazepine**; watch **SIADH (`oxcarbazepine > CBZ`)** and **zero-order toxicity (`phenytoin` nystagmus/ataxia)** |

## Related Lectures & Notes

- [[Neuro-Psych/Lecture/NP2.12 Epilepsy and EEG Principles - Detailed Notes|NP2.12 Epilepsy & EEG]] · [[Neuro-Psych/Lecture/NP2.13 Antiseizure Medications - Detailed Notes|NP2.13 ASMs]] · [[Neuro-Psych/Lecture/NP2.14 Pediatric Epilepsy Syndromes - Detailed Notes|NP2.14 Pediatric Epilepsy]] · [[Neuro-Psych/Lecture/NP2.28 Functional Neurologic Disorders II - Detailed Notes|NP2.28 PNES / FND II]]
