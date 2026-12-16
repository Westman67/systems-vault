---
title: Pulmonary - Diagnostic Flowcharts
type: diagnostic-flowchart-collection
system: Pulmonary
status: active
---

# Pulmonary — Diagnostic Flowcharts

> [!info] How to use these maps
> These are **course-grounded study maps**, not stand-alone clinical protocols. Start with safety and physiology, then localize the involved compartment and choose the least invasive test that answers the question. Local emergency pathways supersede these review diagrams.

## Suspected pneumonia: diagnosis, setting, and complications

```mermaid
---
title: "Suspected Pneumonia: Diagnosis and Disposition — P12, P15, P27–31"
---
flowchart LR
    A[Suspected lower-respiratory infection] --> B{Compatible clinical syndrome plus a new infiltrate?}
    B -->|No| X[Reconsider bronchitis or viral syndrome, edema, PE, hemorrhage, atelectasis, or tumor]
    B -->|Yes| C[Classify setting: CAP, HAP more than 48 h after admission, or VAP more than 48 h after intubation]
    C --> D[Assess physiologic severity, site of care, immune status, aspiration, prior resistant isolate, recent antibiotics, and structural lung disease]
    D --> E{Cavity, pleural collection, or failure to improve?}
    E -->|No| F[Empiric treatment by setting and risk; microbiology by severity; reassess clinical stability]
    E -->|Cavity| G[CT: lung abscess or obstructing lesion; prolonged therapy and investigate cause]
    E -->|Pleural fluid| H[Ultrasound or CT plus pleural sampling when indicated]
    H --> I{pH below 7.2, pus, positive culture, loculation, or very low glucose?}
    I -->|No| J[Uncomplicated parapneumonic effusion: antibiotics and interval imaging]
    I -->|Yes| K[Complicated effusion or empyema: antibiotics plus drainage and source control]
```

![[Pulmonary/Study Material/All Diagrams/29 - Suspected Pneumonia Diagnostic and Disposition Flow.webp]]

**High-yield guardrails**
- Fever and a positive culture are **not required** when the clinical syndrome and imaging fit.
- Outpatients generally do not require broad microbiologic testing; severity, immune status, resistance risk, and treatment failure increase its value.
- A cavity changes duration and prompts evaluation for aspiration, obstruction, immune compromise, or unusual infection.
- Infected or loculated pleural fluid requires source control rather than endlessly broadening antibiotics.

## Dyspnea: stabilize, localize, and confirm

```mermaid
---
title: "Dyspnea: Stabilization, Compartment Localization, and First Tests — P6–8, P12–18, P21, P25, P32–35"
---
flowchart LR
    A[Dyspnea] --> B{Immediate instability? Severe hypoxemia, altered mentation, exhaustion, or hemodynamic compromise}
    B -->|Yes| S[Stabilize airway, breathing, and circulation; support oxygenation and ventilation; obtain immediate targeted data]
    B -->|No| C[Define onset and trajectory, exertional distance, posture, triggers, exposures, medications, and associated symptoms]
    C --> D{Dominant physiologic compartment?}
    D --> E[Airway: wheeze, stridor, prolonged expiration]
    D --> F[Parenchyma: crackles, infiltrate, dry cough]
    D --> G[Pleura: dullness or hyperresonance, asymmetric sounds]
    D --> H[Vascular or cardiac: pleuritic risk, edema, syncope; lung exam may be normal]
    D --> I[Pump or controller: weakness, low effort, somnolence, neuromuscular or CNS clues]
    E --> E1[Spirometry and flow-volume loop; laryngoscopy or bronchoscopy when upper or fixed obstruction is suspected]
    F --> F1[CXR then HRCT or DLCO; infection testing when the syndrome supports it]
    G --> G1[CXR and ultrasound; thoracentesis for fluid or urgent action for tension physiology]
    H --> H1[ECG and echo or biomarkers; D-dimer then CTPA or V/Q according to pretest probability]
    I --> I1[ABG, vital capacity or inspiratory force, medication/CNS review, and sleep or neurologic testing]
```

![[Pulmonary/Study Material/All Diagrams/30 - Dyspnea Stabilization and Localization Flow.webp]]

**High-yield guardrails**
- “Dyspnea” is a symptom, not a compartment. A normal pulmonary examination does not exclude PE.
- Stridor localizes differently from wheeze; fine basal crackles plus clubbing should break an obstructive anchor.
- ABG helps separate oxygenation failure from ventilatory failure; the A–a gradient further localizes hypoxemia.
- Escalate from history/examination and basic imaging or physiology to invasive sampling only when it will change the diagnosis.

## Pleural effusion: classification and source control

