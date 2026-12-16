---
title: Renal - Comprehensive Study Guide
type: comprehensive-study-guide
system: Renal
status: complete
source: Renal/Study Material/Study Guide/Renal - Running Study Guide.md
scope: full-renal-system
cssclasses:
  - renal-guide
---

# Renal comprehensive study guide

> [!abstract] How to use this guide
> - Start here for the integrated, topic-organized review
> - Use the linked **Concept** and **Topic** notes for depth, **Integration** notes for cross-domain reasoning, and the canonical **lecture detailed notes** for source-grounded orientation
> - Original lecture images keep their source captions
> - Figures labeled *Schematic* were drawn for this guide from the same course facts and are not to scale
> - **Bold** marks high-yield points such as course-emphasized mechanisms, thresholds, discriminators, and board-style clues

## 1. Kidney map, histology, and solution language

### Nephron vessels and the filtration barrier

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart LR
    A1["<b>Blood</b>: afferent<br/>arteriole"] --> G1["Glomerular<br/>capillaries"] --> E1["Efferent<br/>arteriole"]
    E1 --> P1["Peritubular capillaries<br/>(reabsorption)"]
    E1 --> V1["Medullary vasa recta"]
    F1["<b>Filtrate</b>: fenestrated<br/>endothelium"] --> F2["Fused basement<br/>membrane"] --> F3["Podocyte slit<br/>diaphragm"] --> F4["Urinary pole<br/>→ tubule"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class A1,G1,E1,F1,F2,F3 proc
    class P1,V1,F4 out
```

*Schematic · blood path versus filtrate path through the nephron*

- About one million nephrons per kidney have glomeruli in the cortex, including juxtamedullary nephrons with long loops descending into the medulla
- The second capillary bed (peritubular capillaries or vasa recta) supports reabsorption
    - It is **not** a second glomerular filter
- **At a matched size, positively charged molecules are more filterable** than neutral molecules, which are more filterable than negatively charged molecules
    - Increasing size reduces filterability, but small negative solutes can still cross
    - The size-and-charge filterability graph is a key recognition image
- **Trace a vessel to its parent artery before labeling it afferent**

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

*Schematic · glomerular filterability falls with size and is ordered cationic > neutral > anionic at a matched size*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R1 - Guide photo 02.webp|340]]

*Lecture Slides Photos, R1 · Nephron vessels and the second capillary bed*

![[Renal/Other/Media/R1 - Normal Anatomy (Nephrons and Vasa Recta) - Diagram.webp|520]]

*R1 · Normal anatomy of nephrons and vasa recta*


### Histology recognition

| Field clue | Identification |
|---|---|
| Corpuscle | **Cortex** |
| Brush border, less clear lumen | **Proximal convoluted tubule** |
| Clearer lumen, no brush border | **Distal convoluted tubule** |
| Crowded nuclei at the vascular pole | **Macula densa** |
| Thin squamous tubule in medulla | **Thin limb** |
| Clear epithelial boundaries in medulla | **Collecting duct** |

Distinguish the urinary pole leading to the proximal tubule from the vascular pole.

### Osmoles, tonicity, and charge

| Solute | Osmoles per mole (course examples) |
|---|:--:|
| Glucose | 1 |
| NaCl | 2 |
| MgCl₂ | 3 |

- Osmolality is per kilogram of solvent
    - Osmolarity is per liter of solution
- **Tonicity depends on *effective* solutes** across the specified membrane rather than total osmoles alone
- **Hypertonic fluid shrinks cells, hypotonic fluid swells them, and isotonic fluid causes no net cell-volume change**
    - **Glucose may act as an effective osmole when insulin is absent**
- Charge concentration is separate from particle concentration

$$
\mathrm{mEq/L}=\mathrm{mmol/L}\times|z|
\qquad\Rightarrow\qquad
2.5\ \mathrm{mmol/L\ Ca^{2+}}\times 2 = 5\ \mathrm{mEq/L}
$$

- The 2.5 mmol/L Ca²⁺ example is 5 mEq/L, **not** twice as many osmotic particles

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R1 - Guide photo 03.webp\|330]] | ![[Renal/Other/Media/R1 - Tonicity.jpg\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R1 · Hypertonic, hypotonic, and isotonic effects on a cell* | *R1 · Tonicity diagram* |

*Further reading:* [[Renal/Study Material/Concepts/Glomerular Filtration Selectivity|filtration selectivity]] · [[Renal/Study Material/Concepts/Renal Histology Recognition|histology recognition]] · [[Renal/Study Material/Concepts/Osmoles, Tonicity and Milliequivalents|osmoles, tonicity, and milliequivalents]] · [[Renal/Lecture/R1 - Kidney Structure, Renal Histology and Osmolarity/R1 - Detailed Notes|R1 detailed notes]]

## 2. Compartments, losses, and effective arterial filling

*With the nephron and solute vocabulary fixed, the next question is where body water sits and how losses redistribute it.*

![[Renal/Other/Media/Study Guide Diagrams/Renal - Body Water Compartments.excalidraw.svg|680]]

*Schematic · course reference compartments (70 kg adult): volumes, electrolytes, osmolality, and tonicity effects*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R2 - Guide photo 05.webp|380]]

*Lecture Slides Photos, R2 · Reference ECF and ICF electrolyte concentrations*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R2 - Guide photo 04.webp|660]]

*Lecture Slides Photos, R2 · Compartment shifts after adding fluids of different tonicities*


- For the 70 kg reference adult, total body water is about 42 L, with 28 L intracellular and 14 L extracellular
    - ECF contains approximately Na⁺ 140, Cl⁻ 100, and K⁺ 4 mEq/L
    - ICF contains Na⁺ 15, Cl⁻ 10, and K⁺ 140 mEq/L
- Both principal spaces equilibrate near **290 mOsm/kg water**
- **Total body water, ECF volume, and effective arterial blood volume (EABV)** answer different questions
- **Isotonic infusion expands ECF without a net transcellular shift**
    - Hypertonic infusion shrinks cells, and hypotonic infusion swells them

### What each type of fluid loss does

| Loss | Remaining ECF Na⁺ / osmolality | Cell-water shift | Arterial-filling effect |
|---|---|---|---|
| **Hypotonic fluid loss** | Rises | ICF → ECF | Shift partly buffers EABV |
| **Isotonic fluid loss** | Approximately stable | No net shift | EABV can fall substantially |
| **Relatively Na⁺-predominant loss** | Falls | ECF → ICF | EABV can fall substantially |

- **Hypotonic *fluid lost* therefore leaves a *hyperosmotic* body fluid**
- Rick's ICF-to-ECF water shift partly protected EABV
- Mr. Krank versus Rick compares isosmotic diarrhea with hypotonic sweat loss
    - They yield distinct tonicity, cell-water shifts, EABV, RBC-size, and hematocrit predictions
- **Hypovolemic shock** is severe blood or fluid loss that reduces effective perfusion
    - It can cause tissue hypoxia, lactate accumulation, and AKI
    - Cardiogenic, mechanical-obstructive, neurogenic, septic, and anaphylactic shock are background comparisons only

| Course case | Loss | Weight loss | Na⁺ (mEq/L) | BP | RBC size | Hematocrit |
|---|---|:--:|:--:|:--:|---|---|
| Mr<br>Krank | Isotonic diarrhea | 12% | 140 | 87/59 (standing) | Stable | Raised |
| Rick | Hypotonic sweat | 6.4% | 151 | 118/78 | Shrunk (hyperosmotic) | Unchanged *if* shrinkage is proportional to blood-volume loss |

- Both had hemoconcentrated RBCs
    - **Do not confuse RBC count with hematocrit**
- In the course model, isosmotic diarrhea leaves RBC size stable and raises hematocrit, whereas hyperosmotic sweat shrinks RBCs

> [!note] Scope
> - These are course cases, not rules for all diarrhea or a patient-specific fluid protocol
> - A single standing BP does not prove a formal orthostatic change

### Daily water balance

- The average reference adult takes in and loses about 2.5 L/day
- In the elevator example there is no intake, 500 mL/day obligatory urine, 300 mL/day metabolic water, and 1.5 L/day total output

$$
1.5\ \mathrm{L/day\ output}-0.3\ \mathrm{L/day\ metabolic\ water}=1.2\ \mathrm{L/day\ net\ loss}
$$

- In the plotted dietary example, sodium excretion lags a change in intake by about three days, transiently changing water retention and pressure
- The arterial fraction in the quiz is 15% of blood

*Further reading:* [[Renal/Study Material/Concepts/Fluid Compartment and EABV Reasoning|fluid compartments and EABV]] · [[Renal/Study Material/Integration/From Osmoles to Volume Contraction|osmoles to volume contraction]] · [[Renal/Lecture/R2 - Fluid Regulation & Fluid Compartments (Physiology)/R2 - Detailed Notes|R2 detailed notes]] · [[Renal/Lecture/R13 - Physiologist and Physician Mini-Case Study Review (Physiology)/R13 - Detailed Notes|R13 detailed notes]]

## 3. Filtration, clearance, flow, and resistance

*With compartments defined, filtration determines how much plasma enters the tubule, and clearance and flow concepts measure it.*

### The barrier and filtration forces

- Glomerular hydrostatic pressure (P<sub>gc</sub>) drives fluid out
    - Tubular hydrostatic pressure (P<sub>T</sub>) and glomerular oncotic pressure (π<sub>gc</sub>) oppose it

$$
P_{\mathrm{net}}=P_{gc}-P_{T}-\pi_{gc}
\qquad
60-18-32=10\ \mathrm{mmHg}
\qquad
\mathrm{SNGFR}=K_f\times P_{\mathrm{net}}
$$

```tikz
\usetikzlibrary{arrows.meta,calc}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth]
% scale 0.05 cm per mmHg
\def\s{0.05}
% outward column
\filldraw[fill=blue!15, draw=blue!70!black, thick] (0,0) rectangle (1.6,{60*\s});
\node[blue!70!black, align=center] at (0.8,{30*\s}) {$P_{gc}$\\60};
% opposing column
\filldraw[fill=orange!20, draw=orange!80!black, thick] (3.0,0) rectangle (4.6,{18*\s});
\filldraw[fill=red!15, draw=red!70!black, thick] (3.0,{18*\s}) rectangle (4.6,{50*\s});
\node[orange!60!black] at (3.8,{9*\s}) {$P_{T}$ 18};
\node[red!70!black] at (3.8,{34*\s}) {$\pi_{gc}$ 32};
% net column
\filldraw[fill=green!20, draw=green!50!black, thick] (6.0,0) rectangle (7.6,{10*\s});
\node[green!40!black, right] at (7.7,{5*\s}) {Net 10 mmHg};
\draw[dashed, gray] (1.6,{60*\s}) -- (6.0,{60*\s});
\draw[dashed, gray] (4.6,{50*\s}) -- (6.0,{50*\s});
\draw[<->, thick] (5.3,{50*\s}) -- (5.3,{60*\s});
\node[above=2pt, align=center] at (0.8,{60*\s}) {Outward};
\node[below=3pt] at (0.8,0) {Filtration};
\node[below=3pt, align=center] at (3.8,0) {Opposition\\(18 + 32 = 50)};
\node[below=3pt] at (6.8,0) {Net outward};
\draw[thick] (-0.3,0) -- (8,0);
\end{tikzpicture}
\end{document}
```

*Schematic · worked-example forces across the glomerular capillary (mmHg)*

- The worked example is 60 − 18 − 32 = 10 mmHg, and single-nephron GFR = K<sub>f</sub> × net force
- Obstruction of Lucy's left ureter **raises P<sub>T</sub> and lowers ipsilateral GFR**
- **Solvent drag** depends on fluid filtration, solute concentration, and reflection coefficient (σ)

$$
J_s=\mathrm{SNGFR}\times C\times(1-\sigma)
$$

- A σ near zero permits passage
    - One near one restricts it
- **A protein-leaky barrier can raise urinary protein even while *total* GFR falls**
- Net pressures of 20 and 7 mmHg average to 13.5 mmHg
    - $\dfrac{20+7}{2}=13.5$

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R3 - Guide photo 06.webp|400]]

*Lecture Slides Photos, R3 · Labeled glomerular corpuscle and vascular pole*

![[Renal/Other/Media/R1 - Glomerular Filtration - Diagram.jpg|620]]

*R1 · Glomerular filtration diagram*


### Keep mass, volume, and marker assumptions separate

| Quantity | Course equation | Meaning |
|---|---|---|
| Urinary mass output | $\text{Excretion rate}=U_x\dot V$ | mass/time |
| Hypothetical plasma cleared | $C_x=\dfrac{U_x\dot V}{P_x}$ | volume/time |
| Freely filtered solute load | $\mathrm{GFR}\times P_x$ | solute filtered per time |
| Net tubular handling | $\text{Excretion}=\text{filtration}+\text{secretion}-\text{reabsorption}$ | what the tubule did |
| Filtration fraction | $\mathrm{FF}=\dfrac{\mathrm{GFR}}{\mathrm{RPF}}$ | fraction of plasma filtered |
| Blood versus plasma flow | $\mathrm{RBF}=\dfrac{\mathrm{RPF}}{1-\mathrm{Hct}}$ | plasma flow → blood flow |

- Only selected freely filtered, untransported markers have clearance approximating GFR in this course
    - **Inulin** is the comparison standard
    - **Creatinine clearance** slightly overestimates GFR because of mild secretion

| Clearance versus equally filtered inulin | Net tubular handling |
|---|---|
| **Lower | Net reabsorption** |
| **Higher | Net secretion** |

- **About 20% of delivered plasma is filtered in the teaching model**
    - Roughly 180 L/day is filtered, 178.5 L/day water reabsorbed, and 1.5 L/day excreted
- GFR ≥90 mL/min can be normal without other abnormalities
    - **CKD diagnosis requires persistence, so a single value is insufficient**
    - CKD is GFR below 60 mL/min/1.73 m² for at least three months in the source definition

| Measure | Course reference | Patient A (worked case) |
|---|---|:--:|
| GFR | ≈120–125 mL/min (healthy young adult) | 45 mL/min |
| Creatinine | 0.6–1.2 mg/dL | 4.3 mg/dL |
| BUN | 7–18 mg/dL | 47 mg/dL |
| Urinary protein | <0.15 g/day | 1.5 g/day |

| CKD stage | GFR (mL/min) |
|---|:--:|
| 1 | 120–90 |
| 2 | 90–60 |
| 3 | 60–30 |
| 4 | 30–15 |
| 5 (ESRD) | <15 |

- Stages 1 and 2 count as CKD only with other manifestations such as hematuria or a transplant history
    - Otherwise a GFR of ≥90 mL/min is usually considered normal

> [!example] Course case · Harry
> - Creatinine rises nonlinearly as GFR falls
> - Mild secretion makes creatinine clearance slightly overestimate GFR

> [!note] Scope
> - FENa and urine specific gravity appear in the teaching but are explicitly **not** on the in-house exam

### RPF, PAH, and arterioles

$$
\mathrm{RPF}\approx\frac{U_x\dot V}{[RP_x]-[RV_x]}
\qquad\qquad
C_{\mathrm{PAH}}=\frac{U_{\mathrm{PAH}}\dot V}{P_{\mathrm{PAH}}}\approx\mathrm{RPF}
\qquad\qquad
\mathrm{FF}=\frac{120}{600}=0.20
$$

- Renal Fick balance gives RPF when renal venous concentration is measured
- **Low-dose PAH clearance** approximates RPF because proximal secretion removes most PAH not filtered, *only while* renal-venous PAH is nearly zero and secretion is unsaturated
- **The course's PAH secretion maximum is 80 mg/min**
    - Once appreciable PAH remains in renal-vein plasma, clearance is not total RPF

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R4 - Guide photo 08.webp|680]]

*Lecture Slides Photos, R4 · Direction of RPF, glomerular pressure, GFR, and FF after arteriole changes*

| Isolated arteriole change | RPF | P<sub>gc</sub> | Initial GFR | FF |
|---|:--:|:--:|:--:|---|
| **Afferent constriction** | ↓ | ↓ | ↓ | Same or slight ↑ |
| **Afferent dilation** | ↑ | ↑ | ↑ | Same or slight ↓ |
| **Efferent constriction** | ↓ | ↑ | ↑ | ↑, unless severe oncotic limitation modifies GFR |
| **Efferent dilation** | ↑ | ↓ | ↓ | ↓ |

- Afferent changes can leave FF unchanged if GFR and RPF change proportionally
    - The professor says RPF commonly changes more, creating the small FF shifts shown
- **Retained protein raises π<sub>gc</sub> faster as RPF falls**
    - At P<sub>gc</sub> 60 and P<sub>T</sub> 18, local filtration stops when π<sub>gc</sub> reaches 42 mmHg
        - $60-18-42=0$
- The isolated filtration-fraction exercise *artificially fixes* GFR at 120 mL/min while RPF varies
    - Actual GFR would change with RPF

| RPF (mL/min) | GFR (fixed in exercise) | FF |
|:--:|:--:|:--:|
| 600 | 120 | 20% |
| 1,200 | 120 | 10% |
| 240 | 120 | 50% |

- Mr. Krank has a reduced-RPF tendency, not a measured RPF/GFR or a specified compensatory arteriole response

> [!example] Course case · Kathy
> - Fixed renal-artery stenosis can keep RPF low despite compensatory systemic hypertension
> - GFR and renal O₂ consumption rise together because filtered Na⁺ drives ATP-dependent reabsorption

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R4 - Guide photo 09.webp|520]]

*Lecture Slides Photos, R4 · Oncotic-pressure profiles along the glomerular capillary at different RPF*

### Autoregulation and tubuloglomerular feedback

- Between roughly 80 and 180 mmHg MAP, RPF and GFR show an *approximate*, not perfectly flat, plateau
    - Afferent myogenic contraction buffers higher pressure
    - Relaxation buffers lower pressure

```tikz
\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth]
% x: 1 cm = 40 mmHg ; plateau 80-180 mmHg
\draw[->, thick] (0,0) -- (7.4,0);
\node[below, yshift=-0.45cm] at (3.7,0) {Mean arterial pressure (mmHg)};
\draw[->, thick] (0,0) -- (0,4.2) node[above, align=center] {RPF and GFR};
\fill[blue!8] (2,0) rectangle (4.5,4.0);
\draw[dashed, gray] (2,0) -- (2,4.0);
\draw[dashed, gray] (4.5,0) -- (4.5,4.0);
\draw[very thick, blue!70!black] (0,0) -- (2,2.2) -- (4.5,2.7) -- (6.6,3.9);
\node[below] at (2,0) {80};
\node[below] at (4.5,0) {180};
\node[align=center, blue!50!black] at (3.25,3.5) {approximate plateau\\(not perfectly flat)};
\node[align=left, anchor=west, font=\footnotesize] at (0.15,3.0) {relaxation\\buffers\\lower pressure};
\node[align=right, anchor=east, font=\footnotesize] at (7.3,1.3) {myogenic\\contraction buffers\\higher pressure};
\end{tikzpicture}
\end{document}
```

*Schematic · RPF/GFR autoregulation plateau (approximate, so focus on direction rather than a calculation from the plot)*

- **Macula-densa tubuloglomerular feedback (TGF) senses NaCl delivery at the checkpoint and coordinates the two arterioles**
- The JGA consists of **macula-densa tubular cells, renin-releasing JG arteriolar cells, and extraglomerular mesangial cells**
    - The macula densa itself does **not** secrete renin

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R5 - Guide photo 11.webp|640]]

*Lecture Slides Photos, R5 · Juxtaglomerular apparatus cells and their anatomic positions*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    L["<b>Low pressure /<br/>low MD NaCl</b>"] --> LA["Afferent dilation<br/>nNOS → NO; COX-2 → PGE₂/PGI₂<br/>myogenic relaxation"]
    L --> LE["Efferent constriction (mild)<br/>JG renin → Ang II"]
    LA --> LO["Restore<br/>Pgc / GFR"]
    LE --> LO
    H["<b>High pressure /<br/>high MD NaCl</b>"] --> HA["Afferent constriction<br/>ATP → adenosine → A1<br/>myogenic contraction"]
    H --> HE["Less renin / Ang II<br/>permits efferent dilation"]
    HA --> HO["Reduce<br/>Pgc / GFR"]
    HE --> HO
    classDef trig fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class L,H trig
    class LA,LE,HA,HE proc
    class LO,HO out
```

