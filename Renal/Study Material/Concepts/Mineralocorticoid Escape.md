---
title: Mineralocorticoid Escape
aliases: [aldosterone escape, escape from aldosterone]
type: concept
system: Renal
domains: [physiology, clinical]
exam_priority: high
cssclasses:
  - renal-guide
---

# Mineralocorticoid Escape

> [!question] Why can primary aldosterone excess cause hypertension without endless sodium accumulation or marked edema?
> - **ECF expansion triggers natriuretic responses** that return urinary Na⁺ toward intake at a somewhat higher ECF volume and BP
> - **Escape from progressive Na⁺ retention is not disappearance of aldosterone excess** or of its K⁺ and H⁺ effects

## Sequence

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["<b>Aldosterone excess</b><br/>↑ collecting-duct Na⁺ uptake<br/>↓ urine Na⁺"] --> E["<b>ECF expansion</b>"]
    E --> P["↑ peritubular hydrostatic pressure<br/>↓ peritubular oncotic pressure"]
    E --> N["↑ ANP"]
    E --> S["↓ basal renal<br/>sympathetic activity"]
    E --> R["<b>↓ renin</b>"]
    P --> X["<b>↓ proximal Na⁺ reabsorption</b>"]
    N --> X
    S --> X
    X --> B["<b>Na⁺ balance restored</b><br/>hypertension, hypokalemia persist"]
    classDef start fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class A start
    class E,P,N,S,R proc
    class X,B out
```

*Schematic · mineralocorticoid escape*

| Response | Effect on Na⁺ excretion |
|---|---|
| **Higher peritubular hydrostatic pressure and diluted peritubular proteins** | Both decrease proximal tubular Na⁺ reabsorption |
| **Increased atrial natriuretic peptide** | Models afferent dilation and efferent constriction with more GFR and filtered Na⁺, plus possible direct collecting-duct inhibition |
| **Lower basal renal sympathetic activity** | Less proximal Na⁺ reabsorption |

- Aldosterone initially increases collecting-duct Na⁺ uptake, lowers urine Na⁺, and expands ECF
- The same case has **suppressed renin** because the expanded volume feeds back on RAAS
- Escape explains why the patient lacks major peripheral or pulmonary edema
    - It does not establish normal effective volume or normal pressure
- For the contrast with low effective arterial volume, see [[Renal/Study Material/Concepts/Fluid Compartment and EABV Reasoning.md|EABV Reasoning]]

## Retrieval prompts

- What happens first to urine Na⁺ and ECF, and what happens after escape
- Which proximal-tubule Starling forces change with volume expansion
- Why can hypokalemia persist after Na⁺ balance is re-established

*Further reading:* [[Renal/Lecture/R39 - Renal Mystery Illness Questions for Discussion/R39 - Detailed Notes.md|R39]] (RLS pp. 33–37 · Lecture Slides pp. 21–22 · transcript pp. 14–15) · [[Renal/Study Material/Concepts/Aldosterone and Potassium Secretion.md|Aldosterone and Potassium Secretion]] · [[Renal/Study Material/Topics/Physiology.md|Physiology]] · [[Renal/Study Material/Study Guide/Renal - Running Study Guide.md|Running Study Guide]]
