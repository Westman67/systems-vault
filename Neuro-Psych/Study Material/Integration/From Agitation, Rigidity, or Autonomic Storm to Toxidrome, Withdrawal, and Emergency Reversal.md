---
title: From Agitation, Rigidity, or Autonomic Storm to Toxidrome, Withdrawal, and Emergency Reversal
type: integration
system: Neuro-Psych
exam_unit: Exam 2 Unit 6 - Psychosis, Substance Use, Trauma, FND, Forensics, and Behavioral Emergencies
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From Agitation, Rigidity, or Autonomic Storm to Toxidrome, Withdrawal, and Emergency Reversal

[[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]] · [[Neuro-Psych/Study Material/Conditions/Comparator/Substance Use Disorders, Intoxication, and Withdrawal Syndromes|SUD & Toxidrome Comparator]] · [[Neuro-Psych/Study Material/Drugs/CNS Neurotransmitters, Receptor Pharmacology, and Toxidromes|Receptors & Toxidromes]] · [[Neuro-Psych/Study Material/Drugs/Substance Use Disorder Pharmacotherapy and Toxicology Antidotes|SUD & Toxicology Drugs]]

> [!summary] Core reasoning chain (`NP1.4`, `NP2.2`, `NP2.3`, `NP2.19`, `NP2.22`, `NP2.33`)
> Acute neuropsychiatric storms demand rapid triage by **vitals, pupils, skin moisture, bowel sounds, deep tendon reflexes (`hyperreflexia/clonus` vs `hyporeflexia/lead-pipe`), ECG `QRS/QTc`, and cessation timeline**, immediately pairing each life-threatening syndrome with its **exact rescue (`B1 before dextrose`, `DTs benzos`, `naloxone`, `NaHCO₃`, `cyproheptadine`, or `IV dantrolene`)**.

## 1. Emergency toxidrome & withdrawal localization tree

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["Acute Agitation, Delirium, Hyperthermia,<br/>or Autonomic Instability"] --> B{"Primary Clinical Pattern?"}
    B -->|"Fever + Autonomic Storm + Neuromuscular Exam"| NM["Hyperreflexia + Ankle Clonus + ↑BS = Serotonin Syndrome<br/>(Cyproheptadine + Benzos)<br/>Hyporeflexia + Lead-Pipe + ↑↑CK = NMS (Dantrolene + Bromocriptine)<br/>OR Intra-op ↑EtCO2 + Masseter Spasm = MH (IV Dantrolene NOW)"]
    B -->|"Delirium + Mydriasis + Tachycardia<br/>(Check Skin + Bowel Sounds + ECG!)"| SK["Dry Hot Flushed + ↓BS + Urinary Retention + QRS >100 ms:<br/>Anticholinergic / TCA → IV NaHCO3 (or Physostigmine if NO TCA)<br/>Diaphoretic + ↑BS + HTN / Chest Pain:<br/>Sympathomimetic (Cocaine/Amphetamine) → Benzodiazepines!"]
    B -->|"Recent Cessation of Alcohol / Benzodiazepine"| EW["Tremor/Autonomic (6-36h) → Seizure (6-48h) → DT (48-96h)<br/>IV Thiamine BEFORE Glucose (Wernicke!)<br/>IV Benzodiazepines (Oxazepam/Lorazepam in Cirrhosis)"]
    B -->|"Pinpoint Pupils + ↓↓RR (<8) vs<br/>Piloerection + Rhinorrhea + Diarrhea"| OP["Overdose → Naloxone (re-dose for fentanyl/methadone!)<br/>Withdrawal → Buprenorphine (wait until moderate!) or Clonidine"]
    classDef act fill:#fde8e8,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class B dec
    class NM,SK,EW,OP out
```

![[Neuro-Psych/Other/Media/SS-vs-NMS-symptoms-venn.webp|680]]

## 2. Emergency drug traps & exact rescue protocols

| Critical vignette trap | Underlying mechanism | Immediate intervention & rationale |
|---|---|---|
| **Malnourished alcoholic given `IV D5W` → ophthalmoplegia & ataxia** (`NP2.2`) | Glucose load consumes remaining **thiamine (`B1`)** pyruvate dehydrogenase cofactor → **hemorrhagic necrosis of mammillary bodies (`Wernicke`)** | **ALWAYS give `IV Thiamine` BEFORE dextrose**! |
| **Acute cirrhosis alcohol withdrawal (`48–96 h` DTs)** (`NP2.2`, `NP2.3`) | **Loss of chronic `GABA-A` tone + ↑NMDA rebound**; cirrhotic livers fail Phase I `CYP450` oxidation | **Benzodiazepines (`IV Lorazepam` / `PO Oxazepam`)** via `OTL` direct glucuronidation; phenytoin does NOT stop withdrawal seizures |
| **Patient on `Methadone` or `Fentanyl` takes `Suboxone`** (`NP2.3`, `NP2.33`) | **Buprenorphine** (`high-affinity partial μ agonist`) displaces full agonist → **abrupt precipitated withdrawal** (or **IV crushed Suboxone naloxone triggers instant withdrawal**) | Wait for **moderate withdrawal (`COWS ≥8–12`)** before initiating sublingual buprenorphine; use **`Naltrexone`** only after **`7–10 d` opioid-free** |
| **TCA overdose (`anticholinergic delirium + QRS >100 ms`)** (`NP1.10`) | Fast cardiac **`Na⁺` channel blockade** + `M1/α₁/H1` antagonism | Give **`IV Sodium Bicarbonate (NaHCO₃)`** (`narrows QRS & restores Na⁺ gradient`); **NEVER give physostigmine in TCA OD (`causes asystole/seizures!`)** |
| **Acute psychosis + agitation: `IM Olanzapine + IM Lorazepam`** (`NP2.19`, `NP2.22`) | Synergistic CNS + cardiorespiratory collapse | Separate by **≥1 hour** or pair **haloperidol + lorazepam** instead; screen acute agitation for **hypoxia/hypoglycemia/intoxication** first |

## Related Lectures & Notes

- [[Neuro-Psych/Lecture/NP1.4 Receptor Theory, Neurotransmitters, Reticular Formation, and Anesthetics - Detailed Notes|NP1.4 Anesthetics & NTs]] · [[Neuro-Psych/Lecture/NP2.2 Substance Use Disorders - Detailed Notes|NP2.2 SUD]] · [[Neuro-Psych/Lecture/NP2.3 Substance Use Disorder Treatments - Detailed Notes|NP2.3 SUD Treatments]] · [[Neuro-Psych/Lecture/NP2.19 Violence Assessment and Behavioral Emergencies - Detailed Notes|NP2.19 Behavioral Emergencies]] · [[Neuro-Psych/Lecture/NP2.22 Antipsychotic Medications - Detailed Notes|NP2.22 Antipsychotics]] · [[Neuro-Psych/Lecture/NP2.33 Opioid Pharmacology and Analgesics - Detailed Notes|NP2.33 Opioids]]
