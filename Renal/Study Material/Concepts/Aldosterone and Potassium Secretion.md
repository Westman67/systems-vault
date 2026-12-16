---
title: Aldosterone and Potassium Secretion
aliases: [SGK1 NEDD4 ENaC, Aldosterone ENaC potassium]
type: concept
system: Renal
domains: [physiology, clinical]
exam_priority: high
cssclasses:
  - renal-guide
---

# Aldosterone and Potassium Secretion

> [!question] Why does aldosterone increase Na⁺ reabsorption and K⁺ secretion together?
> - **Aldosterone keeps ENaC at the apical membrane**, so Na⁺ uptake creates the lumen-negative drive for K⁺ secretion

## Mechanism

- **Ang II during low perfusion and directly raised extracellular K⁺** stimulate adrenal-cortical aldosterone
- Aldosterone enters late-distal and principal cells, binds the **mineralocorticoid receptor**, and raises **SGK1**
- **SGK1 phosphorylates NEDD4**, which reduces ENaC ubiquitination, so apical ENaC persists
- It also upregulates basolateral Na⁺/K⁺-ATPase, ROMK, and in the course summary NCC
- **ENaC** brings Na⁺ inward, **the pump** moves Na⁺ toward blood and K⁺ into the cell, and **apical ROMK** lets K⁺ enter urine
- Increased flow and BK channels can amplify K⁺ secretion

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    S["<b>Ang II, ↑ K⁺</b>"] --> A["<b>Aldosterone</b>"] --> M["MR → <b>SGK1</b>"] --> N["Phosphorylates <b>NEDD4</b><br/>ENaC persists"] --> E["<b>↑ Na⁺ uptake</b><br/>lumen negative"] --> K["<b>↑ ROMK and BK</b><br/>K⁺ secretion"]
    A --> P["↑ Na⁺/K⁺-ATPase,<br/>ROMK, NCC"]
    classDef start fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class S start
    class A,M,N,P proc
    class E,K out
```

*Schematic · aldosterone to ENaC survival and K⁺ secretion*

![[Renal/Other/Media/Solute Handling/R8 Slide 006 - Aldosterone Mechanism in Principal Cells.webp|620]]

*Lecture Slides Photos, R8 · Aldosterone mechanism in principal cells*

## Primary versus secondary excess

- The mineralocorticoid receptor can also bind cortisol, so **11β-HSD2** converts cortisol to cortisone nearby
    - The Notes teach licorice-associated enzyme inhibition as a mechanism of inappropriate receptor activation
- **Primary hyperaldosteronism** has adrenal excess with suppressed renin and Ang II
- **Secondary hyperaldosteronism** has increased renin and Ang II from reduced renal perfusion

## Distal delivery and cases

- Aldosterone must be read **alongside distal Na⁺ and flow**
    - ENaC uptake creates a lumen-negative voltage for ROMK, and faster flow prevents luminal K⁺ buildup and opens BK
    - Severe volume depletion may raise aldosterone while angiotensin II increases proximal salt reclamation and limits distal delivery, the lecturer's **aldosterone paradox**
- **Case discriminator**
    - BP 178/102, K⁺ 2.9, urinary K⁺ 46 mEq/day, aldosterone 35 ng/dL, and renin 0.28 ng/mL/h point to **primary aldosterone excess with renal K⁺ wasting**
    - Renovascular secondary aldosteronism would raise renin and aldosterone
    - **Liddle syndrome's constitutive ENaC activity would suppress both**
    - Gitelman syndrome can waste K⁺ but usually does not produce this hypertension
- The three K⁺-secretion drivers are the **luminal K⁺ gradient and flow**, the **lumen-negative voltage from ENaC Na⁺ uptake**, and **aldosterone-dependent Na⁺ permeability**

## Retrieval prompts

- What does SGK1 phosphorylation of NEDD4 do to ENaC survival
- Why do raised ECF K⁺ and raised tubular flow increase renal K⁺ loss
- Which renin and Ang II pattern separates primary from secondary aldosterone excess

*Further reading:* [[Renal/Lecture/R8 - ADH and Aldosterone (Physiology)/R8 - Detailed Notes|R8]] (RLS pp. 6, 16 · Notes pp. 4, 9 · transcript Parts 2 and 4) · [[Renal/Lecture/R32 - Serum Potassium Regulation (Pathophysiology)/R32 - Detailed Notes.md|R32]] (RLS pp. 17–22 · transcript pp. 6–7, 14) · [[Renal/Lecture/R39 - Renal Mystery Illness Questions for Discussion/R39 - Detailed Notes.md|R39]] (RLS pp. 6–8, 23–25 · Lecture Slides pp. 6, 11–16 · transcript pp. 7–12) · [[Renal/Study Material/Topics/Physiology|Physiology]] · [[Renal/Study Material/Concepts/Distal Na Delivery and Hypokalemic Alkalosis|Distal Na Delivery and Hypokalemic Alkalosis]]
