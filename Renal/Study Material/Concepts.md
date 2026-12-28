---
title: Concepts
type: completed-concept
system: Renal
layer: Concepts
status: complete
source: Renal/Study Material/Concepts/
cssclasses:
  - study-guide
aliases:
  - "Renal Concepts - Completed"
---

# Concepts

*Each concept answers one reusable question. The notes below are combined by the question they answer, and every individual note remains linked as the source layer. Use the [[Renal/Other/Study Material/Concepts/Renal Concept Index|Concept Index]] for navigation and the [[Renal/Other/Study Material/Concepts/Nephron Solute Handling Map|Nephron Solute Handling Map]] for the segment-by-segment solute atlas.*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    F["<b>1. Filtration</b><br/>flow, clearance"] --> T["<b>2. Tubular transport</b><br/>concentration, hormones"] --> L["<b>3. Fluids, acid–base</b><br/>bladder"] --> P["<b>4. Presentations</b><br/>diagnostics, stones"]
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class F,T,L,P a
```

*Schematic · the four concept domains in the order they build on each other*

## Nephron map in brief

![[Renal/Other/Media/Study Guide Diagrams/Renal - Nephron Segments and Transport.excalidraw.svg|760]]

*Schematic · nephron segments and the transport each performs*

| Site | Dominant course-taught work | Key method or regulator | Example disruption |
|---|---|---|---|
| Glomerulus | Filters water and small solutes<br>usually retains large proteins and cells | Hydrostatic/oncotic forces, filtration coefficient, barrier selectivity | Glomerular injury can add protein/RBCs to filtrate or lower GFR. R1.1 RLS pp. 7–8<br>R3 RLS pp. 9–12, 25 |
| Proximal tubule | Bulk Na⁺/water/Cl⁻/HCO₃⁻/K⁺/Ca²⁺ uptake<br>nearly complete normal glucose and amino-acid recovery<br>organic-ion secretion | Basolateral Na⁺/K⁺-ATPase powers NHE3, cotransport, paracellular solvent drag and AQP1<br>CA recycles bicarbonate | Fanconi/proximal RTA, SGLT blockade, CA inhibition, osmotic diuresis. R6 RLS pp. 21–28<br>R12 RLS pp. 54–62<br>R16 RLS pp. 7–19 |
| Thin descending limb | Water exit into hyperosmotic medulla | AQP1<br>countercurrent gradient | Less medullary gradient or an unreabsorbed luminal osmole limits water recovery. R7 RLS pp. 6, 11<br>R16 RLS pp. 17–19 |
| Thick ascending limb and macula densa | Reabsorbs NaCl without water<br>recycles K⁺<br>lumen-positive voltage supports paracellular Ca²⁺/Mg²⁺<br>senses NaCl delivery | Apical NKCC2 and ROMK, basolateral Na⁺/K⁺-ATPase, claudin-containing tight junctions | Bartter physiology, loop diuretics, activating CaSR<br>weaker concentration/dilution. R7 RLS pp. 11–12<br>R26 RLS pp. 9, 26–27 |
| Distal convoluted tubule | Reabsorbs NaCl without matching water<br>active Ca²⁺ and Mg²⁺ fine-tuning | NCC<br>late-DCT TRPV5 and TRPM6<br>PTH/other course-listed modulators | Gitelman/thiazide pattern, renal Mg loss. R7 RLS pp. 13–14<br>R17 RLS pp. 7–12<br>R26 RLS pp. 10–12, 28–29 |
| Late distal/collecting system | Na⁺ uptake and K⁺ secretion by principal cells<br>regulated water and inner-medullary urea uptake<br>acid/base work by intercalated cells | ENaC, ROMK/BK, aldosterone<br>V2–cAMP–AQP2 and UT-A1/3<br>α-cell H⁺ pumps and β-cell HCO₃⁻ secretion | Liddle, aldosterone excess/deficiency, central/nephrogenic DI, acidification defects. R7 RLS pp. 15–16<br>R8 RLS pp. 6, 9, 35–36<br>R9 RLS pp. 19–22 |

*Individual note* [[Renal/Other/Study Material/Concepts/Nephron Solute Handling Map|Nephron Solute Handling Map]]

## 1. Filtration, flow, and clearance

*What reaches Bowman's space, how flow and pressure set GFR, and how clearance measures it.*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["<b>Barrier</b><br/>size and charge"] --> B["<b>Net force</b><br/>Pgc − PT − πgc"] --> C["<b>GFR</b><br/>clearance measures it"]
    D["<b>Arterioles</b><br/>afferent, efferent"] --> B
    E["<b>TGF, AngII, NO, PGs</b>"] --> D
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class A,B,D,E a
```

*Schematic · how the concepts in this domain connect*

| Quantity | What it tells you | Key condition |
|---|---|---|
| **Inulin or creatinine clearance** | **GFR** | Freely filtered with no net tubular transport |
| **PAH clearance** | **RPF** | Proximal secretion not saturated (Tm 80 mg/min) |
| **FF = GFR/RPF** | Fraction of plasma filtered, about 0.20 | Depends on both arterioles |
| **σ** | Solute reflection coefficient in solvent drag | σ ≈ 0 crosses like water, σ ≈ 1 no drag |
| **TGF** | NaCl at the macula densa adjusts the arterioles | Defends GFR across about 80–180 mmHg MAP |


### Glomerular Filtration Selectivity

> [!question] Central question
> - How do structure, size, and charge determine the filterability shown in R1
> - **Size and charge act together**, and the lecturer explicitly emphasizes this graph relationship

#### Rapid answer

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

#### Mechanism and graph reading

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

#### Retrieval prompts

- Trace the barrier from capillary lumen to urinary space
- Compare equally sized positive, neutral, and negative molecules
- Explain why a small negative molecule does not violate the size-and-charge model

*Further reading:* [[R1 Kidney Structure, Renal Histology and Osmolarity - Detailed Notes|R1 detailed notes]] (S2 pp. 2–3 · S5 p. 6 · S6 pp. 7–9 · S8 pp. 9–10) · [[R3 Filtration & GFR (Physiology) - Detailed Notes|R3 applies this barrier to solvent drag and σ]] · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Topics/Renal - Diagnostics|Renal - Diagnostics]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/Glomerular Filtration Selectivity|Glomerular Filtration Selectivity]]

### Filtration Forces and Solvent Drag

> [!question] How do fluid pressure and barrier selectivity jointly determine what enters Bowman's space?
> - **Fluid flow follows the net of three pressures**, and **solute flux also depends on the reflection coefficient**

#### Fluid filtration

$$
\mathrm{SNGFR}=K_f\,(P_{gc}-P_T-\pi_{gc})
$$

- **Pgc pushes out** and **PT and πgc oppose**
- The RLS example gives 60 − 18 − 32 = **10 mmHg** net outward force
- Little protein normally reaches the tubule, so tubular oncotic pressure is omitted
- **Kf summarizes the available filtration surface and fluid permeability**, not a solute's reflection coefficient

#### Solvent drag

$$
J_s=\mathrm{SNGFR}\times C\times(1-\sigma)
$$

- C is the log-mean concentration and σ is the solute–membrane reflection coefficient
- At **σ ≈ 0** a small solute crosses nearly as freely as water
- At **σ ≈ 1** solvent drag approaches zero
- Higher molecular radius and more negative charge reduce passage through the size- and charge-selective barrier
    - A small negative molecule may still filter
- The Notes relate effective osmotic pressure to σ, but σ is not identical to a direct permeability measurement

#### Worked example along the capillary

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

#### Retrieval prompts

- What changes when a ureteral obstruction raises PT
- Why can lowering albumin raise filtration in a fixed-pressure exercise
- How can a high σ reduce solute passage even with outward water flow

*Further reading:* [[R3 Filtration & GFR (Physiology) - Detailed Notes|R3]] (RLS pp. 9–11 · Notes pp. 3, 5–8) · [[Renal/Other/Study Material/Concepts/Glomerular Filtration Selectivity|Glomerular Filtration Selectivity]] · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Topics/Renal - Clinical|Renal - Clinical]]

*Individual note* [[Renal/Other/Study Material/Concepts/Filtration Forces and Solvent Drag|Filtration Forces and Solvent Drag]]

### Renal Clearance and Solute Handling

> [!question] When does a measured solute clearance estimate GFR, and what does a mismatch reveal
> - **A marker's clearance approximates GFR only if it is freely filtered with no net tubular transport**
> - **A mismatch with inulin reveals net reabsorption or net secretion**

#### Equations

$$
\text{Excretion rate}=U_x\dot V
\qquad
C_x=\frac{U_x\dot V}{P_x}
\qquad
\text{Filtered load}=\mathrm{GFR}\times P_x
$$

$$
\text{Excretion}=\text{filtration}+\text{secretion}-\text{reabsorption}
$$

- **UxV is mass per time**, whereas **clearance is an equivalent hypothetical plasma volume per time**
- Whole-kidney GFR is the plasma volume filtered per time, not excretion rate
- The professor uses inulin and creatinine, and calls creatinine clearance an approximation
- **Filtered load applies to freely filtered solutes**
    - Do not apply GFR × total plasma concentration to a large protein excluded by the barrier
- Under matched filterability
    - **Cx < Cinulin** indicates net reabsorption
    - **Cx > Cinulin** indicates net secretion
    - Excretion below filtered load also indicates net reabsorption, and above it net secretion
- "Net" does not exclude simultaneous opposing transport

#### Worked examples

| Input | Result |
|---|---|
| Ucreatinine 250 mg/dL, Pcreatinine 2.5 mg/dL, urine flow 0.5 mL/min | **Clearance ≈ GFR = 50 mL/min** in the course example |
| Clearance falls 120 → 20 mL/min while production stays constant and a new steady state forms | **Serum creatinine 1 → about 6 mg/dL** in the professor's exercise |

$$
C_{\mathrm{Cr}}=\frac{1{,}620\ \mathrm{mg/day}}{1.1\ \mathrm{mg/dL}\times1{,}440\ \mathrm{min/day}}\times100\ \mathrm{mL/dL}\approx103\ \mathrm{mL/min}
$$

- The endocrine and electrolyte case has creatinine excretion 1,620 mg/day and plasma creatinine 1.1 mg/dL
- **Preserved creatinine-clearance-estimated GFR does not exclude important renal transport dysfunction**
- The lecturer prioritizes **the equivalent plasma-volume meaning and checking units** over formula recitation
- The 180 L/day table gives Na⁺ filtered load 25,200 mmol/day, excretion 150, and net reabsorption 25,050 or **99.4%**

![[Renal/Other/Media/Solute Handling/R3 Slide 016 - Clearance Criteria for Measuring GFR.webp|620]]

*Lecture Slides Photos, R3 · Clearance criteria for measuring GFR*

![[Renal/Other/Media/Solute Handling/R3 Slide 018 - Clearance Change with Tubular Reabsorption.webp|620]]

*Lecture Slides Photos, R3 · Clearance change with tubular reabsorption*

#### Retrieval prompts

