---
title: How structure, surfactant, resistance, and mechanics keep alveoli ventilated
type: integration
system: Pulmonary
lectures:
  - P1
  - P2
  - P3
  - P4
  - P5
  - P6
  - P7
  - P8
  - P10
  - P11
  - P17
domains:
  - Histology
  - Physiology
  - Pathology
---

# How structure, surfactant, resistance, and mechanics keep alveoli ventilated

> [!question] Integrating question
> How do airway structure, alveolar surface forces, vascular resistance, pleural mechanics, and diffusion/transport work together to keep gas-exchanging units open, ventilated, perfused, and actually exchanging gas?

## Integrated ventilation-to-transport flow

```mermaid
---
title: "Integrated Alveolar Ventilation and Transport — P1–8, P10–11, P17"
---
flowchart TD
    A[Brainstem drive] --> B[Respiratory muscles]
    B --> C[Pleural coupling and negative intrapleural pressure]
    C --> D[Alveolar expansion]
    D --> H[Alveolar ventilation]

    O[Type II pneumocyte repair] --> F[Alveolar stability]
    E[Surfactant and alveolar interdependence] --> F
    F --> D
    G[Airway caliber and resistance] --> H

    H --> K[Ventilation-perfusion matching]
    I[Low-resistance pulmonary circulation] --> J[Perfusion]
    J --> K

    K --> M[Oxygen and carbon dioxide diffusion]
    L[Thin alveolar-capillary barrier] --> M
    M --> N[Hemoglobin and bicarbonate transport]

    C -.-> P[Pneumothorax → ventilation failure]
    F -.-> Q[Surfactant deficiency → atelectasis]
    G -.-> R[Airway obstruction → low ventilation]
    J -.-> S[Pulmonary embolus → low perfusion]
    L -.-> T[Fibrosis or emphysema → reduced diffusion capacity]

    classDef process fill:#eaf2ff,stroke:#6366f1,color:#111827;
    classDef support fill:#e8fbf3,stroke:#6366f1,color:#111827;
    classDef failure fill:#fff3c4,stroke:#6366f1,color:#111827;
    class A,B,C,D,H,K,M,N process;
    class E,F,G,I,J,L,O support;
    class P,Q,R,S,T failure;
```

*Rendered PNG: [[Pulmonary/Study Material/Diagrams/Alveolar Ventilation Integrated Mechanics Flow.webp|Integrated alveolar ventilation-to-transport flow]]*

| Link in the chain | Normal contribution | Failure example |
|---|---|---|
| Distal structure | Thin diffusion barrier | Emphysema destroys exchange area |
| Surfactant + interdependence | Prevent collapse | Prematurity causes atelectasis |
| Pleural coupling | Transmits inspiratory expansion | Pneumothorax uncouples lung from chest wall |
| Flow matching | Directs perfusion to ventilated alveoli | Diffuse hypoxia raises pulmonary pressure |
| Functional measurement | Connects flow and volume patterns to the failed mechanism | Obstruction and restriction produce different spirometric signatures |
| Gas exchange payoff | Thin barrier + adequate DL let O2/CO2 equilibrate in 0.75 s; hemoglobin and bicarbonate carry the gases onward | Thickened/reduced membrane (fibrosis, emphysema) is diffusion-limiting for O2 well before it limits CO2 |
| Diagnostic readout | The A-a gradient localizes which link broke: normal gradient points outside the lung, elevated gradient points to shunt/V-Q mismatch/diffusion impairment | Mr. Smoke and Shipbuilder Bob both show an elevated, age-adjusted A-a gradient from multiple simultaneous intrapulmonary failures |
| Neural control | The brainstem Respiratory Control Center and its chemoreceptors set the actual ventilation rate that every upstream mechanism (P1–P7) depends on | Chemoreceptor-driven hyperventilation compensates for Mr. Smoke's and Shipbuilder Bob's disease until it cannot keep pace |
| Repair response | Type II pneumocytes restore epithelium after limited injury | Severe or repetitive injury organizes into fibrosis |

