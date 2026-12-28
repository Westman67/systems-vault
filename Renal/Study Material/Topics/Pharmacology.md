---
title: Pharmacology
type: completed-topic
system: Renal
bucket: Pharmacology
status: complete
source: Renal/Other/Study Material/Topics/Renal - Pharmacology.md
cssclasses:
  - study-guide
aliases:
  - "Renal - Pharmacology - Completed"
---

# Pharmacology

*Follow each drug to its nephron site, predict the urine and plasma pattern, then match it to the clinical use and the injury it can cause. The notes are grouped by reasoning task and are linked to the [[Renal/Other/Study Material/Topics/Renal - Pharmacology|running Pharmacology Topic]] and the [[Renal/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]].*

## 1. Drugs that change renal hemodynamics

*Renal blood flow and GFR depend on the balance of afferent and efferent tone, so drugs that remove a dilator or a constrictor can lower filtration.*

<!-- exam-guidance:R5:emphasized:start -->
- **Explicitly emphasized.** Be familiar with the source's five constrictor and three dilator groups and how their competing effects alter renal flow and filtration <!-- emphasis-id:R5-EMPH-02 -->
    - Source [[R5 Autoregulation & Renal Hemodynamics (Physiology) - Detailed Notes|R5 detailed notes]] · transcript Part 3 p. 1 · RLS pp. 17–29
<!-- exam-guidance:R5:emphasized:end -->

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    N["<b>NSAID</b><br/>COX inhibition"] --> N2["↓ PGE₂ / PGI₂<br/>(afferent dilators)"] --> N3["Unopposed afferent<br/>constriction"] --> O["<b>↓ RPF and GFR</b>"]
    A["<b>ACE inhibitor</b><br/>(high-renin, volume-contracted)"] --> A2["↓ AngII"] --> A3["Efferent<br/>dilation"] --> O
    C["<b>Cyclosporine<br/>iodinated contrast</b>"] --> C2["Endothelin<br/>release"] --> C3["Vasoconstriction<br/>↓ flow"] --> O
    classDef drug fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class N,A,C drug
    class N2,N3,A2,A3,C2,C3 proc
    class O out