- Why is clearance a volume per time even though UxV is mass per time
- What must be assumed before comparing an unknown Cx with Cinulin
- Why does less excretion than filtered load imply net reabsorption

*Further reading:* [[R3 Filtration & GFR (Physiology) - Detailed Notes|R3]] (RLS pp. 13–19 · Notes pp. 9–11, 14–16) · [[R39 Renal Mystery Illness Questions for Discussion - Detailed Notes|R39]] (RLS pp. 19–21 · Lecture Slides pp. 13–14 · transcript pp. 12–13) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Topics/Renal - Diagnostics|Renal - Diagnostics]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/Renal Clearance and Solute Handling|Renal Clearance and Solute Handling]]

### Renal Plasma Flow and PAH Clearance

> [!question] Why does PAH clearance estimate renal plasma flow, and when does it fail
> - **Proximal secretion removes PAH in one pass**, so renal-venous PAH is nearly zero
> - **Saturation of the 80 mg/min transport maximum breaks the simplification**

#### Fick balance

$$
\mathrm{RPF}=\mathrm{RVF}+\dot V
\qquad
[RP_x]\,\mathrm{RPF}=[RV_x]\,\mathrm{RVF}+[U_x]\,\dot V
$$

$$
\mathrm{RPF}\approx\frac{U_x\dot V}{[RP_x]-[RV_x]}
$$

- **RPF is arterial plasma volume delivered to the kidneys per time**
- V is only about 1–2 mL/min versus RPF around 600 mL/min, so **RVF ≈ RPF**
- A measured renal-venous concentration is normally difficult to obtain

#### PAH

$$
\mathrm{RPF}\approx C_{\mathrm{PAH}}=\frac{U_{\mathrm{PAH}}\dot V}{P_{\mathrm{PAH}}}
\qquad
\mathrm{RBF}=\frac{\mathrm{RPF}}{1-\mathrm{Hct}}
$$

- Low-dose exogenous PAH is **freely filtered**, and the remainder is **secreted from peritubular capillaries into the proximal tubule**
- PAH does not all cross the glomerulus, since about **20% of plasma filters**
- The taught secretory transport maximum is **80 mg/min**
    - Once saturated, venous PAH is no longer negligible, so clearance alone fails as a total-RPF measure
    - Sampling renal artery and vein allows the full Fick difference
- Hematocrit is entered as a fraction
- **Quiz results**
    - PAH clearance 125 × 1/0.25 = **500 mL/min**
    - With hematocrit 0.60, RBF is **1,250 mL/min**
    - These are printed-data results, not reference ranges

![[Renal/Other/Media/Solute Handling/R4 Slide 006 - Renal Plasma Flow and PAH Clearance.webp|620]]

*Lecture Slides Photos, R4 · Renal plasma flow and PAH clearance*

#### Retrieval prompts

- Why is proximal secretion necessary for one-pass PAH removal
- What fails when PAH transport saturates
- Why divide RPF by 1 − hematocrit to obtain RBF

*Further reading:* [[R4 Renal Plasma Flow (Physiology) - Detailed Notes|R4]] (RLS pp. 6–8 · Notes pp. 3, 9–10 · transcript Part 2 pp. 1–2 · Quiz pp. 1–3) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Concepts/Renal Clearance and Solute Handling|Renal Clearance and Solute Handling]]

*Individual note* [[Renal/Other/Study Material/Concepts/Renal Plasma Flow and PAH Clearance|Renal Plasma Flow and PAH Clearance]]

### Arteriolar Resistance and Filtration Fraction

> [!question] Why do afferent and efferent resistance changes have different GFR effects?
> - **The arterioles bracket the glomerular capillaries**, so each controls entry or exit differently

#### Rapid answer

$$
\mathrm{FF}=\frac{\mathrm{GFR}}{\mathrm{RPF}}=\frac{120}{600}=0.20
$$

| Maneuver | RPF | Pgc | GFR |
|---|:--:|:--:|:--:|
| **Afferent constriction** | ↓ | ↓ | ↓ |
| **Afferent dilation** | ↑ | ↑ | ↑ |
| **Efferent constriction** | ↓ | ↑ | **↑ initially** |
| **Efferent dilation** | ↑ | ↓ | ↓ |

- The lecturer explicitly says to learn the **entire relation table**, not only the GFR arrows
- **FF in the lecture model**
    - Afferent constriction can raise FF slightly because RPF usually falls more than GFR, and it is unchanged if both fall proportionally
    - Afferent dilation can lower FF slightly because RPF usually rises more than GFR
    - Efferent constriction raises FF initially, with the excessive-constriction caveat
    - Efferent dilation lowers FF

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R4 - Guide photo 08.webp|680]]

*Lecture Slides Photos, R4 · Direction of RPF, glomerular pressure, GFR, and FF after arteriole changes*

#### The excessive-efferent-constriction caveat

- When low RPF greatly raises FF, filtered water concentrates retained protein, so **πgc rises faster along the capillary**
- With Pgc 60 and PT 18 mmHg, **filtration stops locally if πgc reaches 42 mmHg**
- Severe efferent constriction may therefore offset its initial pressure-driven GFR rise
- The figure's GFR fixed at 120 while varying RPF is deliberately hypothetical
- Kf changes can separately alter filtration but are not the course's typical regulatory mechanism

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R4 - Guide photo 09.webp|520]]

*Lecture Slides Photos, R4 · Oncotic-pressure profiles along the glomerular capillary at different RPF*

#### Retrieval prompts

- Which arteriole can lower RPF while raising Pgc
- What does the asterisk beside efferent constriction qualify
- Why is 42 mmHg not a universal filtration threshold

*Further reading:* [[R4 Renal Plasma Flow (Physiology) - Detailed Notes|R4]] (RLS pp. 15–20, 23–25 · Notes pp. 6–8 · transcript Part 3 pp. 2–4 · Part 4 pp. 1–3) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Concepts/Filtration Forces and Solvent Drag|Filtration Forces and Solvent Drag]]

*Individual note* [[Renal/Other/Study Material/Concepts/Arteriolar Resistance and Filtration Fraction|Arteriolar Resistance and Filtration Fraction]]

### Tubuloglomerular Feedback and the JGA

> [!question] How does a nephron use distal NaCl delivery to defend its own GFR
> - **The macula densa senses luminal NaCl and coordinates arteriolar tone** to stabilize downstream delivery
> - **The myogenic response does not directly sense GFR**

#### Autoregulation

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

#### The JGA

- The **JGA** comprises NaCl-sensing **macula-densa epithelium**, renin-releasing **modified-smooth-muscle JG cells**, and **extraglomerular mesangial cells**
- The transcript suggests a signaling relay role for the extraglomerular mesangial cells, and the Notes say their exact role is still studied
- **Macula densa cells do not themselves secrete renin**
- Afferent NO and prostaglandins counter AngII's local constrictor effect, leaving the efferent side relatively responsive

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R5 - Guide photo 11.webp|640]]

*Lecture Slides Photos, R5 · Juxtaglomerular apparatus cells and their anatomic positions*

#### Retrieval prompts

- Which JGA cell detects NaCl, and which releases renin
- What happens to each arteriole when macula-densa NaCl falls
- Why is the low-pressure efferent response only mild

*Further reading:* [[R5 Autoregulation & Renal Hemodynamics (Physiology) - Detailed Notes|R5]] (RLS pp. 6–13, 38–39 · Notes pp. 3–7 · transcript Part 2 pp. 3–6) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Concepts/Arteriolar Resistance and Filtration Fraction|Arteriolar Resistance and Filtration Fraction]]

*Individual note* [[Renal/Other/Study Material/Concepts/Tubuloglomerular Feedback and the JGA|Tubuloglomerular Feedback and the JGA]]

### Vasoactive Control of Renal Filtration

> [!question] Why can two vasoconstrictors have opposite GFR effects, and why can AngII and ANP both favor GFR
> - **The site and severity of resistance matter**
> - Mild efferent-predominant AngII maintains GFR, whereas strong afferent constriction lowers it

#### Rapid answer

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

#### Receptors and sources

- **TGF adenosine acting at A1 constricts afferent arterioles**, and A2 dilation elsewhere is a different receptor setting
- **nNOS-derived NO** participates in low-NaCl TGF, while **eNOS-derived NO** supplies broader vascular counterbalance
- **Endothelin** is associated with injury and contrast in the course, not a dominant normal basal controller
- These are source-taught mechanisms, not medication decisions for a patient

#### Retrieval prompts

- Why can lower RPF coincide with initially higher GFR after mild efferent constriction
- Which volume state releases ANP, and how does its Na⁺ handling differ from AngII
- Why can NSAID inhibition of prostaglandins lower GFR

*Further reading:* [[R5 Autoregulation & Renal Hemodynamics (Physiology) - Detailed Notes|R5]] (RLS pp. 17–29 · Notes pp. 9–12 · transcript Part 3 pp. 1–6) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Study Material/Integration/Volume Contraction and Glomerular Filtration|Volume Contraction and Glomerular Filtration]]

*Individual note* [[Renal/Other/Study Material/Concepts/Vasoactive Control of Renal Filtration|Vasoactive Control of Renal Filtration]]

## 2. Tubular transport, concentration, and hormones

*Follow filtrate segment by segment, then add ADH, aldosterone, and the drugs that interrupt each step.*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["<b>Proximal tubule</b><br/>bulk uptake"] --> B["<b>Loop</b><br/>gradient, TAL NaCl"] --> C["<b>DCT</b><br/>NCC, Ca²⁺, Mg²⁺"] --> D["<b>Collecting duct</b><br/>ENaC, K⁺, H⁺, AQP2"]
    H1["<b>ADH</b>"] -.-> D
    H2["<b>Aldosterone</b>"] -.-> D
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef c fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    class A,B,C,D a
    class H1,H2 c