*Schematic · tubuloglomerular feedback and myogenic responses to low versus high delivery*

- TGF stabilizes NaCl delivery *at the macula densa*, not necessarily final Na⁺ excretion
    - With excess dietary Na⁺, high-NaCl TGF becomes less sensitive, its set point can reset, and downstream reabsorption changes
- **Aldosterone is the principal downstream regulator**
    - ANP opposes it
- **Mild efferent-predominant Ang II can preserve GFR during low volume while increasing Na⁺ reabsorption**
    - Severe SNS/catecholamine/endothelin activation can instead constrict upstream vessels and lower both RPF and GFR
    - SNS is not intrinsic autoregulation
- NO and PGE₂/PGI₂ protect against basal constriction
    - **NSAID COX inhibition removes prostaglandin protection**
- Atrial stretch in high volume releases ANP, favoring GFR, lowering Na⁺ reabsorption, and blunting high-pressure TGF
- Severe diarrhea lowers perfusion before compensation
    - Afferent dilation/efferent constriction attempts cannot guarantee normal GFR
- The separate hemorrhage case is *probable* AKI, not laboratory-confirmed

> [!example] Course case · Jim (heart failure)
> - Heart failure lowers effective arterial filling *despite edema*
> - Low macula-densa delivery favors NO/prostaglandin afferent dilation and Ang II efferent constriction
> - RAAS/ADH/SNS retention may worsen congestion
> - Aldosterone/ENaC can increase K⁺ secretion

*Further reading:* [[Renal/Study Material/Concepts/Filtration Forces and Solvent Drag|filtration forces and solvent drag]] · [[Renal/Study Material/Concepts/Renal Clearance and Solute Handling|clearance and solute handling]] · [[Renal/Study Material/Concepts/Renal Plasma Flow and PAH Clearance|RPF and PAH]] · [[Renal/Study Material/Concepts/Arteriolar Resistance and Filtration Fraction|arteriolar resistance and FF]] · [[Renal/Study Material/Concepts/Tubuloglomerular Feedback and the JGA|TGF and JGA]] · [[Renal/Study Material/Concepts/Vasoactive Control of Renal Filtration|vasoactive control]] · [[Renal/Lecture/R3 - Filtration & GFR (Physiology)/R3 - Detailed Notes|R3 detailed notes]] · [[Renal/Lecture/R4 - Renal Plasma Flow (Physiology)/R4 - Detailed Notes|R4 detailed notes]] · [[Renal/Lecture/R5 - Autoregulation & Renal Hemodynamics (Physiology)/R5 - Detailed Notes|R5 detailed notes]]

## 4. Proximal tubule and transporter limits

*Filtrate next meets the proximal tubule, which reclaims most of it. Transporter limits explain glucose, bicarbonate, and drug handling.*

![[Renal/Other/Media/Study Guide Diagrams/Renal - Proximal Tubule Cell Transport.excalidraw.svg|700]]

*Schematic · proximal tubule cell showing Na⁺-coupled glucose uptake, H⁺ secretion with bicarbonate return, aquaporin water movement, and paracellular routes*

### Sodium, water, chloride, and potassium

- **The proximal tubule reabsorbs about 65% of filtered Na⁺ and water**, or roughly 117 L/day water from a 180 L/day filtrate
    - $0.65\times180\approx117\ \mathrm{L/day}$
    - **Basolateral Na⁺/K⁺-ATPase, moving 3 Na⁺ out and 2 K⁺ in, drives much apical secondary transport**
- Water follows Na⁺ through constitutive AQP1 and a roughly 25% paracellular contribution, so fluid remains approximately isoosmotic
- **Around 80% of proximal Cl⁻ uptake is paracellular, mainly later**
    - About 20% is formate/oxalate-linked transcellular uptake
- **About 65% of filtered K⁺ is reabsorbed paracellularly, chiefly by solvent drag**

### Bicarbonate, glucose, and drug secretion

- **About 80% of filtered HCO₃⁻ is conserved early**
    - Apical H⁺ secretion, luminal carbonic anhydrase 4/14, CO₂ entry, cytosolic carbonic anhydrase 2, and basolateral Na⁺/3HCO₃⁻ exit return bicarbonate to blood

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R30 - Guide photo 22.webp|520]]

*Lecture Slides Photos, R30 · Proximal bicarbonate reclamation schematic*


- **SGLT1/2 takes up glucose with Na⁺, then GLUT1/2 mediates basolateral exit**

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R6 - Guide photo 12.webp|380]]

*Lecture Slides Photos, R6 · Proximal SGLT and GLUT glucose transport*

- **First urinary glucose appears around plasma 180–200 mg/dL**
    - Maximal reabsorption **T<sub>m</sub>** is around 375 mg/min
    - **Threshold is a *concentration*, T<sub>m</sub> a *rate***
    - Carrier saturation creates splay between first spillover and T<sub>m</sub> and can lead to osmotic diuresis

```tikz
\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth]
\draw[->, thick] (0,0) -- (7.0,0) node[below left] {Plasma glucose};
\draw[->, thick] (0,0) -- (0,5.3) node[above] {Rate (mg/min)};
\fill[orange!15] (2.52,0) rectangle (2.8,5.0);
\node[font=\footnotesize, align=center, orange!60!black, above] at (2.66,5.0) {threshold\\180--200 mg/dL};
\draw[dashed, gray] (0,3.75) -- (6.4,3.75);
\node[anchor=east] at (0,3.75) {$T_m$ 375};
\draw[thick, black!60] (0,0) -- (6.1,5.45);
\draw[very thick, blue!70!black] plot[smooth] coordinates {(0,0) (2.20,1.96) (2.30,2.06) (2.41,2.15) (2.52,2.25) (2.64,2.34) (2.76,2.44) (2.88,2.54) (3.01,2.65) (3.14,2.74) (3.27,2.84) (3.41,2.94) (3.55,3.03) (3.69,3.13) (3.83,3.21) (3.97,3.30) (4.12,3.37) (4.26,3.45) (4.40,3.51) (4.55,3.57) (4.69,3.62) (4.84,3.67) (4.98,3.70) (5.12,3.73) (5.26,3.74) (5.40,3.75) (6.20,3.75)};
\draw[very thick, red!70!black] plot[smooth] coordinates {(2.20,0.00) (2.30,0.00) (2.40,0.00) (2.50,0.01) (2.60,0.01) (2.70,0.02) (2.80,0.02) (2.90,0.03) (3.00,0.04) (3.10,0.05) (3.20,0.07) (3.30,0.08) (3.40,0.10) (3.50,0.12) (3.60,0.15) (3.70,0.17) (3.80,0.20) (3.90,0.23) (4.00,0.26) (4.10,0.30) (4.20,0.33) (4.30,0.38) (4.40,0.42) (4.50,0.47) (4.60,0.52) (4.70,0.57) (4.80,0.63) (4.90,0.69) (5.00,0.76) (5.10,0.83) (5.20,0.91) (5.30,0.99) (5.40,1.07) (5.50,1.16) (5.60,1.25) (5.70,1.34) (5.80,1.43) (5.90,1.52) (6.00,1.61) (6.10,1.70) (6.20,1.79)};
\node[black!60, anchor=west, font=\footnotesize] at (6.1,5.45) {Filtered load};
\node[blue!70!black, anchor=west, font=\footnotesize] at (6.25,3.75) {};
\node[blue!70!black, anchor=south west, font=\footnotesize] at (4.1,3.8) {Reabsorption};
\node[red!70!black, anchor=west, font=\footnotesize] at (6.1,1.8) {Excretion};
\draw[->, thin] (4.5,2.75) -- (3.95,3.3);
\node[anchor=west, font=\footnotesize] at (4.45,2.55) {splay};
\end{tikzpicture}
\end{document}
```

*Schematic · glucose titration with spillover beginning near 180–200 mg/dL before reabsorption saturates at T<sub>m</sub>, after which excretion tracks filtered load minus T<sub>m</sub>*

- Impaired proximal secretion can lower drug clearance
    - The named drugs illustrate the principle without all using one transporter
- **Fanconi syndrome** is a functional constellation of combined proximal losses
    - Glucose, amino acids, phosphate, and bicarbonate are lost
    - It causes glycosuria, aminoaciduria, hypophosphatemia, and metabolic acidosis
    - Causes are hereditary or acquired rather than one etiology

### TF/P reasoning

| TF/P comparison | Correct inference |
|---|---|
| Inulin 1 → 3 | One-third of water remains<br>about two-thirds was reabsorbed |
| Solute X 1 → 2 while inulin 1 → 3 | X is net **reabsorbed**, despite its final TF/P >1 |
| Solute X 1 → 5 while inulin 1 → 3 | X is net **secreted** |

```tikz
\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth]
\draw[->, thick] (0,0.4) -- (6.4,0.4) node[below left] {Proximal tubule: early $\rightarrow$ late};
\draw[->, thick] (0,0.4) -- (0,5.6) node[above] {TF/P};
\foreach \y/\l in {1/1,2/2,3/3,4/4,5/5} { \draw (0.08,{0.4+\y}) -- (-0.08,{0.4+\y}); \node[left] at (0,{0.4+\y}) {\l}; }
\draw[dashed, gray] (0,1.4) -- (5.8,1.4);
\draw[very thick, black!70] (0,1.4) .. controls (2.5,1.9) and (4.3,2.7) .. (5.8,3.4);
\draw[very thick, blue!70!black] (0,1.4) .. controls (2.5,1.55) and (4.3,1.9) .. (5.8,2.4);
\draw[very thick, red!70!black] (0,1.4) .. controls (2.5,2.6) and (4.3,4.2) .. (5.8,5.4);
\node[anchor=west, black!70] at (5.85,3.4) {Inulin (1$\rightarrow$3)};
\node[anchor=west, blue!70!black] at (5.85,2.4) {X reabsorbed (1$\rightarrow$2)};
\node[anchor=west, red!70!black] at (5.85,5.2) {X secreted (1$\rightarrow$5)};
\end{tikzpicture}
\end{document}
```

*Schematic · solute handling is judged against inulin, not against 1.0*

- Peritubular reabsorptive pressure in the course example is positive:

$$
(P_{\mathrm{int}}+\pi_{\mathrm{cap}})-(P_{\mathrm{cap}}+\pi_{\mathrm{int}})=(6+32)-(13+15)=+10\ \mathrm{mmHg}
$$

- Higher peritubular P<sub>cap</sub> reduces fluid/Na⁺ reabsorption and increases Na⁺ excretion in the pressure-natriuresis model
- **TF/P >1 alone does not prove secretion**
    - Compare its change with inulin

*Further reading:* [[Renal/Study Material/Concepts/Proximal Tubule Transport and Glucose Handling|proximal transport]] · [[Renal/Lecture/R6 - Proximal Tubule (Physiology)/R6 - Detailed Notes|R6 detailed notes]]

## 5. Medullary gradient, distal delivery, K⁺, and water

*What the proximal tubule leaves behind is diluted, concentrated, and fine-tuned along the loop, distal tubule, and collecting duct under ADH and aldosterone control.*

![[Renal/Other/Media/Study Guide Diagrams/Renal - Nephron Segments and Transport.excalidraw.svg|760]]

*Schematic · nephron segments with the transport features and percentages taught in the course*

### Segment features and the medullary gradient

- **The descending thin limb has constitutive AQP1, allowing water to leave into the increasingly osmotic medulla and concentrating tubular fluid**
- **The water-impermeable TAL/straight distal tubule takes up Na⁺/K⁺/2Cl⁻ via NKCC-type transport, adding salt to the interstitium while diluting tubular fluid**
- **K⁺ recycling produces a lumen-positive potential supporting paracellular Mg²⁺/Ca²⁺ uptake**
- **Early distal type 1 cells have NCC**
    - **Later type 2 cells have NCC plus ENaC**
- **Principal collecting-duct cells have ENaC, BK/ROMK, and ADH-responsive AQP2**
    - α-Intercalated cells secrete H⁺ and reclaim K⁺/HCO₃⁻
    - β cells reverse acid–base polarity

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R7 - Guide photo 15.webp|680]]

*Lecture Slides Photos, R7 · Countercurrent flow and the corticomedullary osmotic gradient*

- **Urea supplies about half the inner-medullary gradient**
    - ADH increases inner-medullary urea transport and collecting-duct water permeability
- **U-shaped, slow-flow vasa recta preserve the gradient through exchange, whereas excessive medullary flow washes it out**
- Protein deprivation lowers urea and maximal concentrating ability
- **Keep countercurrent *multiplication*, vasa-recta *exchange*, and ADH-gated water *equilibration* distinct**
    - The course teaches urine near 40–1200 mOsm/L
        - **The upper end requires both ADH and a strong medullary gradient**

### Distal Na⁺ delivery, K⁺ secretion, and alkalosis

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["<b>Loop / Bartter</b><br/>NKCC loss"] --> D["↑ Distal NaCl and H₂O delivery<br/>↑ tubular flow"]
    B["<b>Thiazide / Gitelman</b><br/>NCC loss"] --> D
    C["<b>Liddle</b><br/>excess ENaC activity"] --> E
    D --> E["↑ ENaC-supported Na⁺ uptake<br/>lumen-negative voltage"]
    E --> F["Flow-dependent ROMK/BK<br/>K⁺ secretion"]
    E --> G["α-Intercalated H⁺ secretion<br/>K⁺ salvage, HCO₃⁻ returned"]
    F --> H["<b>Hypokalemic metabolic alkalosis</b>"]
    G --> H
    X["<b>Amiloride</b>: blocks ENaC directly<br/><b>Spironolactone</b>: lowers aldosterone drive"] -.-> E
    classDef src fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    classDef drug fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    class A,B,C src
    class D,E,F,G proc
    class H out
    class X drug