```mermaid
---
title: "Pleural Effusion: Classification and Drainage Decision — P12, P15, P25, P31"
---
flowchart LR
    A[Suspected pleural effusion: dullness, reduced fremitus, blunted costophrenic angle] --> B[Confirm and characterize with ultrasound or chest imaging]
    B --> C{Sample indicated? New, unexplained, unilateral, large, febrile, loculated, or atypical}
    C -->|No| D[Small or clinically obvious systemic transudate: treat cause and reassess]
    C -->|Yes| E[Thoracentesis: paired pleural and serum protein/LDH plus cell count, pH, glucose, culture, and cytology as indicated]
    E --> F{Any Light criterion positive? Protein ratio above 0.5, LDH ratio above 0.6, or pleural LDH above two-thirds serum ULN}
    F -->|No| G[Transudate: hydrostatic or oncotic systemic process]
    F -->|Yes| H[Exudate: infection, malignancy, PE, inflammation, or other local pleural disease]
    H --> I{Parapneumonic and pH below 7.2, pus, positive culture, loculation, or very low glucose?}
    I -->|No| J[Uncomplicated parapneumonic effusion: antibiotics and interval imaging]
    I -->|Yes| K[Complicated effusion or empyema: chest-tube drainage plus antibiotics; escalate source control if persistent]
```

![[Pulmonary/Study Material/All Diagrams/31 - Pleural Effusion Classification and Drainage Flow.webp]]

**High-yield guardrails**
- Consolidation and effusion can both be dull to percussion: **fremitus rises over connected consolidation but falls over pleural fluid**.
- Light criteria are an **OR** rule: any one positive criterion makes the fluid exudative.
- Exudate classification does not name the cause; use clinical context, cell pattern, microbiology, and cytology.

## Hemoptysis: verify the source, quantify, and localize

```mermaid
---
title: "Hemoptysis: Source Verification and Diagnostic Localization — P15, P19, P25–28, P32"
---
flowchart LR
    A[Reported coughing of blood] --> B{True lower-respiratory bleeding?}
    B -->|No| C[Evaluate posterior epistaxis, oral bleeding, or hematemesis]
    B -->|Yes| D[Quantify amount and rate; assess gas exchange, airway patency, hemodynamics, and anticoagulation]
    D --> E{Life-threatening pattern? About 150 mL in 24 h, more than 100 mL in 1 h, or physiologic compromise}
    E -->|Yes| F[Stabilize first and urgently localize bleeding with airway, imaging, bronchoscopy, and interventional resources per local protocol]
    E -->|No| G[Use history, examination, CXR, and prior imaging to choose the dominant branch]
    G --> H[Infection or cavity: pneumonia, abscess, TB, or fungal disease]
    G --> I[Structural airway: bronchiectasis, CF, foreign body, or chronic suppuration]
    G --> J[Malignancy: smoking risk, weight loss, focal or recurrent post-obstructive disease]
    G --> K[Vascular or cardiac: PE, pulmonary hypertension, AVM, or mitral stenosis]
    G --> L[Diffuse alveolar hemorrhage or coagulopathy: hematuria, vasculitis clues, or excessive anticoagulation]
    H --> M[CT and targeted microbiology]
    I --> N[High-resolution CT; bronchoscopy when localization or obstruction requires it]
    J --> O[Contrast CT followed by bronchoscopic or image-guided tissue diagnosis]
    K --> P[CTPA or V/Q, echo, or vascular imaging according to the suspected process]
    L --> Q[CBC/coagulation, urinalysis/renal testing, autoimmune workup, and bronchoscopy when indicated]
```

![[Pulmonary/Study Material/All Diagrams/32 - Hemoptysis Source and Localization Flow.webp]]

**High-yield guardrails**
- Amount matters, but airway obstruction and gas-exchange failure can make a smaller volume immediately dangerous.
- Bronchiectasis can produce life-threatening **bronchial-artery** bleeding.
- Hemoptysis plus hematuria should retrieve pulmonary–renal syndromes such as Goodpasture syndrome and granulomatosis with polyangiitis.

## Related course material
- [[Pulmonary/Lecture/P15 - Approach to the Patient with Respiratory Disease and Pulmonary Preventative Care/P15 - Detailed Notes|P15 clinical approach]]
- [[Pulmonary/Lecture/P31 - Review of Pneumonia - Pathology and Pharmacology/P31 - Detailed Notes|P31 pneumonia review]]
- [[How history examination and initial tests localize pulmonary dyspnea|Dyspnea localization]]
- [[How fremitus and percussion distinguish pneumonia from pleural effusion|Pneumonia versus effusion examination]]
- [[How Light criteria distinguish exudative from transudative pleural effusions|Light criteria]]
- [[How clinical findings and imaging establish pneumonia without positive cultures|Clinical plus imaging diagnosis]]
- [[How parapneumonic fluid determines whether drainage is required|Pleural source control]]
- [[Pulmonary/Study Material/All Diagrams/Pulmonary Diagram Index|Pulmonary Diagram Index]]