```

*Schematic · how the concepts in this domain connect*

| Signal or drug | Target | Main consequence |
|---|---|---|
| **ADH** | Basolateral V2 → cAMP → apical AQP2 | **Water reabsorption**, needs the medullary gradient |
| **Aldosterone** | MR → SGK1 → NEDD4 → persistent ENaC | **Na⁺ uptake and K⁺ secretion** |
| **Loop** | TAL NKCC2 | **↑ urinary Ca²⁺ and Mg²⁺**, dilution and concentration impaired |
| **Thiazide** | DCT NCC | **↓ urinary Ca²⁺**, Mg²⁺ wasting, dilution impaired |
| **Amiloride or MR antagonist** | ENaC or MR | **↓ K⁺ and H⁺ secretion**, hyperkalemia and acidosis possible |


### Proximal Tubule Transport and Glucose Handling

> [!question] Central question
> - Why can the proximal tubule reclaim most filtered water and Na⁺ while glucose begins to appear in urine only above a threshold
> - **The basolateral Na⁺/K⁺-ATPase gradient drives uptake, and the glucose carrier capacity is finite**

![[Renal/Other/Media/Study Guide Diagrams/Renal - Proximal Tubule Cell Transport.excalidraw.svg|700]]

*Schematic · proximal tubule cell transport*

#### Mechanism

- **Basolateral Na⁺/K⁺-ATPase exports 3 Na⁺ for 2 K⁺** and keeps intracellular Na⁺ low
- Apical Na⁺ entry drives **NHE3, SGLT1/2**, and other secondary uptake
- **Constitutive AQP1 and leaky tight junctions** let water follow, so proximal fluid stays approximately isoosmotic
- About **25% of proximal water uptake is paracellular**

| Step | Consequence |
|---|---|
| **ATPase and K⁺ recycling** | Maintains the Na⁺ gradient, and K⁺ needs a leak pathway to prevent cellular buildup |
| **Na⁺/H⁺ exchange and carbonic anhydrases** | Conserves most filtered HCO₃⁻ indirectly through luminal CO₂ formation and intracellular HCO₃⁻ regeneration |
| **AQP1 and proximal junctions** | Water follows Na⁺ |
| **Later PT Cl⁻ gradient** | Earlier water and HCO₃⁻ removal concentrates luminal Cl⁻, favoring paracellular Cl⁻ movement, and K⁺ also follows water by solvent drag |
| **Apical SGLT1/2, basolateral GLUT1/2** | Nearly complete normal glucose reabsorption, with finite apical capacity |

![[Renal/Other/Media/Solute Handling/R6 Slide 028 - Glucose Filtration Reabsorption and Excretion Curves.webp|620]]

*Lecture Slides Photos, R6 · Glucose filtration, reabsorption, and excretion curves*

#### Glucose threshold, Tm, and splay

- The **180–200 mg/dL plasma threshold** is first urinary appearance
- **Tm of about 375 mg/min** is the maximal reabsorptive rate
- **Splay** is the transition, and it reflects anatomical and kinetic differences among nephrons rather than a separate secretion process
- Once glucose remains luminal its **osmotic effect opposes water reabsorption** and can increase urine flow
- In the hypothetical **complete** block of all proximal glucose reabsorption, excretion equals filtered load and glucose clearance approximates inulin
    - This is not a claim about a named real medication
- See [[Renal/Other/Study Material/Concepts/Renal Clearance and Solute Handling|Renal Clearance and Solute Handling]] for the source-specific terms

#### Retrieval prompts

- If inulin TF/P rises from 1 to 3 but X rises only to 2, why is X net reabsorbed
- Why is a plasma glucose threshold not interchangeable with Tm in mg/min
- Why can an increase in peritubular Pcap reduce Na⁺ reabsorption even if GFR is autoregulated

*Further reading:* [[R6 Proximal Tubule (Physiology) - Detailed Notes|R6]] (RLS pp. 22–28 · Notes pp. 8–14) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal Physiology]] · [[Renal/Other/Study Material/Topics/Renal - Diagnostics|Renal Diagnostics]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/Proximal Tubule Transport and Glucose Handling|Proximal Tubule Transport and Glucose Handling]]

### Countercurrent Gradient and Urine Concentration

> [!question] Why does water leave one limb of the loop but the final urine still depend on ADH?
> - **The loop builds the gradient and ADH opens the exit**, so both are required for maximal concentration

#### Building the gradient

- The **thin descending limb** is water permeable through constitutive AQP1 and relatively solute impermeable in the course model
    - Water leaves into progressively more concentrated medulla
- The **ascending limbs are water impermeable**
    - The TAL removes NaCl through Na⁺/K⁺/2Cl⁻ cotransport and dilutes the tubular fluid
- The inner medullary gradient is **approximately half urea and half mostly NaCl**
- **ADH inserts apical AQP2** in collecting-duct principal cells and increases inner-medullary urea reabsorption through UT-A1 and UT-A3
    - Water can then move out by osmosis
- **Without the gradient, ADH-induced permeability alone cannot maximize concentration**

![[Renal/Other/Media/Solute Handling/R7 Slide 006 - Countercurrent Mechanism and Medullary Osmotic Gradient.webp|620]]

*Lecture Slides Photos, R7 · Countercurrent mechanism and medullary osmotic gradient*

#### Preserving the gradient

- The U-shaped, slow-flow **vasa recta exchange** water and solute to prevent washout, whereas the loop's salt transport **builds** the gradient
- The lecturer gives about **5–10% of renal flow** to the medulla, and increased medullary flow washes out concentration
- **Low protein intake reduces urea and maximal urine concentration**
- Teaching limits are about **40–1,200 mOsm/L** urine from plasma near 290

#### Retrieval prompts

- What happens to distal tubular osmolality and medullary tonicity if TAL NaCl transport is inhibited
- Why can ADH not compensate fully for low urea or medullary washout
- How do countercurrent multiplication and vasa-recta exchange differ

*Further reading:* [[R7 Countercurrent Mechanism, Distal Tubule & Collecting Duct (Physiology) - Detailed Notes|R7]] (RLS pp. 5–8, 11–12, 16 · Notes pp. 3–5 · transcript Part 2) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/Countercurrent Gradient and Urine Concentration|Countercurrent Gradient and Urine Concentration]]

### ADH, Aquaporins and Water Balance

> [!question] How can ADH conserve water without directly transporting water?
> - **ADH changes late-nephron permeability** and relies on the medullary gradient to pull the water out

#### Mechanism

- **Hypothalamic osmolality sensing** is the main ordinary release signal
    - Reduced effective arterial volume increases the ADH response
- Posterior-pituitary ADH binds **basolateral V2 receptors** on the distal and principal-cell pathway
- **Adenylyl cyclase → cAMP → PKA** inserts stored **AQP2** into the apical membrane
- Water enters through AQP2 and exits toward blood through constitutive basolateral **AQP3 and AQP4**
- **The medullary osmotic gradient is required**
    - ADH also supports Na⁺/K⁺/2Cl⁻, NCC, and inner-medullary urea reabsorption to maintain the gradient
- Ethanol suppresses ADH, and nicotine and morphine stimulate it in the course

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    S["<b>↑ osmolality</b> or<br/>↓ EABV"] --> A["<b>ADH</b> release"] --> V["Basolateral <b>V₂</b>"] --> C["AC → cAMP → PKA"] --> Q["<b>Apical AQP2</b><br/>insertion"] --> W["Water exits via<br/>AQP3 and AQP4"] --> U["<b>Concentrated urine</b><br/>needs medullary gradient"]
    classDef start fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class S start
    class A,V,C,Q,W proc
    class U out
```

*Schematic · ADH–V₂–cAMP–AQP2 pathway*

![[Renal/Other/Media/Solute Handling/R8 Slide 009 - Antidiuretic Hormone Mechanism in Principal Cells.webp|620]]

*Lecture Slides Photos, R8 · Antidiuretic hormone mechanism in principal cells*

#### Patterns that make dilute urine

| Pattern | Key distinction |
|---|---|
| **Central diabetes insipidus** | Too little ADH, and exogenous ADH can raise urine osmolality if the kidney response is intact |
| **Nephrogenic diabetes insipidus** | ADH is present but the kidney response is impaired, so exogenous ADH does not concentrate urine appropriately |
| **Excessive water intake** | Suppresses ADH through lowered osmolality, and urine can concentrate on water deprivation if the axis is intact |

- **All three can produce dilute urine**, so urine dilution alone does not identify the cause

#### Applications

- **Dual-input principle**
    - Low EABV can maintain ADH even when plasma is hypotonic
    - A near-euvolemic SIADH-pattern patient has concentrated urine despite no appropriate volume or tonic stimulus
    - The hypernatremia guide contrasts high ADH with dilute urine in hypercalcemia-associated nephrogenic DI
- **Correction-sensitive consequence**
    - Restoring low EABV can remove nonosmotic stimulation, lower urine osmolality, and abruptly increase free-water clearance
    - Concentrated urine in SIADH is separated from dilute urine in primary polydipsia or low-solute intake, and renal function and medication context remain essential
- **Lithium case**
    - An intubated postoperative patient with long-term lithium use has 6 L/day urine, Na⁺ 154 mEq/L, urine osmolality 120 mOsm/L, and **no rise after desmopressin**
    - That supports **AVP resistance rather than deficiency**, whereas pituitary surgery and subarachnoid hemorrhage would suggest central DI
    - Chronic lithium-related concentrating impairment may only become obvious when the patient cannot drink to replace ongoing losses
    - **Measure urine osmolality first in polyuria** to separate water from solute diuresis, and do not mistake lithium discontinuation for the proven new cause

#### Retrieval prompts

- Which aquaporin is regulated, and on which membrane
- Why is a medullary gradient required even after AQP2 insertion
- What separates central DI, nephrogenic DI, and primary polydipsia

*Further reading:* [[R8 ADH and Aldosterone (Physiology) - Detailed Notes|R8]] (RLS pp. 9–10, 35–36 · Notes pp. 5–6, 6, 10–11 · transcript Part 2 pp. 3–5) · [[R23 Fluid Regulation Disorders (Pathophysiology) - Detailed Notes|R23]] (RLS pp. 40–41) · [[R24 Electrolyte Disorders (Pathophysiology) - Detailed Notes|R24]] (RLS pp. 37–42 · transcript pp. 13–14, 17–18) · [[R27 Fluid Imbalance Case Studies (Clinical) - Detailed Notes|R27]] (RLS pp. 19–24, 32–40 · Hypernatremia Guide pp. 15–17) · [[R36 Treatment Pitfalls & AI Use Case Studies (Clinical) - Detailed Notes|R36]] (RLS pp. 21–25 · Lecture Slides pp. 17–20, 28 · transcript pp. 18–23, 29) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Concepts/Countercurrent Gradient and Urine Concentration|Countercurrent Gradient]]

*Individual note* [[Renal/Other/Study Material/Concepts/ADH, Aquaporins and Water Balance|ADH, Aquaporins and Water Balance]]

### Free Water Clearance

> [!question] What does the sign of free-water clearance mean?
> - **Positive means solute-free water is excreted**, and **negative means water is conserved**

#### Equations

$$
C_{\mathrm{osm}}=\frac{U_{\mathrm{osm}}\dot V}{P_{\mathrm{osm}}}
\qquad
C_{\mathrm{H_{2}O}}=\dot V-C_{\mathrm{osm}}=\dot V\left(1-\frac{U_{\mathrm{osm}}}{P_{\mathrm{osm}}}\right)
$$

- **Osmolar clearance** is the hypothetical plasma volume cleared of osmoles per time
- **Free-water clearance** is the excess or deficit of water relative to urine that would be iso-osmotic with plasma
- The algebraic sign comes from subtracting the ratio from 1, with V positive

| Uosm/Posm | Urine | CH₂O | Course interpretation |
|---|---|---|---|
| **Above 1** | Concentrated | **Negative** | Water conserved relative to an iso-osmotic output, often with more ADH |
| **Equal to 1** | Iso-osmotic | **Zero** | No excess solute-free water in the calculated output |
| **Below 1** | Dilute | **Positive** | Solute-free water excreted, often with less ADH |

- The sign is taught as a hydration clue, but **the ratio alone does not diagnose an individual patient's volume state**

