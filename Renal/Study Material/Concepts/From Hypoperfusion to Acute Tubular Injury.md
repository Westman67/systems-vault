---
title: From Hypoperfusion to Acute Tubular Injury
aliases:
  - prerenal to intrinsic AKI transition
  - ischemic acute tubular necrosis
type: concept
system: Renal
domains:
  - physiology
  - pathology
  - diagnostics
  - clinical
exam_priority: high
cssclasses:
  - renal-guide
---

# From Hypoperfusion to Acute Tubular Injury

> [!question] Central question
> - How can one patient have initial prerenal physiology and later intrinsic tubular injury
> - **The course is not a forced choice between prerenal and intrinsic** throughout the whole hospital stay

## Pathway

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    P["<b>Perfusion stress</b><br/>CHF ↓ forward flow<br/>sepsis ↓ SVR<br/>diuretic, ACE inhibitor, NSAID"] --> T["<b>Tubular injury</b><br/>reabsorption fails<br/>↑ urine Na⁺ and FENa"]
    T --> S["<b>Casts and debris</b><br/>↑ intratubular pressure<br/>↓ GFR"]
    S --> R["<b>Recovery</b><br/>GFR returns before<br/>reabsorption<br/>→ large diuresis"]
    classDef start fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class P start
    class T,S proc
    class R out
```

*Schematic · stages from hypoperfusion to ATN and recovery*

## Stages and clues

| Stage | Expected clue | Case application |
|---|---|---|
| **Perfusion stress** | CHF reduces forward flow, sepsis lowers systemic vascular resistance, and diuretic, ACE inhibitor, and NSAID exposures alter renal hemodynamics | Severe hypotension partially improves after saline, but creatinine has already risen sharply |
| **Tubular injury** | Reabsorption fails, so **urine Na and FENa rise while urine osmolality and urine/plasma creatinine fall** | Na 50 mEq/L, FENa 3%, osmolality 300 mOsm/L, urine/plasma creatinine 11 |
| **Sediment and filtration** | Dead tubular-cell material enters proteinaceous casts and obstructs the lumen, raising pressure that opposes filtration | **Muddy-brown casts** plus severe oliguria support ATN, and absent urinary eosinophils make AIN less convincing but not impossible |
| **Recovery** | GFR can improve before tubular reabsorptive capacity returns | Diuresis persists after furosemide stops, and losses must be monitored to avoid renewed hypoperfusion |

- Low effective renal perfusion from CHF and septic vasodilation can reduce filtration while the tubules initially conserve sodium and water
- Severe or sustained hypoperfusion injures tubule cells
- The thresholds are context-dependent course heuristics
- Specific gravity 1.030 is described as concentrated, yet measured urine osmolality is 300 mOsm/L, which is why the **whole pattern** is interpreted
- **Ischemic septic shock is the lecturer's leading ATN cause**, and contrast and gentamicin are possible contributors rather than separately proved etiologies

## Retrieval prompts

- Why does heart failure provoke sodium retention despite edema
- Which urine and sediment findings point from initial hypoperfusion toward tubular damage
- Why can urine output overshoot during ATN recovery

*Further reading:* [[Renal/Lecture/R38 - Nephrology Clinical Case Discussion/R38 - Detailed Notes.md|R38 case]] (RLS pp. 8, 11, 17–20, 24–27 · Lecture Slides pp. 18–19, 24) · [[Renal/Study Material/Topics/Diagnostics.md|Diagnostics]] · [[Renal/Study Material/Topics/Pathology.md|Pathology]] · [[Renal/Study Material/Study Guide/Renal - Running Study Guide.md|Running Study Guide]] · [[Renal/Study Material/Concepts/Fluid Compartment and EABV Reasoning.md|EABV Reasoning]]
