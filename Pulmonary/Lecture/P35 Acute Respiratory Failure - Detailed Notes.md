---
title: P35 - Acute Respiratory Failure - Detailed Notes
lecture_id: P35
module: Pulmonary
system: Pulmonary
exam_unit: Unit 3 - Obstructive, Restrictive, Vascular, Neoplastic and Acute Failure
type: detailed-lecture-note
status: complete
source_manifest: Pulmonary/Other/Production/P35 - Acute Respiratory Failure/lecture-manifest.json
cssclasses:
  - study-guide
---

# P35 — Acute Respiratory Failure

> [!summary] Lecture in one minute
> Localize acute respiratory failure before naming the disease. **Type 1/hypoxemic failure** is a gas-exchanger problem; ask whether V/Q mismatch, diffusion impairment, shunt, or a mixture is lowering oxygenation. **Type 2/hypercapnic failure** is inadequate effective alveolar ventilation; distinguish a distressed patient who **cannot breathe** (ventilatory-pump failure) from a relatively under-responsive patient who **will not breathe** (controller failure). Match support to the failed function: oxygenation support for exchanger failure, inspiratory/ventilatory assistance for pump failure, and timed ventilation plus reversal of the cause for controller failure.

## Learning objectives
1. Relate basic respiratory physiology to the localization of respiratory failure.
2. Explain how airway resistance and respiratory-system compliance change tidal volume and airway pressure during pressure- or volume-controlled ventilation.
3. Explain how positive-pressure ventilation supports the physiology of gas-exchanger, ventilatory-pump, and controller failure.

## Sources reconciled
- **Authentic RLS (26 slides):** lecture backbone, cases, equations, graphs, imaging, and take-home framework.
- **Lecture Slides (18 handout pages):** independently reviewed annotations and case/ventilator explanations; unique details were retained with the visuals they explain.
- **Transcript (13 substantive pages):** reviewed in full for case reveals, clinical examples, quantitative details, treatment escalation, and lecturer emphasis.
- No named bacterium, virus, fungus, or parasite appears in the scoped source set. Disease labels such as pneumonia and COVID ARDS were not converted into inferred organisms.

> [!important] High-yield orientation
> 1. **Hypoxemic?** Localize the gas-exchange mechanism and quantify severity with PaO₂/FiO₂.
> 2. **Hypercapnic?** Use appearance and respiratory effort: *cannot breathe* = pump; *will not breathe* = controller.
> 3. **Ventilated?** Use the equation of motion to decide whether pressure is being spent overcoming resistance or elastance.

## A physiologic definition and localization framework

The lecturer used a deliberately practical definition: respiratory failure is the **inability to sustain life without assistance from an advanced device**. There is no single exact definition in this framework, and “advanced device” now includes high-flow nasal cannula and noninvasive ventilation as well as an invasive ventilator.

| Failed component | Core failure | Bedside pattern | Immediate physiologic goal |
|---|---|---|---|
| Gas exchanger | Inadequate oxygen transfer | Hypoxemia/type 1 failure | Improve oxygenation and recruit functioning gas-exchange units |
| Ventilatory pump | Drive is present, but the patient cannot generate adequate effective breaths | Hypercapnia with tachypnea, tachycardia, distress, or accessory-muscle use | Augment inspiratory capacity/tidal volume and reduce work |
| Controller | Brain signal is absent or response to CO₂ is inadequate | Hypercapnia with unexpectedly little respiratory effort, lethargy, or apnea | Provide a timed/guaranteed ventilation mode and correct the cause |

```mermaid
---
title: "Acute Respiratory Failure Localization — P35"
---
flowchart TD
    A[Respiratory failure] --> B{Dominant blood-gas problem}
    B -->|Low PaO2| C[Type 1: gas exchanger]
    C --> D{Mechanism}
    D --> E[V/Q mismatch]
    D --> F[Diffusion impairment]
    D --> G[Shunt]
    B -->|High PaCO2| H[Type 2: inadequate alveolar ventilation]
    H --> I{Respiratory drive/effort}
    I -->|Distressed and trying| J[Can't breathe: pump failure]
    I -->|Little response or lethargic| K[Won't breathe: controller failure]
    J --> L[Intrapulmonary load or extrapulmonary weakness/restriction]
    K --> M[Lack of signal or reduced response to signal]
```

## Case RM — type 1 gas-exchanger failure

