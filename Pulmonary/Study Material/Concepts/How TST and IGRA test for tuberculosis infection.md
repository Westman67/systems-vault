---
title: How TST and IGRA test for tuberculosis infection
type: concept
system: Pulmonary
domains: [Diagnostics, Immunology, Clinical]
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# How TST and IGRA test for tuberculosis infection

> [!question] Central question
> How do the tuberculin skin test and interferon-gamma release assay detect tuberculosis infection, and what can neither test prove?

> [!important] 15-second answer
> TST measures delayed T-cell hypersensitivity to injected tuberculin after 48 to 72 hours. IGRA measures interferon-gamma released by sensitized T cells in blood. Either supports TB infection, but neither distinguishes latent tuberculosis infection from active tuberculosis disease.

## Screening-to-diagnosis flow

```mermaid
---
title: "TST and IGRA Screening — P15"
---
flowchart TD
    A[Meaningful TB exposure or reactivation risk] --> B{Prior BCG or return visit unlikely?}
    B -- Yes --> C[IGRA: one blood draw; less affected by BCG]
    B -- No --> D[Choose TST or IGRA according to context]
    D --> C
    D --> E[TST requires induration reading at 48 to 72 hours]
    C --> F{Result}
    E --> F
    F -- Positive --> G[TB infection is supported]
    G --> H[Assess symptoms and chest imaging; obtain microbiology when indicated]
    H --> I{Evidence of active disease?}
    I -- Yes --> J[Evaluate and treat active TB]
    I -- No --> K[Latent TB infection pathway]
    F -- Negative or indeterminate --> L[Interpret in context: recent infection or impaired cellular immunity may limit testing]
```

*Rendered PNG: [[Pulmonary/Study Material/Diagrams/TST versus IGRA Interpretation Flow.webp|TST-versus-IGRA flow]]*

## Comparison

| Feature | TST | IGRA |
|---|---|---|
| Method | Intradermal antigen with later induration measurement | Single blood draw with antigen-stimulated interferon-gamma measurement |
| Interpretation | Induration threshold depends on risk | Positive, negative, or indeterminate |
| Limitations | Return visit, reader variability, false positives after BCG or some nontuberculous mycobacteria | Requires laboratory processing; indeterminate results may require repeat testing |
| False negatives | Immunosuppression, very recent infection, or improper administration and interpretation | Impaired cellular response can also limit performance |

A positive screening test must be followed by assessment for active disease before preventive treatment. The lecture emphasizes screening populations with meaningful exposure or reactivation risk rather than indiscriminate testing.

## Retrieval prompts
1. What immune mechanism produces TST induration?
2. Why can prior BCG complicate TST interpretation?
3. What essential distinction can neither TST nor IGRA make?

## Connected notes
- [[P15 Approach to the Patient with Respiratory Disease and Pulmonary Preventative Care - Detailed Notes|P15 lecture note]]
- [[Pulmonary/Other/Study Material/Topics/Pulmonary - Diagnostics#P15 Approach to the Patient with Respiratory Disease and Pulmonary Preventative Care|Diagnostics P15]]
