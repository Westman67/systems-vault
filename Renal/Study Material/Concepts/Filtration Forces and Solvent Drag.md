---
title: Filtration Forces and Solvent Drag
aliases:
  - SNGFR
  - net filtration force
  - reflection coefficient
type: concept
system: Renal
domains:
  - physiology
  - biophysics
exam_priority: high
cssclasses:
  - renal-guide
---

# Filtration Forces and Solvent Drag

> [!question] How do fluid pressure and barrier selectivity jointly determine what enters Bowman's space?
> - **Fluid flow follows the net of three pressures**, and **solute flux also depends on the reflection coefficient**

## Fluid filtration

$$
\mathrm{SNGFR}=K_f\,(P_{gc}-P_T-\pi_{gc})
$$

- **Pgc pushes out** and **PT and πgc oppose**
- The RLS example gives 60 − 18 − 32 = **10 mmHg** net outward force
- Little protein normally reaches the tubule, so tubular oncotic pressure is omitted
- **Kf summarizes the available filtration surface and fluid permeability**, not a solute's reflection coefficient

## Solvent drag

$$
J_s=\mathrm{SNGFR}\times C\times(1-\sigma)
$$

- C is the log-mean concentration and σ is the solute–membrane reflection coefficient
- At **σ ≈ 0** a small solute crosses nearly as freely as water
- At **σ ≈ 1** solvent drag approaches zero
- Higher molecular radius and more negative charge reduce passage through the size- and charge-selective barrier
    - A small negative molecule may still filter
- The Notes relate effective osmotic pressure to σ, but σ is not identical to a direct permeability measurement

## Worked example along the capillary

- The supplemental example gives **afferent net force 20 mmHg and efferent 7 mmHg**
- **Oncotic pressure rises toward the efferent end** as water filters and plasma proteins remain

```tikz
\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\normalsize, scale=1.3, transform shape, >=Stealth, x=1cm, y=0.12cm]
\draw[->, thick] (0,0) -- (0,48) node[above] {mmHg};
\draw[->, thick] (0,0) -- (7.5,0) node[below left] {Afferent to efferent end};
\draw[dashed, thick, blue!70!black] (0,40) -- (7,40);
\node[blue!70!black, anchor=west] at (7.05,40) {Pgc $-$ PT};
\draw[very thick, red!70!black] (0,20) .. controls (3,22) and (5,27) .. (7,33);
\node[red!70!black, anchor=west] at (7.05,33) {$\pi_{gc}$};
\draw[<->, thick] (0.4,20) -- (0.4,40);
\node[anchor=west] at (0.5,30) {20};
\draw[<->, thick] (6.6,33) -- (6.6,40);
\node[anchor=east] at (6.5,36.5) {7};
\end{tikzpicture}
\end{document}
```

*Schematic · net outward force falls from 20 to 7 mmHg as πgc rises along the capillary (Pgc 60, PT 20)*

## Retrieval prompts

- What changes when a ureteral obstruction raises PT
- Why can lowering albumin raise filtration in a fixed-pressure exercise
- How can a high σ reduce solute passage even with outward water flow

*Further reading:* [[Renal/Lecture/R3 - Filtration & GFR (Physiology)/R3 - Detailed Notes|R3]] (RLS pp. 9–11 · Notes pp. 3, 5–8) · [[Renal/Study Material/Concepts/Glomerular Filtration Selectivity|Glomerular Filtration Selectivity]] · [[Renal/Study Material/Topics/Physiology|Physiology]] · [[Renal/Study Material/Topics/Clinical|Clinical]]
