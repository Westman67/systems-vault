---
title: Vasoactive Control of Renal Filtration
aliases:
  - renal vasoactive factors
  - angiotensin II versus ANP
  - NSAID renal hemodynamics
type: concept
system: Renal
domains:
  - physiology
  - pharmacology
  - clinical reasoning
exam_priority: high
cssclasses:
  - renal-guide
---

# Vasoactive Control of Renal Filtration

> [!question] Why can two vasoconstrictors have opposite GFR effects, and why can AngII and ANP both favor GFR
> - **The site and severity of resistance matter**
> - Mild efferent-predominant AngII maintains GFR, whereas strong afferent constriction lowers it

## Rapid answer

- **Mild efferent-predominant AngII** constriction can lower RPF slightly but raise Pgc and maintain GFR when volume or pressure falls
- **Strong preglomerular or afferent constriction** from severe SNS, catecholamines, or endothelin lowers RPF, Pgc, and GFR
- **Afferent NO and PGE₂/PGI₂** buffer basal constrictors but can be overcome during severe injury or volume loss
- Very severe efferent constriction can also raise glomerular oncotic pressure enough to limit GFR

| Context | Arteriolar and tubular teaching |
|---|---|
| **Low pressure, AngII** | Efferent constriction supports Pgc and GFR, while direct Na⁺ transport effects and aldosterone increase reabsorption to conserve volume |
| **High volume, ANP** | Atrial stretch increases ANP, and afferent dilation plus efferent constriction favors GFR while distal Na⁺ reabsorption and renin and aldosterone fall, supporting excretion<br>ANP blunts high-pressure TGF rather than abolishing it |
| **NSAID exposure** | **COX inhibition removes afferent-protective PGE₂/PGI₂**, allowing unbalanced constriction and possible RPF and GFR decline, especially in susceptible settings |

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["<b>Severe SNS, catecholamines,<br/>endothelin</b>"] --> AC["Strong afferent constriction"] --> AO["<b>↓ RPF, Pgc, GFR</b>"]
    B["<b>Mild AngII</b>"] --> EC["Efferent constriction"] --> EO["↓ RPF slightly<br/><b>↑ Pgc, GFR maintained</b>"]
    C["<b>NSAID</b><br/>↓ PGE₂ / PGI₂"] --> CC["Unopposed afferent<br/>constriction"] --> AO
    classDef drug fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class A,B,C drug
    class AC,EC,CC proc
    class AO,EO out
```

*Schematic · site of constriction determines the GFR effect*

## Receptors and sources

- **TGF adenosine acting at A1 constricts afferent arterioles**, and A2 dilation elsewhere is a different receptor setting
- **nNOS-derived NO** participates in low-NaCl TGF, while **eNOS-derived NO** supplies broader vascular counterbalance
- **Endothelin** is associated with injury and contrast in the course, not a dominant normal basal controller
- These are source-taught mechanisms, not medication decisions for a patient

## Retrieval prompts

- Why can lower RPF coincide with initially higher GFR after mild efferent constriction
- Which volume state releases ANP, and how does its Na⁺ handling differ from AngII
- Why can NSAID inhibition of prostaglandins lower GFR

*Further reading:* [[Renal/Lecture/R5 - Autoregulation & Renal Hemodynamics (Physiology)/R5 - Detailed Notes|R5]] (RLS pp. 17–29 · Notes pp. 9–12 · transcript Part 3 pp. 1–6) · [[Renal/Study Material/Topics/Physiology|Physiology]] · [[Renal/Study Material/Topics/Pharmacology|Pharmacology]] · [[Renal/Study Material/Integration/Volume Contraction and Glomerular Filtration|Volume Contraction and Glomerular Filtration]]
