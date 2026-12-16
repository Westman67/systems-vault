---
title: Glomerular Filtration Selectivity
aliases: ["Size and Charge Selectivity", "Glomerular Filtration Barrier"]
type: concept
system: Renal
domains: ["Anatomy", "Physiology"]
exam_priority: lecturer-emphasized
cssclasses:
  - renal-guide
---

# Glomerular Filtration Selectivity

> [!question] Central question
> - How do structure, size, and charge determine the filterability shown in R1
> - **Size and charge act together**, and the lecturer explicitly emphasizes this graph relationship

## Rapid answer

- The barrier is **negatively charged and size selective**
    - Fenestrated endothelium, fused basement membrane, and podocyte slit diaphragms form it
- **Increasing molecular size reduces passage**
- At a matched size **positive > neutral > negative** filterability
- **Small negative molecules can nevertheless pass**

```tikz
\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth, x=1cm, y=1cm]
\draw[->, thick] (0,0) -- (7.4,0) node[below left] {Molecular size (effective radius)};
\draw[->, thick] (0,0) -- (0,4.4) node[above, align=center] {Relative filterability};
\node[left] at (0,3.6) {1};
\node[left] at (0,0) {0};
\draw[dashed, gray] (0,3.6) -- (7,3.6);
\draw[very thick, blue!70!black]  (0.2,3.55) .. controls (4.2,3.5) and (5.6,2.6) .. (7.0,0.9);
\draw[very thick, black!70]       (0.2,3.5)  .. controls (3.4,3.4) and (4.6,1.9) .. (6.2,0.25);
\draw[very thick, red!70!black]    (0.2,3.4)  .. controls (2.2,3.1) and (3.2,1.5) .. (4.6,0.2);
\node[blue!70!black, anchor=west] at (7.0,0.9) {Cationic};
\node[black!70, anchor=west, yshift=-2pt] at (6.2,0.4) {Neutral};
\node[red!70!black, anchor=east] at (3.0,1.2) {Anionic};
\end{tikzpicture}
\end{document}
```

*Schematic · filterability falls with size and is ordered cationic > neutral > anionic at a matched size*

## Mechanism and graph reading

- Start on the blood side and cross the **endothelial fenestra, basement membrane, and slit diaphragm between interdigitating podocyte pedicels**
- The basement membrane is contributed by both endothelium and podocytes
- **Mesangial cells** provide support, contractile properties, and debris clearance rather than forming an additional filtering layer
- **Negative charge** comes from endothelial glycosaminoglycans, basement-membrane heparan sulfate proteoglycans, and slit-associated sialic acid
- The dimensions taught for fenestrae, basement-membrane pores, and slits refer to different structures
- Read the graph **horizontally for molecular diameter and vertically for relative filterability**
    - A size-controlled comparison isolates the charge effect
    - Following one curve across the x axis isolates the size effect
    - A positive molecule can still be too large to filter readily
    - A negative molecule is not automatically excluded at every size
- The lecturer's cue does not establish that every listed molecular constituent or dimensional value was separately declared testable

![[Renal/Other/Media/Solute Handling/R1.1 Slide 007 - Glomerular Filtration Barrier Layers.webp|620]]

*Lecture Slides Photos, R1 · Glomerular filtration barrier layers*

![[Renal/Other/Media/Solute Handling/R1.1 Slide 008 - Glomerular Filtration Barrier Size and Charge Selectivity.webp|620]]

*Lecture Slides Photos, R1 · Size and charge selectivity of the glomerular filtration barrier*

## Retrieval prompts

- Trace the barrier from capillary lumen to urinary space
- Compare equally sized positive, neutral, and negative molecules
- Explain why a small negative molecule does not violate the size-and-charge model

*Further reading:* [[Renal/Lecture/R1 - Kidney Structure, Renal Histology and Osmolarity/R1 - Detailed Notes|R1 detailed notes]] (S2 pp. 2–3 · S5 p. 6 · S6 pp. 7–9 · S8 pp. 9–10) · [[Renal/Lecture/R3 - Filtration & GFR (Physiology)/R3 - Detailed Notes|R3 applies this barrier to solvent drag and σ]] · [[Renal/Study Material/Topics/Physiology|Physiology]] · [[Renal/Study Material/Topics/Diagnostics|Diagnostics]] · [[Renal/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]
