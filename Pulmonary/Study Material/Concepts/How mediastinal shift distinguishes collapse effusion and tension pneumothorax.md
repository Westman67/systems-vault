---
title: How mediastinal shift distinguishes collapse effusion and tension pneumothorax
type: concept
system: Pulmonary
domains: [Diagnostics, Radiology, Pathology]
exam_priority: high
status: active
cssclasses:
  - study-guide
---

# How mediastinal shift distinguishes collapse effusion and tension pneumothorax

> [!question] Central question
> How does the direction of mediastinal shift separate diseases that can all make one hemithorax look abnormal?

> [!important] 15-second answer
> Volume loss pulls the mediastinum toward the affected side. Added pleural fluid or trapped pleural air pushes it away. Therefore, opacity plus ipsilateral shift favors collapse, opacity plus contralateral shift favors a large effusion, and hyperlucency with absent markings plus contralateral shift identifies tension pneumothorax.

## Radiographic decision flow

```mermaid
---
title: "Mediastinal Shift Diagnostic Flow — P18"
---
flowchart TD
    A[Verify rotation, then inspect the abnormal hemithorax] --> B{Predominantly white or dark?}
    B -- White --> C{Mediastinal shift?}
    C -- Toward abnormal side --> D[Atelectasis: volume loss]
    C -- Away from abnormal side --> E[Large pleural effusion: added volume]
    C -- Little or none --> F[Consolidation is a leading pattern]
    B -- Dark --> G{Visceral pleural line and absent peripheral markings?}
    G -- No --> H[Reassess technique and other causes of hyperlucency]
    G -- Yes --> I{Contralateral shift or hemodynamic compromise?}
    I -- No --> J[Simple pneumothorax]
    I -- Yes --> K[Tension pneumothorax: immediate decompression]
```

*Rendered PNG: [[Pulmonary/Study Material/Diagrams/Mediastinal Shift Diagnostic Flow.webp|Mediastinal-shift diagnostic flow]]*

## Mechanism table

| Process | Density change | Mediastinal response | Mechanism |
|---|---|---|---|
| Atelectasis | White | Toward | Lung volume is lost |
| Large pleural effusion | White | Away | Pleural fluid adds volume |
| Consolidation | White | Usually little shift | Alveoli fill without major hemithorax volume change |
| Simple pneumothorax | Dark | Usually little shift | Pleural air partially collapses the lung without progressive pressure |
| Tension pneumothorax | Dark | Away | A one-way valve raises pleural pressure and reduces venous return |

Always judge rotation before trusting the apparent tracheal position. For pneumothorax, confirm a visceral pleural line and absence of peripheral lung markings rather than relying on darkness alone.

## Retrieval prompts
1. Which cause of unilateral opacity shifts the mediastinum toward the abnormal side?
2. What converts a pneumothorax from simple to tension on a chest radiograph?
3. Why can consolidation be white without causing major mediastinal shift?

**Source:** [[P18 Basic Interpretation of Chest X-Ray - Detailed Notes|P18 lecture note]]
