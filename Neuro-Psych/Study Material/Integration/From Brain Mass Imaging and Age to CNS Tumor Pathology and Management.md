---
title: From Brain Mass Imaging and Age to CNS Tumor Pathology and Management
type: integration
system: Neuro-Psych
exam_unit: Exam 2 Unit 5 - Clinical Neurology, Pain, Headaches, Neuro-Oncology, and Neurocritical Care
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From Brain Mass Imaging and Age to CNS Tumor Pathology and Management

[[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]] · [[Neuro-Psych/Study Material/Conditions/Comparator/CNS Infections, Demyelination, Neuro-Oncology, and Neurocritical Care|Neuro-Oncology Comparator]] · [[Heme-Onc/Study Material/Conditions/Comparator/Principles of Neoplasia and Inherited Cancer Syndromes|Inherited Cancer Syndromes]] · [[Neuro-Psych/Study Material/Study Guide/Neuro-Psych - Comprehensive Study Guide|Comprehensive Study Guide]]

> [!summary] Core reasoning chain (`NP2.30`, `NP2.31`, `NP2.32`, `NP1.3`)
> On CNS neoplasm vignettes, integrate **(1) patient age (`adult supratentorial vs pediatric infratentorial`)**, **(2) compartment (`intra-axial vs extra-axial dural tail vs sellar/CPA/4th ventricle`)**, **(3) MRI contrast & mass-effect/herniation risk** (`vasogenic edema → dexamethasone`; **NO LP before CT!**), and **(4) pathognomonic histopathology + genetic syndromes (`NF1, NF2, VHL, TSC, Li-Fraumeni`)**.

## 1. Age- and compartment-based CNS tumor pathway

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    M["Brain Mass on Imaging / Focal Deficit + ↑ICP"] --> A{"Patient Age &<br/>Primary Compartment?"}
    A -->|"Adult Supratentorial<br/>Intra-Axial"| AD["Multiple Gray-White Junction Lesions = Metastases (Lung/Breast/Melanoma/RCC)<br/>Butterfly Crossing Corpus Callosum + Ring Enhancement = Glioblastoma (GFAP+, IDH-wt)<br/>Frontal Calcified 'Fried-Egg' = Oligodendroglioma (1p/19q)"]
    A -->|"Adult Extra-Axial<br/>(Dural / CPA / Sella)"| EX["Dural Tail Convexity = Meningioma (Psammoma bodies, Whorls)<br/>CPA Acoustic Mass = Schwannoma (S100+, Antoni A/Verocay; NF2 if bilateral)<br/>Sellar = Pituitary Adenoma vs Rathke / Craniopharyngioma"]
    A -->|"Childhood Posterior Fossa<br/>(Cerebellum / 4th Ventricle)"| PF["Cyst + Enhancing Mural Nodule = Pilocytic Astrocytoma (Rosenthal fibers, BRAF)<br/>Solid Midline Vermis + Obstructive Hydrocephalus = Medulloblastoma (Homer-Wright)<br/>4th Ventricle Floor = Ependymoma (Perivascular pseudorosettes)"]
    A -->|"Childhood/Adult Suprasellar<br/>Calcified Cyst"| CR["Craniopharyngioma (Rathke Pouch)<br/>Wet Keratin + Bitemporal Hemianopsia + Growth Delay"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class A dec
    class AD,EX,PF,CR out
```

## 2. Diagnostic pathology, genetics & acute neuro-oncology rules

| Tumor / Syndrome | Genetic / Histologic hallmark | Radiologic clue & clinical priority (`NP2.30`–`NP2.32`) |
|---|---|---|
| **Metastases vs. Glioblastoma (`GBM`)** | **Metastases** (`~50%` of adult brain tumors; lung #1, breast, melanoma [hemorrhagic!], RCC, CRC) · **`GBM` (`IDH`-wildtype `WHO 4`)**: **pseudopalisading necrosis + microvascular proliferation + `GFAP+`** | Both show **ring enhancement + vasogenic edema**: **multiple well-circumscribed gray–white junction lesions** = Mets · **solitary infiltrative corpus-callosum `"butterfly"`** = **`GBM`** (steroids `dexamethasone` ↓vasogenic edema immediately; resection + **`temozolomide` + RT**) |
| **Oligodendroglioma vs. Meningioma** | **Oligo**: **perinuclear halos (`"fried-egg"`), `chicken-wire` vessels, `IDH`-mutant + `1p/19q` co-deletion** (`chemosensitive!`) · **Meningioma**: **psammoma bodies + meningothelial whorls** | **Oligo**: **calcified frontal cortex** (`seizures`) · **Meningioma**: extra-axial convexity/parasagittal **`dural tail`** (`estrogen-sensitive`; prior cranial radiation!) |
| **Pediatric Posterior Fossa (`Pilocytic` vs. `Medulloblastoma` vs. `Ependymoma`)** | **Pilocytic**: **Rosenthal fibers (`BRAF`)** · **Medulloblastoma**: small blue cells + **Homer-Wright rosettes** (`WNT/SHH/MYC`) · **Ependymoma**: **perivascular pseudorosettes** | **Pilocytic** = benign **cyst + mural nodule** (**#1 pediatric**); **Medulloblastoma** = rapid midline vermian mass **dropping CSF `"sugar-coating"` metastases** → **craniospinal RT (`H18`)** |
| **Hereditary Tumor Syndromes (`NP2.30`, `H24`)** | **`NF1`**: **optic pathway glioma + pilocytic astrocytoma** · **`NF2`**: **bilateral vestibular schwannomas + meningiomas + ependymomas** · **`VHL`**: **cerebellar/retinal hemangioblastoma (`↑EPO → ↑Hct!`) + bilateral RCC** · **`TSC`**: **SEGA (subependymal giant cell astrocytoma) + cortical tubers (`West syndrome`)** | Always check skin/eye/systemic stigmata (**café-au-lait / Lisch nodules**, **port-wine V1 `Sturge-Weber`**, **ash-leaf spots**) when an atypical CNS lesion appears in youth! |

## Related Lectures & Notes

- [[Neuro-Psych/Lecture/NP2.30 Neuropathology of Nervous System Tumors - Detailed Notes|NP2.30 Tumor Pathology]] · [[Neuro-Psych/Lecture/NP2.31 Neuroradiology of Nervous System Tumors - Detailed Notes|NP2.31 Tumor Radiology]] · [[Neuro-Psych/Lecture/NP2.32 Core Tenets of Neurocritical Care - Detailed Notes|NP2.32 Neurocritical Care]] · [[Heme-Onc/Lecture/H24 Inherited Cancer Predisposition Syndromes - Detailed Notes|H24 Inherited Cancer Syndromes]]