```

*Schematic · three drug routes that lower renal flow or filtration*

- **NSAIDs are COX inhibitors that lower renal PGE₂ and PGI₂**
    - Loss of these afferent (preglomerular) dilators allows more constriction and can lower RPF and GFR, especially in susceptible settings
    - Ibuprofen and aspirin are examples rather than developed regimens
    - Sustained injury is called **analgesic nephropathy**
- Cyclosporine and iodinated contrast are named as possible triggers of endothelin release with reduced flow
    - These are mechanistic cautions, not universal outcomes or prescribing guidance
- **R5 quiz case** is a mildly volume-contracted, high-renin patient
    - ACE inhibition is predicted to lower GFR because loss of AngII relaxes the efferent arteriole in that simplified condition
    - The case supplies no patient-specific treatment decision
- Related concept [[Renal/Other/Study Material/Concepts/Vasoactive Control of Renal Filtration|Vasoactive Control of Renal Filtration]]

*Further reading:* [[R5 Autoregulation & Renal Hemodynamics (Physiology) - Detailed Notes|R5 detailed notes]] (RLS pp. 18, 25 · Notes pp. 9–10 · transcript Part 3 pp. 2, 5 · Quiz pp. 1–4) · [[R4 Renal Plasma Flow (Physiology) - Detailed Notes|R4 detailed notes]] (Notes pp. 9–10)

## 2. Diuretics by nephron segment

*Diuretics reach the lumen and block one transporter, so the segment explains the urine pattern, the electrolyte risk, and the use.*

![[Renal/Other/Media/Study Guide Diagrams/Renal - Diuretic Sites of Action.excalidraw.svg|760]]

*Schematic · primary nephron site of each diuretic class*

### Diuretic exam checkpoints

<!-- exam-guidance:R16:emphasized:start -->
- **Explicitly emphasized.** Know **acetazolamide** as the principal CA inhibitor discussed <!-- emphasis-id:R16-EMPH-01 -->
    - Source [[R16 Diuretics I (Pharmacology) - Detailed Notes|R16 detailed notes]] · transcript p. 3
- **Explicitly testable.** **Ethacrynic acid** is the non-sulfonamide loop exception <!-- emphasis-id:R16-EMPH-02 -->
    - Source [[R16 Diuretics I (Pharmacology) - Detailed Notes|R16 detailed notes]] · transcript p. 8
<!-- exam-guidance:R16:emphasized:end -->
<!-- exam-guidance:R17:emphasized:start -->
- **Explicitly emphasized.** Recognize **chlorthalidone and indapamide** as important thiazide-like agents <!-- emphasis-id:R17-EMPH-01 -->
    - Source [[R17 Diuretics II (Pharmacology) - Detailed Notes|R17 detailed notes]] · transcript p. 5
<!-- exam-guidance:R17:emphasized:end -->
<!-- exam-guidance:R36:emphasized:start -->
- **Explicitly emphasized.** Know the full potential case 5 profile of **overdiuresis with hypotension and oliguria plus hypokalemia, AIN with WBC casts, and ototoxicity**
    - Overdiuresis is more common than the latter two effects <!-- emphasis-id:R36-EMPH-01 -->
    - Source [[R36 Treatment Pitfalls & AI Use Case Studies (Clinical) - Detailed Notes|R36 lecture note]] · transcript pp. 10–12
<!-- exam-guidance:R36:emphasized:end -->
<!-- exam-guidance:R26:emphasized:start -->
- **Explicitly emphasized.** **Urine calcium distinguishes loop from thiazide effect** on board-style questions <!-- emphasis-id:R26-EMPH-02 -->
    - Source [[R26 Serum Calcium & Magnesium Regulation (Pathophysiology) - Detailed Notes|R26 lecture note]] · transcript pages 16–17 · RLS pages 13, 35
<!-- exam-guidance:R26:emphasized:end -->

### Class comparison

| Class and course example | Site and mechanism | Main distinction |
|---|---|---|
| **Carbonic anhydrase inhibitor** (acetazolamide) | Proximal HCO₃⁻ reclamation | **Bicarbonaturia, alkaline urine, K⁺ loss, hyperchloremic acidosis**<br>No other specific generic named in the source table |
| **Osmotic** ([[Renal/Other/Study Material/Drugs/Mannitol\|mannitol]]) | Luminal osmotic water retention | Compared with unreabsorbed glucose<br>Not a glucose prescription |
| **Loop** ([[Renal/Other/Study Material/Drugs/Furosemide\|furosemide]]) | TAL Na⁺/K⁺/2Cl⁻ | **Strong salt and water loss**<br>Bartter-like K⁺ wasting and alkalosis possible |
| **Thiazide** ([[Renal/Other/Study Material/Drugs/Renal - Hydrochlorothiazide\|hydrochlorothiazide]], chlorothiazide) | Distal NCC | **Lower urine Ca²⁺**<br>Gitelman-like downstream consequences |
| **ENaC blocker** ([[Renal/Other/Study Material/Drugs/Amiloride\|amiloride]], triamterene) | Direct ENaC block | Interrupts the K⁺-secretory pathway |
| **MR antagonist** ([[Renal/Other/Study Material/Drugs/Spironolactone\|spironolactone]], eplerenone, [[Renal/Other/Study Material/Drugs/Finerenone\|finerenone]]) | Aldosterone antagonism upstream of ENaC | **Not direct pore block**<br>The annotated slide corrects the RLS shorthand "targets ENaC" |

- Hypokalemia and metabolic alkalosis are potential loop and thiazide effects through increased distal flow and ENaC-supported K⁺ and H⁺ loss
    - They are not inevitable outcomes and not dosing advice
- Arrows on the course effect tables describe **urinary excretion**, not plasma concentration
- Class effects are possible rather than certain, and the arrow counts do not replace clinical assessment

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
\node[left] at (0,1.4) {ENaC blocker};
\node[left] at (0,0.6) {MR antagonist};
\node[right] at (5.0,4.6) {25};
\node[right] at (4.0,3.8) {20};
\node[right] at (1.6,3.0) {8};
\node[right] at (1.0,2.2) {5};
\node[right] at (0.6,1.4) {3};
\node[right] at (0.6,0.6) {3};
\end{tikzpicture}
\end{document}
```