```

*Schematic · three entry points converge on ENaC-supported K⁺ secretion and α-intercalated H⁺ secretion*

- Loop/Bartter and thiazide/Gitelman begin with upstream salt-transport loss at NKCC or NCC, increasing downstream NaCl/H₂O delivery and flow
- Liddle begins with excess ENaC activity
- All three can increase ENaC-supported K⁺ secretion through electrochemical and flow-dependent ROMK/BK mechanisms
    - **α-Intercalated K⁺ salvage secretes H⁺ and returns HCO₃⁻, favoring hypokalemic metabolic alkalosis**
- Amiloride blocks ENaC directly
    - **Spironolactone indirectly reduces its aldosterone drive**
- About 65% and 25% of filtered K⁺ are taken up in proximal tubule and TAL, respectively
- **Raised extracellular K⁺, aldosterone, and distal flow enhance distal K⁺ secretion**

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R7 - Guide photo 16.webp|400]]

*Lecture Slides Photos, R7 · Principal-cell K⁺ secretion and intercalated-cell H⁺ secretion*

### ADH and aldosterone are not interchangeable

```mermaid
---
config:
  flowchart:
    nodeSpacing: 20
    rankSpacing: 22
    padding: 6
---
flowchart TD
    A0["<b>ADH</b> — water"] --> A1["Hyperosmolality or<br/>low effective volume"]
    A1 --> A2["Posterior pituitary ADH"]
    A2 --> A3["V₂ receptor"]
    A3 --> A4["Adenylyl cyclase → cAMP → PKA"]
    A4 --> A5["Apical AQP2 insertion:<br/>↑ water permeability"]
    B0["<b>Aldosterone</b> — Na⁺ and K⁺"] --> B1["Ang II or high<br/>extracellular K⁺"]
    B1 --> B2["Adrenal cortex aldosterone"]
    B2 --> B3["Mineralocorticoid receptor"]
    B3 --> B4["SGK1 inhibits NEDD4-mediated<br/>ENaC breakdown"]
    B4 --> B5["↑ ENaC and Na⁺/K⁺-ATPase: Na⁺ uptake<br/>ROMK: K⁺ secretion"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    classDef head fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    class A0,B0 head
    class A1,A2,A3,A4,B1,B2,B3,B4 proc
    class A5,B5 out
```

*Schematic · ADH acts on water permeability and aldosterone acts on ENaC and K⁺ secretion*

- Basolateral AQP3/4 are constitutive
    - ADH also supports TAL salt and inner-medullary urea concentration
**- Primary aldosterone excess has low renin/Ang II**
    - **Secondary excess has high renin/Ang II**
- Both hormones rise in Mr. Krank's isosmotic volume depletion
    - ADH directly regulates water reabsorption
    - A medullary gradient and actual drinking remain necessary for effective water conservation and replacement
- The low-pressure course figure also shows myogenic/TGF afferent dilation, renin/Ang II efferent constriction, systemic sympathetic constriction, reduced ANP, and thirst
    - These can compensate moderate loss but cannot ensure net GFR rise
        - Severe loss can sharply reduce RPF
- Krank's Na⁺ is 140 mEq/L, so hyperosmolality is not demonstrated
- **Desmopressin increases inner-medullary urea uptake**
    - In the course question, *urea* is the clearance most lowered

> [!example] Course case · Beth (hypotonic sweat loss)
> - Raises plasma osmolality, ADH–V₂–cAMP–PKA–AQP2, aldosterone/SGK1, and urea retention
> - NEDD4 and adenosine-mediated afferent constriction are wrong-direction distractors
> - Mild contraction may raise HCO₃⁻ above 24 mEq/L, but severe hypoxia may reverse that acid–base expectation

### Aldosterone excess, deficiency, and reninoma

- **Primary hyperaldosteronism (Conn syndrome)** is adrenal overproduction with feedback-suppressed renin
- **Secondary hyperaldosteronism** follows extra-adrenal low renal perfusion or diuretic-related RAAS activation
- **Hypoaldosteronism** is associated with Addison disease or diabetic nephropathy
    - Do not merge these three mechanisms
- **Reninoma (juxtaglomerular-cell tumor)** raises aldosterone through renin and causes hypertension and hypokalemia
    - Unlike primary aldosteronism, plasma renin is **high**
    - Renovascular hypertension is a second high-renin, high-aldosterone branch

### Free-water clearance

$$
C_{\mathrm{H_2O}}=\dot V\left(1-\frac{U_{\mathrm{osm}}}{P_{\mathrm{osm}}}\right)
$$

| U<sub>osm</sub>/P<sub>osm</sub> | C<sub>H₂O</sub> | Urine |
|:--:|:--:|---|
| >1 | Negative | Concentrated |
| =1 | Zero | Same osmolality as plasma |
| <1 | Positive | Dilute |

- **Prioritize the *sign* over full-formula calculation**
- **A dilute urine alone cannot distinguish central DI, nephrogenic DI, and excessive drinking**
    - Determine ADH source or response to ADH/water deprivation
    - The ratio is not a stand-alone volume-status diagnosis
- ADH-responsive AQP2 still cannot concentrate urine without the medullary gradient

> [!example] Course case · Susan (renal ADH resistance)
> - High ADH, hyperosmolar plasma, dilute urine, and positive free-water clearance indicate renal ADH resistance
> - Daily outputs total 2,000 mL urine + 1,000 mL other = 3,000 mL
> - Subtracting 300 mL metabolic water gives **2.7 L/day ingested**

### Primary aldosterone excess and mineralocorticoid escape

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 22
    padding: 6
---
flowchart TD
    A["<b>Primary aldosterone excess</b><br/>low renin / Ang II"] --> B["ENaC + Na⁺/K⁺-ATPase reclaim Na⁺<br/>ROMK secretes K⁺<br/>α-intercalated H⁺ secretion"]
    B --> C["↑ ECF volume and pressure"]
    C --> D["↑ ANP<br/>↓ renal sympathetic tone"]
    D --> E["Na⁺ output returns toward intake<br/><b>mineralocorticoid escape</b>"]
    E --> F["Persisting: ↑ BP/ECF,<br/>K⁺ and H⁺ abnormalities"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    classDef bad fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    class A,B,C,D proc
    class E out
    class F bad
```

*Schematic · escape restores Na⁺ balance but not the pressure and K⁺/H⁺ phenotype*

- **Primary aldosterone excess** connects collecting-duct transport to a whole-body pressure phenotype
    - Principal-cell Na⁺/K⁺-ATPase and ENaC reclaim Na⁺ while ROMK, sustained by flow and a lumen-negative voltage, secretes K⁺
    - α-Intercalated H⁺ secretion supports alkalosis
- Increased ECF pressure, ANP, and lower renal sympathetic tone eventually restore Na⁺ output toward intake (“mineralocorticoid escape”), but BP/ECF and K⁺/H⁺ abnormalities persist
- This explains why serum K⁺ 2.9, urine K⁺ 46 mEq/day, bicarbonate 36, and low-renin/high-aldosterone hormones fit the taught case without identifying its exact adrenal lesion

*Further reading:* [[Renal/Study Material/Concepts/Countercurrent Gradient and Urine Concentration|countercurrent gradient]] · [[Renal/Study Material/Concepts/Distal Na Delivery and Hypokalemic Alkalosis|distal Na⁺ delivery and alkalosis]] · [[Renal/Study Material/Concepts/Aldosterone and Potassium Secretion|aldosterone and K⁺ secretion]] · [[Renal/Study Material/Concepts/ADH, Aquaporins and Water Balance|ADH and aquaporins]] · [[Renal/Study Material/Concepts/Free Water Clearance|free-water clearance]] · [[Renal/Study Material/Concepts/Mineralocorticoid Escape.md|mineralocorticoid escape]] · [[Renal/Lecture/R7 - Countercurrent Mechanism, Distal Tubule & Collecting Duct (Physiology)/R7 - Detailed Notes|R7 detailed notes]] · [[Renal/Lecture/R8 - ADH and Aldosterone (Physiology)/R8 - Detailed Notes|R8 detailed notes]] · [[Renal/Lecture/R10 - Renal Physiology Lecture Review (Physiology)/R10 - Detailed Notes|R10 detailed notes]] · [[Renal/Lecture/R39 - Renal Mystery Illness Questions for Discussion/R39 - Detailed Notes.md|R39 detailed notes]]

## 6. Disorders of water, sodium, potassium, calcium, and magnesium

*When these steps of water, sodium, and potassium handling fail, the result is the fluid and electrolyte disorders below.*

### Sodium, tonicity, and water

- **Serum [Na⁺] is a water-to-sodium ratio, not total-body sodium or EABV**
    - **The taught tonicity calculation is 2[Na⁺] + glucose/18**
    - **Calculated osmolality adds BUN/2.8, whose urea is not an effective cell-shifting osmole**

$$
\text{Tonicity}\approx 2[\mathrm{Na^+}]+\frac{\text{glucose}}{18}
\qquad\qquad
\text{Calculated osmolality}=2[\mathrm{Na^+}]+\frac{\text{glucose}}{18}+\frac{\mathrm{BUN}}{2.8}
$$

| Loss | Distribution | Plasma lost |
|---|---|:--:|
| **1 L pure water** | About two-thirds ICF, one-third ECF | ≈83 mL |
| **1 L isotonic saline** | ECF only | ≈250 mL |

- Low EABV can raise filtration fraction and peritubular oncotic force, stimulate proximal retention, and keep RAAS/ADH active despite hypotonicity
- With 800 mOsm/day solute, urine osmolality of 80, 400, or 1200 mOsm/kg implies roughly 10, 2, or 0.67 L/day urine

$$
V_{\mathrm{urine}}=\frac{\text{daily solute load}}{U_{\mathrm{osm}}}=\frac{800\ \mathrm{mOsm/day}}{U_{\mathrm{osm}}}
$$

```tikz
\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth]
\draw[->, thick] (0,0) -- (7.0,0);
\node[below, yshift=-0.4cm] at (3.5,0) {Urine osmolality (mOsm/kg)};
\draw[->, thick] (0,0) -- (0,4.9) node[above] {Urine volume (L/day)};
\draw[very thick, blue!70!black] plot[smooth] coordinates {(0.394,4.000) (0.492,3.200) (0.591,2.667) (0.689,2.286) (0.788,2.000) (0.886,1.778) (0.985,1.600) (1.083,1.455) (1.182,1.333) (1.280,1.231) (1.378,1.143) (1.477,1.067) (1.575,1.000) (1.674,0.941) (1.772,0.889) (1.871,0.842) (1.969,0.800) (2.068,0.762) (2.166,0.727) (2.265,0.696) (2.363,0.667) (2.462,0.640) (2.560,0.615) (2.658,0.593) (2.757,0.571) (2.855,0.552) (2.954,0.533) (3.052,0.516) (3.151,0.500) (3.249,0.485) (3.348,0.471) (3.446,0.457) (3.545,0.444) (3.643,0.432) (3.742,0.421) (3.840,0.410) (3.938,0.400) (4.037,0.390) (4.135,0.381) (4.234,0.372) (4.332,0.364) (4.431,0.356) (4.529,0.348) (4.628,0.340) (4.726,0.333) (4.825,0.327) (4.923,0.320) (5.022,0.314) (5.120,0.308) (5.218,0.302) (5.317,0.296) (5.415,0.291) (5.514,0.286) (5.612,0.281) (5.711,0.276) (5.809,0.271) (5.908,0.267)};
\foreach \u/\v in {80/10, 400/2, 1200/0.67} {
  \fill[red!70!black] ({\u*0.00492},{\v*0.40000}) circle (2.5pt);
}
\node[anchor=west] at (0.55,4.0) {80 mOsm/kg $\rightarrow$ 10 L};
\node[anchor=west] at (2.3,1.2) {400 $\rightarrow$ 2 L};
\node[anchor=south] at (5.9,0.55) {1200 $\rightarrow$ 0.67 L};
\foreach \u in {0,400,800,1200} { \draw ({\u*0.00492},0.07) -- ({\u*0.00492},-0.07); \node[below, font=\footnotesize] at ({\u*0.00492},-0.07) {\u}; }
\end{tikzpicture}
\end{document}
```

*Schematic · the same 800 mOsm/day solute load needs far more urine at low osmolality*

- **D5W becomes free water after metabolism**
- MDMA, beer potomania, and tea-and-toast intake illustrate distinct water and solute problems
    - These examples are not a claim of exam priority

### Low serum sodium

```mermaid
---
config:
  flowchart:
    nodeSpacing: 14
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["<b>Low serum [Na⁺]</b>"] --> B{"Classify by tonicity"}
    B --> P["<b>Pseudohyponatremia</b><br/>plasma lipid / protein solids"]
    B --> HT["<b>Hypertonic</b><br/>hyperglycemia: effective glucose<br/>plus osmotic-diuretic water loss"]
    B --> HY["<b>True hypotonic</b><br/>water excess"]
    HY --> M1["Depleted Na⁺ and EABV<br/>with nonosmotic ADH"]
    HY --> M2["CHF: body Na⁺ and water ↑<br/>EABV low"]
    HY --> M3["Low solute intake"]
    HY --> M4["SIADH-like: near-euvolemic<br/>urine osm 750, urine Na⁺ >50"]
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class A,B dec
    class P,HT,HY proc
    class M1,M2,M3,M4 out
```

*Schematic · classify low serum Na⁺ by tonicity first, then by mechanism*

- For each dysnatremia, first assess EABV/edema and neurologic severity
    - Then assess serum osmolality and tonicity
    - Follow with urine osmolality, urine Na⁺, intake, drugs, and renal capacity
    - Do not prescribe from the sodium number alone

| Low-sodium mechanism | Total-body sodium / effective volume | How to avoid a wrong inference |
|---|---|---|
| **Diarrhea plus water drinking** | Depleted sodium and EABV with nonosmotic ADH | Restore perfusion in the taught depleted-EABV case<br>do not prescribe from [Na⁺] alone |
| **CHF with edema** | Body sodium and water increased but EABV low | Urine may look sodium-avid like depletion, yet additional volume data are needed before treatment |
| **Low-solute intake** | Too few daily osmoles to excrete ingested water | ADH can be suppressed and urine dilute<br>not the same mechanism as SIADH |
| **SIADH-like case** | Near-euvolemic, hypotonic plasma with urine osm 750 and urine Na⁺ >50 | Concentrated urine argues against simple polydipsia<br>normal saline alone may worsen the taught physiology |
| **Glucose 1600** | Hypertonicity from effective glucose plus osmotic-diuretic water loss | Na⁺ 135 can mask opposing dilution and dehydration<br>glucose-related hyponatremia is hypertonic, unlike laboratory pseudohyponatremia |

- Isotonic diarrhea can present in the worked case with Na⁺ 139, urine Na⁺ 10, and urine osm 800
    - CHF with Na⁺ 127
    - Diarrhea plus water with Na⁺ 130
    - Equal isotonic versus hypotonic 1-L losses
- **After EABV restoration ADH may fall and sodium may rise rapidly**
    - Monitor the response rather than relying on one rigid correction formula
- Hypernatremia likewise needs water-access, DI, osmotic loss, rare sodium-gain, and volume assessment
- Compare SIADH and DI through physiology before reviewing long cause lists
- **Filtration fraction rises from 120/600 = 0.20 to 110/370 ≈ 0.30 in the worked example because RPF falls more than GFR**
- Its two opening Na⁺ 120 cases cannot be assigned identical therapy
    - CHF lacks enough volume data, whereas the diarrheal case has low-EABV signs and uses isotonic restoration in the course example
- Pseudohyponatremia with plasma lipid/protein differs from hyperglycemic hypertonic hyponatremia and from true hypotonic water excess

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R24 - Guide photo 43.webp|680]]

*Lecture Slides Photos, R24 · Pseudohyponatremia diagram with elevated plasma solids*

### Potassium

- **Internal K⁺ shift by insulin or β₂ agonism differs from bodily removal**
- Proximal tubule takes up roughly 65% and TAL roughly 25% of filtered K⁺ in the course model
    - Distal aldosterone/ENaC/ROMK, Na⁺ delivery and flow/BK determine secretion, while α-intercalated H⁺/K⁺-ATPase can reclaim K⁺ during depletion
- **DKA may have high serum K⁺ with total-body depletion**
- High angiotensin II may restrict distal Na⁺ delivery despite aldosterone

