---
title: From Acute Focal Deficit or Headache to Stroke, Hemorrhage, and Neurocritical Care
type: integration
system: Neuro-Psych
exam_unit: Exam 1 Unit 2 - Brainstem, Cortex, Vascular, Infectious, and Autoimmune Neuro
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From Acute Focal Deficit or Headache to Stroke, Hemorrhage, and Neurocritical Care

[[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]] · [[Neuro-Psych/Study Material/Conditions/Comparator/Spinal Cord, Brainstem, and Cerebrovascular Localization Syndromes|Stroke & ICH Comparator]] · [[Neuro-Psych/Study Material/Conditions/Comparator/CNS Infections, Demyelination, Neuro-Oncology, and Neurocritical Care|Neurocritical Care Comparator]] · [[Neuro-Psych/Study Material/Study Guide/Neuro-Psych - Comprehensive Study Guide|Comprehensive Study Guide]]

> [!summary] Core reasoning chain (`NP1.3`, `NP1.8`, `NP2.26`, `NP2.32`)
> Every acute focal neurologic deficit or **"worst headache of life"** follows one non-negotiable triage sequence: **stabilize ABCs & fingerstick glucose (exclude hypoglycemia stroke mimic!) → STAT non-contrast head CT FIRST (exclude hemorrhage before antithrombotics!) → localize vascular/meningeal compartment → execute time-window intervention (`tPA ≤4.5 h`, thrombectomy ≤24 h, nimodipine/coiling in SAH, or ICP/herniation rescue)**.

## 1. Emergency stroke, hemorrhage & ICP triage flowchart

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    E["Acute Focal Deficit OR<br/>Sudden Thunderclap / Severe Headache"] --> G["1. ABCs + Fingerstick Glucose<br/>2. STAT Non-Contrast Head CT"]
    G -->|"Blood Absent (Ischemic)"| IS["Time Since Last Known Well?"]
    IS -->|"≤4.5 h & No Bleeding CI"| TPA["IV Alteplase / Tenecteplase<br/>Target BP <185/110 first!"]
    IS -->|"Large Vessel Occlusion ≤24 h<br/>or Past tPA Window"| EVT["CTA + Mechanical Thrombectomy<br/>Permissive HTN (<220/120) if no tPA"]
    G -->|"Acute Blood on CT (or LP Xanthochromia)"| HM{"Hemorrhage Compartment?"}
    HM -->|"Biconvex / Lucid Interval"| EDH["Epidural (MMA Pterion) → STAT Evacuation"]
    HM -->|"Crescentic Crossing Sutures"| SDH["Subdural (Bridging Veins) → Reverse Coag / Surgery"]
    HM -->|"Basal Cisterns / Sulci (SAH)"| SAH["CTA/Angiogram Coiling + Nimodipine (Vasospasm)"]
    HM -->|"Putamen/Thalamus/Pons/Lobar ICH"| ICH["Reverse Warfarin/DOAC + Careful BP Control + ICP Care"]
    E -->|"Papilledema, Blown CN III Pupil,<br/>Cushing Triad (↑BP + ↓HR + Irregular Resp)"| HERN["IMPENDING HERNIATION<br/>Elevate HOB 30°, Hypertonic 3% NaCl / Mannitol,<br/>Brief Hyperventilation (PaCO2 30–35) · NO LP!"]
    classDef act fill:#fde8e8,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class G,HERN act
    class IS,HM dec
    class TPA,EVT,EDH,SDH,SAH,ICH out
```

![[Neuro-Psych/Other/Media/Major-cerebral-arteries.webp|740]]

## 2. Vascular territories & neurocritical rescue checkpoints (`NP1.8`, `NP2.26`, `NP2.32`)

| Clinical clue / branch | Anatomical & hemodynamic pathophysiology | Mandatory action & critical board trap |
|---|---|---|
| **Acute `MCA` vs. `ACA` vs. `PCA` vs. Lacunar** | **`MCA`**: contralateral face/arm > leg + gaze **TOWARD lesion** + aphasia (`L`) / neglect (`R`) · **`ACA`**: contralateral **leg > arm** + incontinence · **`PCA`**: contralateral homonymous hemianopsia **w/ macular sparing** · **Lacunar (`HTN` lipohyalinosis)**: **NO cortical signs** | **NEVER drop BP aggressively** before `tPA` exclusion (`permissive HTN up to 220/120` maintains penumbral **`CPP = MAP − ICP`**; once giving **`tPA`**, lower BP `<185/110`!) |
| **Acute `>50 yr` headache + jaw claudication (`GCA`)** | Granulomatous arteritis of **ophthalmic/temporal arteries** (`↑ESR/CRP`) | Start **high-dose `Prednisone` IMMEDIATELY BEFORE temporal artery biopsy** — waiting risks permanent blindness (`AION`)! |
| **Thunderclap `SAH` w/ negative early CT** | Sensitivity of head CT drops over hours post-bleed from **saccular (`berry`) aneurysm** | Perform **Lumbar Puncture** looking for **xanthochromia** (bilirubin breakdown); start **`Nimodipine`** (`dihydropyridine CCB`) to prevent delayed vasospasm (`days 4–14`) |
| **Suspected ↑ICP + herniation signs (`NP1.3`, `NP2.32`)** | **Uncal herniation** stretches outer **`CN III` parasympathetic fibers (`ipsilateral blown pupil`)** + crushes **contralateral hemiparesis** (`or ipsilateral via Kernohan`) | **NEVER perform LP when ↑ICP mass suspected** (`causes fatal cerebellar tonsillar herniation!`); elevate HOB **30°**, keep neck midline, give **`mannitol` or `3% NaCl`** (`preserve CPP >60 mmHg`) |
| **Subacute hypertensive lobar bleed vs. putaminal bleed** | **Deep basal ganglia (`putamen`) / thalamus / pons / cerebellum** = **chronic `HTN` (`Charcot-Bouchard`)** · **Elderly normotensive superficial `lobar`** = **`Cerebral Amyloid Angiopathy`** (`β-amyloid` in media/adventitia) | In warfarin/DOAC-associated `ICH`, reverse immediately (**`4F-PCC + Vit K`** for warfarin; **`idarucizumab` / `andexanet`** for DOACs — bridge to Heme-Onc/Cardio!) |

## Related Lectures & Notes

- [[Neuro-Psych/Lecture/NP1.3 Neurodevelopment, Critical Periods, Malformations, and Neurosurgical Emergencies - Detailed Notes|NP1.3 Neurosurgical Emergencies]] · [[Neuro-Psych/Lecture/NP1.8 Cerebrovascular Anatomy, Ischemic Stroke, and Intracranial Hemorrhage - Detailed Notes|NP1.8 Stroke & ICH]] · [[Neuro-Psych/Lecture/NP2.26 Primary and Secondary Headaches - Detailed Notes|NP2.26 Headaches]] · [[Neuro-Psych/Lecture/NP2.32 Core Tenets of Neurocritical Care - Detailed Notes|NP2.32 Neurocritical Care]] · [[Heme-Onc/Study Material/Drugs/Heme-Onc - Drug Comparator|Heme-Onc Antithrombotic Reversal]]
