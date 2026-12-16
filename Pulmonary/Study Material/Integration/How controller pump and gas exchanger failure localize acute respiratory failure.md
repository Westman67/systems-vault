---
title: How controller pump and gas exchanger failure localize acute respiratory failure
type: integration
system: Pulmonary
domains:
  - Physiology
  - Pathology
  - Diagnostics
  - Clinical
lectures:
  - P4
  - P7
  - P21
  - P26
  - P35
status: complete
cssclasses:
  - study-guide
---

# How controller, pump, and gas-exchanger failure localize acute respiratory failure

> [!question] Integrating question
> How do ABG pattern, respiratory effort, imaging, and mechanics identify the failed respiratory component and the support it needs?

```mermaid
---
title: "Acute Respiratory Failure — Localization Before Disease Label"
---
flowchart LR
    A[Respiratory distress or altered mental status] --> B{Dominant ABG problem}
    B -->|Hypoxemia| C[Gas exchanger]
    C --> D[V/Q mismatch, diffusion impairment, shunt]
    D --> E[Oxygen/HFNC → intubation → ECMO as severity rises]
    B -->|Hypercapnia| F{Drive visible?}
    F -->|Tachypnea/distress| G[Pump: can't breathe]
    G --> H{Imaging/load}
    H -->|Lung/pleura/chest wall abnormal| I[Mechanical load]
    H -->|Imaging relatively normal| J[Neuromuscular weakness]
    F -->|Lethargy/apnea with little response| K[Controller: won't breathe]
    K --> L[Timed/guaranteed ventilation + reverse cause]
```

| Discriminator | Gas exchanger | Ventilatory pump | Controller |
|---|---|---|---|
| Dominant gas | Low PaO₂ | High PaCO₂ | High PaCO₂ |
| Drive/effort | Often high from hypoxemia | High but ineffective | Inappropriately low |
| Imaging | May show pneumonia, edema, atelectasis, ARDS, vascular or interstitial disease | May show obstruction, ILD, pleural/chest-wall disease; may be normal in neuromuscular weakness | May show low volumes/obesity but does not explain absent drive |
| Key physiologic question | V/Q mismatch, diffusion impairment, shunt? | Resistance, compliance, or weak muscles? | Missing brain signal or reduced chemoreceptor response? |
| Support | Oxygenation/recruitment | Inspiratory pressure or invasive ventilation | Backup rate/guaranteed ventilation plus reversal |

P4 supplies compliance and pressure mechanics; P7 supplies the hypoxemia mechanisms; P21 supplies sleep-related controller/pump overlap; P26 supplies ARDS/DAD pathology; P35 unifies them at the bedside. The core trap is to treat the number instead of the failed function: oxygen alone does not unload a weak pump, and un-timed BiPAP may not ventilate a patient who is not initiating breaths.

## Connected notes
- [[How alveolar ventilation determines PaCO2|Alveolar ventilation and PaCO₂]]
- [[How the respiratory equation of motion separates resistive and elastic loads|Equation of motion]]
- [[How diffuse alveolar damage produces the phases and outcome of ARDS|DAD and ARDS]]
- [[How positive pressure ventilation changes lung pressures|Positive-pressure ventilation]]
- [[P35 Acute Respiratory Failure - Detailed Notes|P35]]