#### Worked examples

- V = 2 L/day, Uosm = 140, Posm = 280 mOsm/kg gives **Cosm = 1 L/day and CH₂O = +1 L/day**
- A low-ADH, low-solute state differs from high-ADH SIADH
    - Even urine at 80 mOsm/kg can eliminate only about 1 L if the daily osmole load is just 80 mOsm
    - When low-EABV ADH switches off after volume repair, free-water excretion can rise quickly
- The SIADH-pattern hyponatremia case applies the opposite concentrated-urine logic, and the sign alone still does not determine the patient's EABV

#### Retrieval prompts

- How is Cosm calculated from a urine sample and flow rate
- Which ratio yields negative free-water clearance, and why
- Why is a negative sign not literally negative water in the urine

*Further reading:* [[R8 ADH and Aldosterone (Physiology) - Detailed Notes|R8]] (RLS p. 13 · Notes pp. 7–8 · transcript Part 3 pp. 1–2) · [[R23 Fluid Regulation Disorders (Pathophysiology) - Detailed Notes|R23]] (RLS p. 32) · [[R24 Electrolyte Disorders (Pathophysiology) - Detailed Notes|R24]] (RLS pp. 40–42 · transcript pp. 17–18) · [[R27 Fluid Imbalance Case Studies (Clinical) - Detailed Notes|R27]] (RLS pp. 32–40) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Concepts/ADH, Aquaporins and Water Balance|ADH and AQP2]]

*Individual note* [[Renal/Other/Study Material/Concepts/Free Water Clearance|Free Water Clearance]]

### Aldosterone and Potassium Secretion

> [!question] Why does aldosterone increase Na⁺ reabsorption and K⁺ secretion together?
> - **Aldosterone keeps ENaC at the apical membrane**, so Na⁺ uptake creates the lumen-negative drive for K⁺ secretion

#### Mechanism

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

#### Primary versus secondary excess

- The mineralocorticoid receptor can also bind cortisol, so **11β-HSD2** converts cortisol to cortisone nearby
    - The Notes teach licorice-associated enzyme inhibition as a mechanism of inappropriate receptor activation
- **Primary hyperaldosteronism** has adrenal excess with suppressed renin and Ang II
- **Secondary hyperaldosteronism** has increased renin and Ang II from reduced renal perfusion

#### Distal delivery and cases

- Aldosterone must be read **alongside distal Na⁺ and flow**
    - ENaC uptake creates a lumen-negative voltage for ROMK, and faster flow prevents luminal K⁺ buildup and opens BK
    - Severe volume depletion may raise aldosterone while angiotensin II increases proximal salt reclamation and limits distal delivery, the lecturer's **aldosterone paradox**
- **Case discriminator**
    - BP 178/102, K⁺ 2.9, urinary K⁺ 46 mEq/day, aldosterone 35 ng/dL, and renin 0.28 ng/mL/h point to **primary aldosterone excess with renal K⁺ wasting**
    - Renovascular secondary aldosteronism would raise renin and aldosterone
    - **Liddle syndrome's constitutive ENaC activity would suppress both**
    - Gitelman syndrome can waste K⁺ but usually does not produce this hypertension
- The three K⁺-secretion drivers are the **luminal K⁺ gradient and flow**, the **lumen-negative voltage from ENaC Na⁺ uptake**, and **aldosterone-dependent Na⁺ permeability**

#### Retrieval prompts

- What does SGK1 phosphorylation of NEDD4 do to ENaC survival
- Why do raised ECF K⁺ and raised tubular flow increase renal K⁺ loss
- Which renin and Ang II pattern separates primary from secondary aldosterone excess

*Further reading:* [[R8 ADH and Aldosterone (Physiology) - Detailed Notes|R8]] (RLS pp. 6, 16 · Notes pp. 4, 9 · transcript Parts 2 and 4) · [[R32 Serum Potassium Regulation (Pathophysiology) - Detailed Notes|R32]] (RLS pp. 17–22 · transcript pp. 6–7, 14) · [[R39 Renal Mystery Illness Questions for Discussion - Detailed Notes|R39]] (RLS pp. 6–8, 23–25 · Lecture Slides pp. 6, 11–16 · transcript pp. 7–12) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Concepts/Distal Na Delivery and Hypokalemic Alkalosis|Distal Na Delivery and Hypokalemic Alkalosis]]

*Individual note* [[Renal/Other/Study Material/Concepts/Aldosterone and Potassium Secretion|Aldosterone and Potassium Secretion]]

### Mineralocorticoid Escape

> [!question] Why can primary aldosterone excess cause hypertension without endless sodium accumulation or marked edema?
> - **ECF expansion triggers natriuretic responses** that return urinary Na⁺ toward intake at a somewhat higher ECF volume and BP
> - **Escape from progressive Na⁺ retention is not disappearance of aldosterone excess** or of its K⁺ and H⁺ effects

#### Sequence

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
- For the contrast with low effective arterial volume, see [[Renal/Other/Study Material/Concepts/Fluid Compartment and EABV Reasoning|EABV Reasoning]]

#### Retrieval prompts

- What happens first to urine Na⁺ and ECF, and what happens after escape
- Which proximal-tubule Starling forces change with volume expansion
- Why can hypokalemia persist after Na⁺ balance is re-established

*Further reading:* [[R39 Renal Mystery Illness Questions for Discussion - Detailed Notes|R39]] (RLS pp. 33–37 · Lecture Slides pp. 21–22 · transcript pp. 14–15) · [[Renal/Other/Study Material/Concepts/Aldosterone and Potassium Secretion|Aldosterone and Potassium Secretion]] · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/Mineralocorticoid Escape|Mineralocorticoid Escape]]

### Distal Na Delivery and Hypokalemic Alkalosis

> [!question] Why can different transporter defects and diuretics converge on low K⁺ and high HCO₃⁻?
> - **More NaCl, water, and flow reach the late distal nephron**, which drives ENaC-supported K⁺ and H⁺ loss

#### Pathway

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

#### Alkalosis and the lumen

- **α-Intercalated H⁺/K⁺-ATPase tries to recover K⁺ but secretes H⁺**
    - Carbonic anhydrase yields more H⁺ and HCO₃⁻, with bicarbonate returned to blood
    - If K⁺ reclamation is insufficient hypokalemia remains, and H⁺ loss with HCO₃⁻ return favors alkalosis
- Increased luminal Cl⁻ and ENaC-driven removal of luminal positive Na⁺ make the lumen more negative, which increases K⁺ and H⁺ secretion
    - This is the course's simplified electrical model
- **Amiloride blocks ENaC directly, and spironolactone acts upstream through aldosterone antagonism**, as clarified by the annotated slides

![[Renal/Other/Media/Solute Handling/R7 Slide 019 - Diuretic Effects on Potassium and Acid Base Balance.webp|700]]

*Lecture Slides Photos, R7 · Why loops, thiazides, and the Bartter, Gitelman, and Liddle syndromes cause hypokalemia and metabolic alkalosis*

#### Retrieval prompts

- Which defect starts with salt loss, and which starts with ENaC gain
- How does α-intercalated K⁺ rescue contribute to alkalosis
- Why does direct ENaC block spare K⁺

*Further reading:* [[R7 Countercurrent Mechanism, Distal Tubule & Collecting Duct (Physiology) - Detailed Notes|R7]] (RLS pp. 12, 14, 16, 19 · Notes pp. 12–14 · Lecture Slides pp. 13–14 · transcript Part 3) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]]

*Individual note* [[Renal/Other/Study Material/Concepts/Distal Na Delivery and Hypokalemic Alkalosis|Distal Na Delivery and Hypokalemic Alkalosis]]

### Renal Calcium and Magnesium Transport

> [!question] Why can the same diuretic increase urinary calcium and magnesium, while another conserves calcium but wastes magnesium?
> - **A loop removes the lumen-positive voltage**, so both ions are lost
> - **Chronic thiazide physiology conserves calcium but wastes magnesium**

#### Mechanism map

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

#### Retrieval prompts

- Which segment explains loop-associated calciuria and magnesuria
- Why can a thiazide yield low urine calcium but low serum magnesium
- Why may potassium replacement fail until magnesium is restored

*Further reading:* [[R26 Serum Calcium & Magnesium Regulation (Pathophysiology) - Detailed Notes|R26]] (RLS pp. 9–14, 27–38, 46 · transcript pp. 6–8, 15–17 · pre-lecture pp. 3–6) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Renal Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/Renal Calcium and Magnesium Transport|Renal Calcium and Magnesium Transport]]

### Diuretic Segment and Electrolyte Logic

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

#### Retrieval prompts

- Why does a loop increase urinary calcium while a thiazide decreases it
- Why can a loop impair both dilution and concentration while a thiazide impairs only dilution
- Why is amiloride useful in Liddle syndrome when spironolactone is not

*Further reading:* [[R16 Diuretics I (Pharmacology) - Detailed Notes|R16]] (RLS pp. 5–25 · Pre Lecture p. 3) · [[R17 Diuretics II (Pharmacology) - Detailed Notes|R17]] (RLS pp. 7–24) · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/Diuretic Segment and Electrolyte Logic|Diuretic Segment and Electrolyte Logic]]

## 3. Fluids, electrolytes, acid–base, and bladder

