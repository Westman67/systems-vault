---
title: Renal Calcium and Magnesium Transport
aliases:
  - CaSR NKCC2 ROMK TRPV5 TRPM6
type: concept
system: Renal
domains:
  - Physiology
  - Pharmacology
exam_priority: high
cssclasses:
  - renal-guide
---

# Renal Calcium and Magnesium Transport

> [!question] Why can the same diuretic increase urinary calcium and magnesium, while another conserves calcium but wastes magnesium?
> - **A loop removes the lumen-positive voltage**, so both ions are lost
> - **Chronic thiazide physiology conserves calcium but wastes magnesium**

## Mechanism map

| Nephron site | Calcium | Magnesium |
|---|---|---|
| **Proximal tubule** | Bulk, mostly passive and paracellular, about 65% in the prep source | A minority, about 15–25% of the filterable load |
| **TAL** | About 25%, **voltage-driven paracellular** | **Dominant, about 70%**, voltage-driven paracellular |
| **Late DCT and CNT** | **TRPV5/TRPV6** with PTH and vitamin D regulation | **TRPM6** with EGF-pathway regulation, approximately 5–10% |

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    N["<b>TAL NKCC2 + ROMK</b>"] --> V["Lumen-positive voltage"] --> P["Paracellular Ca²⁺ and Mg²⁺<br/>uptake (claudin-linked)"]
    L["<b>Loop diuretic</b>"] -.-> V
    L --> U["<b>↑ urinary Ca²⁺ and Mg²⁺</b>"]
    T["<b>Chronic thiazide</b>"] --> C["↑ Ca²⁺ recovery<br/><b>↓ urine Ca²⁺</b>"]
    T --> M["↓ TRPM6<br/><b>Mg²⁺ wasting</b>"]
    classDef drug fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class L,T drug
    class N,V,P proc
    class U,C,M out
```

*Schematic · loop versus thiazide effects on divalent cations*

- **High Ca²⁺ or Mg²⁺ activates CaSR and suppresses TAL uptake**
- **Inactivating CaSR is the lecture's FHH explanation**, whereas **activating CaSR causes a Bartter-like loss pattern**
- **Severe Mg depletion impairs PTH and releases distal ROMK potassium secretion**, which explains refractory low Ca and K
- The pre-lecture handout distinguishes TAL ROMK impairment from distal ROMK-driven K loss, so these are not one undifferentiated channel effect

## Retrieval prompts

- Which segment explains loop-associated calciuria and magnesuria
- Why can a thiazide yield low urine calcium but low serum magnesium
- Why may potassium replacement fail until magnesium is restored

*Further reading:* [[Renal/Lecture/R26 - Serum Calcium & Magnesium Regulation (Pathophysiology)/R26 - Detailed Notes.md|R26]] (RLS pp. 9–14, 27–38, 46 · transcript pp. 6–8, 15–17 · pre-lecture pp. 3–6) · [[Renal/Study Material/Topics/Physiology|Physiology]] · [[Renal/Study Material/Topics/Pharmacology|Pharmacology]] · [[Renal/Study Material/Study Guide/Renal - Running Study Guide|Renal Running Study Guide]]