*Schematic · ceiling of sodium excretion by class from the course summary table (class pattern, not a patient prediction)*

![[Renal/Other/Media/Solute Handling/R17 RLS p24.webp|620]]

*RLS p. 24, R17 · General effects of diuretics on urinary Na⁺, K⁺, Ca²⁺, Mg²⁺, and Cl⁻ with the notes the lecturer attached*

![[Renal/Other/Media/Solute Handling/R17 RLS p07.webp|620]]

*RLS p. 7, R17 · Sites and mechanisms of action of diuretics (Goodman and Gilman)*

### Proximal tubule, carbonic anhydrase inhibitors and osmotic agents

- **Acetazolamide blocks proximal carbonic anhydrase-dependent HCO₃⁻ reclamation**
    - Result is **bicarbonaturia, alkaline urine, K⁺ loss, and a self-limited hyperchloremic acidosis**
    - No other specific CA inhibitor generic is named in the source table
- **Mannitol** is an IV, filtered, unreabsorbed osmotic solute that holds water in the lumen
    - **Volume depletion** is the risk
    - The lecturer compares it with unreabsorbed glucose, which is not a glucose prescription
- Urea, glycerin, and isosorbide are named as other osmotic agents

*Further reading:* [[R16 Diuretics I (Pharmacology) - Detailed Notes|R16 detailed notes]] (RLS pp. 7–25 · transcript pp. 3–11) · [[Renal/Other/Study Material/Drugs/Acetazolamide|Acetazolamide]] · [[Renal/Other/Study Material/Drugs/Mannitol|Mannitol]]

### Thick ascending limb, loop diuretics

![[Renal/Other/Media/Solute Handling/R16 RLS p22.webp|560]]

*RLS p. 22, R16 · Ion transport across the thick ascending limb cell (Katzung)*

- **Furosemide and other loop agents block TAL NKCC2**
    - They erase the ROMK-supported lumen-positive voltage
    - **Urinary Ca²⁺ and Mg²⁺ rise**
    - **Both diluting and concentrating function are impaired**
- **Ethacrynic acid is the non-sulfonamide loop exception**
- Downstream effect is more distal Na⁺ delivery, which promotes K⁺ and H⁺ loss and can cause hypokalemic alkalosis
- Furosemide effects to know for cases
    - **Overdiuresis** is the most common
    - AIN and ototoxicity are possible but less common

*Further reading:* [[R16 Diuretics I (Pharmacology) - Detailed Notes|R16 detailed notes]] (RLS pp. 7–25 · transcript pp. 3–11) · [[R17 Diuretics II (Pharmacology) - Detailed Notes|R17 detailed notes]] (RLS pp. 7–24 · Lecture Slides pp. 19–23 · transcript pp. 4–13) · [[Renal/Other/Study Material/Drugs/Furosemide|Furosemide]]

### Distal convoluted tubule, thiazides and thiazide-like agents

![[Renal/Other/Media/Solute Handling/R17 RLS p09.webp|560]]

*RLS p. 9, R17 · Ion transport across the distal convoluted tubule with PTH influence (Katzung)*

- **Thiazides inhibit DCT NCC**
    - NaCl excretion rises but **urinary Ca²⁺ falls**
    - Dilution is impaired without abolishing medullary concentration