*Count particles and charge correctly, read volume status from composition of the loss, then sort acid–base and voiding patterns.*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["<b>Osmoles and tonicity</b>"] --> B["<b>Fluid loss</b><br/>composition"] --> C["<b>EABV</b>"] --> D["<b>ADH, aldosterone</b><br/>responses"]
    E["<b>Acid load</b>"] --> F["<b>Anion gap</b><br/>and renal handling"]
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class A,B,C,D,E,F a
```

*Schematic · how the concepts in this domain connect*

| Question | Answer | Concept |
|---|---|---|
| Which quantity predicts cell volume | **Tonicity**, which needs membrane permeability | [[Renal/Other/Study Material/Concepts/Osmoles, Tonicity and Milliequivalents\|Osmoles]] |
| Why can two losses differ in BP | **Composition of the loss** sets the ICF shift | [[Renal/Other/Study Material/Concepts/Fluid Compartment and EABV Reasoning\|EABV]] |
| When is HCO₃⁻ new | **When secreted H⁺ is excreted** on NH₃ or a titratable buffer | [[Renal/Other/Study Material/Concepts/Renal Acid-Base Handling\|Acid-base handling]] |
| What does a normal gap mean | **HCO₃⁻ loss with Cl⁻ retention** | [[Renal/Other/Study Material/Concepts/Anion Gap Interpretation\|Anion gap]] |
| What separates stress, urge, overflow | **Support failure, detrusor overactivity, retention** | [[Renal/Other/Study Material/Concepts/Micturition and Bladder Control\|Micturition]] |


### Osmoles, Tonicity and Milliequivalents

> [!question] Central question
> - Which quantity is needed to count particles, predict cell-volume change, or compare ionic charge
> - **Osmoles count particles, tonicity predicts cell volume, and milliequivalents count charge**

#### Four operations

| Operation | Course example |
|---|---|
| **Dissociate the solute** | 1 mol MgCl₂ gives 1 mol Mg²⁺ and 2 mol Cl⁻, totaling **3 Osm** |
| **Choose the denominator** | 1 mol NaCl in 1 kg water gives **2,000 mOsm/kg** |
| **Consider membrane permeability** | Retained sodium versus permeating urea in the supplied cartoon |
| **Multiply by charge magnitude** | 2.5 mmol/L Ca²⁺ × 2 gives **5 mEq/L** |

$$
\mathrm{mEq/L}=\mathrm{mmol/L}\times|z|
$$

- **Osmolality is particles per kg solvent and osmolarity is particles per L solution**
- They are close in dilute aqueous fluids because water density is near 1 kg/L, but they are not interchangeable definitions
    - At 37°C the source gives 1 kg water ≈ 1.007 L
    - The slide's osmolarity examples using 1 L water treat the solution denominator as 1 L
- **Tonicity requires knowing which solutes maintain the gradient**
    - Hypertonic surroundings draw water out and shrink cells
    - Hypotonic surroundings draw water in and can cause swelling or lysis
    - **Isotonic means no net volume change**, not a cessation of bidirectional water movement
- The source groups glucose normally with ineffective osmoles but qualifies this with absent insulin in diabetes
    - Do not turn the introductory example into "glucose never contributes to tonicity"
- **Twice the valence means twice the charge equivalents at equal molar concentration**, not twice the osmotic particle count

![[Renal/Other/Media/R1 - Tonicity.webp|380]]

*R1 · Tonicity and cell-volume change*

#### Clinical equations

$$
\mathrm{Osm}_{\mathrm{calc}}=2[\mathrm{Na}^{+}]+\frac{\text{glucose}}{18}+\frac{\mathrm{BUN}}{2.8}
$$

- **Tonicity omits BUN/2.8**, since urea permeates
- Extreme glucose both raises effective tonicity and **lowers measured serum [Na⁺]** by shifting water from cells
- **First dysnatremia branch**
    - Glucose or mannitol can truly lower serum [Na⁺] by hypertonic water redistribution
    - Excess lipid or protein can create a falsely low laboratory result with **normal measured osmolality**
- The 4-g *elemental sodium* example is about **174 mEq**, not the same as 4 g NaCl

#### Retrieval prompts

- Separate the number of MgCl₂ particles from the charge of Mg²⁺
- State the exact denominators of osmolality and osmolarity
- Identify the missing membrane information before predicting tonicity from total particles

*Further reading:* [[R1 Kidney Structure, Renal Histology and Osmolarity - Detailed Notes|R1]] (S3 pp. 1–4 · S9 pp. 5–15) · [[R23 Fluid Regulation Disorders (Pathophysiology) - Detailed Notes|R23]] (RLS pp. 6–10) · [[R24 Electrolyte Disorders (Pathophysiology) - Detailed Notes|R24]] (RLS pp. 7–8, 12–15) · [[R27 Fluid Imbalance Case Studies (Clinical) - Detailed Notes|R27]] (RLS pp. 26–30) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Topics/Renal - Diagnostics|Renal - Diagnostics]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/Osmoles, Tonicity and Milliequivalents|Osmoles, Tonicity and Milliequivalents]]

### Fluid Compartment and EABV Reasoning

> [!question] Why can two people lose body water but have very different blood pressures?
> - **The amount lost matters, but so does the osmotic composition of the loss**
> - **EABV tracks effective arterial filling and perfusion**, not total body water alone

#### Loss patterns

| Loss pattern | ECF tonicity | Water shift | EABV implication |
|---|---|---|---|
| **Isosmotic Na⁺ and water loss** | Unchanged | No net ICF↔ECF shift | ECF and plasma are not replaced from cells, so **EABV can fall substantially** |
| **Relatively water-predominant loss** | Rises | ICF → ECF | Cell water partly replenishes ECF, so EABV decline is smaller for the same ECF loss |
| **Relatively Na⁺-predominant loss or diluted post-loss ECF** | Falls | ECF → ICF | ECF loss is amplified, so EABV can fall substantially |

- **Mr. Krank's isotonic diarrhea** produces severe isosmotic volume depletion
    - 20 lb or about 12% body-weight loss, Na⁺ 140 mEq/L, standing BP 87/59
- **Rick's hypotonic sweat loss** produces moderate hyperosmotic dehydration
    - 10 lb or about 6.4%, Na⁺ 151 mEq/L, standing BP 118/78
- Do not infer that all diarrhea is isotonic
- The lecturer warns not to call any contraction "dehydration" without specifying the mechanism

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R2 - Guide photo 04.webp|660]]

*Lecture Slides Photos, R2 · Compartment shifts after adding fluids of different tonicities*

#### Sensing and responses

- Reduced EABV is sensed by **aortic, carotid, and renal afferent-arteriolar baroreceptors**
    - Sympathetic, RAAS, and ADH responses follow
- A single standing BP cannot diagnose an orthostatic change, because no supine comparison exists

#### Applications

- **Equal 1-L losses**
    - Isotonic diarrhea contracts plasma more, and hypotonic sweat shrinks cells more
    - A diarrheal patient and an edematous heart-failure patient can both have low EABV, but their total-body sodium differs
- **Two Na⁺ 120 mEq/L patients**
    - Current EABV cannot be inferred from the number
    - The CHF patient needs examination before fluid selection, whereas diarrhea plus low BP supports salt-and-water depletion
    - A one-liter isotonic loss removes about 250 mL plasma, whereas a hypotonic loss combines ECF salt loss with cell-water loss
- **Shock case**
    - Low renal perfusion is not synonymous with low total body fluid, since CHF lowers forward flow and provokes renal salt and water retention even when the patient is edematous
    - Subsequent septic vasodilation and hypotension need prompt reassessment, but CHF and oliguria make prolonged high-rate saline hazardous
    - Once ATN recovery brings uncontrolled diuresis, losses can again lower effective perfusion

#### Retrieval prompts

- If ECF [Na⁺] remains normal during volume loss, which compartment loses water and why
- Why does losing hypotonic sweat create a hyperosmotic body state
- What additional measurement is needed to establish orthostatic hypotension from one standing BP

*Further reading:* [[R2 Fluid Regulation & Fluid Compartments (Physiology) - Detailed Notes|R2]] (RLS pp. 29–49 · Lecture Slides pp. 24, 30 · transcript Part 6 pp. 3–7) · [[R24 Electrolyte Disorders (Pathophysiology) - Detailed Notes|R24]] (RLS pp. 27–36, 45–48) · [[R27 Fluid Imbalance Case Studies (Clinical) - Detailed Notes|R27]] (RLS pp. 11–18, 41–46) · [[R38 Nephrology Clinical Case Discussion - Detailed Notes|R38 case]] (RLS pp. 3–5, 8, 17, 22–27 · transcript pp. 4, 7, 13–14) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Topics/Renal - Clinical|Renal - Clinical]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/Fluid Compartment and EABV Reasoning|Fluid Compartment and EABV Reasoning]]

### Renal Acid-Base Handling

> [!question] When is bloodward HCO₃⁻ reclaimed, and when is it new?
> - **Reclaimed** when secreted H⁺ reacts with filtered HCO₃⁻
> - **New** when secreted H⁺ is trapped by NH₃ or a titratable buffer and excreted

#### Pathways

| Path | Luminal partner for secreted H⁺ | Bloodward result |
|---|---|---|
| **Proximal recycling** | Filtered HCO₃⁻ → H₂CO₃ → CO₂/H₂O under apical CA 4/14, and intracellular CA 2 reforms H⁺ and HCO₃⁻ | **Reclaims** the filtered bicarbonate equivalent, and depends on H⁺ secretion |
| **Titratable acid** | Especially phosphate conjugate base accepts H⁺ and is excreted | **New HCO₃⁻** enters blood when H⁺ is eliminated rather than spent reclaiming filtered HCO₃⁻ |
| **Ammonium** | Proximal glutamine yields two NH₄⁺ and α-ketoglutarate, and α-ketoglutarate metabolism yields two new HCO₃⁻<br>NH₃ is membrane permeable and binds luminal H⁺ to form excreted NH₄⁺ | **New bicarbonate** is added, and NH₃/NH₄⁺ production rises with acidosis |

- The sources associate most new bicarbonate with proximal glutamine–ammonium metabolism and also show α-intercalated collecting-duct generation
- **About 80% of filtered HCO₃⁻ and about 80% of taught H⁺ secretion occur in the proximal tubule**
- The collecting duct determines **final urine pH**, and α-intercalated cells use apical H⁺-ATPase and H⁺–K⁺-ATPase
    - This is not a claim that only the collecting duct makes new HCO₃⁻

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R30 - Guide photo 22.webp|520]]

*Lecture Slides Photos, R30 · Proximal bicarbonate reclamation schematic*

![[Renal/Other/Media/Solute Handling/R9 Slide 022 - Renal Ammonia and Ammonium Generation.webp|620]]

*Lecture Slides Photos, R9 · Renal ammonia and ammonium generation*

#### Case patterns

- The urine anion gap infers urinary NH₄⁺ in non-gap acidosis
    - **A negative UAG supports an appropriate NH₄Cl response to diarrhea**
    - **A positive UAG in the distal and type 4 RTA cases supports inadequate NH₄⁺ excretion**
- **Type 4's hyperkalemia suppresses proximal glutaminase and new HCO₃⁻ generation** even when urine pH is below 5.5
- **Type 2's urine pH changes with filtered bicarbonate load**
- These patterns do not reduce acid disposal to urine pH alone

#### Retrieval prompts

- What becomes of the apically secreted H⁺ in recycling versus new-bicarbonate pathways
- Why does lowering phosphate reabsorption in acidosis permit greater H⁺ excretion
- Which glutamine products move to lumen and blood

*Further reading:* [[R9 Acid-Base Regulation (Physiology) - Detailed Notes|R9]] (RLS pp. 17–22 · Notes pp. 7–9 · Lecture Slides pp. 12, 15–16) · [[R12 Acid-Base Case Studies Beginners (Physiology) - Detailed Notes|R12 detailed notes]] adds seven applied cases · [[R35 Acid-Base Case Studies Advanced (Clinical) - Detailed Notes|R35 advanced cases]] (Pre Lecture pp. 6–10 · continued Lecture Slides pp. 8–22) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Concepts/Proximal Tubule Transport and Glucose Handling|Proximal Transport]] · [[Renal/Study Material/Integration/Acid-Base and Potassium Reasoning|Acid-Base and Potassium Reasoning]]

*Individual note* [[Renal/Other/Study Material/Concepts/Renal Acid-Base Handling|Renal Acid-Base Handling]]

### Anion Gap Interpretation

> [!question] Why can plasma be electrically neutral while its calculated anion gap is nonzero?
> - **Unmeasured anions account for the difference**, so electroneutrality is not violated

#### Equation

$$
\mathrm{AG}=[\mathrm{Na}^{+}]-\bigl([\mathrm{Cl}^{-}]+[\mathrm{HCO}_{3}^{-}]\bigr)
\qquad
140-(104+24)=12\ \mathrm{mEq/L}
$$

- Only measured Na⁺, Cl⁻, and HCO₃⁻ enter the course equation
- **The taught normal range is 8–16 mEq/L**
- Unmeasured ions, especially anions in the simplified diagram, account for the gap

#### Pattern table

| Metabolic acidosis pattern | Mechanism | Examples named |
|---|---|---|
| **High AG** | More fixed-acid conjugate anions, with HCO₃⁻ used buffering H⁺ | Lactic acid, diabetic keto acids, selected poisonings, chronic renal failure |
| **Normal AG** | HCO₃⁻ loss or failed renal reclamation or new generation with compensating Cl⁻ retention | Diarrhea, renal tubular dysfunction or acidosis |
| **Low AG** | Not the usual classification of metabolic acidosis, and loss of negatively charged albumin can narrow the gap | Hemorrhage, cirrhosis, nephrotic syndrome in the lecture table |

- **Illustrative high-gap calculation**
    - Na⁺ 140 and Cl⁻ 104 with HCO₃⁻ falling to 10 gives **26 mEq/L**
    - It is not Mary's measured result, because her case provides no Na⁺, Cl⁻, or HCO₃⁻ values
- **A normal gap does not rule out metabolic acidosis**
- An apparent low gap needs attention to albumin and possible measurement issues rather than reflex labeling as a separate acidosis subtype

#### Retrieval prompts

- Which measured ions enter the course formula, and what do the omitted ions mean
- Why do fixed-acid accumulation and bicarbonate loss affect the gap differently
- Can the anion gap be calculated numerically for Mary from her case data

*Further reading:* [[R9 Acid-Base Regulation (Physiology) - Detailed Notes|R9]] (RLS pp. 28–33, 36–41 · Notes pp. 11–12) · [[R12 Acid-Base Case Studies Beginners (Physiology) - Detailed Notes|R12 detailed notes]] adds seven applied cases · [[Renal/Other/Study Material/Topics/Renal - Clinical|Renal - Clinical]] · [[Renal/Other/Study Material/Concepts/Renal Acid-Base Handling|Renal Acid-Base Handling]] · [[Renal/Study Material/Integration/Acid-Base and Potassium Reasoning|Acid-Base and Potassium Reasoning]]

*Individual note* [[Renal/Other/Study Material/Concepts/Anion Gap Interpretation|Anion Gap Interpretation]]

### Micturition and Bladder Control

> [!question] Central question
> - How do neural outputs switch the bladder from storage to coordinated voiding
> - Which defect explains stress, urge, or overflow leakage

#### Storage versus voiding

- **Storage relaxes the detrusor while keeping both outlets closed**
- **Voiding contracts the detrusor while relaxing the outlets**
- The self-study explicitly tests pelvic parasympathetic, hypogastric sympathetic, pudendal somatic, and bladder-stretch afferent roles

| Pathway | Target | Role |
|---|---|---|
| **Hypogastric sympathetic, T10–L2** | Detrusor β₃/β₂, internal outlet α₁ | Relaxes the body and tightens the bladder neck for **storage** |
| **Pudendal somatic, S2–S4** | External sphincter nicotinic N₁ | Voluntarily maintains external closure and **guarding** |
| **Pelvic parasympathetic, S2–S4** | Detrusor M₃/M₂, stretch afferents travel back to the CNS | Detrusor contraction and the **micturition reflex**, with afferents reporting filling |

- **Pontine storage-center bias** supports the hypogastric and pudendal guarding reflex
- **Pontine micturition-center bias** promotes pelvic outflow, detrusor contraction, and coordinated sphincter relaxation

![[Renal/Other/Media/Study Guide Diagrams/Renal - Bladder Neural Control.excalidraw.svg|680]]

*Schematic · neural control of bladder storage and voiding*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R11 - Guide photo 24.webp|380]]

*Lecture Slides Photos, R11 · Pontine storage and voiding control centers*

#### Pattern discriminator

| Stress | Urge | Overflow |
|---|---|---|
| **Small leak with coughing or exertion** because support fails, usually not at night | **Detrusor overactivity**, strong sudden urge, possible nocturia | **Retention, high residual, distension**, repeated small leaks, often no urgency |

- **A lost brain-level brake can produce urge leakage** with the sacral reflex arc intact
- **An infrasacral reflex or afferent injury** can cause flaccid retention and overflow
- **A suprasacral lesion** can produce urge, or overflow when detrusor–sphincter coordination fails
    - Preserved sacral reflexes can cause urge leakage, but detrusor–sphincter dyssynergia can instead cause retention and overflow
- An acute spinal-shock phase precedes later reflex activity, so timing after injury matters
- Course examples
    - Pelvic-floor exercises for stress
    - Oxybutynin and tolterodine as anticholinergic relaxation for urge
    - Catheterization and cause treatment for overflow
    - These are not individualized treatment instructions
- The ten-item micturition review tests hypogastric, pelvic, and pudendal roles, pontine storage suppression, the **approximately 200 mL urge landmark**, stress leakage, and sacral sensory-loss overfilling
    - The instructor says micturition will appear on the Thursday physiology quiz

#### Volume landmarks

- Around **200 mL** pelvic stretch afferents can elicit short sacral reflex detrusor contractions
    - Continued filling produces stronger, more frequent, self-regenerative waves because contraction increases sensory input
- The visual review depicts approximate first sensation at **150–200 mL** and strong urge at **400–600 mL**
- The professor's guide describes an external-sphincter override with extreme fullness over **800–1,000 mL**
- These are different landmarks, not a single full-bladder cutoff
- Higher centers and the pudendal external sphincter can suppress or interrupt voiding, and abdominal pressure can recruit the reflex even at lower volume

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R11 - Guide photo 25.webp|520]]

*Lecture Slides Photos, R11 · Cystometrogram showing filling pressure and micturition contractions*

#### Retrieval prompts

- Which three nerves and receptor groups dominate bladder storage versus voiding
- Why can a suprasacral lesion produce either urge or overflow
- What separates a cough-induced leak from retention with high residual urine

*Further reading:* [[R10 Renal Physiology Lecture Review (Physiology) - Detailed Notes|R10]] (RLS pp. 40–42 · Lecture Slides pp. 29–30 · transcript p. 22) · [[R11 Micturition (Self-Study) - Detailed Notes|R11]] (Self-Study Guide pp. 5–8 · user visual review pp. 8–11 · BB pp. 23–24 · R11 Self-Study Guide p. 7) · [[R13 Physiologist and Physician Mini-Case Study Review (Physiology) - Detailed Notes|R13 case review]] (Quiz pp. 2–5 · transcript p. 1) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Topics/Renal - Clinical|Renal - Clinical]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/Micturition and Bladder Control|Micturition and Bladder Control]]

## 4. Presentations, diagnostics, and stones

*Recognize the region, read the sample, choose the study, and link the finding to a presentation.*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["<b>Urine and clinical pattern</b>"] --> B["<b>Imaging</b><br/>by question"] --> C["<b>Biopsy</b><br/>LM, IF, EM"] --> D["<b>Presentation label</b><br/>not a diagnosis"]
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class A,B,C,D a
```