```mermaid
---
config:
  flowchart:
    nodeSpacing: 14
    rankSpacing: 22
    padding: 6
---
flowchart LR
    A["<b>Hyperkalemia with<br/>ECG changes</b>"] --> B["<b>1 · Calcium</b><br/>membrane stabilization"] --> C["<b>2 · Shift K⁺ in</b><br/>insulin/dextrose<br/>or albuterol"] --> D["<b>3 · Remove K⁺</b><br/>when kidneys cannot<br/>excrete it"]
    classDef key fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class A key
    class B,C proc
    class D out
```

*Schematic · taught sequence for hyperkalemia with ECG changes*

### Calcium and magnesium

- **Ionized Ca²⁺ rather than total Ca²⁺ drives excitability**
    - **Alkalosis increases albumin binding and lowers ionized Ca²⁺**
- Correct total calcium for low albumin before calling hypocalcemia
    - Add 0.8 mg/dL for every 1 g/dL that albumin falls below 4, or measure ionized Ca²⁺
    - Albumin 2 g/dL with Ca 7 mg/dL corrects to 8.6 mg/dL
- TAL NKCC2/ROMK lumen-positive voltage promotes Mg²⁺ uptake
    - Distal TRPV5 and TRPM6 regulate Ca²⁺ and Mg²⁺, respectively
- **Loop blockade increases urinary Ca²⁺/Mg²⁺, whereas chronic thiazide/Gitelman physiology lowers urinary Ca²⁺ while increasing Mg²⁺ loss**
    - **Severe Mg²⁺ depletion can impede PTH function and cause refractory K⁺ loss**
- **FHH can look like primary hyperparathyroidism but has relatively low urine calcium**
    - Crohn-related fat malabsorption can increase intestinal oxalate uptake and Ca-oxalate stones

### Laboratory artifacts and inherited variants

- **Pseudohyperkalemia** gives a discordant high specimen K⁺ from hemolysis, thrombocytosis, or marked leukocytosis
    - Confirm with the ECG and a repeat sample rather than assuming true excess
- **Pseudohypocalcemia and pseudohypercalcemia** reflect albumin or assay effects with a normal ionized fraction
- **Parathyroid adenoma** appears in the FHH differential and in the thiazide-unmasking case
- **Familial hypomagnesemia with hypercalciuria and nephrocalcinosis** reflects CLDN16/19 loss in the TAL

*Further reading:* [[Renal/Study Material/Concepts/Renal Calcium and Magnesium Transport.md|Calcium and magnesium transport]] · [[Renal/Lecture/R23 - Fluid Regulation Disorders (Pathophysiology)/R23 - Detailed Notes.md|R23 detailed notes]] · [[Renal/Lecture/R24 - Electrolyte Disorders (Pathophysiology)/R24 - Detailed Notes.md|R24 detailed notes]] · [[Renal/Lecture/R26 - Serum Calcium & Magnesium Regulation (Pathophysiology)/R26 - Detailed Notes.md|R26 detailed notes]] · [[Renal/Lecture/R27 - Fluid Imbalance Case Studies (Clinical)/R27 - Detailed Notes.md|R27 detailed notes]] · [[Renal/Lecture/R32 - Serum Potassium Regulation (Pathophysiology)/R32 - Detailed Notes.md|R32 detailed notes]]

## 7. Acid–base reasoning and disorders

*Hydrogen-ion handling uses the same proximal and distal transporters, so acid–base balance follows directly from tubular transport.*

| Course normal | pH | pCO₂ | HCO₃⁻ |
|---|:--:|:--:|:--:|
| Mean (range) | 7.4 (7.35–7.45) | 40 mm Hg (36–44) | 24 mEq/L (22–26) |

$$
\mathrm{pH}=6.1+\log\frac{[\mathrm{HCO_3^-}]}{0.03\,P_{\mathrm{CO_2}}}
$$

- **Lower HCO₃⁻ or higher pCO₂ lowers pH**
- Buffers respond immediately
    - Lungs rapidly change CO₂
    - Kidneys provide longer-term fixed-acid excretion and bicarbonate control
- Use pH, pCO₂, and HCO₃⁻ together to classify an ABG

### Classify an ABG

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    A["<b>ABG</b>: pH, pCO₂, HCO₃⁻"] --> B{"pH"}
    B -->|"acidemia<br/>↓ HCO₃⁻"| E["<b>Metabolic acidosis</b>"]
    B -->|"acidemia<br/>↑ pCO₂"| F["<b>Respiratory acidosis</b>"]
    B -->|"alkalemia<br/>↑ HCO₃⁻"| G["<b>Metabolic alkalosis</b>"]
    B -->|"alkalemia<br/>↓ pCO₂"| H["<b>Respiratory alkalosis</b>"]
    E --> I["Expected compensation:<br/>↓ pCO₂ (Winter's)"]
    E --> J["Anion gap<br/>Na⁺ − (Cl⁻ + HCO₃⁻)"]
    J -->|"high"| K["Fixed-acid accumulation"]
    J -->|"normal"| L["HCO₃⁻ loss with<br/>Cl⁻ retention"]
    classDef dec fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class B,J dec
    class A,I proc
    class E,F,G,H,K,L out
```

*Schematic · first classify pH, then the primary pCO₂ or HCO₃⁻ disturbance and its expected compensatory direction*

- For acid–base cases, first classify pH, then identify the primary pCO₂ or HCO₃⁻ disturbance and the expected compensatory direction
    - In metabolic acidosis, calculate Na⁺ − (HCO₃⁻ + Cl⁻), using the course's 8–16 mEq/L normal-gap range
- Practice both ABG → diagnosis and diagnosis → ABG reasoning
    - **A lower pCO₂ in metabolic acidosis is compensation, not the primary disorder**

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R12 - Guide photo 21.webp|700]]

*Lecture Slides Photos, R12 · Course flowchart for classifying an acid–base disorder*

### What the kidney does

| Renal task | Mechanism | Output |
|---|---|---|
| **Recycle** filtered HCO₃⁻ | Proximal H⁺ reacts with luminal filtered HCO₃⁻<br>CO₂/H₂O transfer and basolateral HCO₃⁻ return | About 80% of *filtered* HCO₃⁻ reclaimed proximally |
| **Add new** HCO₃⁻ | Secreted H⁺ leaves in urine bound to NH₃ or titratable phosphate | Newly formed HCO₃⁻ returns to blood |
| **Calculate** anion gap | AG = Na⁺ − (Cl⁻ + HCO₃⁻) | Example 12 mEq/L<br>taught range 8–16 |

- Apical CA 4/14 and cytosolic CA 2 facilitate CO₂/H₂O transfer in bicarbonate recycling
- Proximal glutamine yields 2 NH₄⁺ and α-ketoglutarate, then 2 new HCO₃⁻ in the lecture diagram
    - α-Intercalated cells also contribute to new HCO₃⁻
- **Fixed-acid accumulation widens the gap**
    - **HCO₃⁻ loss with Cl⁻ retention can produce normal-gap acidosis**
- **A normal gap does not exclude metabolic acidosis**
- **Acidosis does not guarantee high serum K⁺**
    - Diarrhea can cause stool K⁺ loss, and DKA can have elevated serum K⁺ despite total-body K⁺ depletion

> [!example] Course case · Mary
> - Type 1 diabetes, fruity breath, glucose 400 mg/dL, and pH 7.25 point to keto-acid metabolic acidosis
> - Buffering should lower HCO₃⁻, ventilation should lower pCO₂, and renal acid excretion/NH₄⁺ generation should rise
> - A widened gap is expected, but its *numeric* value cannot be calculated without Mary's Na⁺, Cl⁻, and HCO₃⁻
> - The separate 26 mEq/L example is not her result

### Ammonium and bicarbonate generation

- The kidney reclaims filtered HCO₃⁻ before making new bicarbonate through fixed-acid excretion
    - Proximal glutaminase helps produce adjustable NH₄⁺, and hyperkalemia reduces ammoniagenesis
- Understand the glutamine-to-ammonium mechanism rather than memorizing the reaction alone

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R30 - Guide photo 50.webp|380]]

*Lecture Slides Photos, R30 · Proximal ammonium generation from glutamine*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R30 - Guide photo 23.webp|660]]

*Lecture Slides Photos, R30 · Distal acid-secretion pump and voltage-defect schematic*


### Course ABG patterns

| Clinical pattern | Key data | Primary interpretation |
|---|---|---|
| Shock | pH 7.0, HCO₃⁻ 5.0, pCO₂ 20 | Lactate-associated **high-gap** metabolic acidosis |
| Vomiting | pH 7.5, HCO₃⁻ 36.2, pCO₂ 48 | **Gastric HCl loss<br>metabolic alkalosis** |
| COPD / hypoventilation | pH 7.32, pCO₂ 63, HCO₃⁻ 31.9 | **Respiratory acidosis** |
| Excessive ventilation | pH 7.50, pCO₂ 30, pO₂ 260 | **Respiratory alkalosis (on supplemental O₂)** |
| Chronic renal disease | pH 7.30, HCO₃⁻ 11.9, pCO₂ 30 | **Fixed-acid retention<br>impaired HCO₃⁻ handling** |
| Proximal tubular defect | pH 7.30, HCO₃⁻ 13.8, Cl⁻ 116 | **Normal-gap** RTA<br>urine pH 7.0, glycosuria, aminoaciduria |
| Aspirin overdose | pH 7.47, pCO₂ 14, HCO₃⁻ 9, gap 27 | Mixed respiratory alkalosis + metabolic acidosis |

- The aspirin row is awareness-level, not a required physiology-exam diagnosis
- Volume contraction can favor alkalosis through RAAS, but severe hypoperfusion or diarrhea can outweigh it through lactate accumulation or HCO₃⁻ loss
- The COPD case has low pO₂ in a chronic respiratory disorder
- The vomiting row is a pyloric-obstruction case with prolonged gastric acid loss and hypochloremia
- Hyperemesis gravidarum is a second **chloride-responsive** example with low serum and urine chloride and an appropriate pCO₂ rise
    - Serum K⁺ was not provided
    - Both are case diagnoses, not a rule that all vomiting has the same acid–base outcome

### Sort a normal-gap acidosis

- In non-gap acidosis, diarrhea's appropriate NH₄Cl excretion often gives a negative urine anion gap
- For non-diarrheal normal-gap acidosis, sort RTA by serum K⁺, urine pH, and a renal NH₄⁺ proxy

$$
\mathrm{UAG}=U_{\mathrm{Na^+}}+U_{\mathrm{K^+}}-U_{\mathrm{Cl^-}}
$$

| Pattern | Urine pH | NH₄⁺ / UAG clue |
|---|---|---|
| **Diarrhea** | — | Appropriate NH₄Cl excretion<br>often **negative** UAG |
| **Distal / type 1** acidification failure | High | **Positive** UAG |
| Hyperkalemic distal-voltage RTA | High | Distal-voltage defect |
| **Proximal / type 2** | Changes as serum HCO₃⁻ falls | Bicarbonate wasting |
| **Hyperkalemic / type 4** (hypoaldosterone) | Below 5.5 (relatively acidic) | Insufficient NH₄⁺ |

- **Neither hyperkalemic distal-voltage RTA nor type 4 is inferred from serum K⁺ alone**

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R30 - Guide photo 51.webp|380]]

*Lecture Slides Photos, R30 · Course categories of renal tubular acidosis*

### Check for second disorders

- **Check serum anion gap and Winter's expected pCO₂ for a second disorder**
    - The lecturer repeatedly practiced this sequence and **singled out Winter's formula to remember**
    - In metabolic alkalosis the expected pCO₂ is [(HCO₃⁻ − 24) × 0.7] + 40 ± 2
        - HCO₃⁻ 36 predicts 48 and HCO₃⁻ 43 predicts 53.3

$$
P_{\mathrm{CO_2,\,expected}}=1.5\times[\mathrm{HCO_3^-}]+8\pm2
$$

- For metabolic alkalosis, distinguish generation from maintenance and **use urine chloride below/above 20 mEq/L in context**
- A sepsis example pairs HCO₃⁻ 10 with pCO₂ 23 as appropriate respiratory compensation

| Worked case | Anion gap |
|---|:--:|
| Sepsis | 28 |
| Diarrhea | 5 |
| Myeloma | 2 |

- Apply the sequence to DKA, loop-related hypokalemic alkalosis, post-hypercapnic alkalosis, and high-gap or osmolar-gap states
    - An osmolal gap with little bicarbonate response raises a toxic-alcohol concern but cannot identify the specific toxin
    - In the worked case, AG is 29, osmolal gap 45, and HCO₃⁻ rises only 1 mEq/L after 400 mEq

| Taught case | Decision |
|---|---|
| **DKA** | Replete circulation before insulin |
| Wrestler (loop-related alkalosis) | Stop the loop<br>restore salt/K⁺ |
| Ventilated patient (post-hypercapnic alkalosis) | Replace volume/Cl⁻ rather than routine acetazolamide |

### Worked shock and resuscitation case

- In the worked acid–base case, pH is 7.28, HCO₃⁻ is 14, PaCO₂ is 28, and the anion gap is 25
- **Winter**'s expected PaCO₂ is 27–31, and lactate 5.4 mmol/L supports shock-related acid load
- The case's early resuscitation reverses hypotension, but continued 4,500 mL intake against 300 mL urine and rising filling pressures risks overload
    - When output later reaches 400 mL/hour off furosemide, GFR may improve before salt/water reabsorption
        - Replace observed losses rather than assuming the kidney has fully recovered
- Discharge creatinine 1.9 remains above the 1.3 baseline
- Give initial IV saline for the unresponsive, profoundly hypotensive patient, then reassess carefully because CHF makes overload hazardous
- In new-onset CHF, rule out acute MI as the initial critical alternative in this case

$$
\mathrm{AG}=141-(102+14)=25\ \mathrm{mEq/L}
\qquad\qquad
P_{\mathrm{aCO_2,\,expected}}=1.5(14)+8\pm2=27\text{–}31\ \mathrm{mm\,Hg}
$$

*Further reading:* [[Renal/Study Material/Concepts/Renal Acid-Base Handling|renal acid–base handling]] · [[Renal/Study Material/Concepts/Anion Gap Interpretation|anion gap]] · [[Renal/Lecture/R9 - Acid-Base Regulation (Physiology)/R9 - Detailed Notes|R9 detailed notes]] · [[Renal/Lecture/R12 - Acid-Base Case Studies Beginners (Physiology)/R12 - Detailed Notes.md|R12 detailed notes]] · [[Renal/Lecture/R30 - Acid-Base Balance/R30 - Detailed Notes.md|R30 detailed notes]] · [[Renal/Lecture/R35 - Acid-Base Case Studies Advanced (Clinical)/R35 - Detailed Notes.md|R35 detailed notes]] · [[Renal/Lecture/R38 - Nephrology Clinical Case Discussion/R38 - Detailed Notes.md|R38 detailed notes]]

## 8. Bladder storage, voiding, and lesion localization

*Urine formed by the nephron is then stored and voided. The lower tract adds its own neural logic.*

- Bladder reasoning integrates lower-tract anatomy, three motor nerves, pelvic stretch afferents, guarding, coordinated voiding, volume landmarks, and incontinence with lesion localization

![[Renal/Other/Media/Study Guide Diagrams/Renal - Bladder Neural Control.excalidraw.svg|680]]

*Schematic · spinal levels, motor nerves, and receptors that govern storage and voiding*

| State | Detrusor | Outlets and neural program |
|---|---|---|
| **Filling / guarding** | Relaxed | Internal/external outlets closed<br>hypogastric sympathetic T10–L2 (β₃/α₁) and pudendal somatic S2–S4 (N₁) dominate<br>pelvic parasympathetic motor drive is restrained |
| **Voiding** | Contracts | Pelvic parasympathetic S2–S4 and M₃ drive detrusor contraction<br>pudendal contraction is inhibited, sphincters relax, and the pontine micturition center biases coordinated emptying |

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R11 - Guide photo 24.webp|380]]

*Lecture Slides Photos, R11 · Pontine storage and voiding control centers*

### Afferent feedback and volume landmarks

- **Pelvic *afferents* carry stretch information to the sacral cord and brain**
    - **Near 200 mL, a brief reflex detrusor contraction may create a cystometrogram pressure spike**
    - Continued filling stretches wall and posterior urethra, strengthening afferent feedback and creating more frequent, stronger self-regenerative waves
- Cerebral inhibition and the external sphincter can defer voiding
- The user-authored visual review places first sensation near 150–200 mL and strong urge near 400–600 mL
    - The professor guide describes extreme-fullness sphincter override above 800–1000 mL
    - **First sensation and extreme-fullness sphincter override are different bladder-volume landmarks**
- Distinguish first urge and fullness without treating one volume as a universal cutoff

```tikz
\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth, x=0.0085cm]
% x scale: 0.0085 cm per mL  -> 1000 mL = 8.5 cm
\draw[->, thick] (0,0) -- (1060,0);
\node[below, yshift=-0.4cm] at (530,0) {Bladder volume (mL)};
\foreach \v in {0,200,400,600,800,1000} { \draw (\v,0.08) -- (\v,-0.08); \node[below, font=\footnotesize] at (\v,-0.08) {\v}; }
\fill[green!25] (150,0.35) rectangle (200,0.85);
\node[anchor=west, font=\footnotesize] at (215,0.6) {first sensation 150--200};
\draw[thick, green!50!black] (175,0.85) -- (175,0.85);
\fill[orange!30] (400,1.05) rectangle (600,1.55);
\node[anchor=west, font=\footnotesize] at (615,1.3) {strong urge 400--600};
\fill[red!25] (800,1.75) rectangle (1000,2.25);
\node[anchor=east, font=\footnotesize, align=right] at (785,2.0) {extreme fullness:\\sphincter override 800--1000};
\draw[->, thick, blue!70!black] (200,2.75) -- (200,0.9);
\node[anchor=west, font=\footnotesize, blue!70!black] at (215,2.8) {$\approx$200: brief reflex detrusor contraction};
\end{tikzpicture}
\end{document}
```

*Schematic · bladder-volume landmarks (treat as landmarks, not universal cutoffs)*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R11 - Guide photo 25.webp|520]]

*Lecture Slides Photos, R11 · Cystometrogram showing filling pressure and micturition contractions*

### Incontinence and lesion localization

| Incontinence pattern | Core discriminator |
|---|---|
| **Stress** | Leakage with exertion from outlet-support failure |
| **Urge** | Sudden urgency from involuntary detrusor activity |
| **Overflow** | Retention/high residual with repeated small leaks |

```mermaid
---
config:
  flowchart:
    nodeSpacing: 14
    rankSpacing: 22
    padding: 6