- **Chlorthalidone and indapamide** are the important thiazide-like agents, and hydrochlorothiazide or chlorothiazide are the course examples
- Downstream consequences resemble Gitelman syndrome
- Loop versus thiazide on a board question
    - Loop raises urine Ca²⁺
    - Thiazide lowers urine Ca²⁺

*Further reading:* [[R17 Diuretics II (Pharmacology) - Detailed Notes|R17 detailed notes]] (RLS pp. 7–24 · Lecture Slides pp. 19–23 · transcript pp. 4–13) · [[Renal/Other/Study Material/Drugs/Renal - Hydrochlorothiazide|Renal - Hydrochlorothiazide]]

### Collecting duct, ENaC blockers versus MR antagonists

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R17 - Guide photo 48.webp|560]]

*Lecture Slides Photos, R17 · Mineralocorticoid-receptor signaling and ENaC expression*

- **Amiloride and triamterene block ENaC directly**
- **Spironolactone, eplerenone, and finerenone oppose MR-driven gene responses** upstream of ENaC
    - Spironolactone does not plug the pore, so the RLS shorthand "targets ENaC" is corrected by the annotated slide
- **Both K⁺-sparing routes can cause hyperkalemia and acidosis**
- **Liddle syndrome responds to ENaC blockade rather than MR blockade**
- Finerenone is a selective nonsteroidal MR antagonist with potential hyperkalemia
    - MR signaling also affects inflammatory and fibrotic pathways beyond Na⁺/K⁺ transport
- **Lithium and HCTZ** caution must stay visible when sequential blockade is considered

<!-- exam-guidance:R13:not-required:start -->
- **Not tested.** The finerenone comparison and extended MR inflammatory signaling are not physiology-quiz requirements, and the heart-failure LVEF threshold is not retained as an indication <!-- emphasis-id:R13-EMPH-05 -->
    - Source [[R13 Physiologist and Physician Mini-Case Study Review (Physiology) - Detailed Notes|R13 detailed notes]] · RLS p. 19 · transcript pp. 13–15
- **Background/context only.** The ARB–neprilysin combination discussion is explicitly beyond this exam <!-- emphasis-id:R13-EMPH-07 -->
    - Source [[R13 Physiologist and Physician Mini-Case Study Review (Physiology) - Detailed Notes|R13 detailed notes]] · transcript p. 13
<!-- exam-guidance:R13:not-required:end -->

*Further reading:* [[R17 Diuretics II (Pharmacology) - Detailed Notes|R17 detailed notes]] (RLS pp. 7–24 · Lecture Slides pp. 19–23 · transcript pp. 4–13) · [[Renal/Other/Study Material/Drugs/Amiloride|Amiloride]] · [[Renal/Other/Study Material/Drugs/Spironolactone|Spironolactone]] · [[Renal/Other/Study Material/Drugs/Finerenone|Finerenone]] · [[Renal/Other/Study Material/Drugs/Lithium|Lithium]]

### Collecting duct, ADH antagonists

- **ADH antagonists interrupt V2-mediated water reabsorption**
    - They act on water handling, not on Na⁺ channels

### Why K⁺ and acid–base change

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart TD
    L["<b>Loop</b> (NKCC2) or<br/><b>thiazide</b> (NCC)"] --> D["↑ distal NaCl and H₂O delivery<br/>↑ tubular flow"]
    D --> E["↑ ENaC-supported Na⁺ uptake<br/>lumen-negative voltage"]
    E --> K["↑ ROMK / BK K⁺ secretion<br/>↑ α-intercalated H⁺ secretion"]
    K --> H["<b>Hypokalemic metabolic alkalosis</b>"]
    B["<b>Amiloride</b> blocks ENaC<br/><b>MR antagonists</b> lower aldosterone drive"] -.-> E
    B --> R["↓ K⁺ and H⁺ secretion<br/><b>Hyperkalemia and acidosis</b>"]
    classDef drug fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    classDef proc fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class L,B drug
    class D,E,K proc
    class H,R out