RM is a **65-year-old woman** with respiratory distress, fever, and cough: temperature **103°F**, HR **120/min**, BP **95/60 mmHg**, RR **32/min**, SpO₂ **79% on room air**, accessory-muscle use, and speech limited to short sentences. ABG: **pH 7.37, PaCO₂ 40 mmHg, PaO₂ 46 mmHg**. Her chest radiograph shows a large **right-upper-lobe lobar consolidation**. Fever, tachycardia, tachypnea, severe hypoxemia, and the focal opacity make pneumonia with gas-exchanger failure the lecture diagnosis.

### Mechanisms of hypoxemic failure

Type 1 failure should trigger the question **why oxygen transfer is failing**:

- **V/Q mismatch:** ventilation and perfusion are not appropriately matched; emphysematous lung was the visual example.
- **Diffusion impairment:** oxygen transfer across the alveolar-capillary interface is limited. Pulmonary vascular disease can reduce diffusion capacity through loss or abnormality of the capillary bed rather than only through a thickened membrane.
- **Shunt:** blood reaches the arterial circulation without adequate oxygenation; severe atelectasis was the example.
- A single disease can use several mechanisms. Pneumonia may produce V/Q mismatch, inflammatory diffusion impairment, and intrapulmonary shunt simultaneously.

### ARDS as severe hypoxemic failure

ARDS may follow **pneumonia**, systemic illness such as **pancreatitis**, or postoperative complications. Alveolar and vascular inflammation make oxygenation difficult; surfactant destruction promotes alveolar collapse, and later fibroblast proliferation can progress to persistent pulmonary fibrosis. The lecturer's clinical example was residual fibrotic lung years after severe COVID ARDS.

The lecture's recognition criteria were:

- **PaO₂/FiO₂ (P/F) ≤300 mmHg** as impaired oxygenation; room air FiO₂ is **0.21**.
- **P/F <100 mmHg** in severe ARDS was presented as particularly concerning.
- **Bilateral opacities** may be identified by CXR, CT, or ultrasound.
- The opacities must not be fully explained by cardiogenic pulmonary edema. A patient may still have some concomitant edema or volume overload; the exclusion is of *purely* cardiogenic edema.

> [!warning] Case trap
> RM's focal right-upper-lobe pneumonia radiograph is **not** the bilateral-opacity ARDS image. The ARDS discussion is a physiologic extension of the case, not a relabeling of RM.

### Escalating oxygenation support

Escalate according to oxygenation and work of breathing:

1. **Conventional low-flow nasal cannula.** Delivered oxygen mixes with entrained room air, so actual FiO₂ depends on the patient's inspiratory flow. In the lecture example, a patient inspiring **6 L/min** while receiving **2 L/min** of oxygen entrains about **4 L/min** of room air.
2. **High-flow nasal cannula.** It can deliver up to **60 L/min** at a set FiO₂, minimizes room-air entrainment, and can reduce work of breathing.
3. **Intubation and mechanical ventilation.** Persistent distress or inadequate oxygenation despite high flow should prompt invasive support, which can deliver very high FiO₂ and help recruit/hold alveoli open.
4. **Extracorporeal membrane oxygenation (ECMO).** This is rescue “lung bypass” for refractory severe type 1 failure: venous blood is removed, oxygenated extracorporeally, and returned to the venous circulation.

## Case LZ — type 2 ventilatory-pump failure

LZ is a **65-year-old man** with months of progressive dyspnea and weakness: temperature **98°F**, HR **125/min**, BP **154/90 mmHg**, RR **36/min**, and SpO₂ **90% on room air**. He has muscle wasting and fasciculations of the tongue and arms. ABG: **pH 7.26, PaCO₂ 89 mmHg, PaO₂ 62 mmHg**. The marked CO₂ retention with acidemia is acute respiratory acidosis/hypoventilation. The chest radiograph is essentially normal despite severe distress, supporting an extrapulmonary problem; the lecture's diagnosis was **ALS causing ventilatory-pump failure**.

### Why PaCO₂ tracks alveolar ventilation

CO₂ is taught as about **20 times more soluble than O₂**. Its solubility offsets its smaller diffusion gradient (**45→40 mmHg** for CO₂ versus **100→60 mmHg** for O₂ in the lecture graph). Thus V/Q mismatch, shunt, and diffusion limitation are usually much less important determinants of CO₂ retention than **effective alveolar ventilation**.

$$V_T = V_D + V_A$$

$$\dot V_E = f \times V_T$$

