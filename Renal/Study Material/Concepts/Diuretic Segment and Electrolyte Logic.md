---
title: Diuretic Segment and Electrolyte Logic
aliases:
  - diuretic transporter map
type: concept
system: Renal
domains:
  - pharmacology
  - physiology
exam_priority: high
cssclasses:
  - renal-guide
---

# Diuretic Segment and Electrolyte Logic

> [!question] What must be known to predict a diuretic's electrolyte pattern?
> - **Locate the target**, identify which solute normally moves there, then follow the change in downstream delivery and lumen voltage
> - **A urinary arrow is not a plasma arrow**

![[Renal/Other/Media/Study Guide Diagrams/Renal - Diuretic Sites of Action.excalidraw.svg|760]]

*Schematic · primary nephron site of each diuretic class*

| Segment | Blockade | Mechanistic consequence |
|---|---|---|
| **Proximal** | CA inhibition | HCO₃⁻ reclamation falls, causing **bicarbonaturia and hyperchloremic acidosis**<br>Downstream compensation limits Na⁺ loss |
| **Proximal, water permeable** | Mannitol | Unreabsorbed luminal osmoles retain water<br>Filtration is required |
| **TAL** | NKCC2 inhibition | ROMK-supported lumen-positive voltage falls, so **paracellular Ca²⁺ and Mg²⁺ reabsorption falls**<br>Medullary and cortical effects disrupt concentration and dilution |
| **DCT** | NCC inhibition | NaCl uptake falls<br>Lower intracellular Na⁺ favors Na⁺/Ca²⁺ exchange and **calcium reabsorption**<br>Dilution falls but concentrating ability remains |
| **Collecting duct** | ENaC or MR inhibition | Less electrogenic Na⁺ uptake makes the lumen less negative and **decreases K⁺ and H⁺ secretion**<br>Direct ENaC block differs from MR-gene regulation |
| **Collecting duct water** | V2 antagonism | Less cAMP and AQP2 insertion lowers water reabsorption without duplicating salt blockade |

```tikz
\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth, x=1.2cm, y=1cm]
\draw[->, thick] (0,0) -- (0,5.2);
\draw[->, thick] (0,0) -- (6.4,0);
\foreach \xa/\xb in {0/0, 1/5, 2/10, 3/15, 4/20, 5/25}{
  \draw (\xa,0) -- (\xa,-0.1) node[below] {\xb};
}
\node[anchor=north] at (3,-0.75) {Maximum \% of filtered Na$^+$ excreted};
\fill[red!65!black]  (0,4.3) rectangle (5.0,4.9);
\fill[orange!80!black] (0,3.5) rectangle (4.0,4.1);
\fill[blue!60!black] (0,2.7) rectangle (1.6,3.3);
\fill[teal!70!black] (0,1.9) rectangle (1.0,2.5);
\fill[gray!70] (0,1.1) rectangle (0.6,1.7);
\fill[gray!70] (0,0.3) rectangle (0.6,0.9);
\node[left] at (0,4.6) {Loop};
\node[left] at (0,3.8) {Osmotic};
\node[left] at (0,3.0) {Thiazide};
\node[left] at (0,2.2) {CA inhibitor};
\node[left] at (0,1.4) {K$^+$-sparing};
\node[left] at (0,0.6) {K$^+$-sparing};
\node[right] at (5.0,4.6) {25};
\node[right] at (4.0,3.8) {20};
\node[right] at (1.6,3.0) {8};
\node[right] at (1.0,2.2) {5};
\node[right] at (0.6,1.4) {3};
\node[right] at (0.6,0.6) {3};
\end{tikzpicture}
\end{document}
```

*Schematic · course comparison of maximum Na⁺ excretion, approximately 5% CA inhibitor, 20% osmotic, 25% loop, 8% thiazide, and 3% K⁺-sparing (teaching comparisons, not fixed responses)*

- The sequence explains why **loop and thiazide therapy may promote hypokalemic alkalosis**, whereas **ENaC and MR blockade can produce hyperkalemia and acidosis**
- Pairing diuretics at successive segments can overcome distal compensation while increasing electrolyte hazards

## Retrieval prompts

- Why does a loop increase urinary calcium while a thiazide decreases it
- Why can a loop impair both dilution and concentration while a thiazide impairs only dilution
- Why is amiloride useful in Liddle syndrome when spironolactone is not

*Further reading:* [[Renal/Lecture/R16 - Diuretics I (Pharmacology)/R16 - Detailed Notes.md|R16]] (RLS pp. 5–25 · Pre Lecture p. 3) · [[Renal/Lecture/R17 - Diuretics II (Pharmacology)/R17 - Detailed Notes.md|R17]] (RLS pp. 7–24) · [[Renal/Study Material/Topics/Pharmacology|Pharmacology]] · [[Renal/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]