---
flowchart LR
    S1["<b>Supraspinal lesion</b>"] --> S2["Loss of timing control<br/>coordinated sacral<br/>emptying preserved"] --> S3["Favors <b>urge</b>"]
    U1["<b>Suprasacral lesion</b>"] --> U2["May cause urge <i>or</i><br/>detrusor–sphincter<br/>dyssynergia"] --> U3["Retention and<br/><b>overflow</b> possible"]
    I1["<b>Infrasacral sacral /<br/>root injury</b>"] --> I2["Lost sensation and reflex<br/>flaccid distended bladder"] --> I3["<b>Overflow</b>"]
    classDef lesion fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class S1,U1,I1 lesion
    class S2,U2,I2 proc
    class S3,U3,I3 out
```

*Schematic · lesion level → bladder behavior*

- **Primary versus secondary enuresis depends on whether a six-month dry interval ever occurred**
- **Never classify every cord injury as urge**
    - Ask whether the sacral reflex survives and whether the sphincter opens during detrusor contraction

*Further reading:* [[Renal/Study Material/Concepts/Micturition and Bladder Control|micturition and bladder control]] · [[Renal/Lecture/R11 - Micturition (Self-Study)/R11 - Detailed Notes|R11 detailed notes]]

## 9. Localize renal injury before assigning etiology

*From function to disease. Localize injury by compartment and urine pattern before assigning an etiology.*

- The first pathology decision is which compartment and clinical pattern explain the phenotype

### Biopsy and stains

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    B["<b>Renal biopsy</b><br/>cortex containing glomeruli,<br/>divided for three studies"] --> LM["<b>Light microscopy</b><br/>glomerular, tubular, interstitial,<br/>vascular architecture and activity"]
    B --> IF["<b>Immunofluorescence</b><br/>immune, complement,<br/>paraprotein staining"]
    B --> EM["<b>Electron microscopy</b><br/>localizes deposits; podocyte,<br/>endothelial, GBM ultrastructure"]
    LM --> S["PAS highlights normal renal boundaries<br/>Jones silver: smooth capillary-loop ribbons<br/>Spikes or craters require context"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    classDef key fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    class B key
    class LM,IF,EM proc
    class S out
```

*Schematic · what each biopsy study contributes*

- **A single crescent, double contour, or RBC morphology is not a complete etiologic diagnosis**

### Entry phenotypes and their guardrails

| Entry phenotype | Useful discriminators |
|---|---|
| **Nephritic / RPGN** | Hematuria, reduced GFR, modest protein and hypertension<br>dysmorphic RBCs and **RBC casts** support glomerular bleeding<br>RPGN is rapid functional loss |
| **Nephrotic** | >3.5 g/day protein with low albumin, edema, hyperlipidemia and lipiduria |
| **Tubular / interstitial** | Granular casts after ischemic or nephrotoxic injury<br>WBC casts with tubulointerstitial inflammation<br>heme pad positive with few RBCs suggests pigment |
| **Vascular** | Thrombi, endothelial change, stenosis, infarction, or venous obstruction in the appropriate setting |

> [!warning] Guardrails
> - **Nephritic**
>     - Dysmorphic RBCs alone are not highly sensitive or specific
>     - Rare nonglomerular RBC-cast formation is possible
> - **Nephrotic**
>     - Nephrotic-range protein alone is not always the full syndrome
> - **Tubular/interstitial**
>     - WBC casts do not uniquely identify AIN
>     - A positive blood pad does not prove intact urinary RBCs
> - **Vascular**
>     - Hypertension may be cause or consequence
>     - Vessel caliber, acuity, and lesion location matter

- The urine pad chiefly detects albumin and is affected by concentration
    - **First-morning UPC <0.2 with upright ≥0.2 but <1 illustrates orthostatic proteinuria**
    - Interpret the pad and sediment together
    - Albumin-sensitive pads miss some tubular proteins
- **Its low-C3/normal-C4 nephritic case favors postinfectious GN**
    - Nitrite negativity does not exclude UTI, and crystals alone do not prove a stone's metabolic cause
- **Envelope, coffin-lid, and hexagonal crystals correspond to calcium oxalate, struvite, and cystine in the course**
- **UPC ≥2 with edema is a strong nephrotic-range clue**
    - Do not infer an albumin or cholesterol value that was not measured
- **Azotemia means raised BUN/creatinine with possible non-GFR influences, whereas uremia adds symptoms and biochemical effects**
    - AKI and CKD can coexist
        - An isolated creatinine cannot determine chronicity
- Asymptomatic urinary blood/protein also requires consideration of genitourinary lesions
- Polyuria/nocturia and electrolyte disorders can reflect tubular dysfunction
    - Colic/hematuria can arise with obstruction even when hydronephrosis varies

### Glomerular candidates

| Candidate | LM / IF / EM pattern and context |
|---|---|
| **Postinfectious GN** | Prior infection, often low C3<br>neutrophilic endocapillary injury<br>granular IgG/C3<br>subepithelial humps<br>A worked case names *S. pyogenes* pharyngitis |
| **IgA nephropathy or vasculitis** | Hematuria around respiratory/GI illness<br>mesangial IgA-dominant deposits<br>Compare systemic skin/GI/joint clues |
| **C3 glomerulopathy** | C3-dominant IF<br>Distinguish C3GN's variable deposits from dense intramembranous ribbons of dense-deposit disease |
| **Anti-GBM versus ANCA-associated GN** | Both can be necrotizing/crescentic<br>linear IgG/C3 versus pauci-immune IF<br>In the pulmonary–renal presentation these remain untested alternatives, not findings |
| **Lupus, Alport, thin GBM** | Lupus class varies and classic full-house IF is not universal<br>Alport basket-weave splitting contrasts with uniform thin GBM |
| **Minimal change versus primary FSGS** | Nearly normal LM, negative IF and diffuse podocyte effacement *versus* focal segmental scar with diffuse effacement<br>FSGS is a lesion pattern with primary/secondary context |
| **Membranous, diabetes, amyloid** | Granular capillary IgG/C3 with subepithelial deposits (membranous)<br>diabetic diffuse/nodular sclerosis may show linear IgG trapping but is not anti-GBM<br>**Congo-red-positive** amyloid needs AL/AA/ATTR typing |

- **MPGN is a morphologic double-contour/proliferative pattern, not one etiology**
    - Focal/diffuse counts involved glomeruli, whereas segmental/global counts how much of a tuft is involved
- The anti-nephrin continuum is emerging context, not a replacement for conventional MCD/FSGS categories
- Separate VEGF-inhibitor fibrin-thrombus TMA, antibiotic/eosinophilic AIN, and lambda-restricted AL amyloid by their compartments and stains
- **Fibrillary glomerulonephritis** may cause proteinuria or active GN
    - DNAJB9 is an associated marker
    - Congo red and IF pattern plus larger ~18–20 nm fibrils help distinguish it from amyloid
    - Coexisting autoimmune or hepatitis findings do not alone prove causation

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R21 - Guide photo 33.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 30.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R21 · Double-contour glomerular histology in the labeled case* | *Lecture Slides Photos, R18 · Crescentic glomerulonephritis histology* |

### Tubular, interstitial, and vascular injury

- Tubular epithelial injury spans ATI to severe ATN and may follow ischemia, toxins, or another renal lesion

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 22
    padding: 6