*Schematic · how the concepts in this domain connect*

| Presentation or finding | Pattern | Concept |
|---|---|---|
| **Nephritic** | Acute hematuria, falling GFR, hypertension, RBC casts | [[Renal/Other/Study Material/Concepts/Nephritic versus Nephrotic Presentations\|Nephritic versus nephrotic]] |
| **Nephrotic** | Over 3.5 g/day protein, hypoalbuminemia, edema, lipiduria | [[Renal/Other/Study Material/Concepts/Urinalysis Pattern Localization\|Urinalysis]] |
| **ATN** | Muddy-brown casts, urine Na 50, FENa 3% | [[Renal/Other/Study Material/Concepts/From Hypoperfusion to Acute Tubular Injury\|Hypoperfusion to ATN]] |
| **Crescents** | Linear IgG, pauci-immune, or granular IF | [[Renal/Other/Study Material/Concepts/Glomerular Biopsy Pattern Logic\|Biopsy pattern logic]] |
| **Stones** | Material determines prevention | [[Renal/Other/Study Material/Concepts/Stone Type and Urine Chemistry\|Stone chemistry]] |


### Renal Histology Recognition

> [!question] Central question
> - How can a renal histology field be identified without relying on one ambiguous feature
> - **Identify the region first, then epithelium, luminal appearance, and neighboring structures**

#### Recognition framework

| Step | Source-supported discriminator |
|---|---|
| **Locate the field** | **Corpuscles** versus **thin limbs and vasa recta** |
| **Separate cortical tubules** | Proximal **brush border and less clear lumen** versus distal **clear lumen without brush border** |
| **Orient the corpuscle** | **Urinary pole** opens into proximal tubule, **vascular pole** contains the arteriolar relationship or macula densa |
| **Resolve a vessel** | Trace its connection before deciding afferent versus efferent |
| **Separate medullary tubules** | Thin squamous wall, thick mitochondria-rich cuboidal segment, or collecting duct with distinct cell borders |

- Renal corpuscles establish cortex, and thin limbs and vasa recta support medulla in the supplied fields
- **A medullary ray remains a cortical structure**
- A proximal profile usually has greater outer diameter, fewer visible nuclei, and a less clean lumen
    - More proximal than distal profiles appear because the proximal segment is longer
    - These are combined recognition clues, not absolute cutoffs
- Within the tuft, nuclei may belong to mesangial or endothelial cells rather than podocytes
    - Locate podocytes on the visceral side of urinary space and the squamous parietal layer outside it
- **Crowded nuclei in the terminal distal straight segment identify the macula densa** at the vascular pole
- **Ureter** is folded transitional epithelium around a stellate lumen
- **Bladder** shows dome-shaped, sometimes binucleate umbrella cells and interwoven muscle with dense irregular connective tissue

![[Renal/Other/Media/R1 - Normal Anatomy (Nephrons and Vasa Recta) - Diagram.webp|520]]

*R1 · Normal anatomy of nephrons and vasa recta*

#### Retrieval prompts

- Establish cortex or medulla before naming a tubule
- Explain which paired features distinguish proximal and distal tubules
- Trace the urinary pole and vascular pole separately