The airway narrows and simplifies from cartilage-supported, mucociliary conducting tubes to thin gas-exchanging alveoli. This architecture minimizes diffusion distance but makes distal units mechanically vulnerable. Surfactant lowers surface tension, and interdependence supplies radial traction so small alveoli remain open. Pleural coupling then converts diaphragm-driven thoracic expansion into more negative intrapleural pressure and alveolar expansion.

Flow depends on the gradient divided by resistance. Parallel distal branches lower total airway resistance, while pulmonary vessels recruit and distend to accept cardiac output at low pressure. Local alveolar hypoxia constricts pulmonary arterioles, matching perfusion to ventilation. FRC is the mechanical operating point where inward lung recoil and outward chest-wall recoil balance; pulmonary vascular resistance is also near its minimum around this volume.

Pathology breaks different links: pneumothorax removes pleural coupling, surfactant deficiency promotes atelectasis, emphysema raises compliance but destroys recoil and exchange area, and fibrosis impairs diffusion while increasing hypoxic vascular load.

P5 adds the functional readout. Obstruction produces disproportionate expiratory flow loss and dynamic airway compression, while restriction reduces the available volume for inspiration. Spirometry therefore turns the structural and mechanical failures from P1 through P4 into measurable patterns.

P6 closes the loop: once an alveolus is open, ventilated, and perfused, gas actually has to cross the same thin structural barrier from P1 and be carried away. Because CO2 diffuses roughly 20 times faster than O2, the same membrane changes that reduce DL in fibrosis or emphysema (P3's alveolar-capillary barrier, P5's disease patterns) impair O2 exchange long before they impair CO2 elimination. Downstream, hemoglobin's dissociation curve and the bicarbonate/chloride-shift system determine how much of that exchanged gas actually reaches or leaves the tissues — the physiologic payoff for everything P1 through P5 built.

P7 supplies the diagnostic mirror of this whole pathway. Each structural or mechanical failure introduced in P1 through P6 maps onto one of the five causes of hypoxemia: alveolar destruction and airway/vascular obstruction produce shunt and V/Q mismatch, a thickened or reduced-area barrier produces diffusion impairment, and problems entirely outside this chain (chest wall, CNS drive, ambient pO2) produce hypoventilation or low inspired pO2. The A-a gradient is simply a bedside readout of which category the failure belongs to, and gravity's normal V/Q zoning (apex vs. base) shows that some mismatch exists even in a perfectly healthy version of this whole pathway. Mr. Smoke and Shipbuilder Bob, carried from P5 into P7, are worked examples of the same P1–P6 structural failures expressed as an elevated, age-adjusted A-a gradient.

P8 supplies the control layer underneath everything above it. The brainstem Respiratory Control Center and its chemoreceptors are what actually set alveolar ventilation moment to moment, and it is chemoreceptor-driven hyperventilation — not any structural repair — that keeps Mr. Smoke's and Shipbuilder Bob's blood gases as compensated as they are. P8 also reframes P7's extrapulmonary causes of hypoxemia (hypoventilation, low inspired pO2) as failures or challenges to this specific control system rather than to the P1–P6 structural pathway: a brainstem or chemoreceptor problem, or genuinely low ambient pO2, can produce hypoxemia in an otherwise perfectly intact lung.

P10 turns the integrated pathway into six clinical stress tests. Opioid overdose fails the control and ventilation link, airline travel lowers the environmental input, pulmonary AVM bypasses the exchange interface, bleomycin thickens it, a foreign body removes ventilation from a perfused region, and pulmonary embolism removes perfusion from a ventilated region. P11 tests the same chain in reverse through graphs, ratios, V-Q endpoints, and chemoreceptor blood-gas logic.

P17 reconnects this integrated pathway to introductory pathology. Its fibroelastic framework explains both alveolar interdependence and small-airway tethering, while its layered epithelial defenses show how the exchange surface is protected. It then closes the injury cycle: surviving type II pneumocytes can repopulate a preserved alveolar scaffold, but severe or repetitive injury produces organization, collagen deposition, and fibrosis. Radiographic airspace, interstitial, nodular, and near-normal patterns are structural readouts of which link has failed.

