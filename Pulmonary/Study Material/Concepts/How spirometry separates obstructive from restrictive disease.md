---
title: How spirometry separates obstructive from restrictive disease
type: concept
system: Pulmonary
domains:
  - Physiology
  - Diagnostics
  - Pathology
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# How spirometry separates obstructive from restrictive disease

> [!question] Central question
> How do spirometry and lung volumes separate obstructive from restrictive disease?

> [!important] 15 second answer
> Obstructive disease produces disproportionate loss of expiratory flow, so FEV1 falls more than FVC and the FEV1 over FVC ratio falls. Restrictive disease reduces available lung volume, so FEV1 and FVC fall together while the ratio remains normal or rises. Confirmation of restriction requires a reduced TLC because simple spirometry cannot measure TLC directly.

## Interpretation flow

```mermaid
---
title: "Spirometry Interpretation — P5"
---
flowchart TD
    A[Start with spirometry] --> B{FEV1/FVC reduced?}
    B -- Yes --> C[Obstructive pattern]
    C --> D{Is FVC also reduced?}
    D -- No --> E[Obstruction is likely]
    D -- Yes --> F[Measure TLC to separate air trapping from mixed disease]
    B -- No --> G{Is FVC reduced?}
    G -- No --> H[No obstructive or restrictive spirometric pattern]
    G -- Yes --> I[Possible restriction]
    I --> J{Is TLC reduced?}
    J -- Yes --> K[Restriction confirmed]
    J -- No --> L[Not true restriction: consider air trapping, effort, or another cause]
```

*Rendered PNG: [[Pulmonary/Study Material/Diagrams/Spirometry Obstructive versus Restrictive Flow.webp|Spirometry interpretation flow]]*

## Pattern framework

| Feature | Obstructive pattern | Restrictive pattern |
|---|---|---|
| Main limitation | Expiratory flow | Lung expansion and volume |
| FEV1 | Markedly reduced | Reduced |
| FVC | Normal or reduced | Reduced |
| FEV1 over FVC | Reduced | Normal or increased |
| RV and FRC | Often increased by air trapping | Reduced |
| TLC | Often increased | Reduced |
| Flow volume loop | Scooped expiratory limb | Small loop with preserved contour |
| Compliance example | Increased in emphysema | Reduced in fibrosis |

## Retrieval prompts

1. Which measurement falls disproportionately in obstruction?
2. Why can spirometry suggest restriction but not confirm TLC?
3. How do emphysema and fibrosis move compliance in opposite directions?

## Connected notes

* [[P5 Spirometry, Obstructive and Restrictive Pulmonary Diseases - Detailed Notes|P5 lecture note]]
* [[Pulmonary/Other/Study Material/Topics/Pulmonary - Diagnostics#P5 Spirometry, Obstructive and Restrictive Pulmonary Diseases|Diagnostics]]
* [[Which lung volumes cannot spirometry measure|Which lung volumes cannot spirometry measure]]

<!-- lecture:P37:start -->
## P37 workshop update
- Inspect quality and the loop before classifying the numbers.
- A very low FVC can occur in severe obstruction; the low ratio and prolonged expiratory time prevent a false restriction label.
- Confirm true restriction with a reduced TLC.

**Lecture:** [[P37 Advanced Spirometry Review - Interactive Workshop - Detailed Notes|P37]]
<!-- lecture:P37:end -->