$$\dot V_A = f \times (V_T - V_D)$$

- Anatomical dead space is conducting-airway volume that does not exchange gas; alveolar volume reaches gas-exchanging alveoli.
- Normal resting minute ventilation is roughly **5–8 L/min** in this lecture. With mild exercise it may rise toward **10 L/min**, matching increased CO₂ production so PaCO₂ remains relatively stable.
- If PaCO₂ rises, one of three things happened: **CO₂ production increased** (rare as the main clinical explanation), **minute ventilation decreased**, or **dead-space ventilation increased** so alveolar ventilation fell.
- A mechanically ventilated patient with a fixed minute ventilation can become hypercapnic after a large pulmonary embolism abruptly increases physiologic dead space.

### “Can't breathe” versus “won't breathe”

The first branch in hypercapnia is whether respiratory drive is intact.

- **Cannot breathe — pump failure:** tachypnea, tachycardia, hypertension, dyspnea, or other visible work indicates that the controller is signaling but the pump cannot meet the load. Causes include neuromuscular weakness (ALS, myasthenia gravis, Guillain-Barré syndrome, muscular dystrophy), respiratory-muscle deconditioning after prolonged critical illness, obstructive load, ILD, pleural disease, and chest-wall restriction.
- **Will not breathe — controller failure:** severe hypercapnia with little respiratory response, lethargy, or apnea suggests absent drive or impaired response. Examples include opioids or sedatives, brainstem lesions/tumors, and obesity hypoventilation.

Two lecturer cases sharpened the branch:

1. Persistent apnea with rising CO₂ during a spontaneous-breathing trial **after sedatives had cleared** led to brain MRI and discovery of a **Chiari malformation compressing the brainstem**.
2. Another patient became tachypneic, tachycardic, hypertensive, and dyspneic whenever ventilator support was reduced. Normal imaging redirected evaluation to the pump; EMG identified **Guillain-Barré syndrome**.

### Localizing pump failure

| Pump problem | Lecture examples | Localization clue |
|---|---|---|
| Intrapulmonary increased resistance | COPD/emphysema, asthma, severe bronchoconstriction during anaphylaxis | Excess pressure is required to generate flow through narrowed tubes |
| Intrapulmonary decreased compliance | ILD/fibrosis, hyperinflated end-stage COPD | Excess pressure is required to expand a stiff or near-maximally inflated system |
| Extrapulmonary pleural/chest-wall load | Pleural effusion, mesothelioma, air, fluid, inflammation, pus, tumor, or a thick pleural rind; severe skin graft-versus-host disease restricting the chest wall | Imaging or examination identifies the structure that cannot expand |
| Respiratory muscle/neuromuscular weakness | ALS, myasthenia gravis, Guillain-Barré syndrome, muscular dystrophy, prolonged ICU deconditioning | Severe effort with relatively normal chest imaging; examine for weakness, fasciculations, or tremor and use neurologic testing such as EMG when indicated |

Pain by itself should not change measured lung mechanics. In prolonged critical illness, one to three weeks of ventilation can leave profound respiratory-muscle weakness; a tracheostomy may permit ongoing support while strength recovers, with later removal if independent breathing returns.

### Supporting LZ

LZ needs **ventilation**, not oxygenation alone. Bilevel PAP/noninvasive ventilation supplies inspiratory pressure support that augments tidal volume. Nasal cannula or high-flow nasal cannula alone will not correct the failed pump. If NIV cannot be used or the patient is too ill, intubation and invasive mechanical ventilation are required; pressure- or volume-control/support strategies can be used.

## Lung mechanics and the ventilator equation of motion

Compliance is volume change per pressure change:

$$C_{rs}=\frac{\Delta V}{\Delta P}$$

High compliance means a large volume change for little pressure (balloon); poor compliance means a small volume change despite large pressure (bowling ball). **Elastance is the inverse of compliance** and expresses stiffness.

Total inspiratory/peak pressure can be organized as:

$$P_{peak}=\underbrace{V_T\left(\frac{1}{C_{rs}}\right)}_{\text{elastic pressure}}+\underbrace{\dot V\,(R)}_{\text{resistive pressure}}$$

- **Resistive pressure** generates flow through tube-like structures: the airways and, in an intubated patient, the endotracheal tube. It rises with flow or airway resistance, as in marked bronchoconstriction.
- **Elastic pressure** expands bag-like structures: alveoli, lung parenchyma, pleura, and chest wall. It rises with elastance and delivered volume.
- Pleural stiffness may come from air, fluid, inflammation, pus, or tumor; severe hyperinflation also reduces inspiratory capacity because the lungs are already near maximal expansion.

