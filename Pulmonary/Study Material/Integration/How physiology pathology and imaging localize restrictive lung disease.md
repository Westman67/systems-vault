---
title: How physiology pathology and imaging localize restrictive lung disease
type: integration
system: Pulmonary
domains:
  - Physiology
  - Pathology
  - Diagnostics
  - Clinical
lectures:
  - P5
  - P24
  - P25
  - P35
---

# How physiology, pathology, and imaging localize restrictive lung disease

> [!question] Integrating question
> How do PFTs, imaging distribution, pathology, and acute work of breathing narrow suspected restriction to a cause and identify decompensation?

```mermaid
---
title: "Restrictive Lung Disease Localization — P5, P24–25, P35"
---
flowchart TD
    A[Low FVC] --> B{TLC reduced?}
    B -- No --> C[Not confirmed restriction: consider air trapping or poor effort]
    B -- Yes --> D{DLCO reduced?}
    D -- No --> E[Extrinsic: pleura, chest wall, neuromuscular, obesity/abdomen]
    D -- Yes --> F[Intrinsic parenchymal disease]
    F --> G{Imaging distribution/pattern}
    G --> H[Basal subpleural honeycomb: UIP/IPF or asbestosis]
    G --> I[Upper nodules/PMF: silicosis]
    G --> J[Hilar nodes/perilymphatic nodules: sarcoidosis]
    G --> K[Patchy consolidation: organizing pneumonia]
    G --> L[Exposure-linked centrilobular disease: HP]
    E --> M{Hypercapnia with acute distress?}
    F --> M
    M -- Yes, drive intact --> N[Pump failure: load exceeds inspiratory capacity]
    M -- Little drive/lethargy --> O[Controller contribution: e.g., obesity hypoventilation or depressant]
```

| Final discriminator | Diagnosis/process favored |
|---|---|
| Pleural plaques + asbestos bodies | Asbestosis |
| Fibroblastic foci + temporal heterogeneity | UIP/IPF |
| Poorly formed bronchiolocentric granulomas | HP |
| Well-formed non-necrotizing lymphangitic granulomas | Sarcoidosis |
| Masson bodies with preserved architecture | Organizing pneumonia |
| High respiratory effort + hypercapnia + restrictive imaging/load | Ventilatory-pump decompensation |
| Severe hypercapnia with unexpectedly little effort | Controller failure or mixed controller/pump disease |

## Acute-decompensation bridge from P35
Restrictive disease can progress from a PFT label to **ventilatory-pump failure** when stiff lung, pleura, chest wall, or severe obesity creates an elastic load the patient can no longer overcome. The equation of motion predicts high pressure requirements for a set tidal volume. Conversely, relatively normal lung imaging with severe effort and hypercapnia redirects attention to neuromuscular weakness. Obesity hypoventilation may combine a mechanical chest-wall load with reduced chemoreceptor responsiveness.

## Key trap
A restrictive-looking spirometry trace is only a screening pattern. Air trapping can lower FVC without low TLC, while DLCO and imaging localize the anatomic cause. In acute illness, oxygen saturation alone does not tell whether the failing function is oxygen exchange, the ventilatory pump, or the respiratory controller.

## Connected notes
- [[How spirometry separates obstructive from restrictive disease|Spirometry]]
- [[How intrinsic and extrinsic restrictive lung disease differ|Intrinsic versus extrinsic restriction]]
- [[How organizing pneumonia differs from UIP|Organizing pneumonia versus UIP]]
- [[How exposure and pathology separate major interstitial lung diseases|Major ILD discriminators]]
- [[How the respiratory equation of motion separates resistive and elastic loads|Equation of motion]]
- [[How controller pump and gas exchanger failure localize acute respiratory failure|Acute respiratory failure localization]]
- [[Pulmonary/Lecture/P5 - Spirometry, Obstructive and Restrictive Pulmonary Diseases/P5 - Detailed Notes|P5]] · [[Pulmonary/Lecture/P24 - Diseases of the Respiratory Tract - Part 2 - Restrictive Disease (Pathology)/P24 - Detailed Notes|P24]] · [[Pulmonary/Lecture/P25 - Radiology of Restrictive Lung Disease and Extras/P25 - Detailed Notes|P25]] · [[Pulmonary/Lecture/P35 - Acute Respiratory Failure/P35 - Detailed Notes|P35]]