```

*Schematic · loops and thiazides raise distal flow and ENaC-driven K⁺ and H⁺ loss, whereas ENaC and MR blockers do the opposite*

![[Renal/Other/Media/Solute Handling/R7 Slide 019 - Diuretic Effects on Potassium and Acid Base Balance.webp|700]]

*Lecture Slides Photos, R7 · Why loops, thiazides, and the Bartter, Gitelman, and Liddle syndromes cause hypokalemia and metabolic alkalosis*

- Loop and thiazide drugs increase distal Na⁺ and flow, so K⁺ secretion rises
- Amiloride, triamterene, and mineralocorticoid antagonists reduce secretion
- Insulin with dextrose and β₂ agonists **only redistribute K⁺** into cells
    - **Calcium stabilizes the hyperkalemic myocardium** without moving K⁺

### Resistance and combinations

- Loop resistance can prompt **sequential segment blockade**
    - Electrolyte loss must stay visible
    - The lithium and HCTZ caution applies

*Further reading:* [[R7 Countercurrent Mechanism, Distal Tubule & Collecting Duct (Physiology) - Detailed Notes|R7 detailed notes]] (RLS pp. 12, 14, 19, 23 · Lecture Slides p. 14 · transcript Part 4) · [[Renal/Other/Study Material/Concepts/Diuretic Segment and Electrolyte Logic|Diuretic Segment and Electrolyte Logic]] · [[Renal/Other/Study Material/Concepts/Nephron Solute Handling Map|Nephron Solute Handling Map]]

## 3. Drugs that act on K⁺, Ca²⁺, and Mg²⁺

*The same drug can lower one ion and spare another, so match each drug to the ion it moves.*

### Aldosterone-excess case

- Jim's excess aldosterone increases ENaC-linked Na⁺ uptake, Na⁺/K⁺-ATPase, and ROMK/BK K⁺ secretion, which makes hypokalemia possible
    - Furosemide can further raise distal delivery and K⁺ loss
- **Amiloride blocks ENaC directly, whereas spironolactone and eplerenone antagonize MR**
    - Finerenone is described as a selective nonsteroidal MR antagonist with potential hyperkalemia
- R39 high-aldosterone, low-renin, hypokalemic case
    - Spironolactone antagonizes the mineralocorticoid receptor upstream of aldosterone-dependent ENaC activity
    - Amiloride blocks ENaC directly
    - Both may reduce Na⁺ uptake and renal K⁺ secretion in the taught model
    - **Daily ibuprofen can raise BP through prostaglandin inhibition but cannot by itself explain the K⁺ loss**
    - The lecture gives no dose and no final treatment, and finerenone is mentioned only as another MR antagonist

*Further reading:* [[R13 Physiologist and Physician Mini-Case Study Review (Physiology) - Detailed Notes|R13 detailed notes]] (RLS pp. 17–19 · Lecture Slides pp. 12–13 · transcript pp. 13–15) · [[R39 Renal Mystery Illness Questions for Discussion - Detailed Notes|R39 detailed notes]] (RLS pp. 12–13, 29–31 · Lecture Slides pp. 9, 12, 19–20 · transcript pp. 8–9, 12–14) · [[Renal/Other/Study Material/Drugs/Ibuprofen|Ibuprofen]]

### Calcium and magnesium

- **Lithium raises the CaSR threshold** and **cinacalcet increases CaSR sensitivity**
- Proton pump inhibitors reduce intestinal Mg²⁺ uptake
- Anti-EGFR agents and calcineurin inhibitors waste renal Mg²⁺
- **Amiloride is Mg²⁺-sparing**
- Loop agents increase urinary Ca²⁺ and Mg²⁺, whereas thiazides reduce urinary Ca²⁺
- Emergency correction categories belong in the detailed lecture note, not in a universal treatment algorithm

*Further reading:* [[R26 Serum Calcium & Magnesium Regulation (Pathophysiology) - Detailed Notes|R26 detailed notes]] · [[Renal/Other/Study Material/Drugs/Cinacalcet|Cinacalcet]] · [[Renal/Other/Study Material/Drugs/Lithium|Lithium]] · [[R32 Serum Potassium Regulation (Pathophysiology) - Detailed Notes|R32 detailed notes]] (RLS pp. 9, 20–22, 25 · transcript pp. 3, 6–9)

## 4. CKD and stone-directed treatment

*Therapy follows the complication or the stone type, with potassium and volume tradeoffs kept visible.*

### CKD complications

- **Proteinuria therapies**
    - RAAS blockade (losartan), SGLT2 inhibitors, finerenone, and dual endothelin and angiotensin blockade with sparsentan are course examples
    - Greater albuminuria reduction goes with a lower hazard ratio for the renal end point and for ESRD in the trial figure
- **CKD complication drugs**
    - Vitamin D preparations, phosphate binders, cinacalcet, sodium bicarbonate and citrates, ESAs, iron, and daprodustat
- Keep potassium and volume tradeoffs visible

![[Renal/Other/Media/R31/R31 RLS p12.webp|600]]

*RLS p. 12, R31 · Change in albuminuria versus hazard ratio for the renal end point and ESRD (RENAAL analysis)*

![[Renal/Other/Media/R31/R31 RLS p18.webp|640]]

*RLS p. 18, R31 · CKD mineral and bone pathway with the four listed interventions*

*Further reading:* [[R31 Treatment Strategies & Dialysis - Detailed Notes|R31 detailed notes]] (RLS pp. 10–22) · [[Renal/Other/Study Material/Drugs/Losartan|Losartan]] · [[Renal/Other/Study Material/Drugs/Sparsentan|Sparsentan]] · [[Renal/Other/Study Material/Drugs/Daprodustat|Daprodustat]] · [[Renal/Other/Study Material/Drugs/Calcitriol|Calcitriol]] · [[Renal/Other/Study Material/Drugs/Sodium Bicarbonate|Sodium Bicarbonate]]

### Stone medications are type specific

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    U["<b>Uric acid stone</b>"] --> UK["<b>Potassium citrate</b><br/>alkalinizes urine"]
    C["<b>Calcium stone</b>"] --> CK["<b>Potassium citrate</b><br/>citrate inhibitor"]
    C --> CT["<b>Thiazide</b> if hypercalciuria<br/>benefit depends on sodium intake"]
    S["<b>Infected struvite</b>"] --> SD["Potassium citrate is not sole therapy<br/><b>Drain the infected system</b>"]
    P["<b>Passage and symptoms</b>"] --> PT["<b>Tamsulosin</b>, analgesics<br/>antiemetic"]
    classDef src fill:#fff3c4,stroke:#d4a017,stroke-width:2px,color:#111827
    classDef drug fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    class U,C,S,P src
    class UK,CK,CT,SD,PT drug
```