| Ventilator strategy | Operator sets | Dependent variable | Mechanics lesson |
|---|---|---|---|
| Volume control | Tidal volume and flow | Peak/inspiratory pressure | High pressure demands a search for high resistance versus low compliance |
| Pressure control | Inspiratory pressure | Delivered tidal volume | High resistance or high elastance reduces the resulting tidal volume |

In severe COPD or asthma on pressure control, much of the set pressure may be spent overcoming airway resistance, leaving less available to expand the respiratory system and producing a low tidal volume. In contrast, ALS initially has normal lungs, chest wall, and airways; once a ventilator supplies the work that weak muscles cannot, measured lung mechanics should look normal. COPD and ILD impose excessive mechanical loads rather than primary weakness at onset.

## Case TL — controller failure

TL is **37 years old**, with **BMI 45** and obstructive sleep apnea, presenting with lethargy and altered mental status. He is afebrile with HR **80/min**, BP **130/75 mmHg**, RR **20/min**, and SpO₂ **91% on room air**. ABG: **pH 7.20, PaCO₂ 110 mmHg, PaO₂ 65 mmHg**. CXR shows low volumes and is hazy/difficult to interpret through a very large chest wall; CT shows small compressed-appearing lungs.

Despite extreme hypercapnic acidemia, TL is lethargic rather than markedly tachypneic or distressed. An intact controller should respond to pH 7.20/PaCO₂ 110 with dyspnea and increased ventilation, so the absent response identifies a **“won't breathe” controller failure**. The lecture diagnosis was acute-on-chronic hypercapnic failure from **obesity hypoventilation syndrome**.

Controller failure may reflect:

- **Lack of signal:** brainstem/medullary tumor or respiratory-depressant substances such as opioids and benzodiazepines.
- **Inadequate response to signal:** chronic hypercapnia in obesity hypoventilation can reset/reduce chemoreceptor responsiveness. Mechanical restriction from obesity and the thoracic cage also contributes, so the controller and pump loads can coexist.

### Supporting TL safely

- Standard BiPAP needs spontaneous drive. A patient with impaired drive may need a mode with a **backup respiratory rate**, for example a timed breath every **10 or 12 seconds**, or a noninvasive ventilator set to guarantee target minute ventilation.
- NIV requires adequate mental status and airway protection; vomiting into a tight mask creates major aspiration risk.
- A markedly lethargic patient who cannot protect the airway may require intubation and invasive ventilation.
- Correct the underlying cause immediately. For opioid overdose, give **naloxone (Narcan)** while ventilation is supported with bagging, NIV, or invasive ventilation as appropriate.

## Lecture visuals

> [!example]- Original RLS slides
> ![[Pulmonary/Other/Media/P35/Controller–ventilatory pump–gas exchanger model of respiratory failure - RLS p4.webp|720]]
> *P35 RLS, PDF p. 4 · Controller–ventilatory pump–gas exchanger model of respiratory failure*
>
> ![[Pulmonary/Other/Media/P35/Right upper lobe pneumonia - RLS p5.webp|720]]
> *P35 RLS, PDF p. 5 · Right upper lobe pneumonia*
>
> ![[Pulmonary/Other/Media/P35/Mechanisms of hypoxemic respiratory failure - RLS p7.webp|720]]
> *P35 RLS, PDF p. 7 · Mechanisms of hypoxemic respiratory failure*
>
> ![[Pulmonary/Other/Media/P35/Acute respiratory distress syndrome (ARDS) - RLS p8.webp|720]]
> *P35 RLS, PDF p. 8 · Acute respiratory distress syndrome (ARDS)*
>
> ![[Pulmonary/Other/Media/P35/Normal chest radiograph in ventilatory-pump failure - RLS p10.webp|720]]
> *P35 RLS, PDF p. 10 · Normal chest radiograph in ventilatory-pump failure*
>
> ![[Pulmonary/Other/Media/P35/Carbon dioxide is much more soluble than oxygen - RLS p12.webp|720]]
> *P35 RLS, PDF p. 12 · Carbon dioxide is much more soluble than oxygen*
>
> ![[Pulmonary/Other/Media/P35/PaCO2 varies inversely with alveolar ventilation - RLS p13.webp|720]]
> *P35 RLS, PDF p. 13 · PaCO2 varies inversely with alveolar ventilation*
>
> ![[Pulmonary/Other/Media/P35/Myasthenic ptosis due to ventilatory-pump weakness - RLS p15.webp|720]]
> *P35 RLS, PDF p. 15 · Myasthenic ptosis due to ventilatory-pump weakness*
>
> ![[Pulmonary/Other/Media/P35/Respiratory system equation of motion - RLS p19.webp|720]]
> *P35 RLS, PDF p. 19 · Respiratory system equation of motion*
>
> ![[Pulmonary/Other/Media/P35/Pressure control sets pressure; volume control sets tidal volume and flow - RLS p20.webp|720]]
> *P35 RLS, PDF p. 20 · Pressure control sets pressure; volume control sets tidal volume and flow*
>
> ![[Pulmonary/Other/Media/P35/Low-volume chest radiograph in obesity hypoventilation - RLS p21.webp|720]]
> *P35 RLS, PDF p. 21 · Low-volume chest radiograph in obesity hypoventilation*