---
flowchart LR
    A["<b>Initiation</b><br/>ischemia, toxin, or<br/>another renal lesion"] --> B["<b>Maintenance</b><br/>low output with<br/>K⁺ and acid problems"] --> C["<b>Recovery</b><br/>often polyuric"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class A,B proc
    class C out
```

*Schematic · course model of tubular injury*

- Drug-related AIN produces interstitial inflammation, with rash, fever, or eosinophilia possible rather than obligatory
- **Acute pyelonephritis has neutrophilic tubules/microabscesses**
    - Recurrent reflux or obstruction can yield asymmetric scars, blunted calyces, and thyroidization
- **Fractured light-chain casts favor cast nephropathy**
- Vascular differential includes TTP/ADAMTS13, Shiga-toxin HUS, complement-mediated HUS, fibromuscular dysplasia, atherosclerotic renal-artery stenosis, renal-vein thrombosis, cortical necrosis, and wedge-shaped infarction
    - **Fibromuscular dysplasia** is nonatherosclerotic stenosis with beadlike arterial imaging
    - Atherosclerotic stenosis involves proximal renal-artery plaque and renovascular hypertension
- ANCA-primed neutrophils injure small vessels
    - Chronic TMA may acquire double contours from new basement membrane
- Keep PAN, GPA/EGPA/MPA, Kawasaki, and IgA vasculitis in their taught vessel/systemic contexts
- **Urease-positive *Proteus* links infection to struvite obstruction**
    - BK-virus and *Candida* tubular infections are illustrated in immunocompromised or transplant settings
    - A name alone does not identify a pictured lesion
- It explicitly deprioritizes memorizing the full ischemic cascade
- Include sickle-associated ischemia in the papillary-necrosis differential
    - Distinguish renal-artery stenosis, embolic infarction, and renal-vein thrombosis

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R20 - Guide photo 32.webp|440]]

*Lecture Slides Photos, R20 · Neutrophil-rich tubular cast in acute pyelonephritis*

### Case patterns that localize before etiology

| Case pattern | Favors | Limit |
|---|---|---|
| Exertional heme 4⁺ with 2–5 RBC/HPF, FENa >2%, Na⁺ 113, K⁺ 6.4, creatinine 15.9 | **Pigment-associated tubular injury<br>prompts CK** | 945 mL/day output does not make that AKI mild |
| Rapid creatinine 1.5→3.5 plus RBC casts and pulmonary bleeding | **Pulmonary–renal RPGN problem** | Does not separate anti-GBM versus ANCA versus immune-complex cause |
| New pantoprazole plus WBC casts/eosinophilia | **AIN** | — |
| Childhood edema with 7.6 g/day protein, albumin 1.8, cholesterol 450 and lipiduria | **MCD<br>intravascular depletion possible despite edema** | — |
| Sixteen-year proteinuria, 4.2 g/day loss, small kidneys, anemia and mineral changes | **Chronic scarred disease** | Does not prove membranous versus FSGS |
| CHF patient with BUN/creatinine 23/1.3 → 93/4.6, K⁺ 7, HCO₃⁻ 14, urine Na⁺ 50, osm 300, U/P creatinine 11, FENa 3%, and muddy-brown casts | **Tubular injury despite CHF/hypotension** | Absent urine eosinophils make AIN less compelling, not impossible<br>The early BUN:creatinine ratio does not anchor the diagnosis |

### Pathologic findings and urine clues

| Finding | Pattern it points toward |
|---|---|
| **Cola-colored urine**, often called dark or coffee-ground urine in the cases | Glomerular hematuria in a nephritic presentation, especially with edema, hypertension, dysmorphic RBCs, or RBC casts |
| Dysmorphic RBCs and RBC casts | Glomerular bleeding and inflammatory sediment |
| Muddy-brown granular casts | Tubular epithelial injury in the right ischemic or toxic setting |
| WBC casts and pyuria | Tubulointerstitial inflammation, including AIN or pyelonephritis |
| Lipiduria with heavy protein loss | Nephrotic pattern |

### Urine microscopy in pictures

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 93.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 96.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R15 · RBC cast on urine microscopy (arrow)* | *Lecture Slides Photos, R15 · Eumorphic red cells in non-glomerular hematuria* |

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 94.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 95.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R15 · Fatty cast with oval fat body (OFB)* | *Lecture Slides Photos, R15 · Coarsely granular (muddy brown) casts* |

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 97.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 98.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R15 · Calcium oxalate crystals (envelope shape)* | *Lecture Slides Photos, R15 · Struvite crystals (coffin-lid shape)* |

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 99.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 100.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R15 · Cystine crystals (hexagonal)* | *Lecture Slides Photos, R15 · Uric acid crystals (rhomboid)* |

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 101.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R15 - Guide photo 102.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R15 · Drug crystals (indinavir and acyclovir)* | *Lecture Slides Photos, R15 · Sulfa crystals (needle sheaves)* |


### Named biopsy findings

| Named biopsy finding | Most useful association | Do not confuse with |
|---|---|---|
| Neutrophilic endocapillary proliferation, granular IgG/C3, and EM subepithelial humps | **Classic postinfectious GN**, particularly with preceding infection and low C3 | A hump alone is not specific<br>C3GN can also form hump-like deposits but has C3-dominant IF |
| C3-dominant IF with dense intramembranous ribbon-like deposits | **Dense deposit disease** within C3 glomerulopathy | C3GN can have variable mesangial, subendothelial, or hump-like deposits |
| Necrotizing crescents with smooth linear GBM IgG | **Anti-GBM disease**, especially with pulmonary hemorrhage | Pauci-immune ANCA GN may also form crescents but has little or no immune staining |
| Mesangial IgA-dominant deposits | **IgA nephropathy or IgA vasculitis** | Kidney biopsy may look alike<br>systemic purpura, joint, and GI symptoms help separate the clinical syndromes |
| Wire loops and classic full-house IF | **Active proliferative lupus nephritis** with large subendothelial deposits | Full-house staining is a classic clue, not present in every lupus biopsy or sufficient without context |
| GBM double contours or tram tracks | **MPGN remodeling pattern** | MPGN is morphology seen in more than one etiology, including immune-complex disease, C3 glomerulopathy, and lupus |
| Basket-weave GBM splitting versus diffusely thin GBM | **Alport syndrome** versus thin basement membrane lesion | Both may present with hematuria<br>hearing and eye findings favor Alport in the course comparison |
| Nearly normal LM with diffuse podocyte foot-process effacement | **Minimal change disease** | Primary FSGS can also show diffuse effacement but has focal segmental scars on adequately sampled LM |
| Silver-stain spikes and craters with subepithelial deposits | **Membranous nephropathy** after GBM remodeling | Early deposits may precede visible spikes<br>primary and secondary causes need context |
| Congo-red-positive material with green birefringence | **Amyloid deposition** | Determine AL, AA, or ATTR constituent rather than stopping at amyloid morphology |
| Kimmelstiel–Wilson nodules with GBM thickening | **Diabetic nodular sclerosis** | Diabetic nodules are not immune-complex deposits<br>silver staining helps contrast amyloid |

### Biopsy recognition gallery

#### Nephritic and immune-complex patterns

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 60.webp|440]]

*Lecture Slides Photos, R18 · Subepithelial hump-like electron-dense deposit on EM in infection-associated GN*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 61.webp|330]]

*Lecture Slides Photos, R18 · Endocapillary proliferation with neutrophils in capillary loops in infection-associated GN*

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 62.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 63.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R18 · Granular immunofluorescence pattern of immune complexes* | *Lecture Slides Photos, R18 · Linear immunofluorescence pattern along the GBM* |

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 64.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 65.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R18 · Cellular crescent (extracapillary proliferation)* | *Lecture Slides Photos, R18 · Linear IgG staining along the GBM in anti-GBM disease* |

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 66.webp|620]]

*Lecture Slides Photos, R18 · Intramembranous deposits of dense deposit disease versus subepithelial hump-like deposits of C3 GN on EM*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 67.webp|440]]

*Lecture Slides Photos, R18 · Membranoproliferative pattern with a “tram track” GBM on silver stain*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 68.webp|620]]

*Lecture Slides Photos, R18 · Lupus nephritis immunofluorescence for IgG, IgM, and IgA*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 69.webp|620]]

*Lecture Slides Photos, R18 · Lupus nephritis immunofluorescence for C3 and C1q*

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 70.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 71.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R18 · Alport syndrome GBM on EM* | *Lecture Slides Photos, R18 · Thin basement membrane lesion on EM with measured GBM thickness* |

#### Nephrotic and sclerosing patterns

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 72.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 73.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R18 · Membranous nephropathy on PAS with thickened capillary loops* | *Lecture Slides Photos, R18 · Membranous nephropathy with granular IgG staining along capillary loops* |

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 74.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 75.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R18 · Minimal change disease with a nearly normal glomerulus* | *Lecture Slides Photos, R18 · Primary FSGS with segmental sclerosis* |

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 76.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 77.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R18 · Collapsing glomerulopathy* | *Lecture Slides Photos, R18 · Podocyte injury (podocytopathy) on EM* |

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R18 - Guide photo 78.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R19 - Guide photo 79.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R18 · Kimmelstiel-Wilson nodule in diabetic nephropathy on Jones silver stain* | *Lecture Slides Photos, R19 · Amyloid in a glomerulus on Jones silver stain* |

#### Tubulointerstitial patterns

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R20 - Guide photo 80.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R20 - Guide photo 81.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R20 · BK nephropathy in an allograft kidney* | *Lecture Slides Photos, R20 · Nuclear viral particles of BK nephropathy on EM* |

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R20 - Guide photo 82.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R20 - Guide photo 83.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R20 · Candida in the kidney* | *Lecture Slides Photos, R20 · Xanthogranulomatous pyelonephritis* |

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R20 - Guide photo 84.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R20 - Guide photo 85.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R20 · Light chain casts with acute tubular injury and inflammation* | *Lecture Slides Photos, R20 · Casts positive for kappa light chain by immunofluorescence* |

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R20 - Guide photo 86.webp|440]]

*Lecture Slides Photos, R20 · Acute tubulointerstitial nephritis with interstitial eosinophils*

#### Vascular patterns

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R21 - Guide photo 87.webp|330]]

*Lecture Slides Photos, R21 · Acute thrombotic angiopathy with mural fibrinoid necrosis and a fibrin thrombus*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R21 - Guide photo 88.webp|330]]

*Lecture Slides Photos, R21 · Atheroembolic disease with cholesterol clefts*

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R21 - Guide photo 89.webp\|330]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R21 - Guide photo 91.webp\|330]] |
|:--:|:--:|
| *Lecture Slides Photos, R21 · Diffuse cortical necrosis* | *Lecture Slides Photos, R21 · Renal infarction* |

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R21 - Guide photo 90.webp|330]]

*Lecture Slides Photos, R21 · IgA vasculitis (Henoch-Schönlein purpura) with purpura, IgA staining, and skin histology*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R21 - Guide photo 92.webp|330]]

*Lecture Slides Photos, R21 · Kawasaki disease clinical features*


### Extrarenal findings that redirect the renal differential

- Use an extrarenal finding to broaden or narrow the differential, then verify the renal pattern and relevant testing
    - Rash is a clue, not a renal diagnosis

| Outside-kidney finding | Renal association to consider | Necessary qualifier |
|---|---|---|
| Malar rash, pleuritic chest symptoms, or serositis | **Lupus nephritis** when hematuria, casts, or proteinuria coexist | Urine alone does not classify lupus<br>compare systemic findings with biopsy patterns |
| **Palpable purpura** or hemorrhagic urticaria with abdominal pain and arthralgia | **IgA vasculitis** with renal IgA injury | Renal biopsy may resemble IgA nephropathy, so the systemic syndrome matters |
| Fever or rash after a new medication with AKI | **Drug-associated AIN** | Rash and eosinophilia may be absent<br>consider timing, sediment, and competing causes |
| Hemoptysis or alveolar hemorrhage with rapid kidney-function decline | **Pulmonary–renal syndrome**, including anti-GBM or ANCA-associated disease | Pulmonary bleeding plus RPGN does not choose the antibody or biopsy pattern by itself |
| Upper-airway or lung granulomatous disease with vasculitis | **Granulomatosis with polyangiitis (GPA)** and pauci-immune GN | Compare PR3/MPO serology, biopsy, and the broader clinical picture |
| Asthma or allergic rhinitis with eosinophilia and vasculitis | **Eosinophilic granulomatosis with polyangiitis (EGPA)** | Not every eosinophilic patient has this disease or renal involvement |
| Hearing loss and eye abnormalities with familial hematuria | **Alport syndrome** | Thin GBM lesions can also cause hematuria but lack these extrarenal findings in the course comparison |
| Liver cysts, intracranial aneurysm, or mitral valve prolapse | **Autosomal dominant polycystic kidney disease (ADPKD)** | These are associated findings, not required in every patient |
| Congenital hepatic fibrosis or portal-hypertension findings with childhood cystic kidneys | **Autosomal recessive polycystic kidney disease (ARPKD)** | Severe neonatal disease may also cause pulmonary hypoplasia or respiratory distress |
| Skin fibrofolliculomas with lung cysts or spontaneous pneumothorax | **Birt–Hogg–Dubé syndrome** with renal tumor risk | A skin or lung finding alone does not identify a renal mass histology |
| Cutaneous and uterine leiomyomas with a renal mass | **FH-associated hereditary leiomyomatosis and renal cell cancer (HLRCC) syndrome** | Do not assume a small associated renal tumor is indolent |

### Outcome patterns as cautions
- Use outcome patterns as cautions rather than individualized predictions
    - **It reports roughly 95% childhood PIGN recovery but a worse adult course**
    - **Cellular versus sclerotic anti-GBM crescents signal different reversibility**
    - Active lupus lesions merit attention in a patient with rash, serositis and Libman–Sacks valve lesions
    - Post-ATI diuresis can lose several liters per day for weeks

*Further reading:* [[Renal/Study Material/Concepts/Glomerular Biopsy Pattern Logic.md|Biopsy pattern logic]] · [[Renal/Study Material/Concepts/Urinalysis Pattern Localization.md|Urinalysis localization]] · [[Renal/Study Material/Organisms/Renal - Organisms Mentioned.md|Organism review]] · [[Renal/Lecture/R14 - Intro to Renal Pathology/R14 - Detailed Notes.md|R14 detailed notes]] · [[Renal/Lecture/R15 - Urinalysis/R15 - Detailed Notes.md|R15 detailed notes]] · [[Renal/Lecture/R18 - Renal Pathology - Glomerular Diseases (Part 1) (Nephritic Diseases) (Pathology)/R18 - Detailed Notes.md|R18 detailed notes]] · [[Renal/Lecture/R19 - Glomerular Diseases (Part 2) (Nephrotic Diseases) (Pathology)/R19 - Detailed Notes.md|R19 detailed notes]] · [[Renal/Lecture/R20 - Interstitial Diseases (Pathology)/R20 - Detailed Notes.md|R20 detailed notes]] · [[Renal/Lecture/R21 - Vascular Diseases (Pathology)/R21 - Detailed Notes.md|R21 detailed notes]] · [[Renal/Lecture/R22 - Cystic Diseases & Congenital Anomalies (Pathology)/R22 - Detailed Notes.md|R22 detailed notes]] · [[Renal/Lecture/R28 - Renal & Urinary Tract Malignancies (Urology - Part 1)/R28 - Detailed Notes.md|R28 detailed notes]] · [[Renal/Lecture/R34 - Renal Pathology - Renal Diseases - Slide Review/R34 - Detailed Notes.md|R34 detailed notes]] · [[Renal/Lecture/R38 - Nephrology Clinical Case Discussion/R38 - Detailed Notes.md|R38 detailed notes]] · [[Renal/Lecture/R41 - Renal Gross Specimen Review/R41 - Detailed Notes.md|R41 detailed notes]]

## 10. Anatomy, imaging, obstruction, stones, and masses

*Structure and imaging complement the urine and biopsy patterns above, and obstruction, stones, and masses add the anatomic differential.*

### Cysts versus malformed anatomy

- Distinguish inherited cyst formation from malformed urinary anatomy

| Cystic entity | Genetics / mechanism | Key features |
|---|---|---|
| **ADPKD** | PKD1/PKD2<br>polycystins<br>cAMP/CFTR-dependent cyst fluid | Enlargement<br>extrarenal liver and aneurysm concerns |
| **ARPKD** | PKHD1<br>fibrocystin | Early collecting-duct ectasia<br>congenital hepatic fibrosis |
| Dialysis-associated cysts | Acquired | Follow long-term dialysis |
| **ADTKD** | Dominant tubulointerstitial disease | Bland urine<br>often smaller kidneys |

| Anomaly or term | Key point |
|---|---|
| Dysplasia | Malformed tissue |
| Hypoplasia | Too few otherwise normal nephrons |
| Horseshoe kidney | Fuses at the lower poles and meets the inferior mesenteric artery during ascent |
| Duplex kidney | Upper moieties may obstruct from ectopic ureter/ureterocele, whereas lower moieties reflux |
| VUR | Backward flow |
| Posterior urethral valves | Obstruct the male posterior urethra |
| UPJ obstruction | Blocks pelvis-to-ureter drainage |
| Hydronephrosis | Names dilation, **not** its cause |

- Severe fetal urinary failure may cause oligohydramnios and pulmonary hypoplasia
- **Potter sequence** reflects severe bilateral urine-output impairment
- Unilateral renal agenesis shows an absent kidney with contralateral hypertrophy
- CAKUT can reduce nephron endowment or obstruct and reflux urine
    - **CAKUT accounts for 30–50% of childhood renal replacement therapy**
- **Horseshoe kidney is associated with Turner syndrome** and is held at the inferior mesenteric artery
    - Crossed-fused ectopia lies on one side after contralateral fusion during ascent
- Duplicated collecting systems are complete (two draining ureters) or partial (joining before the bladder)
    - Lower-pole reflux versus upper-pole obstruction
- **Medullary sponge kidney** is collecting-duct ectasia that can present with hematuria, stones or nephrocalcinosis, UTI, or concentrating difficulty
    - It is often incidental and is not synonymous with ADPKD or ADTKD
- **Tuberous sclerosis complex** (TSC1/TSC2) can include renal angiomyolipoma, cysts, and lymphangioma with brain, heart, skin, eye, and lung findings
    - Angiomyolipoma may bleed

| ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R22 - Guide photo 36.webp\|230]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R22 - Guide photo 35.webp\|150]] | ![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R25 - Guide photo 37.webp\|220]] |
|:--:|:--:|:--:|
| *Lecture Slides Photos, R22 · Horseshoe kidney on coronal imaging* | *Lecture Slides Photos, R22 · CT image of enlarged bilateral cystic kidneys* | *Lecture Slides Photos, R25 · Bilateral collecting-system dilation labeled hydronephrosis* |

### Imaging choices

| Diagnostic question | Course-supported approach | Limit or discriminator |
|---|---|---|
| Dilation, kidney size, cortex, bladder | **Ultrasound** surveys anatomy and hydronephrosis | Bright cortex, small kidney, or thin parenchyma does not identify histology<br>biopsy answers that |
| Reflux or posterior urethral anatomy | **VCUG** shows reflux/urethra | US may show dilation |
| Split function, scarring, drainage | **Radionuclide studies** answer distinct functional questions | DMSA cortical scar can exist with normal US |
| Connected central fluid versus separate cysts | UPJ obstruction can produce central communicating dilation | MCDK has peripheral separate cysts and poor function |
| Solid renal mass | Multiphase pre/postcontrast **CT** characterizes enhancement<br>MRI helps with a contrast concern or venous extent | Simple cyst is anechoic/thin-walled/nonenhancing<br>macroscopic fat suggests AML<br>fat-poor AML or enhancing oncocytoma can mimic RCC |
| Collecting-system cancer | Inspect the full urothelium with excretory CT/MR urography when indicated | Renal/bladder US can miss an upper-tract lesion |

- Focus imaging review on staging and urographic distinctions rather than memorizing every displayed HU value or CT phase detail
- Renal-artery avulsion can show an unperfused kidney
    - A generic anatomic survey may be insufficient
- Renal trauma can show whole-kidney or segmental nonperfusion depending on the artery
    - Renal laceration and perinephric hematoma show perirenal trauma appearances
- Medical renal disease shows an echogenic cortex and shrinking thin parenchyma, and imaging is nonspecific
- Transplant rejection (hyperacute, acute, chronic) is assessed by function and perfusion
- A simple cyst has a thin wall, anechoic fluid, and no enhancement
    - Bosniak complexity changes follow-up rather than making every cyst malignant

#### Imaging examples

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R25 - Guide photo 106.webp|660]]

*Lecture Slides Photos, R25 · Renal CT phases correlated with histology*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R25 - Guide photo 105.webp|620]]

*Lecture Slides Photos, R25 · Radionuclide renal scan with normal-function criteria*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R25 - Guide photo 103.webp|460]]

*Lecture Slides Photos, R25 · Voiding cystourethrogram of posterior urethral valves*

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R25 - Guide photo 104.webp|400]]

*Lecture Slides Photos, R25 · Voiding cystourethrogram with high-grade vesicoureteral reflux and a trabeculated bladder*


### Renal masses and staging

- Distinguish cortical RCC from renal-pelvis urothelial carcinoma

| Renal tumor | Course association |
|---|---|
| **Clear cell RCC** | VHL/3p25<br>venous extension |
| Papillary type 1 | MET<br>chromosome 7/17 gain |
| Papillary type 2 (aggressive) | FH / HLRCC |
| Chromophobe | Birt–Hogg–Dubé |
| Benign oncocytoma | Mitochondria-rich morphology<br>possible sestamibi uptake |

| Slide size shorthand | Category |
|---|:--:|
| <4 cm | T1a |
| >4 to ≤7 cm | T1b |
| >7 cm | T2 |

- **A 5 cm renal mass falls in the taught T1b size category**
    - Size neither proves malignancy nor surgical ease
- **The classic pain–hematuria–palpable-mass triad is uncommon**
- Choose surveillance, partial/radical surgery, or selected ablation using biology, anatomy, comorbidity, opposite kidney and preference
    - **An IVC thrombus does not automatically mean distant metastasis**
- **Sudden left varicocele in an older man can point to renal-vein obstruction**
- Most solid renal cortical masses are found incidentally
- Before choosing management, confirm two kidneys and characterize location, depth, collecting-system or hilar proximity, necrosis, venous extension, nodes, and other-organ invasion
- A renal mass with prior eye loss from retinal angioma should cue **VHL syndrome**
- **Stauffer syndrome** is nonjaundiced hepatic dysfunction associated with RCC that reverses after nephrectomy
- The hairy-kidney appearance of Erdheim–Chester disease is a Step 1 / UWorld association

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R28 - Guide photo 38.webp|620]]

*Lecture Slides Photos, R28 · Renal mass with labeled renal-vein and IVC involvement*

### Stones and obstruction

- **For stones, obstruction rather than stone diameter drives pain/pressure risk**
- **Noncontrast CT** is the taught imaging approach
- Match ESWL, URS, and PCNL to size, density, location, infection and patient context rather than one size rule

> [!warning] Infected obstruction
> - Infected obstruction needs drainage before definitive removal

| Stone | Crystal clue | Urine chemistry or mechanism | Course management |
|---|---|---|---|
| **Calcium oxalate** | Envelope | — | Prevention may require normal dietary calcium, lower salt/protein, citrate, or selective thiazide **rather than** a low-calcium diet |
| **Uric acid** | — | Low urine pH around 5–5.5 | Potassium-citrate alkalinization may dissolve it |
| **Cystine** | Hexagon | COLA transport case | Water, alkalinization, and selected thiol drugs |
| **Struvite** | Coffin lid | Urease infection<br>possible staghorn | Infection control and removal of debris |

- **Branching *Proteus*-associated stones carry infection and XGP risk**

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R29 - Guide photo 40.webp|600]]

*Lecture Slides Photos, R29 · Staghorn calculus slide with CT examples*

- A cut-open specimen shows two upper-pole calyceal concretions, one branching
    - The guide links this staghorn configuration to urease-associated struvite, classically *Proteus* at genus level, and acute pyelonephritis
        - Obstruction can foster infection, although ascending or hematogenous routes also exist
- Gross shape does not identify the organism without culture

*Further reading:* [[Renal/Study Material/Concepts/Stone Type and Urine Chemistry.md|Stone Type and Urine Chemistry]] · [[Renal/Lecture/R22 - Cystic Diseases & Congenital Anomalies (Pathology)/R22 - Detailed Notes.md|R22 detailed notes]] · [[Renal/Lecture/R25 - Renal Imaging - Part 1 (Radiology)/R25 - Detailed Notes.md|R25 detailed notes]] · [[Renal/Lecture/R28 - Renal & Urinary Tract Malignancies (Urology - Part 1)/R28 - Detailed Notes.md|R28 detailed notes]] · [[Renal/Lecture/R29 - Renal Imaging - Part 2 (Radiology)/R29 - Detailed Notes.md|R29 detailed notes]] · [[Renal/Lecture/R33 - Stones & Obstruction (Urology)/R33 - Detailed Notes.md|R33 detailed notes]] · [[Renal/Lecture/R41 - Renal Gross Specimen Review/R41 - Detailed Notes.md|R41 detailed notes]]

## 11. Diuretics, medication toxicity, and treatment traps

*Therapeutic and toxic drug effects on these nephron sites connect physiology to clinical reasoning.*

![[Renal/Other/Media/Study Guide Diagrams/Renal - Diuretic Sites of Action.excalidraw.svg|760]]

*Schematic · primary nephron site of each diuretic class*

| Segment / class | First mechanism | Key results |
|---|---|---|
| **Proximal** carbonic anhydrase inhibitor | Acetazolamide reduces H⁺ recycling / NHE3-linked HCO₃⁻ recovery | Bicarbonaturia, alkaline urine, hyperchloremic acidosis, K⁺ wasting |
| **Luminal osmotic agent** | Filtered, unreabsorbed IV mannitol holds tubular water | Osmotic diuresis strongest in water-permeable segments |
| **TAL loop** inhibitor | NKCC2 inhibition removes K⁺ recycling and lumen-positive paracellular Ca²⁺/Mg²⁺ uptake | Strong salt/divalent losses<br>impaired dilution and concentration<br>distal Na⁺-driven K⁺/H⁺ loss |
| **DCT thiazide** | NCC block alters Na⁺/Ca²⁺ exchange | Lower urine Ca²⁺<br>impaired dilution<br>concentrating ability retained |
| **ENaC blocker** (amiloride, triamterene) | Direct apical ENaC block | Spares K⁺/H⁺<br>hyperkalemia/acidosis possible |
| **MR antagonist** (spironolactone, eplerenone, finerenone) | Oppose aldosterone signaling | Spares K⁺/H⁺<br>hyperkalemia/acidosis possible |

- Downstream compensation limits Na⁺ excretion with acetazolamide, and efficacy wanes as plasma bicarbonate falls
- Volume depletion is a caution with mannitol
- **Ethacrynic acid is the non-sulfonamide loop exception**
- **Chlorthalidone and indapamide** are the important thiazide-like agents to recognize
    - Chlorthalidone has a long stated half-life (~47 hours) and red-cell distribution
    - Class effects include hypocalciuria, impaired dilution, K⁺ loss, hyponatremia, volume depletion, gout, glucose intolerance, and hyperlipidemia
- Activated-ENaC Liddle logic favors direct blockade over MR antagonism
- Loop agents can promptly unload venous pressure in pulmonary edema before later diuresis but **may cause volume contraction, low K⁺/Mg²⁺, alkalosis, ototoxicity, and gout**
    - Loop-plus-thiazide can overcome resistance while compounding K⁺ loss
    - Acetazolamide plus loop may oppose acid–base effects but also compound K⁺ depletion
- **Lithium can enter through ENaC and disrupt ADH–V₂–cAMP–AQP2**
    - Amiloride is not the same mechanism as an aquaretic V2 antagonist
    - **HCTZ may raise lithium concentration**
- Focus carbonic-anhydrase inhibitor review on mechanism and major clinical effects rather than pharmacokinetic minutiae

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R17 - Guide photo 48.webp|560]]

*Lecture Slides Photos, R17 · Mineralocorticoid-receptor signaling and ENaC expression*

### Exposure timeline and renal phenotype

- Match the complete exposure timeline to the renal phenotype rather than anchoring on one clue

| Agent | Renal or clinical association |
|---|---|
| **ACE inhibition** | Cough/angioedema can pair with K⁺ and creatinine rise |
| **Gentamicin** | High trough with proximal uptake/ATN |
| **Amphotericin B** | Urinary K⁺/Mg²⁺ wasting rather than PPI-associated gastrointestinal Mg loss |
| **Cisplatin** | Granular casts, Mg depletion, and a positive-UAG normal-gap acidosis |
| **Furosemide** | Common overdiuresis and possible AIN/ototoxicity |
| **Lithium** | Postoperative dilute polyuria, Na⁺ 154, and no desmopressin response |
| IV iodinated CT contrast, gadolinium MRI in advanced CKD, oral CT contrast | Distinct taught risks |
| Atazanavir-class drugs | Can crystallize |
| Oxycodone plus oxybutynin | Can cause postoperative retention/hydronephrosis |

- **Loop diuretic adverse effects** and **lithium-associated nephrogenic DI** are high-yield associations
    - **Overdiuresis is more common than AIN or ototoxicity** with furosemide
- Clinical AI output still requires full patient context, independent reasoning, privacy and evidence checks

- Ibuprofen may contribute to hypertension but does not explain renal K⁺ wasting
    - Spironolactone blocks the mineralocorticoid receptor, whereas amiloride blocks ENaC directly
    - The options are named without a dose or final prescription
- Distinguish naproxen/ACE-inhibitor perfusion effects, gentamicin/contrast tubular co-insults, and furosemide effects on fluid balance
    - Use the exposure *timeline* and urine phenotype rather than treating every medication as the proven cause


### Other drugs named in the course

| Drug | Class | Course point |
|---|---|---|
| **Tolvaptan** | V2 antagonist (oral) | Lists hyponatremia and SIADH<br>Lecturer skipped it for time |
| **Conivaptan** | V1a/V2 antagonist (IV) | Lists hyponatremia and CHF contexts<br>Lecturer skipped it for time |
| **Calcium gluconate** | IV calcium salt | Immediate cardiac-membrane stabilizer in hyperkalemia<br>Does not move K⁺ into cells or remove it |
| **Potassium citrate** | Urinary alkalinizer and citrate | Dissolves uric acid stones<br>Citrate inhibitor for calcium stones<br>Not definitive for infected struvite |
| **Sodium bicarbonate** | Alkali | CKD acidosis target above 22 mEq/L if possible |
| **Cinacalcet** | Calcimimetic | Raises CaSR sensitivity so lower calcium suppresses PTH<br>Opposite of lithium's raised CaSR threshold |
| **Calcitriol** | Active vitamin D | CKD mineral-bone management<br>Distinct from nutritional vitamin D3 or ergocalciferol |
| **Daprodustat** | HIF-pathway drug | CKD anemia option alongside ESAs, iron, and transfusion |
| **Losartan** | ARB | Reduces proteinuria and slows CKD progression in the trial shown |
| **Sparsentan** | Dual endothelin/angiotensin receptor antagonist | Proteinuria-reduction example |
| **Finerenone** | Nonsteroidal MR antagonist | Kidney and heart anti-inflammatory and antifibrotic framing |
| **Bevacizumab** | VEGF inhibitor | Course case of anti-VEGF therapy preceding biopsy-proven thrombotic microangiopathy |
| **Tamsulosin** | Alpha blocker | Facilitates passage of some ureteral stones and eases stent symptoms<br>Does not relieve infected obstruction |
| **Pantoprazole** | Proton pump inhibitor | Answer-selected culprit for drug-induced AIN in a course case |
| **Ibuprofen** | NSAID | Can raise blood pressure through prostaglandin inhibition<br>Does not explain renal K⁺ wasting |
| **Lithium** | Mood stabilizer | Raises the CaSR calcium threshold so PTH and calcium can rise<br>Also causes nephrogenic DI |

*Further reading:* [[Renal/Study Material/Integration/Diuretic Resistance and Electrolyte Tradeoffs.md|Diuretic tradeoffs]] · [[Renal/Lecture/R16 - Diuretics I (Pharmacology)/R16 - Detailed Notes.md|R16 detailed notes]] · [[Renal/Lecture/R17 - Diuretics II (Pharmacology)/R17 - Detailed Notes.md|R17 detailed notes]] · [[Renal/Lecture/R36 - Treatment Pitfalls & AI Use Case Studies (Clinical)/R36 - Detailed Notes.md|R36 detailed notes]] · [[Renal/Lecture/R38 - Nephrology Clinical Case Discussion/R38 - Detailed Notes.md|R38 detailed notes]] · [[Renal/Lecture/R39 - Renal Mystery Illness Questions for Discussion/R39 - Detailed Notes.md|R39 detailed notes]]

## 12. CKD complications and renal replacement

*Chronic loss of nephron function brings the complications and replacement options below.*

- **CKD prognosis uses both GFR and albuminuria**
    - Combine pressure, glycemia, and proteinuria management with bone/mineral, acidosis, and anemia care
    - Losartan, SGLT2 inhibition, finerenone and sparsentan are course examples
        - **The teaching aims for bicarbonate above 22 if feasible while recognizing sodium/K⁺ tradeoffs**
- **Refractory volume/acidosis**, malnutrition or symptomatic uremia contribute to replacement decisions rather than a single automatic GFR threshold
- **CKD is also endocrine failure**
    - Cortical peritubular/interstitial fibroblasts release erythropoietin and CKD can cause anemia
    - Proximal-tubule 1α-hydroxylation converts liver-stored 25-hydroxyvitamin D to calcitriol, and CKD can lower it
    - Anemia is frequent in advanced disease but not universal
- CKD mineral-bone disorder includes hypocalcemia, hyperphosphatemia, secondary hyperparathyroidism, and renal osteodystrophy
    - These are possible consequences, not criteria every patient must meet
- Uremic syndrome adds symptoms such as pericarditis, pleuritis, encephalopathy, and neuropathy
    - Symptomatic uremia is a replacement indication
- ESKD is GFR below 5% of age-expected normal in the source definition
    - Later lectures use it as a progression outcome rather than a cause
- Transplantation carries graft-rejection risk
- **Course case Harry**
    - CKD can reduce EPO/RBC production and proximal-tubule calcitriol activation

| Modality | Mechanism | Access and practical points |
|---|---|---|
| **Hemodialysis (HD)** | Extracorporeal diffusion plus pressure ultrafiltration | Fistula, graft, or catheter access |
| **Peritoneal dialysis (PD)** | Peritoneum with an osmotic dextrose gradient | Home flexibility<br>peritonitis risk |

- Transplantation and conservative no-dialysis care must be considered against burden and patient goals
- Dialysis may be needed for refractory overload, K⁺, acidosis, symptomatic uremia, or a dialyzable toxin
    - In the worked case, overload becomes the near-term concern after initial stabilization

*Further reading:* [[Renal/Lecture/R31 - Treatment Strategies & Dialysis/R31 - Detailed Notes.md|R31 detailed notes]] · [[Renal/Lecture/R37 - Clinical Nephrology Case Studies (SEA Session)/R37 - Detailed Notes.md|R37 detailed notes]]

<div style="page-break-after: always;"></div>

## Calculation sheet for print

### Page 1 · Filtration and clearance

#### Filtration fraction

$$
\mathrm{FF}=\frac{\mathrm{GFR}}{\mathrm{RPF}}
$$

- Worked example
    - 120 mL/min ÷ 600 mL/min = 0.20 = 20%
    - Both flows must use the same units, so FF has no units
- The worked model holds GFR at 120 mL/min while varying RPF
    - Actual GFR may change with RPF

#### Clearance of substance x

$$
C_x=\frac{U_x\,\dot V}{P_x}
$$

- Uₓ and Pₓ use matching concentration units
    - V̇ is urine volume per time
- Practice values
    - (60 mg/dL × 2 mL/min) ÷ 1 mg/dL = 120 mL/min
    - Clearance is a hypothetical plasma volume per time, not the urine volume
- Inulin clearance approximates GFR
    - **Creatinine clearance** can slightly overestimate it

#### Renal blood flow

$$
\mathrm{RBF}=\frac{\mathrm{RPF}}{1-\mathrm{Hct}}
$$

- Practice values
    - 600 mL/min ÷ (1 − 0.40) = 1,000 mL/min
    - Use hematocrit as a fraction, not 40
- Check dimensions
    - Concentration × urine volume/time ÷ plasma concentration leaves volume/time
- PAH clearance approximates RPF only while renal extraction remains high and secretion is unsaturated
    - After appreciable PAH escapes in renal-vein plasma, its clearance is not total RPF

<!-- PRINT_PAGE_BREAK -->
<div style="page-break-after: always;"></div>

### Page 2 · Acid–base and water

#### Serum anion gap

$$
\mathrm{AG}=[\mathrm{Na}^{+}]-\bigl([\mathrm{Cl}^{-}]+[\mathrm{HCO}_{3}^{-}]\bigr)
$$

```tikz
\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth, scale=0.8, transform shape]
\def\s{0.03}
\filldraw[fill=blue!15, draw=blue!70!black, thick] (0,0) rectangle (2.2,{141*\s});
\node at (1.1,{70*\s}) {Na$^{+}$ 141};
\filldraw[fill=green!20, draw=green!50!black, thick] (4,0) rectangle (6.2,{102*\s});
\filldraw[fill=yellow!30, draw=orange!80!black, thick] (4,{102*\s}) rectangle (6.2,{116*\s});
\filldraw[fill=white, draw=red!70!black, thick, dashed] (4,{116*\s}) rectangle (6.2,{141*\s});
\node at (5.1,{51*\s}) {Cl$^{-}$ 102};
\node[font=\footnotesize] at (5.1,{109*\s}) {HCO$_3^{-}$ 14};
\node[red!70!black] at (5.1,{128.5*\s}) {AG 25};
\node[above=2pt] at (1.1,{141*\s}) {Cations};
\node[above=2pt] at (5.1,{141*\s}) {Anions};
\node[below=3pt, align=center, font=\footnotesize] at (3.1,0) {mEq/L, worked case};
\end{tikzpicture}
\end{document}
```

*Schematic · worked shock case from the acid–base section, with unmeasured anions filling the gap between Na⁺ and measured anions*

- Worked case
    - 141 − (102 + 14) = 25 mEq/L
    - Use values from the same patient's chemistry panel
- The course uses 8–16 mEq/L as a teaching reference

#### Winter's expected PaCO₂ in metabolic acidosis

$$
P_{\mathrm{aCO}_{2},\,\mathrm{expected}}=1.5[\mathrm{HCO}_{3}^{-}]+8\pm2\ \mathrm{mmHg}
$$

- Worked case
    - 1.5 × 14 + 8 ± 2 = 27–31 mm Hg
    - Measured PaCO₂ of 28 mm Hg lies within the expected range
- A result outside the expected range suggests an additional respiratory process

#### Free-water clearance

$$
C_{\mathrm{H}_{2}\mathrm{O}}=\dot V\left(1-\frac{U_{\mathrm{osm}}}{P_{\mathrm{osm}}}\right)
$$

- Uosm and Posm must use the same osmolality units
    - V̇ is a volume per time
- Practice values
    - 2 L/day × (1 − 150/300) = +1 L/day
    - Positive means urine is dilute relative to plasma
        - Zero means equal osmolality
        - Negative means concentrated urine
- Prioritize the sign over full calculation

- A gap or compensation equation classifies the measured pattern
    - It does not establish the cause by itself
- Free-water-clearance sign does not independently determine volume status, central versus nephrogenic DI, or total water balance

<div style="page-break-after: always;"></div>

### Page 3 · Forces, tonicity, and concentration

#### Net filtration force

$$
P_{\mathrm{net}}=P_{gc}-P_{T}-\pi_{gc}
$$

- Worked example
    - 60 − 18 − 32 = 10 mmHg
- Glomerular hydrostatic pressure drives filtration
    - Tubular hydrostatic and glomerular oncotic pressures oppose it

#### Single-nephron GFR

$$
\mathrm{SNGFR}=K_f\times P_{\mathrm{net}}
$$

- Worked example
    - K<sub>f</sub> × 10 mmHg for the filtration-force example above

#### Solvent drag

$$
J_s=\mathrm{SNGFR}\times C\times(1-\sigma)
$$

- σ near 0 permits passage
- σ near 1 restricts passage

#### Peritubular reabsorptive force

$$
F_{\mathrm{reabs}}=(P_{\mathrm{int}}+\pi_{\mathrm{cap}})-(P_{\mathrm{cap}}+\pi_{\mathrm{int}})
$$

- Worked example
    - (6 + 32) − (13 + 15) = +10 mmHg

#### PAH clearance and RPF

$$
C_{\mathrm{PAH}}=\frac{U_{\mathrm{PAH}}\,\dot V}{P_{\mathrm{PAH}}}\approx\mathrm{RPF}
$$

- The approximation needs near-zero renal-venous PAH and unsaturated secretion
    - After appreciable PAH escapes in renal-vein plasma, its clearance is not total RPF

#### Charge concentration

$$
\mathrm{mEq/L}=\mathrm{mmol/L}\times\lvert z\rvert
$$

- Worked example
    - 2.5 mmol/L Ca²⁺ × 2 = 5 mEq/L
    - This is charge, not twice as many osmotic particles

#### Tonicity and calculated osmolality

$$
\mathrm{Tonicity}\approx 2[\mathrm{Na}^{+}]+\frac{[\mathrm{glucose}]}{18}
\qquad
\mathrm{Osm}_{\mathrm{calc}}=2[\mathrm{Na}^{+}]+\frac{[\mathrm{glucose}]}{18}+\frac{\mathrm{BUN}}{2.8}
$$

- Glucose and BUN are in mg/dL
- Urea (BUN/2.8) is not an effective cell-shifting osmole

#### Urine volume from solute load

$$
\dot V=\frac{\text{daily solute load}}{U_{\mathrm{osm}}}
$$

- Worked example
    - 800 mOsm/day ÷ 400 mOsm/L = 2 L/day
    - Osmolality 80 or 1200 mOsm/kg gives roughly 10 or 0.67 L/day

#### Henderson–Hasselbalch

$$
\mathrm{pH}=6.1+\log\frac{[\mathrm{HCO}_{3}^{-}]}{0.03\,P_{\mathrm{CO}_{2}}}
$$

- Lower HCO₃⁻ or higher pCO₂ lowers pH

#### Urine anion gap

$$
\mathrm{UAG}=U_{\mathrm{Na}^{+}}+U_{\mathrm{K}^{+}}-U_{\mathrm{Cl}^{-}}
$$

- Negative with appropriate NH₄Cl excretion in diarrhea
- Positive when distal acidification fails

### Page 4 · Body fluids, balance, and filtration derivations

#### Body-fluid volumes

$$
\begin{aligned}
\mathrm{TBW}&=0.6\ \mathrm{L/kg}\times\mathrm{BW}\\
\mathrm{ECV}&=0.2\ \mathrm{L/kg}\times\mathrm{BW}\\
\mathrm{ICV}&=0.4\ \mathrm{L/kg}\times\mathrm{BW}=\mathrm{TBW}-\mathrm{ECV}\\
\mathrm{PV}&=0.05\ \mathrm{L/kg}\times\mathrm{BW}\\
\mathrm{TBV}&=\frac{\mathrm{PV}}{1-\mathrm{Hct}}
\end{aligned}
$$

- Worked example for 70 kg
    - TBW 42 L, ECV 14 L, ICV 28 L, PV 3.5 L
- ECV is plasma plus interstitial volume
    - Plasma is the water portion of blood
- The TBV form also converts RPF to RBF

#### Hypertonic salt load (worked)

$$
\begin{aligned}
\text{Total solute}&=280\times42=11{,}760\ \mathrm{mOsm}\\
\text{ECF solute}&=280\times14=3{,}920\ \mathrm{mOsm}\\
\text{After }+500\ \mathrm{mOsm}&=12{,}260\ \mathrm{mOsm}\ \Rightarrow\ \frac{12{,}260}{42}=292\ \mathrm{mOsm/L}
\end{aligned}
$$

- New ECV is 4,420 ÷ 292 = 15.1 L
    - New ICV is 42 − 15.1 = 26.9 L
- ECF Na⁺ is about 292 ÷ 2 = 146 mEq/L
- ECF expands and ICF shrinks

#### Pure-water load (worked)

$$
\mathrm{Osm}=\frac{11{,}760}{42+2}\approx267\ \mathrm{mOsm/L}
$$

- New ECV is 3,920 ÷ 267 = 14.7 L
    - New ICV is 44 − 14.7 = 29.3 L
- Both compartments swell

#### Excretion balance and filtered water

$$
\text{Excretion}=\text{filtered}+\text{secreted}-\text{reabsorbed}
\qquad
\text{Filtered load}=\mathrm{GFR}\times P_x
$$

- For inulin, filtered equals excreted
    - $\mathrm{GFR}\times P_{\mathrm{inulin}}=U_{\mathrm{inulin}}\dot V$

$$
180-178.5=1.5\ \mathrm{L/day}
\qquad
\frac{178.5}{180}\approx99.2\%\ \text{reabsorbed}
$$

$$
\text{Fraction reabsorbed}=1-\frac{1}{(\mathrm{TF/P})_{\mathrm{inulin}}}
$$

- TF/P inulin of 3 means one-third of the water remains and two-thirds was reabsorbed

#### Renal plasma flow by mass balance

$$
\mathrm{RPF}=\mathrm{RVF}+\dot V
\qquad
\mathrm{RPF}\,[RP_x]=\mathrm{RVF}\,[RV_x]+[U_x]\,\dot V
\ \Rightarrow\
\mathrm{RPF}=\frac{[U_x]\,\dot V}{[RP_x]-[RV_x]}
$$

- Urine flow is only 1–2 mL/min, so RVF is almost RPF (600 versus 599 mL/min)
- With PAH no venous sample is needed
    - $\mathrm{RPF}\approx\dfrac{U_{\mathrm{PAH}}\dot V}{P_{\mathrm{PAH}}}$

#### Osmotic pressure and the reflection coefficient

$$
\Delta\pi=RT\sum\Delta C_i
\qquad
\Delta\pi=RT\sum\sigma_i\,\Delta C_i
\qquad
\sigma=\frac{\Delta\pi_{\mathrm{effective}}}{\Delta\pi_{\mathrm{ideal}}}
$$

- R is the gas constant and T is absolute temperature
- σ = 1 for solutes that cannot cross the membrane
    - σ = 0 for solutes that cross as easily as solvent

#### Single-nephron GFR (worked)

$$
\mathrm{SNGFR}=4.2\ \mathrm{nL\,min^{-1}\,mmHg^{-1}}\times13\ \mathrm{mmHg}=54.6\ \mathrm{nL/min}
$$

- Net filtration force falls along the capillary
    - Afferent end 60 − 20 − 20 = 20 mmHg
    - Efferent end 60 − 20 − 33 = 7 mmHg

#### Clearance practice

$$
C_x=\frac{250\ \mathrm{mg/dL}\times0.5\ \mathrm{mL/min}}{2.5\ \mathrm{mg/dL}}=50\ \mathrm{mL/min}
$$

$$
C_{\mathrm{Cr}}=\frac{0.07\times1{,}620\ \mathrm{mg/24\,h}}{1.1\ \mathrm{mg/dL}}\approx103\ \mathrm{mL/min}
$$

- Converting dL to mL and 24 h to min gives the factor 0.07
    - 1 dL = 100 mL and 24 h = 1,440 min
- Inulin comparison
    - Plasma inulin 1 and urine inulin 150 mg/mL at 1 mL/min give GFR 150 mL/min
    - Solute X at plasma 2 and urine 100 mg/mL clears 50 mL/min, below GFR, so it is net reabsorbed

#### Wall tension and autoregulation

$$
T=r\times p
\qquad
\mathrm{BP}=\mathrm{CO}\times\text{resistance}
$$

- Afferent constriction or dilation changes wall tension and therefore flow
- Counterfactual illustration without autoregulation
    - BP 100 → 125 mmHg (+25%) would take GFR from 180 to 225 L/day
    - That would excrete 225 − 178.5 = 46.5 L/day of urine

### Page 5 · Sodium, osmolality, and acid–base extensions

#### Sodium filtered and reabsorbed

$$
100\ \mathrm{mL/min}\times1{,}440\ \mathrm{min/day}=144\ \mathrm{L/day}
\qquad
140\ \mathrm{mEq/L}\times144\ \mathrm{L/day}=20{,}160\ \mathrm{mEq/day}
$$

- Intake of 4 g Na⁺ is 4 × 43.48 ≈ 174 mEq/day
    - Na⁺ is 23 g/mol and 1 mmol equals 1 mEq
- Reabsorbed is 20,160 − 174 = 19,986 mEq/day
    - That is 99.15% of the filtered load

#### Saline sodium concentrations

- 0.9% saline carries 154 mEq/L and is isotonic
- 0.45% saline carries about half of that
- 3% saline carries 513 mEq/L

#### Calculated osmolality and osmolal gap

$$
\mathrm{Osm}_{\mathrm{calc}}=2[\mathrm{Na}^{+}]+\frac{\text{glucose}}{18}+\frac{\mathrm{BUN}}{2.8}
\qquad
\text{Osmolal gap}=\mathrm{Osm}_{\mathrm{measured}}-\mathrm{Osm}_{\mathrm{calc}}
$$

- Worked case
    - 2(140) + 5 + 10 = 295 mOsm/kg
    - Measured 340 gives an osmolal gap of 45
- BUN has two nitrogens (28 g/mol) so the divisor is 2.8
    - Glucose is 180 g/mol so the divisor is 18
- Tonicity adds other effective osmoles such as dye or mannitol

#### Hyperglycemia and serum sodium

$$
\mathrm{Na}^{+}_{\mathrm{corrected}}=\mathrm{Na}^{+}_{\mathrm{measured}}+1.6\times\frac{\text{glucose}-100}{100}
$$

- Worked case
    - Glucose 1,600 gives (1,600 − 100) ÷ 100 = 15
    - 15 × 1.6 = 24 and 135 + 24 ≈ 159 mEq/L

#### Osmolar and free-water clearance

$$
\dot V=C_{\mathrm{osm}}+C_{\mathrm{H_{2}O}}
\qquad
C_{\mathrm{osm}}=\frac{U_{\mathrm{osm}}\dot V}{P_{\mathrm{osm}}}
\ \Rightarrow\
C_{\mathrm{H_{2}O}}=\dot V-C_{\mathrm{osm}}
$$

- If U<sub>osm</sub>/P<sub>osm</sub> is 1 the urine is isoosmotic and C<sub>H₂O</sub> is zero

#### Urine concentration limits and obligatory volume

$$
V_{\min}=\frac{\text{solute load}}{U_{\mathrm{osm,max}}}=\frac{600\ \mathrm{mOsm/day}}{1{,}200\ \mathrm{mOsm/L}}=0.5\ \mathrm{L/day}
$$

- The kidney can concentrate urine 4-fold (about 1,200 mOsm/L) or dilute it 7-fold (about 40 mOsm/L)
- Seawater example
    - A 1 L seawater load of 1,200 mOsm needs 1,200 ÷ 1,200 = 1 L of urine
    - Clearing it plus the 0.5 L metabolic load takes 1.5 L of urine for 1 L drunk

#### Saline with concentrated urine (worked)

$$
\frac{308\ \mathrm{mOsm}}{750\ \mathrm{mOsm/L}}\approx0.41\ \mathrm{L\ urine}
\ \Rightarrow\
1-0.41\approx0.6\ \mathrm{L\ retained}
$$

- 1 L of 0.9% saline is 308 mOsm
- A concentrated urine excretes the solute in less water, so water is retained

#### Expected pCO₂ in metabolic alkalosis

$$
P_{\mathrm{CO_{2},\,expected}}=0.7\,\bigl([\mathrm{HCO}_{3}^{-}]-24\bigr)+40\pm2\ \mathrm{mmHg}
$$

- Worked cases
    - HCO₃⁻ 36 gives 0.7 × 12 + 40 = 48 and a measured 47 is compensated
    - HCO₃⁻ 43 gives 0.7 × 19 + 40 = 53.3 and a measured 54 is compensated

#### Bicarbonate space

$$
\text{HCO}_{3}^{-}\ \text{given (mEq)}=0.5\times\text{weight (kg)}\times\Delta[\mathrm{HCO}_{3}^{-}]
$$

- 400 mEq in a 70 kg patient predicts a rise of about 11 mEq/L
    - A measured rise of only 1 mEq/L means ongoing acid production

#### Anion gap worked values

- 150 − (12 + 115) = 23 (high)
- 138 − (36 + 90) = 12 (normal)
- 135 − (38 + 92) = 5 (low)
- 137 − (43 + 85) = 9 (normal)
- 140 − (6 + 105) = 29 (high)
- 148 − (7 + 100) = 41 (high)

#### Acid–base ratio form

$$
[\mathrm{H}^{+}]\propto 24\times\frac{P_{\mathrm{CO_{2}}}}{[\mathrm{HCO}_{3}^{-}]}
$$

- Lungs set pCO₂
    - Kidney and GI tract set HCO₃⁻

#### Net acid excretion

$$
\mathrm{NAE}=\text{titratable acidity}+\mathrm{NH_{4}^{+}}\ \text{excretion}-\text{urinary HCO}_{3}^{-}
$$

- Increased ammonium enhances NAE
- Fixed acid is about 1 mmol/kg/day on a nonvegetarian diet (70–100 mEq/day)
    - Filtered bicarbonate (140 L/day × 24 mEq/L = 3,360 mEq/day in the lecture example) is reclaimed first

#### Corrected calcium

$$
\mathrm{Ca}_{\mathrm{corrected}}=\mathrm{Ca}_{\mathrm{measured}}+0.8\,(4-\text{albumin})
$$

- Albumin 2 g/dL with Ca 7 mg/dL corrects to 8.6 mg/dL

*Sources:* [[Renal/Lecture/R3 - Filtration & GFR (Physiology)/R3 - Detailed Notes.md|R3]] · [[Renal/Lecture/R4 - Renal Plasma Flow (Physiology)/R4 - Detailed Notes.md|R4]] · [[Renal/Study Material/Concepts/Renal Clearance and Solute Handling.md|Clearance concept]] · [[Renal/Lecture/R9 - Acid-Base Regulation (Physiology)/R9 - Detailed Notes.md|R9]] · [[Renal/Lecture/R10 - Renal Physiology Lecture Review (Physiology)/R10 - Detailed Notes.md|R10]] · [[Renal/Lecture/R35 - Acid-Base Case Studies Advanced (Clinical)/R35 - Detailed Notes.md|R35]] · [[Renal/Lecture/R38 - Nephrology Clinical Case Discussion/R38 - Detailed Notes.md|R38]]

## Final retrieval checklist

- Distinguish blood from filtrate, the second capillary bed from a second filter, and osmoles from charge equivalents and tonicity
- **For fluid loss**, predict ECF tonicity → ICF shift → EABV before naming a hormone
- **For filtration**, identify the affected force or arteriole
    - Distinguish excretion rate, clearance, GFR, RPF, and FF
    - Do not call arbitrary clearance GFR or PAH clearance total RPF after saturation
- **For transport**, compare TF/P to inulin, and distinguish glucose threshold from T<sub>m</sub>
- **For concentrated urine**, require both ADH-responsive permeability and the medullary gradient
    - Use Uosm/Posm to determine the free-water-clearance sign
- **For low macula-densa NaCl**, recall NO/prostaglandin afferent dilation and renin/Ang II efferent constriction
    - For high NaCl, recall ATP/adenosine afferent constriction and less renin
- **For distal salt loss or ENaC gain**, follow distal Na⁺ delivery/ENaC → K⁺ secretion and α-intercalated H⁺ secretion → possible hypokalemic alkalosis
- **For an ABG**, classify pH and respiratory/metabolic direction, then separate recycled from new HCO₃⁻ and never calculate a patient-specific gap from someone else's labs
- **For incontinence**, identify storage versus voiding and localize the lesion before predicting urge or overflow

### High-yield priority topics

- Prioritize the physiology that links case data to mechanism
    - TGF mediators
    - **Glucose threshold** 180–200 mg/dL versus T<sub>m</sub> 375 mg/min
    - NKCC/furosemide
    - Aldosterone/ADH pathways
    - pH 7.35–7.45, pCO₂ 36–44 mm Hg, and HCO₃⁻ 22–26 mEq/L
    - Anion-gap causes
    - ABG classification
    - Micturition
    - Focus on the RPF–GFR plateau direction rather than a calculation from the plot

### Not tested or low priority

- Complex star or nomogram graphic (understand it qualitatively)
- Exostosin antigen subtype, IgA nephropathy prognostic biopsy score, and historical MPGN types as etiologic diagnoses
- PAS stain name (recognize the crescent instead)
- SPEP and immunofixation method details and detailed myeloma criteria
- Detailed ATI ischemia and vasoconstriction mechanism diagram
- Specific Hounsfield-unit values, renal-mass CT protocol phases, and the subtle delayed-nephrogram finding
- DTPA versus DMSA details, trauma grade numbers, and individual reflux grades
- Detailed urine-color table (know that foods and medicines change urine color) and the full hematuria differential
- Full glutamine and glutaminase chemical equation (know the proximal NH₄⁺ and bicarbonate products)
- Carbonic-anhydrase-inhibitor pharmacokinetic minutiae
- Urea, glycerin, and isosorbide as other osmotic agents
- Normal laboratory ranges supplied in a case (use the provided ranges)
- Long genetic channel lists on magnesium-loss slides
- Full SIADH and DI etiology lists (familiarity only)

*Course indexes:* [[Renal/Study Material/Drugs/Renal Drug Index|drug index]] · [[Renal/Study Material/Conditions/Renal - Conditions Index|conditions index]] · [[Renal/Study Material/Conditions/Renal - Conditions Study Review|conditions study review]] · [[Renal/Study Material/Concepts/CKD Endocrine Consequences|CKD endocrine consequences]] · [[Renal/Study Material/Concepts/Renal Concept Index|concept index]]