*Schematic · the drug named for each stone setting*

- **Potassium citrate** is the repeated course answer for uric-acid urine alkalinization and as a calcium-stone inhibitor
    - It is not sole therapy for infected struvite
- Thiazide benefit in hypercalciuria depends on sodium intake and is qualified by the lecturer's later evidence slide
- **Tamsulosin and analgesics are symptom and passage tools, not substitutes for infected-system drainage**

*Further reading:* [[R33 Stones & Obstruction (Urology) - Detailed Notes|R33 detailed notes]] (RLS pp. 29, 33, 36–47 · transcript pp. 7–12)

## 5. Drug-related renal injury and prescribing pitfalls

*Match the full exposure timeline to the renal phenotype rather than anchoring on one clue.*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 14
    rankSpacing: 22
    padding: 6
---
flowchart LR
    H1["<b>NSAID</b><br/>ACE inhibitor"] --> H2["Hemodynamic injury<br/>↑ creatinine, ↑ K⁺"]
    T1["<b>Aminoglycoside</b><br/>cisplatin<br/>amphotericin B"] --> T2["Proximal or distal<br/>tubular injury (ATN)<br/>K⁺ and Mg²⁺ loss"]
    I1["<b>Furosemide</b><br/>NSAID"] --> I2["Interstitial nephritis<br/>WBC casts"]
    V1["<b>Bevacizumab</b><br/>cisplatin plus gemcitabine"] --> V2["Thrombotic<br/>microangiopathy"]
    X1["<b>Atazanavir-class</b><br/>oxycodone, oxybutynin"] --> X2["Crystals or stones<br/>urinary retention"]
    classDef drug fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class H1,T1,I1,V1,X1 drug
    class H2,T2,I2,V2,X2 out
