---
title: From Tremor, Rigidity, or Cognitive Decline to Neurodegenerative Pathology and Therapy
type: integration
system: Neuro-Psych
exam_unit: Exam 2 Unit 4 - Motor Systems, Neurodegeneration, Epilepsy, and Special Senses
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From Tremor, Rigidity, or Cognitive Decline to Neurodegenerative Pathology and Therapy

[[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]] · [[Neuro-Psych/Study Material/Conditions/Comparator/Neurodegenerative Disorders, Dementias, and Movement Disorders|Neurodegenerative Comparator]] · [[Neuro-Psych/Study Material/Drugs/Antipsychotics, EPS, NMS, and Movement Disorder Pharmacology|Movement Pharmacology]] · [[Neuro-Psych/Study Material/Drugs/Neurodegenerative, Headache, and Sleep Pharmacotherapy|Dementia Pharmacology]]

> [!summary] Core reasoning chain (`NP2.5`–`NP2.6`, `NP2.9`–`NP2.11`)
> Pair the clinical phenotype (**acute fluctuating inattention = delirium** vs. **insidious memory/behavioral/motor decline**) with **(1) reversible dementia mimics (`TSH, B12, RPR/HIV, NPH`)**, **(2) dominant misfolded protein (`Aβ + tau`, `α-synuclein`, `TDP-43/tau`, `CAG polyQ huntingtin`, `PrP^Sc`)**, and **(3) basal ganglia Direct/Indirect circuit bias (`hypokinetic PD` vs `hyperkinetic HD/hemiballismus`)** to choose targeted pharmacotherapy without triggering fatal traps (`DLB` haloperidol hypersensitivity, sudden `L-DOPA` stop, `VMAT2i` suicidality).

## 1. End-to-end cognitive & movement localization flow

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    P["Cognitive Decline OR Movement Disorder"] --> D{"Acute Fluctuating<br/>Impaired Attention?"}
    D -->|"Yes"| DEL["DELIRIUM (Medical Emergency!)<br/>Treat UTI/Meds/Hypoxia/Metabolic<br/>Low-dose Haloperidol ONLY if dangerous"]
    D -->|"No → Screen TSH, B12, RPR/HIV,<br/>MRI (NPH/Vascular)"| N{"Dominant Clinical Signature?"}
    N -->|"Episodic Memory Loss →<br/>Global Decline"| AD["Alzheimer (Aβ plaques + Tau tangles; ↓ACh)<br/>Donepezil / Rivastigmine / Memantine / Lecanemab"]
    N -->|"Visual Hallucinations + RBD +<br/>Parkinsonism ≤1 yr"| DLB["Lewy Body Dementia (α-synuclein)<br/>Rivastigmine · AVOID typical D2 blockers!"]
    N -->|"Early Disinhibition / Apathy /<br/>Primary Aphasia"| FTD["Frontotemporal / Pick (Tau/TDP-43)<br/>Supportive + SSRI for behavioral control"]
    N -->|"Wet (Urinary) + Wobbly (FIRST)<br/>+ Wacky · Ventriculomegaly"| NPH["Normal Pressure Hydrocephalus<br/>Large-Volume LP Tap → VP Shunt!"]
    N -->|"Bradykinesia + Resting Pill-Rolling Tremor<br/>+ Rigidity (↑SNpc Loss)"| PD["Parkinson Disease<br/>Carbidopa-Levodopa (best) / Pramipexole / MAO-Bi"]
    N -->|"Chorea + Dementia + Psych<br/>OR Contralateral Flinging Limb"| HD["Huntington (Caudate CAG → VMAT2i)<br/>vs STN Hemiballismus (D2 block) vs Essential Tremor (Propranolol)"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class D,N dec
    class DEL,AD,DLB,FTD,NPH,PD,HD out
```

![[Neuro-Psych/Other/Media/Basal-Ganglia-Pathway.webp|740]]

## 2. Circuit logic, proteinopathies & pharmacologic safety traps

| Clinical scenario | Molecular & circuit lesion | Therapy selection & critical safety rule |
|---|---|---|
| **Resting vs. Action tremor** (`NP2.10`, `NP2.11`) | **PD (`4–6 Hz` pill-rolling at REST)**: `SNpc` DA loss drops **Direct `D1`** drive + disinhibits **Indirect `D2` braking** · **Essential Tremor (`6–12 Hz` POSTURAL/KINETIC)**: familial cerebello-olivary oscillator | **PD**: **`Carbidopa-Levodopa`** (`watch dyskinesias, avoid high-protein competition`), **`Pramipexole/Ropinirole`** (`warn about gambling/hypersexuality!`), **`Entacapone`**, **`Selegiline`** · **ET**: **`Propranolol`** or **`Primidone`** (`improves w/ alcohol`) |
| **Psychosis in `PD` or `Lewy Body Dementia`** (`NP2.6`, `NP2.22`) | **Cortical `α-synuclein`** (`DLB`) or chronic `L-DOPA` stimulation | **NEVER give typical high-potency D2 blockers (`haloperidol`)** → precipitates catastrophic rigidity/`NMS`! Use **`Quetiapine`**, **`Pimavanserin` (`5-HT2A` inverse agonist)**, or **`Clozapine`** |
| **Huntington chorea vs. atypical `PSP / MSA / CBD`** (`NP2.6`, `NP2.10`) | **HD**: **Chr 4 `CAG` anticipation** → **striatal `D2` indirect-pathway neuron death** → hyperactive thalamus · **PSP (`vertical gaze + falls`) / MSA (`autonomic`) / CBD (`alien limb`)**: poor L-DOPA response | **HD**: **`VMAT2` inhibitors (`tetrabenazine, deutetrabenazine, valbenazine`)** — monitor closely for **worsening depression & suicidality!** |
| **Alzheimer progression stages** (`NP2.5`, `NP2.11`) | **Nucleus Basalis `ACh` loss** + **NMDA glutamate excitotoxicity** + soluble **`Aβ`** protofibrils | Mild–moderate → **`Donepezil / Rivastigmine / Galantamine`**; Moderate–severe → add **`Memantine`**; early disease-modifying → **`Lecanemab`** (`MRI check for ARIA edema/microhemorrhage!`) |
| **`NPH` vs. `sCJD` vs. Depressive Pseudodementia** (`NP2.5`, `NP2.6`) | **`NPH`**: communicating CSF outflow block (ventricles enlarged > sulci) · **`sCJD`**: `PrP^Sc` rapid myoclonic spongiform encephalopathy · **Pseudodementia**: hypoactive MDD (`"I don't know"`) | **`NPH`** improves **gait FIRST** on large-volume **Miller Fisher tap test** → **VP shunt**; **Pseudodementia** responds to **`SSRI`** (`avoid anticholinergic TCAs!`) |

## Related Lectures & Notes

- [[Neuro-Psych/Lecture/NP2.5 Neurodegenerative Disorders and Dementias I - Detailed Notes|NP2.5 Dementias I]] · [[Neuro-Psych/Lecture/NP2.6 Neurodegenerative Diseases and Proteinopathies II - Detailed Notes|NP2.6 Proteinopathies II]] · [[Neuro-Psych/Lecture/NP2.9 Extrapyramidal Motor Function and Basal Ganglia - Detailed Notes|NP2.9 Basal Ganglia]] · [[Neuro-Psych/Lecture/NP2.10 Parkinson Disease and Huntington Disease - Detailed Notes|NP2.10 PD & HD]] · [[Neuro-Psych/Lecture/NP2.11 Parkinson and Neurodegenerative Pharmacology - Detailed Notes|NP2.11 PD/HD Pharm]]
