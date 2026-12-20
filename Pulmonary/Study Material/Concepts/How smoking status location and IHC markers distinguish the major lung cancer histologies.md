---
title: How smoking status, location, and IHC markers distinguish the major lung cancer histologies
aliases:
  - Lung cancer histology discriminators
  - Adenocarcinoma versus squamous versus small cell versus carcinoid versus mesothelioma
type: concept
system: Pulmonary
domains:
  - Pathology
  - Diagnostics
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# How smoking status, location, and IHC markers distinguish the major lung cancer histologies

> [!question] Central question
> Given a smoking history, tumor location, and an IHC panel, which of the five major thoracic tumor types (adenocarcinoma, squamous cell carcinoma, small cell carcinoma, carcinoid, mesothelioma) fits?

## Rapid answer
Smoking strength and location narrow the field first: adenocarcinoma is peripheral with a variable smoking link (most common overall and in non-smokers); squamous and small cell are both strongly smoking-linked and central, and are separated by IHC (P40 for squamous, CD56/chromogranin for small cell) and grade (small cell is high-grade and non-surgical); carcinoid is weakly smoking-linked, mostly central, and low-grade; mesothelioma has no direct smoking link, arises in the pleura, and follows asbestos exposure.

## Histology classification flow

```mermaid
---
title: "Lung Cancer Histology Classification — P26"
---
flowchart TD
    A[Thoracic tumor: combine morphology, site, smoking, and an IHC panel] --> B{Pleural-based tumor?}
    B -- Yes --> C[Mesothelioma: asbestos association; calretinin, D2-40, WT1]
    B -- No --> D{Gland formation or mucin with a TTF-1 pattern?}
    D -- Yes --> E[Adenocarcinoma: usually peripheral; variable smoking link]
    D -- No --> F{P40 with keratinization or intercellular bridges?}
    F -- Yes --> G[Squamous cell carcinoma: usually central; strong smoking link]
    F -- No --> H{Neuroendocrine markers such as CD56 or chromogranin?}
    H -- Yes --> I{High-grade morphology with molding, mitoses, and necrosis?}
    I -- Yes --> J[Small cell carcinoma: central, smoking-linked, nonsurgical]
    I -- No --> K[Carcinoid: usually central, low-grade, often surgical]
    H -- No --> L[Reassess morphology and broaden the diagnostic panel]
```

*Rendered PNG: [[Pulmonary/Study Material/Diagrams/Lung Cancer Histology Classification Flow.webp|Lung-cancer histology classification flow]]*

| Tumor | Smoking | Location | IHC marker | Pearl |
|---|---|---|---|---|
| Adenocarcinoma | +/- | Peripheral | TTF-1 positive | Most common overall and in non-smokers; EGFR/KRAS/ALK drivers (mutually exclusive EGFR/RAS) |
| Squamous cell carcinoma | Strong | Central | P40 positive; often TTF-1 negative | Hypercalcemia (PTHrP); ± cavitation; keratin/intercellular bridges |
| Small cell carcinoma | Strong | Central | CD56, chromogranin, TTF-1 positive | High-grade, aggressive, non-surgical; SIADH/Cushing; Azzopardi effect |
| Carcinoid | Weak | Mostly central | CD56, chromogranin | Low-grade; surgical; very good prognosis if well-differentiated |
| Mesothelioma | No direct link | Pleura | Calretinin, D2-40, WT1 | Asbestos exposure, long latency; TTF-1 negative |

TTF-1 alone does not separate adenocarcinoma from small cell carcinoma, since both are typically positive — morphology (glandular/mucinous versus small blue cells with nuclear molding) and the rest of the panel (P40, CD56, chromogranin) are required.

## Retrieval prompts
1. A centrally located cavitating mass with hypercalcemia — which tumor, and by what mechanism? — Squamous cell carcinoma, via PTHrP (paraneoplastic) or, separately, osteolytic bone metastases.
2. A peripheral nodule, TTF-1 positive, in a lifelong non-smoker — most likely histology? — Adenocarcinoma (most common lung cancer in non-smokers; consider EGFR-driven disease).
3. What distinguishes carcinoid from small cell carcinoma histologically despite both being neuroendocrine? — Carcinoid shows uniform "salt and pepper" cells in organized cords/trabeculae with minimal atypia (low-grade); small cell shows a diffuse sheet of hyperchromatic, molded, mitotically active cells with necrosis (high-grade).

## Related
- [[P26 Diseases of the Respiratory Tract - Part 3 - Vascular, Cancer, Other Disease (Pathology) - Detailed Notes|P26]]
- [[Pulmonary/Other/Study Material/Topics/Pulmonary - Pathology|Pulmonary - Pathology]] · [[Pulmonary/Other/Study Material/Topics/Pulmonary - Diagnostics|Pulmonary - Diagnostics]]
