---
title: Tubuloglomerular Feedback and the JGA
aliases:
  - TGF
  - macula densa feedback
  - juxtaglomerular apparatus
type: concept
system: Renal
domains:
  - physiology
  - histology
exam_priority: high
cssclasses:
  - renal-guide
---

# Tubuloglomerular Feedback and the JGA

> [!question] How does a nephron use distal NaCl delivery to defend its own GFR
> - **The macula densa senses luminal NaCl and coordinates arteriolar tone** to stabilize downstream delivery
> - **The myogenic response does not directly sense GFR**

## Autoregulation

- Across the lecture's roughly **80–180 mmHg MAP** range, RPF and GFR remain relatively stable
- The afferent **myogenic** response constricts to pressure-induced stretch and dilates when pressure falls
- The **macula densa** at the end of the thick ascending limb and early distal segment senses luminal NaCl through the taught Na⁺–2Cl⁻–K⁺ transporter
- Severe hypotension or generalized SNS constriction can overwhelm the feedback

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    L["<b>Low NaCl</b> at macula densa"] --> LA["Afferent dilation<br/>nNOS → NO, COX-2 → PGE₂/PGI₂<br/>myogenic relaxation"]
    L --> LE["Mild efferent constriction<br/>JG renin → AngII"]
    LA --> LO["<b>↑ Pgc and GFR</b>"]
    LE --> LO
    H["<b>High NaCl</b>"] --> HA["Afferent constriction<br/>ATP → adenosine → A1"]
    H --> HE["↓ renin and AngII<br/>efferent dilation"]
    HA --> HO["<b>↓ Pgc and GFR</b>"]
    HE --> HO
    classDef start fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class L,H start
    class LA,LE,HA,HE proc
    class LO,HO out
```

*Schematic · tubuloglomerular feedback*

| NaCl at macula densa | Afferent response | Efferent response | Intended GFR correction |
|---|---|---|---|
| **Low** | nNOS-derived NO and COX-2-derived PGE₂/PGI₂ dilate, and low-pressure myogenic tone also relaxes | JG renin → AngII mildly constricts | Raise Pgc and GFR |
| **High** | ATP → adenosine activates A1 and constricts, and high-pressure myogenic tone also constricts | Less renin and AngII permits dilation | Lower Pgc and GFR |

## The JGA

- The **JGA** comprises NaCl-sensing **macula-densa epithelium**, renin-releasing **modified-smooth-muscle JG cells**, and **extraglomerular mesangial cells**
- The transcript suggests a signaling relay role for the extraglomerular mesangial cells, and the Notes say their exact role is still studied
- **Macula densa cells do not themselves secrete renin**
- Afferent NO and prostaglandins counter AngII's local constrictor effect, leaving the efferent side relatively responsive

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R5 - Guide photo 11.webp|640]]

*Lecture Slides Photos, R5 · Juxtaglomerular apparatus cells and their anatomic positions*

## Retrieval prompts

- Which JGA cell detects NaCl, and which releases renin
- What happens to each arteriole when macula-densa NaCl falls
- Why is the low-pressure efferent response only mild

*Further reading:* [[Renal/Lecture/R5 - Autoregulation & Renal Hemodynamics (Physiology)/R5 - Detailed Notes|R5]] (RLS pp. 6–13, 38–39 · Notes pp. 3–7 · transcript Part 2 pp. 3–6) · [[Renal/Study Material/Topics/Physiology|Physiology]] · [[Renal/Study Material/Concepts/Arteriolar Resistance and Filtration Fraction|Arteriolar Resistance and Filtration Fraction]]