```

*Schematic · drug groups and the renal site they injure in the R34 and R36 cases*

| Exposure | Source-taught renal or urinary pattern |
|---|---|
| **ACE inhibitor** | Bradykinin cough or angioedema<br>Hyperkalemia and hemodynamic creatinine rise |
| **Aminoglycoside** | Megalin/cubilin-mediated proximal ATN<br>Ototoxicity |
| **Amphotericin B** | Renal K⁺ and Mg²⁺ wasting<br>Type 1 RTA, ATN, or vasoconstrictive AKI |
| **Cisplatin** | ATN and Mg loss<br>Distal or Fanconi proximal RTA<br>Gemcitabine combination may cause TMA |
| **Furosemide** | Overdiuresis and hypokalemic alkalosis<br>Possible AIN and ototoxicity |
| **Lithium** | AVP resistance and nephrogenic DI<br>Other chronic renal and PTH effects |
| **NSAID** | Minimal change disease and AIN<br>Papillary or hemodynamic injury<br>Hyporeninemic hyperkalemia |
| **Atazanavir-class protease inhibitor** | Crystalline nephropathy or stones<br>Tenofovir instead favors proximal tubulopathy |
| **Oxycodone or oxybutynin** | Urinary retention and postrenal hydronephrosis |

- This is a case-retrieval map, not a frequency ranking or current prescribing guide
- **Bevacizumab** is the anti-VEGF exposure in R34 case 8, linked in that patient to glomerular and arteriolar fibrin-thrombus TMA
    - Antibiotics are unnamed in case 9, so no specific agent is inferred
    - Immune checkpoint inhibitors are mentioned as a separate possible cause of interstitial nephritis

*Further reading:* [[R36 Treatment Pitfalls & AI Use Case Studies (Clinical) - Detailed Notes|R36 detailed notes]] (RLS pp. 2–34 · Lecture Slides pp. 1–26) · [[R34 Renal Pathology - Renal Diseases - Slide Review - Detailed Notes|R34 detailed notes]] (RLS pp. 83–96 · transcript pp. 11–14)

## 6. Scope boundaries

*Items the lecturer excluded from the exam, grouped by subject.*

<!-- exam-guidance:R16:not-required:start -->
- **Not tested.** CA-inhibitor pharmacokinetic minutiae are excluded from the lecturer's exam <!-- emphasis-id:R16-EMPH-03 -->
    - Source [[R16 Diuretics I (Pharmacology) - Detailed Notes|R16 detailed notes]] · transcript p. 3
- **Not tested.** Urea, glycerin, and isosorbide are named as other osmotic agents, but the lecturer says they will not be on the test <!-- emphasis-id:R16-EMPH-04 -->
    - Source [[R16 Diuretics I (Pharmacology) - Detailed Notes|R16 detailed notes]] · transcript p. 8
<!-- exam-guidance:R16:not-required:end -->

- The finerenone comparison, the ARB–neprilysin combination, and the V2 antagonist slide are covered under the collecting-duct sections above

## Related

[[Renal/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]] · [[Renal/Other/Study Material/Topics/Renal Topics Index|Topics Index]]