## Emphasized Exam Content
- **Localize first:** gas exchanger versus ventilatory pump versus controller, then match support to the failed physiology. <!-- emphasis-id:P35-EMPH-01 -->
- **For type 1 failure**, identify V/Q mismatch, diffusion impairment, and shunt; use the P/F ratio to quantify impaired oxygenation. <!-- emphasis-id:P35-EMPH-02 -->
- **Alveolar ventilation is the major determinant of PaCO₂**; increased production alone is rarely the explanation for clinical hypercapnia. <!-- emphasis-id:P35-EMPH-03 -->
- **For type 2 failure**, distinguish a distressed “can't breathe” pump patient from a relatively under-responsive “won't breathe” controller patient. <!-- emphasis-id:P35-EMPH-04 -->
- **Use the equation of motion:** volume control makes pressure dependent; pressure control makes tidal volume dependent. <!-- emphasis-id:P35-EMPH-05 -->

## Not Required
- The lecture explicitly introduced the physiologic roles of oxygen devices, invasive ventilation, and ECMO rather than teaching exhaustive operational details of each modality. <!-- emphasis-id:P35-EMPH-06 -->

## Processing status
- Source manifest: `Pulmonary/Other/Production/P35 - Acute Respiratory Failure/lecture-manifest.json`
- Source review: complete; authentic RLS, Lecture Slides, and transcript reconciled
- Organism inventory: no qualifying named organisms
- Last validation: 2026-09-10

## Related
- [[Pulmonary/Other/Study Material/Study Guide/Pulmonary - Running Study Guide|Running Study Guide]]
- [[Pulmonary/Other/Study Material/Topics/Pulmonary - Physiology|Pulmonary - Physiology]] · [[Pulmonary/Other/Study Material/Topics/Pulmonary - Pathology|Pulmonary - Pathology]] · [[Pulmonary/Other/Study Material/Topics/Pulmonary - Diagnostics|Pulmonary - Diagnostics]] · [[Pulmonary/Other/Study Material/Topics/Pulmonary - Clinical|Pulmonary - Clinical]]
- [[How alveolar ventilation determines PaCO2|Alveolar ventilation and PaCO₂]]
- [[How the respiratory equation of motion separates resistive and elastic loads|Equation of motion]]
- [[How positive pressure ventilation changes lung pressures|Positive-pressure ventilation]]
- [[How diffuse alveolar damage produces the phases and outcome of ARDS|DAD and ARDS]]
- [[How controller pump and gas exchanger failure localize acute respiratory failure|Acute respiratory failure localization]]
- [[How physiology pathology and imaging localize restrictive lung disease|Restrictive disease localization]]
- [[Pulmonary - Lecture Index|Pulmonary - Lecture Index]]

> [!tip]- Clinical pattern supplement (External: FA CPR)
> Added from external study material (First Aid Clinical Pattern Recognition), not part of the lecture. Trust the lecture where they differ.
>
> - **ARDS timeline and three phases:** noncardiogenic pulmonary edema (normal PCWP, PaO2/FiO2 <300, bilateral infiltrates) typically develops 6-72 hours after insult (sepsis, pneumonia, aspiration, trauma, pancreatitis) and progresses through exudative (<7-10 d, neutrophil/ROS endothelial leak), proliferative (1-2 wk, type II pneumocyte hyperplasia), and fibrotic (>2 wk) stages. *(FA CPR Pulm p.16-17)*
