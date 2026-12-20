---
title: How obstructive pathology determines asthma and COPD drug choice
type: integration
system: Pulmonary
domains: [Pathology, Pharmacology, Clinical]
lectures: [P19, P22-23, P34]
status: active
cssclasses:
  - study-guide
---

# How obstructive pathology determines asthma and COPD drug choice

> [!question] Integrating question
> How do the lesions taught in P19 and the cases in P34 explain the different pharmacologic priorities taught in P22-23 and P34?

P19 separates asthma's variable bronchoconstriction and inflammatory remodeling from COPD's persistent small-airway narrowing, mucus disease, and emphysematous loss of recoil. P22-23 turns those lesions into treatment targets, and P34 applies them to asthma/COPD cases and current phenotype-guided algorithms.

## Lesion-to-treatment flow

```mermaid
---
title: "Obstructive Pathology to Drug Strategy — P19, P22–23"
---
flowchart TD
    A[Obstructive disease] --> B{Dominant modifiable lesion}
    B --> C[Asthma: variable smooth-muscle constriction]
    C --> C1[SABA for rapid relief]
    B --> D[Asthma: Th2 or eosinophilic inflammation]
    D --> D1[ICS backbone]
    D1 --> D2[Add LABA only with ICS]
    D1 --> D3[Severe phenotype: targeted biologic]
    B --> E[COPD: persistent airway narrowing and cholinergic tone]
    E --> E1[LAMA or LABA bronchodilation]
    B --> F[COPD: recurrent severe exacerbations]
    F --> F1[Escalate combinations and use selected anti-inflammatory therapy]
    B --> G[Emphysema: destroyed septa and lost recoil]
    G --> G1[Improve symptoms; drugs cannot rebuild alveoli]
```

*Rendered PNG: [[Pulmonary/Study Material/Diagrams/Obstructive Disease Pathology to Drug Strategy Flow.webp|Obstructive disease pathology-to-drug flow]]*

| Pathologic problem | Mechanistic consequence | Drug strategy |
|---|---|---|
| Asthmatic smooth-muscle constriction | Rapid, potentially reversible airflow limitation | SABA rescue; LABA only with ICS |
| Eosinophilic or Th2 inflammation and remodeling | Hyperresponsiveness, edema, mucus, and progressive fixed change | ICS backbone; phenotype-directed biologic when severe |
| COPD cholinergic tone and mucus signaling | Persistent bronchoconstriction and secretion | LAMA-centered bronchodilation |
| Emphysematous recoil loss | Dynamic airway collapse that a bronchodilator cannot reverse structurally | Symptom control rather than restoration of destroyed alveoli |
| Recurrent severe exacerbations | High morbidity despite inhaled maintenance therapy | Escalate combinations and consider steroid-sparing or phenotype-specific agents |

This map explains why a preserved or reduced DLCO helps characterize obstruction but does not by itself choose a drug. Pharmacotherapy follows the active, modifiable mechanism. An inhaler can relax smooth muscle or reduce inflammation. It cannot rebuild destroyed alveolar septa or reverse established fibrotic remodeling.

**Lectures:** [[P19 Obstructive Diseases and Airway Diseases - Detailed Notes|P19]] · [[P22-23 Drugs Used for Treatment of Asthma and COPD - Detailed Notes|P22-23]]

**Detailed notes:** [[How asthma and COPD drug strategies differ|Asthma versus COPD strategy]] · [[Pulmonary/Other/Study Material/Topics/Pulmonary - Pathology|Pulmonary - Pathology]] · [[Pulmonary/Other/Study Material/Topics/Pulmonary - Pharmacology|Pulmonary - Pharmacology]]

<!-- lecture:P34:start -->
## P34 clinical application
Case 1 shows a modifiable asthma phenotype: marked reversibility, normal DLCO, and eosinophilia support an ICS-containing regimen and biologic selection by IgE, IL-5/IL-5R, IL-4/13, or TSLP when severe. Case 2 shows fixed COPD with emphysematous recoil loss: LABA/LAMA improves airflow and symptoms but cannot restore destroyed septa. Exacerbation history and blood eosinophils—not FEV1 alone—determine whether to add ICS or selected roflumilast, azithromycin, or biologic therapy.

**Lecture:** [[P34 Respiratory Medicine Clinical Case Studies - Obstructive Diseases (Pathophysiology) - Detailed Notes|P34]]
<!-- lecture:P34:end -->
