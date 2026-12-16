---
title: Distal Na Delivery and Hypokalemic Alkalosis
aliases:
  - ENaC potassium wasting
  - Bartter Gitelman Liddle mechanism
type: concept
system: Renal
domains:
  - renal physiology
  - acid-base
  - pharmacology
exam_priority: high
cssclasses:
  - renal-guide
---

# Distal Na Delivery and Hypokalemic Alkalosis

> [!question] Why can different transporter defects and diuretics converge on low K⁺ and high HCO₃⁻?
> - **More NaCl, water, and flow reach the late distal nephron**, which drives ENaC-supported K⁺ and H⁺ loss

## Pathway

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["<b>Loop / Bartter</b><br/>NKCC loss"] --> D["↑ distal NaCl and H₂O delivery<br/>↑ tubular flow"]
    B["<b>Thiazide / Gitelman</b><br/>NCC loss"] --> D
    C["<b>Liddle</b><br/>excess ENaC activity"] --> E
    D --> E["↑ ENaC-supported Na⁺ uptake<br/>lumen-negative voltage"]
    E --> F["Flow-dependent ROMK and BK<br/>K⁺ secretion"]
    E --> G["α-Intercalated H⁺ secretion<br/>K⁺ salvage, HCO₃⁻ returned"]
    F --> H["<b>Hypokalemic metabolic alkalosis</b>"]
    G --> H
    X["<b>Amiloride</b> blocks ENaC directly<br/><b>Spironolactone</b> lowers aldosterone drive"] -.-> E
    classDef src fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    classDef drug fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    class A,B,C src
    class D,E,F,G proc
    class H out
    class X drug
```

*Schematic · three entry points converge on ENaC-supported K⁺ secretion*

- **Bartter-type TAL dysfunction or loop inhibition**, and **Gitelman-type NCC dysfunction or thiazide inhibition**, leave more NaCl and water for the late distal nephron
- Higher flow stimulates ENaC, which supports more Na⁺ uptake and basolateral Na⁺/K⁺-ATPase activity
    - More intracellular K⁺ then exits principal cells through BK and ROMK
    - The lecturer also allows direct flow stimulation of BK
- **Liddle syndrome starts differently**
    - ENaC is intrinsically overactive and causes Na⁺ retention, volume and BP increase, and a similar K⁺-secretory consequence

## Alkalosis and the lumen

- **α-Intercalated H⁺/K⁺-ATPase tries to recover K⁺ but secretes H⁺**
    - Carbonic anhydrase yields more H⁺ and HCO₃⁻, with bicarbonate returned to blood
    - If K⁺ reclamation is insufficient hypokalemia remains, and H⁺ loss with HCO₃⁻ return favors alkalosis
- Increased luminal Cl⁻ and ENaC-driven removal of luminal positive Na⁺ make the lumen more negative, which increases K⁺ and H⁺ secretion
    - This is the course's simplified electrical model
- **Amiloride blocks ENaC directly, and spironolactone acts upstream through aldosterone antagonism**, as clarified by the annotated slides

![[Renal/Other/Media/Solute Handling/R7 Slide 019 - Diuretic Effects on Potassium and Acid Base Balance.webp|700]]

*Lecture Slides Photos, R7 · Why loops, thiazides, and the Bartter, Gitelman, and Liddle syndromes cause hypokalemia and metabolic alkalosis*

## Retrieval prompts

- Which defect starts with salt loss, and which starts with ENaC gain
- How does α-intercalated K⁺ rescue contribute to alkalosis
- Why does direct ENaC block spare K⁺

*Further reading:* [[Renal/Lecture/R7 - Countercurrent Mechanism, Distal Tubule & Collecting Duct (Physiology)/R7 - Detailed Notes|R7]] (RLS pp. 12, 14, 16, 19 · Notes pp. 12–14 · Lecture Slides pp. 13–14 · transcript Part 3) · [[Renal/Study Material/Topics/Physiology|Physiology]] · [[Renal/Study Material/Topics/Pharmacology|Pharmacology]]
