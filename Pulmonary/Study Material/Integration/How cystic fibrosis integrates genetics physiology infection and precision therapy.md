---
title: How cystic fibrosis integrates genetics physiology infection and precision therapy
type: integration
system: Pulmonary
domains: [Genetics, Physiology, Pathology, Microbiology, Pharmacology, Clinical]
lectures: [P19, P20, P28, P38]
status: active
---
# How does cystic fibrosis connect genotype to bedside physiology and precision therapy?

> [!question] Integrating question
> How does a CFTR defect propagate from epithelial ion transport to obstruction, infection, gas-exchange failure, complications, and genotype-matched treatment?

## Mental model
CFTR quantity/function determines airway-surface hydration. Dehydrated mucus creates a positive-feedback loop of obstruction, chronic infection, neutrophilic DNA burden, and bronchiectatic damage. Physiology and therapy can therefore be predicted from the same chain.

```mermaid
flowchart LR
 A[CFTR genotype/class] --> B[Reduced channel quantity or function]
 B --> C[Dehydrated airway surface liquid]
 C --> D[Mucus retention and obstruction]
 D --> E[Chronic infection]
 E --> F[Neutrophilic inflammation and extracellular DNA]
 F --> D
 D --> G[Air trapping and low V/Q]
 E --> H[Bronchiectasis]
 H --> I[Hemoptysis or pneumothorax risk]
 A --> J[Protein substrate determines modulator strategy]
 C --> K[Hypertonic saline]
 F --> L[Dornase alfa]
 E --> M[Culture-directed antimicrobials]
```

## Defect-to-intervention matrix

| Level | Observable consequence | Treatment logic |
|---|---|---|
| CFTR synthesis/processing/gating | Mutation-class-dependent protein quantity/function | Corrector, potentiator, combination, or mutation-agnostic strategy |
| Airway hydration | Thick secretions and impaired clearance | [[Hypertonic saline]] plus physical airway clearance |
| Neutrophilic infection | DNA-rich sputum and chronic bacterial burden | [[Dornase alfa]] plus culture-directed systemic/inhaled antibiotics |
| Structural damage | Bronchiectasis, mucus plugging, air trapping | Prevent exacerbations; track PFTs and imaging |
| Gas exchange | Increased A–a gradient from low V/Q; later CO2 retention | Oxygen/ventilatory support by physiology, not diagnosis alone |
| Acute complication | Sudden pleuritic pain and worsening hypoxemia | Evaluate pneumothorax; positioning may transiently improve V/Q |

## Precision-therapy boundary
Correctors improve folding/trafficking; potentiators improve opening of channel already at the membrane. A mutation with no usable protein substrate cannot respond to a drug that only potentiates channel gating. See [[How CFTR mutation class predicts modulator responsiveness]].

## Common confusions
- Airway CFTR failure lowers chloride secretion, while sweat-duct CFTR failure impairs chloride reabsorption; both follow the same channel defect in different epithelial tasks.
- A later fall in FVC may reflect air trapping rather than primary restriction.
- Chronic *Pseudomonas* is a consequence and amplifier of mucus disease, not the initiating genetic lesion.

## Sources
[[Pulmonary/Lecture/P19 - Obstructive Diseases and Airway Diseases/P19 - Detailed Notes|P19]] · [[Pulmonary/Lecture/P20 - Radiology of Obstructive Lung Disease/P20 - Detailed Notes|P20]] · [[Pulmonary/Lecture/P28 - Microbiology of Pneumonia - Bacterial Infections/P28 - Detailed Notes|P28]] · [[Pulmonary/Lecture/P38 - Mystery Illness Review Session - Interactive Workshop/P38 - Detailed Notes|P38]]
