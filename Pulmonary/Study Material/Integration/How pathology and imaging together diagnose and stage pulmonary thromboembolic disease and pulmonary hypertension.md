---
title: How pathology and imaging together diagnose and stage pulmonary thromboembolic disease and pulmonary hypertension
type: integration
system: Pulmonary
domains:
  - Pathology
  - Diagnostics
  - Physiology
  - Clinical
lectures:
  - P25
  - P26
  - P32
---

# How pathology and imaging together diagnose and stage pulmonary thromboembolic disease and pulmonary hypertension

> [!question] Integrating question
> A patient has acute dyspnea and possible chest pain — how do clinical probability, imaging, and the underlying vascular pathology work together to diagnose acute PE, recognize its complications, and identify when chronic thromboembolic disease has produced pulmonary hypertension?

```mermaid
---
title: "Pulmonary Embolism and Hypertension Diagnosis — P25–26, P32"
---
flowchart LR
    A[Suspected PE: dyspnea ± pleuritic pain] --> B{Pretest probability + D-dimer}
    B -->|Low probability + negative D-dimer| C[PE effectively ruled out]
    B -->|Elevated risk| X{Is CTPA feasible?}
    X -->|Yes| D[CT pulmonary angiogram]
    X -->|No: renal failure or contrast allergy| F[V/Q scan]
    D -->|Filling defect| E[Acute PE confirmed]
    F -->|Normal ventilation + segmental perfusion defect| E
    E --> G{Embolus burden + host reserve}
    G -->|Solitary; resolves or organizes| H[Recovery and recanalization]
    G -->|Massive| I[Obstructive shock + acute right-heart failure]
    G -->|Recurrent/chronic; about two-thirds of vascular bed obstructed| J[Chronic thromboembolic pulmonary hypertension]
    J --> K[Heath-Edwards remodeling: medial hypertrophy → intimal fibrosis → plexiform lesions]
    K --> L[Irreversible pulmonary hypertension + cor pulmonale risk]

    classDef process fill:#eaf2ff,stroke:#6366f1,color:#111827;
    classDef decision fill:#fff3c4,stroke:#6366f1,color:#111827;
    classDef outcome fill:#e8fbf3,stroke:#6366f1,color:#111827;
    class A,D,F,E process;
    class B,X,G decision;
    class C,H,I,J,K,L outcome;
```

| Question | Imaging answer (P25) | Pathology answer (P26) |
|---|---|---|
| Is there an acute clot? | CTPA filling defect; V/Q shows preserved ventilation with a segmental perfusion defect | Lines of Zahn identify an antemortem thrombus; a saddle embolus can obstruct RV-to-LV flow entirely |
| Did infarction occur? | Wedge-shaped, pleural-based CXR/CT opacity (base toward pleura, apex toward the occluded vessel) | Red (hemorrhagic) infarct from the lung's dual circulation; most PEs do **not** infarct |
| Why is chronic PE dangerous even if subclinical? | V/Q remains especially sensitive for CTEPH screening | Roughly two-thirds of the pulmonary arterial bed must be obstructed before PHTN develops; organized emboli form webs/fibrous bands that permanently narrow vessels |
| Is the PHTN reversible? | — | Heath-Edwards progression (medial hypertrophy → intimal proliferation → intimal fibrosis → plexiform lesions) is stereotyped and non-etiology-specific; plexiform/advanced dilation lesions mark irreversibility |

## P32 hemodynamic bridge
P32 extends P25–26 from anatomic obstruction/remodeling to clinical phenotype. Echo shows RV response and estimates probability; V/Q remains the CTEPH screen; RHC confirms mPAP, wedge pressure, output, and PVR. A pre-capillary pattern is not automatically Group 1 PAH—Groups 3, 4, and 5 still require exclusion.

## Key trap
A normal chest radiograph does not exclude PE — most emboli cause no radiographic abnormality, and classic signs (Westermark sign, Hampton's hump) are insensitive clues rather than reliable rule-outs. Conversely, once pulmonary hypertension has progressed to plexiform lesions, no pharmacologic therapy reverses the structural remodeling, which is why V/Q-based CTEPH screening matters clinically: pulmonary endarterectomy can be curative if chronic thromboembolic disease is identified before end-stage remodeling.

## Connected notes
- [[How Goodpasture syndrome differs from granulomatosis with polyangiitis|Goodpasture syndrome versus GPA]] (the other pulmonary-vascular hemorrhage syndromes taught alongside PE/PHTN in P26)
- [[Pulmonary/Lecture/P25 - Radiology of Restrictive Lung Disease and Extras/P25 - Detailed Notes|P25]] · [[Pulmonary/Lecture/P26 - Diseases of the Respiratory Tract - Part 3 - Vascular, Cancer, Other Disease (Pathology)/P26 - Detailed Notes|P26]] · [[Pulmonary/Lecture/P32 - Pulmonary Hypertension - A Clinical Reasoning Approach/P32 - Detailed Notes|P32]]