*Further reading:* [[R1 Kidney Structure, Renal Histology and Osmolarity - Detailed Notes|R1]] (S4 pp. 1–5 · S7 pp. 2–10 · S8 pp. 2–14, the course's normal-histology examples and not disease criteria) · [[Renal/Other/Study Material/Topics/Renal - Diagnostics|Renal - Diagnostics]] · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/Renal Histology Recognition|Renal Histology Recognition]]

### Renal Biopsy Modalities

> [!question] Central question
> - Why does a renal biopsy need cortex and three different microscopic preparations
> - **Structure, immune-target distribution, and ultrastructure answer different questions**

#### Methods

| Method | Handling | What it adds |
|---|---|---|
| **LM** | **Formalin** | Surveys glomeruli, tubules, interstitium, and vessels for acute and chronic structural injury<br>**PAS** emphasizes boundaries and **Jones silver** outlines GBM and capillary loops |
| **IF** | **Michel's solution** | Fluorophore-tagged antibodies reveal retained IgG, IgA, IgM, C3, C1q, κ, λ, albumin, or fibrin signal after washing |
| **EM** | **Paraformaldehyde and glutaraldehyde** | Higher-resolution deposits and podocyte, endothelial, or GBM abnormalities |

- **The cortex supplies glomeruli**, so the core must include it to assess many kidney pathologies
- The course schematic gives a small glomerulus-containing piece for EM, a somewhat larger one for IF, and the remainder for LM
    - It is not an invariant allocation ratio
- The **1–3 cm core** may show capsule and fat, cortex with reddish rounded glomeruli, and medulla
- Ultrasound, or sometimes CT, can guide sampling toward cortex while avoiding deep larger vessels

#### Normal fields

- **Normal PAS**
    - Tubules are close together without fibrosis or inflammation
    - Glomerular capillary loops remain patent
    - The mesangium is not expanded
    - Bowman space is not hypercellular
- **Normal Jones silver** shows loops as **smooth ribbons**, and later diseases may produce spikes or craters

#### Retrieval prompts

- Which cortical structure makes cortex essential to a glomerular biopsy
- Which preparation asks whether Ig, complement, or light chains are deposited, and which resolves podocyte and GBM ultrastructure
- What makes the shown PAS and Jones-silver fields normal

*Further reading:* [[R14 Intro to Renal Pathology - Detailed Notes|R14 detailed notes]] (RLS pp. 5–16 · transcript pp. 1–3) · [[Renal/Other/Study Material/Topics/Renal - Pathology|Renal - Pathology]] · [[Renal/Other/Study Material/Topics/Renal - Diagnostics|Renal - Diagnostics]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/Renal Biopsy Modalities|Renal Biopsy Modalities]]

### Glomerular Biopsy Pattern Logic

> [!question] What changes when LM, IF, and EM are read together?
> - **LM** establishes proliferation, necrosis, crescents, and chronic scarring
> - **IF** asks whether injury is granular immune-complex, C3 dominant, linear anti-GBM, or pauci-immune
> - **EM** localizes deposits and separates dense intramembranous material, subepithelial humps, and inherited GBM changes
> - **Neither a hump nor a crescent alone identifies etiology**

#### Pattern table

| LM or clinical entry | IF question | EM and context refinement |
|---|---|---|
| **Endocapillary neutrophils after infection** | Granular IgG and C3 | **Subepithelial humps support postinfectious GN** |
| **Mesangial proliferation and hematuria** | Mesangial IgA | Mesangial deposits, and consider systemic IgA vasculitis clinically |
| **MPGN or active GN** | C3 dominant, little Ig | Dense intramembranous DDD versus variable C3GN deposits |
| **Necrotizing crescents** | **Linear IgG and C3** | **Anti-GBM**, with no dense complexes |
| **Necrotizing crescents** | **Pauci-immune** | ANCA context, with no dense complexes |
| **Hematuria with minimal immune staining** | No significant immune deposits | Basket-weave **Alport** versus thin GBM |
| **Variable lupus class** | Classic full house, not obligatory | Deposit location and chronicity classify the lesion |

- **MPGN is a double-contour and proliferative pattern**, whereas **RPGN is a rapid clinical course**

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 62.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 63.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R18 · Granular immunofluorescence pattern of immune complexes* | *Lecture Slides Photos, R18 · Linear immunofluorescence pattern along the GBM* |

#### Applying the logic

- **Ten blinded-style workshop cases**
    - Four nephritic patterns share possible crescents but diverge at IF and context
        - Pauci-immune ANCA
        - Linear-IgG anti-GBM
        - Mesangial-IgA IgA nephropathy or vasculitis
        - Exudative granular immune-complex GN after *S. pyogenes*
    - The proteinuric branch separates **PLA2R granular capillary-wall IgG with subepithelial deposits**, **diabetic nodules without deposits**, and **segmental sclerosis with diffuse podocyte effacement**
    - The non-glomerular branch identifies vascular fibrin thrombi and eosinophilic interstitial inflammation
- **Conditional cases without a reported biopsy**
    - The pulmonary–renal case predicts crescents across competing RPGN causes, then asks IF to distinguish linear anti-GBM, granular immune-complex lupus, and pauci-immune ANCA patterns
    - Anti-GBM antibodies and PR3/MPO-ANCA are proposed tests, not reported results
    - The childhood nephrotic case predicts normal LM, negative IF, and diffuse foot-process effacement for minimal change disease
    - Keep both as expected patterns, not observed pathology
- **Handout review**
    - Crescentic injury is grouped by IF into pauci-immune ANCA, linear anti-GBM, and granular immune-complex patterns
    - EM location then separates **postinfectious irregular subepithelial humps** from **membranous uniform subepithelial deposits** and mesangial IgA
    - It uses legacy MPGN type I and type II wording, which is not assumed to be the exact current equivalent
    - This is a handout-only connection because no RLS was supplied

*Further reading:* [[R18 Renal Pathology - Glomerular Diseases (Part 1) (Nephritic Diseases) (Pathology) - Detailed Notes|R18]] (RLS pp. 20–40, 45–87 · transcript pp. 3–17) · [[R14 Intro to Renal Pathology - Detailed Notes|R14 biopsy foundations]] · [[R34 Renal Pathology - Renal Diseases - Slide Review - Detailed Notes|R34]] (RLS pp. 9–96 · Lecture Slides pp. 68–69) · [[R37 Clinical Nephrology Case Studies (SEA Session) - Detailed Notes|R37]] (RLS pp. 16–20, 30–31) · [[R40 Renal Diseases Review Notes - Detailed Notes|R40 handout notes]] (Handout pp. 12–17)

*Individual note* [[Renal/Other/Study Material/Concepts/Glomerular Biopsy Pattern Logic|Glomerular Biopsy Pattern Logic]]

### Nephritic versus Nephrotic Presentations

> [!question] Central question
> - How do the nephritic, nephrotic, and RPGN labels differ from one another and from a pathologic diagnosis
> - **All are clinical and laboratory presentations**, and none names one unique disease or biopsy pattern

#### Definitions

| Presentation | Course definition | Qualification |
|---|---|---|
| **Nephritic** | **Acute hematuria, diminished GFR, mild-to-moderate proteinuria, hypertension** | Active endocapillary hypercellularity, tuft fibrinoid necrosis, or cellular crescents can disrupt capillaries and lead to urinary RBCs and casts |
| **RPGN** | Nephritic syndrome with **rapidly declining GFR**, illustrated as halving within three months | IgA nephropathy, ANCA-associated GN, or anti-GBM disease may produce this course, but do not always do so |
| **Nephrotic** | **Proteinuria over 3.5 g/day, hypoalbuminemia, edema, hyperlipidemia or lipiduria** | Nephrotic-range proteinuria alone need not produce the full syndrome |

- **Nephritic emphasizes bleeding and reduced filtration**, and **nephrotic emphasizes heavy protein loss with systemic consequences**
- **RBC casts support glomerular bleeding**, whereas dysmorphic urinary RBCs alone are not very sensitive or specific
- Incidental hematuria or proteinuria may reflect subtle glomerular disease, but lower genitourinary lesions must also be excluded
- Nephrotic hypercoagulability comes from urinary **antithrombin III and protein C and S losses**
- MPGN allows nephritic–nephrotic overlap, and nephritic disease can have unusually heavy proteinuria
- The rapid renal-failure label is a tempo category, and crescents require a separate etiologic IF and EM reading

#### Presentation versus etiology in cases

| Case | Findings | Conclusion |
|---|---|---|
| **2** | Rapidly worsening creatinine, dysmorphic RBCs, RBC casts | Pulmonary–renal cause **remains unproven** without serology or biopsy |
| **4** | Protein 7.6 g/day, albumin 1.8 g/dL, edema, cholesterol 450 mg/dL, lipiduria | **Full nephrotic pattern**, and the answer favors minimal change disease |
| **5** | Protein 4.2 g/day, small kidneys, 16 years of proteinuria | **Chronic scarring is central**, and membranous versus FSGS remains a differential |

#### Retrieval prompts

- Which syndrome has acute hematuria and declining GFR, and which has over 3.5 g/day proteinuria plus systemic features
- Why is RPGN not itself an etiology or one histologic diagnosis
- Why does nephrotic-range proteinuria not always establish nephrotic syndrome

*Further reading:* [[R14 Intro to Renal Pathology - Detailed Notes|R14 detailed notes]] (RLS pp. 23–26 · transcript pp. 3–4) · [[R37 Clinical Nephrology Case Studies (SEA Session) - Detailed Notes|R37 case studies]] (RLS pp. 14–20, 27–37) · [[R40 Renal Diseases Review Notes - Detailed Notes|R40 handout notes]] (Handout pp. 9–14, handout-only source) · [[Renal/Other/Study Material/Topics/Renal - Pathology|Renal - Pathology]] · [[Renal/Other/Study Material/Topics/Renal - Clinical|Renal - Clinical]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/Nephritic versus Nephrotic Presentations|Nephritic versus Nephrotic Presentations]]

### Urinalysis Pattern Localization

> [!question] What does a dipstick result mean after specific gravity and microscopy are considered
> - **Read SG, protein or UPC, blood, cell morphology, and casts as a pattern**, not one result at a time

#### Dipstick rules

- The protein pad **chiefly detects albumin**, and its concentration depends on urine dilution
    - A negative albumin pad can miss low-molecular-weight tubular protein
- **A blood-positive pad indicates heme chemistry, not necessarily intact red cells**
- Urine color alone is a weak discriminator

#### Pattern table

| Pattern | Localization |
|---|---|
| **First-morning UPC under 0.2, upright 0.2 or more but under 1** | **Orthostatic proteinuria** rather than persistent nonorthostatic protein loss |
| **Dysmorphic RBCs, protein, RBC casts** | Strong **glomerular or nephritic** clue, and the brown-urine child with low C3 favors PIGN |
| **Eumorphic RBCs without significant protein or casts** | Consider nonglomerular bleeding such as stone, infection, trauma, obstruction, or tumor |
| **Blood pad positive, no RBCs** | Consider **hemoglobinuria or myoglobinuria**, using the clinical context |
| **Muddy-brown cast or WBC cast** | **Tubular injury (ATN)** or **tubulointerstitial inflammation**, respectively |

- RBC casts support glomerular bleeding, and the RLS gives a broader tubular-bleeding mechanism, so avoid an absolute inference
- The presentation labels (nephritic versus nephrotic) are supported by the sediment and UPC clues without replacing biopsy or etiologic workup

#### Cases

- **Five-case review**
    - A **4⁺ heme pad with only 2–5 RBC/HPF after exertion** points toward myoglobinuric tubular injury
    - **Dysmorphic RBCs and rare RBC casts with 1.5 g/day protein** point toward glomerular RPGN
    - **WBC casts after new pantoprazole** point toward interstitial nephritis
    - **Oval fat bodies and fatty casts with 7.6 g/day protein** accompany childhood nephrosis
    - These patterns guide a differential rather than proving a cause alone