## Lecture trail
- [[Pulmonary/Lecture/P1 - Histology of the Respiratory System Review/P1 - Detailed Notes.md|P1 — histologic substrate]]
- [[Pulmonary/Lecture/P2 - Structure and Volumes/P2 - Detailed Notes.md|P2 — structure and volume compartments]]
- [[Pulmonary/Lecture/P3 - Airway and Vascular Flow/P3 - Detailed Notes.md|P3 — stability and resistance]]
- [[Pulmonary/Lecture/P4 - Mechanics, Compliance and Ventilation/P4 - Detailed Notes.md|P4 — mechanics and effective ventilation]]
* [[Pulmonary/Lecture/P5 - Spirometry, Obstructive and Restrictive Pulmonary Diseases/P5 - Detailed Notes.md|P5 functional patterns and positive pressure ventilation]]
* [[Pulmonary/Lecture/P6 - Gas Exchange, Part 1 - Pressures, Diffusion and Transport/P6 - Detailed Notes.md|P6 diffusion and blood transport]]
* [[Pulmonary/Lecture/P7 - Gas Exchange, Part 2 - Causes of Hypoxemia/P7 - Detailed Notes.md|P7 causes of hypoxemia and the A-a gradient]]
* [[Pulmonary/Lecture/P8 - Control of Ventilation/P8 - Detailed Notes.md|P8 neural control of ventilation]]

* [[Pulmonary/Lecture/P10 - Physiology Six-Case Workshop/P10 - Detailed Notes.md|P10 six-case mechanism application]]
* [[Pulmonary/Lecture/P11 - Physiology Practice Question Review/P11 - Detailed Notes.md|P11 practice-question synthesis]]

* [[Pulmonary/Lecture/P17 - Introduction to Respiratory Pathophysiology/P17 - Detailed Notes.md|P17 structure, defense, radiographic patterns, and repair]]

## Connected concepts
- [[How conducting and respiratory zones differ|How conducting and respiratory zones differ]]
- [[How surfactant stabilizes differently sized alveoli|How surfactant stabilizes differently sized alveoli]]
- [[Why hypoxia constricts pulmonary vessels|Why hypoxia constricts pulmonary vessels]]
- [[How pressure changes drive a normal breath|How pressure changes drive a normal breath]]
- [[How FRC balances lung and chest wall recoil|How FRC balances lung and chest wall recoil]]
- [[Why rapid shallow breathing wastes ventilation|Why rapid shallow breathing wastes ventilation]]
* [[How spirometry separates obstructive from restrictive disease|How spirometry separates obstructive from restrictive disease]]
* [[Why forced expiration compresses obstructed airways|Why forced expiration compresses obstructed airways]]
* [[How positive pressure ventilation changes lung pressures|How positive pressure ventilation changes lung pressures]]
* [[How perfusion-limited and diffusion-limited gas transport differ|How perfusion-limited and diffusion-limited gas transport differ]]
* [[Why the oxygen-hemoglobin dissociation curve shifts right or left|Why the oxygen-hemoglobin dissociation curve shifts right or left]]
* [[How the A-a gradient separates intrapulmonary from extrapulmonary hypoxemia|How the A-a gradient separates intrapulmonary from extrapulmonary hypoxemia]]
* [[Why shunt causes hypoxemia that supplemental oxygen cannot fully correct|Why shunt causes hypoxemia that supplemental oxygen cannot fully correct]]
* [[How gravity creates three ventilation-perfusion zones in the lung|How gravity creates three ventilation-perfusion zones in the lung]]
* [[Why central and peripheral chemoreceptors detect different things|Why central and peripheral chemoreceptors detect different things]]
* [[How the DRG, VRG, apneustic, and pneumotaxic centers generate and shape breathing|How the DRG, VRG, apneustic, and pneumotaxic centers generate and shape breathing]]
* [[How type II pneumocytes repair alveolar injury|How type II pneumocytes repair alveolar injury]]
* [[How radiographic patterns localize pulmonary pathology|How radiographic patterns localize pulmonary pathology]]