- **Handout review**
    - Red-brown heme-positive urine without microscopic RBCs suggests free hemoglobin or myoglobin
    - Dysmorphic RBCs or RBC casts favor glomerular bleeding
    - The dipstick 1+ to 4+ ranges are spot concentrations in mg/dL and cannot be reliably converted to g/day without accounting for dilution and volume
- **Mixed-shock case**
    - Muddy-brown casts, urine Na 50 mEq/L, FENa 3%, osmolality 300 mOsm/L, and urine/plasma creatinine 11 collectively support intrinsic tubular injury
    - Difficult catheterization may explain 15–20 RBC/HPF
    - **Absent urine eosinophils makes AIN less likely but does not rule it out**
    - SG 1.030 and modest measured osmolality should be read together

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 93.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 96.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R15 · RBC cast on urine microscopy (arrow)* | *Lecture Slides Photos, R15 · Eumorphic red cells in non-glomerular hematuria* |

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 94.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 95.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R15 · Fatty cast with oval fat body (OFB)* | *Lecture Slides Photos, R15 · Coarsely granular (muddy brown) casts* |

#### Retrieval prompts

- Why can a negative protein dipstick coexist with tubular proteinuria
- What changes when the blood pad is positive but microscopy finds no RBCs
- Which sediment clue most strongly supports the glomerular interpretation in the child case

*Further reading:* [[R15 Urinalysis - Detailed Notes|R15]] (RLS pp. 7–8, 11, 15, 17–28) · [[R14 Intro to Renal Pathology - Detailed Notes|R14]] (RLS clinical-presentation section) · [[R37 Clinical Nephrology Case Studies (SEA Session) - Detailed Notes|R37]] (RLS pp. 3, 14–17, 21–23, 27–30) · [[R40 Renal Diseases Review Notes - Detailed Notes|R40 handout notes]] (Handout pp. 5–7, handout-only source) · [[R38 Nephrology Clinical Case Discussion - Detailed Notes|R38]] (RLS pp. 17–20 · Lecture Slides pp. 17–20) · [[Renal/Other/Study Material/Topics/Renal - Diagnostics|Renal - Diagnostics]] · [[Renal/Other/Study Material/Topics/Renal - Pathology|Renal - Pathology]]

*Individual note* [[Renal/Other/Study Material/Concepts/Urinalysis Pattern Localization|Urinalysis Pattern Localization]]

### From Hypoperfusion to Acute Tubular Injury

> [!question] Central question
> - How can one patient have initial prerenal physiology and later intrinsic tubular injury
> - **The course is not a forced choice between prerenal and intrinsic** throughout the whole hospital stay

#### Pathway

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

#### Stages and clues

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

#### Retrieval prompts

- Why does heart failure provoke sodium retention despite edema
- Which urine and sediment findings point from initial hypoperfusion toward tubular damage
- Why can urine output overshoot during ATN recovery

*Further reading:* [[R38 Nephrology Clinical Case Discussion - Detailed Notes|R38 case]] (RLS pp. 8, 11, 17–20, 24–27 · Lecture Slides pp. 18–19, 24) · [[Renal/Other/Study Material/Topics/Renal - Diagnostics|Renal - Diagnostics]] · [[Renal/Other/Study Material/Topics/Renal - Pathology|Renal - Pathology]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]] · [[Renal/Other/Study Material/Concepts/Fluid Compartment and EABV Reasoning|EABV Reasoning]]

*Individual note* [[Renal/Other/Study Material/Concepts/From Hypoperfusion to Acute Tubular Injury|From Hypoperfusion to Acute Tubular Injury]]

### Choosing Renal Imaging by Question

> [!question] What does each modality answer that the others cannot?
> - **Ultrasound** is the first nonionizing structural and flow look
> - **CT** is the lecture's renal-mass standard
> - A **nuclear study** asks how the kidneys function, whether cortex is scarred, or whether a dilated unit drains
> - **Biopsy** answers the histologic question that size and echogenicity cannot

#### Question-to-modality map

| Question | Lecture-supported route |
|---|---|
| Is there **hydronephrosis** or abnormal graft or renal blood flow | **Ultrasound and Doppler first** |
| What is the detailed vascular or ureteral course | **CTA, MRA, or CT and MR urography** |
| Is the renal cortex **scarred** despite a normal ultrasound | **DMSA cortical imaging** |
| How well does a graft or dilated unit perfuse, function, or drain | **DTPA or MAG3**, and sometimes furosemide-augmented renography |
| What glomerular or interstitial lesion is driving renal failure | **Cortical biopsy** with adequate glomeruli |

- Imaging guides location and urgency, but a bright thin adult renal cortex does not specify the medical renal diagnosis
- **Central UPJ dilation and peripheral multicystic dysplasia** are different image patterns
- R25 explicitly deprioritizes memorizing exact DTPA and DMSA distinctions while retaining **why a functional study is chosen**

#### Retrieval prompts

- Why can DMSA find a scar when ultrasound was normal
- What image question requires biopsy rather than another structural scan
- Why does mapping accessory renal arteries matter after trauma

*Further reading:* [[R25 Renal Imaging - Part 1 (Radiology) - Detailed Notes|R25]] (RLS pp. 2, 18–31 · transcript pp. 1–10, 6–7) · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Renal Running Study Guide]] · [[Renal/Other/Study Material/Topics/Renal - Diagnostics|Renal - Diagnostics]]

*Individual note* [[Renal/Other/Study Material/Concepts/Choosing Renal Imaging by Question|Choosing Renal Imaging by Question]]

### CKD Endocrine Consequences

> [!question] Central question
> - Why can advanced kidney disease lower both hemoglobin and calcium even when filtration is not the only issue
> - **The kidney is an endocrine organ**, and CKD can impair erythropoietin and calcitriol production in parallel

#### Rapid answer

| Renal source | Product and action | CKD consequence |
|---|---|---|
| **Cortical peritubular and interstitial fibroblasts** | Basal and hypoxia-stimulated **erythropoietin** → marrow erythropoiesis | **Anemia** with lower RBC generation, hemoglobin, RBC count, and hematocrit |
| **Proximal tubule** | 25-hydroxyvitamin D → **1,25-dihydroxyvitamin D (calcitriol)** | **Less active vitamin D**, lower GI calcium uptake, and possible hypocalcemia |

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    K["<b>CKD</b>"] --> E["↓ erythropoietin"] --> A["<b>Anemia</b>"]
    K --> V["↓ proximal 1α-hydroxylation"] --> C["↓ calcitriol → ↓ GI Ca²⁺ uptake"] --> H["<b>Hypocalcemia</b>"]
    classDef start fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class K start
    class E,V,C proc
    class A,H out
```

*Schematic · two parallel endocrine failures in CKD*

- The nephrologist distinguishes a **liver-produced and stored 25-hydroxy form** from kidney-mediated on-demand activation
- **Anemia is frequent in advanced disease, not universal in all CKD patients**
- Recombinant erythropoietin, iron, and active calcitriol are treatment context, not a patient treatment plan
- Harry's case in the physiologist and physician mini-cases asks for these two parallel consequences

#### Retrieval prompts

- Which renal cells make erythropoietin, and what tissue responds
- Which organ stores the 25-hydroxy precursor, and which renal enzyme creates calcitriol
- Why might CKD cause anemia and hypocalcemia together

*Further reading:* [[R13 Physiologist and Physician Mini-Case Study Review (Physiology) - Detailed Notes|R13]] (RLS pp. 5–10 · transcript pp. 3–6 · Lecture Slides pp. 5–6) · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Topics/Renal - Clinical|Renal - Clinical]] · [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]

*Individual note* [[Renal/Other/Study Material/Concepts/CKD Endocrine Consequences|CKD Endocrine Consequences]]

### Stone Type and Urine Chemistry

> [!question] Why does the same urinary abnormality not imply the same prevention plan for every stone former
> - **First ask what material actually formed**
> - Urinary calcium, oxalate, citrate, uric acid, pH, flow, and infection interact, and isolated abnormal values need the stone context

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    C["<b>Calcium stone</b><br/>excess Ca²⁺ or oxalate<br/>uric-acid nidus<br/>low citrate"] --> CP["Add <b>citrate</b><br/>adequate dietary calcium"]
    U["<b>Uric acid</b><br/>acidic urine<br/>pH 5–5.5"] --> UP["<b>Potassium citrate</b><br/>may dissolve existing stones"]
    Y["<b>Cystinuria</b><br/>proximal COLA defect"] --> YP["Water, alkalinization,<br/>thiol drugs"]
    S["<b>Struvite</b><br/>urease-positive infection<br/>↑ urine pH"] --> SP["Clear infection and<br/>residual fragments"]
    classDef src fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class C,U,Y,S src
    class CP,UP,YP,SP out
```

*Schematic · stone material determines the prevention plan*

#### Stone types

- **Calcium stones** may involve excessive calcium and oxalate substrate, a uric-acid nidus, or inadequate citrate inhibitor
    - **Citrate addition and adequate dietary calcium can help**, while low calcium intake may increase intestinal oxalate absorption
- **Uric acid** precipitation depends strongly on acidic urine
    - The pH 5–5.5 example motivates **potassium citrate alkalinization**, which may dissolve existing uric-acid stones
- **Cystinuria** is a proximal **COLA** transporter defect
    - Cystine is the poorly soluble disulfide-linked member, so water, alkalinization, and thiol drugs target a different mechanism
- **Struvite** follows urease-positive infection that raises urine pH
    - Infection and residual stone fragments require clearance, not merely more citrate

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 97.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 98.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R15 · Calcium oxalate crystals (envelope shape)* | *Lecture Slides Photos, R15 · Struvite crystals (coffin-lid shape)* |

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 99.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 100.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R15 · Cystine crystals (hexagonal)* | *Lecture Slides Photos, R15 · Uric acid crystals (rhomboid)* |

#### Retrieval prompts

- Which stone can dissolve when acidic urine is alkalinized
- Why does a normal-calcium diet differ from a low-calcium diet for calcium oxalate recurrence
- Why is a urease-positive struvite stone not managed like a uric-acid stone

*Further reading:* [[R33 Stones & Obstruction (Urology) - Detailed Notes|R33]] (RLS pp. 35–47 · Lecture Slides pp. 21–26 · transcript pp. 11–12) · [[Renal/Other/Study Material/Topics/Renal - Clinical|Renal - Clinical]] · [[Renal/Other/Study Material/Drugs/Potassium Citrate|Potassium Citrate]]

*Individual note* [[Renal/Other/Study Material/Concepts/Stone Type and Urine Chemistry|Stone Type and Urine Chemistry]]

## Related

[[Renal/Other/Study Material/Concepts/Renal Concept Index|Concept Index]] · [[Renal/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]] · [[Renal/Other/Study Material/Topics/Renal Topics Index|Topics Index]]
