---
title: Nephron Solute Handling Map
aliases:
  - renal solute handling
  - segmental nephron transport map
  - nephron filtration reabsorption secretion
  - renal electrolyte transport map
type: concept
system: Renal
domains:
  - physiology
  - pharmacology
  - pathology
  - diagnostics
exam_priority: high
cssclasses:
  - renal-guide
---

# Nephron Solute Handling Map

> [!summary] Read this map
> - **The glomerulus decides what enters the filtrate**
> - **The proximal tubule** reclaims most filtered water, salt, bicarbonate, nutrients, and some proteins while secreting organic ions
> - **The descending limb permits water exit**, and the **thick ascending limb** reabsorbs salt without water and creates the voltage for Ca²⁺ and Mg²⁺ recovery
> - **Distal NCC, collecting-duct ENaC, intercalated-cell acid transport, and ADH-regulated AQP2** fine-tune the final urine
> - **Filtered, reabsorbed, secreted, and excreted describe different movements**
> - The map follows only R1–R27 course material, and an unprovided transporter or percentage is not filled in from outside sources

![[Renal/Other/Media/Study Guide Diagrams/Renal - Nephron Segments and Transport.excalidraw.svg|760]]

*Schematic · nephron segments and the transport each performs*

```mermaid
---
config:
  flowchart:
    nodeSpacing: 14
    rankSpacing: 22
    padding: 6
---
flowchart LR
    G["<b>Glomerulus</b><br/>filters water and<br/>small solutes"] --> PT["<b>Proximal tubule</b><br/>bulk Na⁺, water, HCO₃⁻<br/>glucose, amino acids"] --> D["<b>Thin descending limb</b><br/>water exits (AQP1)"] --> T["<b>TAL</b><br/>NaCl without water<br/>lumen-positive voltage"] --> DCT["<b>DCT</b><br/>NCC, Ca²⁺, Mg²⁺"] --> CD["<b>Collecting duct</b><br/>ENaC, K⁺, H⁺<br/>ADH and AQP2"] --> U["<b>Urine</b>"]
    classDef seg fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    classDef out fill:#e8fbf3,stroke:#16a34a,stroke-width:2px,color:#111827
    class G,PT,D,T,DCT,CD seg
    class U out
```

*Schematic · order of work along the nephron*

*Sources* R3 RLS pp. 11–19 · R6 RLS pp. 21–28 · R7 RLS pp. 11–18 · R8 RLS pp. 5–16 · R9 RLS pp. 17–22 · R26 RLS pp. 7–10, 24–29

- The images below show complete RLS PDF pages rather than cropped slide captures
- A few diagrams reach the edge of the original lecture page, such as the lower cell outline on R6 RLS p. 23

## The bookkeeping rule and filtration gate

$$
\text{Excretion}=\text{filtered load}+\text{secretion}-\text{reabsorption}
\qquad
\text{Filtered load}=\mathrm{GFR}\times P_x
\qquad
C_x=\frac{U_x\dot V}{P_x}
$$

- **Excretion rate is urine concentration × urine flow**, whereas clearance divides that rate by plasma concentration and has volume per time units
- Compare a freely filtered solute's clearance with inulin only when its filterability is comparable
- In the simplified marker model **inulin clearance measures GFR and creatinine clearance approximates it**
- **PAH clearance estimates renal plasma flow only when its proximal secretion is not saturated**
- A low urinary amount can coexist with a large filtered load and extensive reabsorption, and a high urinary amount can reflect filtration, secretion, or both
- The glomerular barrier is **size and charge selective**
    - Small Na⁺, Cl⁻, HCO₃⁻, glucose, urea, and other small solutes pass readily with water, and albumin-sized proteins are largely retained
    - **GFR × total plasma concentration is not the correct filtered-load calculation for a substantially protein-bound or excluded substance**
- The calcium slide partitions serum calcium into about **40% protein-bound, 12% complexed, and 48% ionized**
    - Its segment percentages are fractions of the **filterable load**
    - About **70–80% of plasma Mg²⁺ is ultrafilterable**

*Sources* R3 RLS pp. 13–19 · Notes pp. 9–16 · R4 RLS pp. 7–12 · R1.1 RLS pp. 7–8 · R3 RLS pp. 11–12, 19 · R26 RLS pp. 4, 7–8, 24 · pre-lecture transcript p. 1

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R1.1 RLS p05 complete.webp|750]]

*R1.1 RLS p. 5 · Vascular and tubular route, with the glomerular filter and the three tubular directions in the figure atlas below*

## Segment-by-segment orientation

| Site | Dominant course-taught work | Key method or regulator | Example disruption |
|---|---|---|---|
| Glomerulus | Filters water and small solutes<br>usually retains large proteins and cells | Hydrostatic/oncotic forces, filtration coefficient, barrier selectivity | Glomerular injury can add protein/RBCs to filtrate or lower GFR. R1.1 RLS pp. 7–8<br>R3 RLS pp. 9–12, 25 |
| Proximal tubule | Bulk Na⁺/water/Cl⁻/HCO₃⁻/K⁺/Ca²⁺ uptake<br>nearly complete normal glucose and amino-acid recovery<br>organic-ion secretion | Basolateral Na⁺/K⁺-ATPase powers NHE3, cotransport, paracellular solvent drag and AQP1<br>CA recycles bicarbonate | Fanconi/proximal RTA, SGLT blockade, CA inhibition, osmotic diuresis. R6 RLS pp. 21–28<br>R12 RLS pp. 54–62<br>R16 RLS pp. 7–19 |
| Thin descending limb | Water exit into hyperosmotic medulla | AQP1<br>countercurrent gradient | Less medullary gradient or an unreabsorbed luminal osmole limits water recovery. R7 RLS pp. 6, 11<br>R16 RLS pp. 17–19 |
| Thick ascending limb and macula densa | Reabsorbs NaCl without water<br>recycles K⁺<br>lumen-positive voltage supports paracellular Ca²⁺/Mg²⁺<br>senses NaCl delivery | Apical NKCC2 and ROMK, basolateral Na⁺/K⁺-ATPase, claudin-containing tight junctions | Bartter physiology, loop diuretics, activating CaSR<br>weaker concentration/dilution. R7 RLS pp. 11–12<br>R26 RLS pp. 9, 26–27 |
| Distal convoluted tubule | Reabsorbs NaCl without matching water<br>active Ca²⁺ and Mg²⁺ fine-tuning | NCC<br>late-DCT TRPV5 and TRPM6<br>PTH/other course-listed modulators | Gitelman/thiazide pattern, renal Mg loss. R7 RLS pp. 13–14<br>R17 RLS pp. 7–12<br>R26 RLS pp. 10–12, 28–29 |
| Late distal/collecting system | Na⁺ uptake and K⁺ secretion by principal cells<br>regulated water and inner-medullary urea uptake<br>acid/base work by intercalated cells | ENaC, ROMK/BK, aldosterone<br>V2–cAMP–AQP2 and UT-A1/3<br>α-cell H⁺ pumps and β-cell HCO₃⁻ secretion | Liddle, aldosterone excess/deficiency, central/nephrogenic DI, acidification defects. R7 RLS pp. 15–16<br>R8 RLS pp. 6, 9, 35–36<br>R9 RLS pp. 19–22 |

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R8 RLS p05 complete.webp|750]]

*R8 RLS p. 5 · Overview with schematic percentages that do not replace the solute-specific denominators below*

## Water and the main electrolytes

- **Water is not a solute**, but its movement changes concentrations and enables solvent drag
- The 180 L/day example reabsorbs 178.5 L and excretes 1.5 L
- **Proximal AQP1 and paracellular water flow follow Na⁺**
- **The thin descending limb is water permeable**, and **the TAL is water impermeable even with ADH**
- In principal cells **ADH binding basolateral V2 activates cAMP and PKA and inserts apical AQP2**
    - Water exits through basolateral AQP3 and AQP4 **only if** the medullary osmotic gradient exists
- **Central DI lacks ADH, nephrogenic DI lacks an adequate kidney response, and excessive water intake suppresses ADH**

*Sources* R3 RLS pp. 15–16 · R6 RLS p. 23 · R7 RLS pp. 6, 11, 15 · R8 RLS pp. 9–10, 33–36

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R6 RLS p23 complete.webp|700]]

*RLS p. 23, R6 · Proximal tubule water transport*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R8 RLS p09 complete.webp|700]]

*RLS p. 9, R8 · Antidiuretic hormone mechanism in principal cells*

| Solute | Filtration and proximal handling | Later handling and final control | Course source |
|---|---|---|---|
| Na⁺ | Freely filtered. About 65% of filtered load reclaimed proximally through NHE3 and cotransport with glucose, amino acids, and phosphate, with basolateral Na⁺/K⁺-ATPase maintaining the gradient<br>water follows | TAL NKCC2, DCT NCC, and late ENaC reclaim additional Na⁺. Macula-densa NaCl delivery participates in GFR feedback. Aldosterone increases ENaC/pump support, while ANP reduces ENaC in the R7 scheme. Na⁺ excretion reflects intake and effective-volume signals, not plasma [Na⁺] alone | R2 RLS p. 8<br>R6 RLS pp. 21–22<br>R7 RLS pp. 12–16<br>R8 RLS pp. 6–8<br>R23 RLS pp. 6–18 |
| Cl⁻ | Freely filtered. In the proximal segment, most Cl⁻ recovery is paracellular, especially later after earlier water/HCO₃⁻ uptake raises luminal [Cl⁻]<br>a smaller portion uses formate/oxalate exchange. The “80%” in R6 is of **proximal Cl⁻ reabsorption**, not the whole filtered load | TAL NKCC2 and DCT NCC transport Cl⁻ with Na⁺<br>basolateral channels provide exit. Loss of salt transport increases urinary chloride, with loop effects especially prominent in R16 | R6 RLS p. 24<br>Notes pp. 10–11<br>R7 RLS pp. 12–14<br>R16 RLS pp. 22–25 |
| K⁺ | Freely filtered<br>about 65% of filtered K⁺ reabsorbed proximally, largely by water-driven paracellular movement | TAL lumen-positive voltage supports paracellular recovery. Principal-cell Na⁺/K⁺-ATPase loads K⁺ and ROMK/BK secrete it<br>aldosterone, distal Na⁺ delivery, and flow favor loss. α-intercalated H⁺/K⁺-ATPase can reclaim K⁺. Thus final K⁺ excretion cannot be inferred solely from proximal uptake | R6 RLS pp. 21–24<br>R7 RLS pp. 12, 15–16<br>R8 RLS pp. 6, 16–20 |

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R6 RLS p22 complete.webp|700]]

*RLS p. 22, R6 · Proximal tubule sodium transport*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R7 RLS p12 complete.webp|700]]

*RLS p. 12, R7 · Thick ascending limb Na⁺/K⁺/2Cl⁻ cotransporter*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R7 RLS p16 complete.webp|700]]

*RLS p. 16, R7 · Principal and intercalated cell transporters*

- The R3 Notes p. 16 daily filtered-load table gives Na⁺ **25,200 mmol filtered and 150 excreted**, Cl⁻ **18,000 and 150**, and K⁺ **720 and 100**
    - These are example **net balances** at GFR 180 L/day, not fixed segmental percentages and not proof that secretion never occurred
- The R8 potassium figure and R17 drug table in the atlas connect K⁺ changes to medication effects

## Bicarbonate, acid, phosphate, and ammonium

| Substance | Where and how the course handles it | Interpretation or disruption | Course source |
|---|---|---|---|
| HCO₃⁻ | Filtered. About 80% of filtered bicarbonate equivalents are reclaimed in PT<br>Apical NHE3/H⁺-ATPase secretes H⁺, luminal CA4/14 turns H₂CO₃ into diffusible CO₂/H₂O, intracellular CA2 reforms HCO₃⁻, and basolateral Na⁺/HCO₃⁻ cotransport returns it to blood. The original luminal HCO₃⁻ ion does not cross intact. R9 Notes also mention about 15% recovery in TAL<br>α-intercalated cells finish acid/base control | Acetazolamide weakens this cycle, causing bicarbonaturia, alkaline urine and hyperchloremic metabolic acidosis. Broad proximal dysfunction can cause type 2 RTA. The β-intercalated cell can secrete HCO₃⁻ during alkalosis | R6 RLS p. 25<br>R9 RLS pp. 17–20<br>Notes pp. 7–9<br>R12 RLS pp. 59–62<br>R16 RLS pp. 7, 10–16 |
| H⁺ and titratable buffers | H⁺ secretion is a tubular transport step, not simply filtered acid appearing in urine. PT NHE3 and H⁺-ATPase recycle H⁺ for filtered bicarbonate recovery<br>α-intercalated H⁺-ATPase and H⁺/K⁺-ATPase secrete H⁺ distally. Filtered phosphate (HPO₄²⁻), plus other listed buffers, accepts secreted H⁺<br>excretion as H₂PO₄⁻ adds *new* HCO₃⁻ to blood | During acidosis the course decreases proximal phosphate recovery to leave more luminal buffer. Acidification defects reduce this response. Vomiting/volume contraction can maintain H⁺ secretion despite systemic alkalosis | R9 RLS pp. 18–21<br>Notes pp. 7–9<br>R12 RLS pp. 24–29 |
| NH₃/NH₄⁺ | Proximal glutamine metabolism yields two NH₄⁺ plus the course's two new HCO₃⁻ equivalents<br>NH₄⁺ enters the lumen, and diffusible NH₃ can bind secreted H⁺ downstream to be trapped and excreted as NH₄⁺ | Acidosis increases ammoniagenesis. Severe nephron loss can reduce total acid disposal even when residual nephrons still acidify urine. The R16 lecture warns that CA inhibition in cirrhosis can impair NH₄⁺ trapping/excretion | R9 RLS p. 22<br>R12 RLS pp. 47–53<br>R16 RLS pp. 15–16 |
| Phosphate | Small filtered phosphate is normally cotransported with Na⁺ in PT<br>the course does not give a full segmental phosphate percentage or named carrier. Some filtered phosphate remains as titratable urinary buffer | Acidosis reduces phosphate reabsorption in the R9 teaching. The R16 CA-inhibitor slide also lists increased phosphate excretion as a use<br>that is source-specific, not a general patient protocol | R6 RLS p. 22<br>R9 RLS p. 21<br>R16 RLS pp. 12–13 |

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R6 RLS p25 complete.webp|700]]

*RLS p. 25, R6 · Proximal tubule bicarbonate transport*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R9 RLS p22 complete.webp|700]]

*RLS p. 22, R9 · Renal ammonia and ammonium generation*

## Divalent ions

| Ion | Filterable fraction and segmental recovery | Regulators, drugs, and conditions | Course source |
|---|---|---|---|
| Ca²⁺ | Protein-bound Ca is not freely filtered<br>R26 uses its filterable load as the denominator. About 65% is recovered in PT, largely paracellular with salt/water<br>about 25% in TAL through NKCC2/ROMK-generated lumen positivity<br>about 8% actively in late DCT2/connecting tubule through TRPV5/TRPV6, calbindin and basolateral export | PTH, 1,25-vitamin D and other listed factors increase distal recovery. Loop blockade raises calciuria<br>thiazide-associated reduced urinary Ca has both distal and chronic proximal explanations in the lecture. Activating CaSR/Bartter-like changes promote loss<br>inactivating CaSR in FHH gives hypercalcemia with low urinary Ca | R26 RLS pp. 4, 7–14<br>pre-lecture transcript pp. 1, 3–4<br>R17 RLS pp. 7–9 |
| Mg²⁺ | R26 says about 70–80% of plasma Mg is ultrafilterable. Of that load, roughly 15–25% is reclaimed proximally, about 70% paracellularly in TAL through the claudin-16/19 path, and about 5–10% actively in DCT through TRPM6 with basolateral exit including CNNM2. These approximate ranges are source contexts, not additive universal constants | Loop/Bartter/CaSR/claudin problems waste Mg at TAL<br>thiazide/Gitelman/TRPM6/EGF-pathway problems waste Mg distally. PPIs lower intestinal Mg uptake rather than directly blocking a named nephron transporter. Severe Mg deficiency can remove ROMK inhibition and sustain renal K⁺ loss | R26 RLS pp. 24–29, 31–39, 46<br>pre-lecture transcript pp. 4–6 |

![[Renal/Other/Media/Solute Handling/R26 RLS p09.webp|700]]

*RLS p. 9, R26 · Calcium handling along the nephron*

![[Renal/Other/Media/Solute Handling/R26 RLS p28.webp|700]]

*RLS p. 28, R26 · Magnesium handling along the nephron*

## Nutrients, proteins, wastes, markers, and secreted organics

| Substance | What crosses the filter? | Tubular handling and useful inference | Course source |
|---|---|---|---|
| Glucose | Freely filtered | PT SGLT1/2 use the Na⁺ gradient for apical uptake<br>basolateral GLUT1/2 release glucose. Normally essentially all is recovered. At increasing filtered load, transporter saturation produces the threshold, splay and Tm curve<br>glycosuria may also follow PT damage or SGLT2 blockade and can cause osmotic diuresis | R3 Notes p. 16<br>R6 RLS pp. 27–28<br>R12 RLS pp. 54–62<br>R16 RLS p. 9 |
| Amino acids and small proteins | Amino acids and sufficiently small proteins can filter<br>albumin-sized proteins largely do not under normal barrier conditions | PT amino-acid-specific uptake, brush-border cleavage of some peptides, and endocytosis/hydrolysis of small proteins recover the filtered fraction. Aminoaciduria with renal glycosuria and bicarbonate loss points to generalized proximal dysfunction in R12. Albuminuria instead calls attention to barrier leak as well as tubular capacity | R1.1 RLS pp. 7–8<br>R6 RLS p. 26<br>Notes p. 12<br>R12 RLS pp. 54–62 |
| Urea | Freely filtered protein-metabolism product | Partly recovered proximally<br>relatively little crosses TAL/outer-medullary course<br>ADH-sensitive inner-medullary collecting duct UT-A1/UT-A3 return urea to the medulla, where some recycles. Urea supports medullary tonicity and water concentration. R3's example filters 900 and excretes 350 mmol/day, but its 61.1% *net* recovery is not R7's separate “about half the inner-medullary gradient” claim | R3 Notes p. 16<br>R7 RLS pp. 7, 12<br>Notes pp. 3–4, 8<br>R8 RLS pp. 35–36 |
| Creatinine and inulin | In the course model, each is freely filtered<br>inulin is administered, creatinine is endogenous | Inulin is the untransported GFR comparator. Creatinine clearance is an approximation, not perfect identity<br>the lecture simplifies its handling to filtration when teaching equations. Neither R3 nor this map supplies a detailed creatinine secretory-transporter account | R3 RLS pp. 13–19<br>Notes pp. 9–16 |
| PAH and other organic ions/drugs | Low-dose PAH is filtered<br>unfiltered PAH remaining in peritubular plasma is actively secreted by PT | Near-complete one-pass PAH removal estimates renal plasma flow while secretion is unsaturated<br>R4 gives a taught secretory Tm of 80 mg/min. R6 names penicillin, morphine, losartan, NSAIDs, and diuretics as secreted organic-ion/drug examples but does not teach one common carrier for all. Reduced PT secretion can raise drug exposure | R4 RLS pp. 7–8<br>R6 RLS p. 26<br>Notes pp. 12–13 |
| Uric acid/urate | Course material treats urate as filtered and tubule-transported but does not supply a complete fractional or molecular segment map | R17 teaches that volume depletion promotes urate reabsorption and some diuretics impair tubular secretion, contributing to hyperuricemia/gout. Do not infer a specific urate transporter from these lectures | R17 RLS pp. 5–6, 12 |
| Oxalate, citrate, sulfate | The lectures name these in acid-buffer or stone contexts but do not provide a complete nephron transport map for each | R26's Crohn case links intestinal oxalate absorption, urinary oxalate, low citrate, and calcium-oxalate stones<br>R9 lists citrate/sulfate among titratable-buffer contexts. This is not enough to assert a segment-specific reabsorptive percentage | R9 RLS p. 21<br>R26 RLS pp. 19–20 |

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R6 RLS p27 complete.webp|700]]

*RLS p. 27, R6 · Proximal tubule glucose transport*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R3 RLS p15 complete.webp|700]]

*RLS p. 15, R3 · Filtration, reabsorption, and secretion in the nephron*

## Medication and condition perturbation map

- **Urinary arrows in this table describe urinary excretion**, not necessarily the direction of serum concentration
- These are course mechanisms and examples, not treatment instructions
- The R17 RLS p. 24 class table and R17 p. 7 segment diagram are reproduced below
- Sources R16 RLS pp. 7–25 and R17 RLS pp. 7–24

| Interruption | Primary target or site | Expected solute consequence and distinction | Source |
|---|---|---|---|
| Acetazolamide and other carbonic-anhydrase inhibitors | PT CA-dependent HCO₃⁻ reclamation | Bicarbonaturia, alkaline urine, K⁺ loss and systemic hyperchloremic acidosis<br>effect wanes as filtered HCO₃⁻ falls. Proximal RTA/Fanconi can resemble the bicarbonate-loss pattern without the drug | R16 RLS pp. 7, 10–16<br>R12 RLS pp. 54–62 |
| SGLT2 inhibition or PT glucose transport failure | PT Na⁺–glucose uptake | Glycosuria and luminal osmotic effect<br>drug blockade and proximal disease have different causes. Mannitol instead is a filtered, unreabsorbed osmole that retains water primarily in water-permeable segments | R6 RLS pp. 27–28<br>R16 RLS pp. 9, 17–19 |
| Loop agents including furosemide<br>Bartter-type defects | TAL NKCC2/ROMK/Cl⁻ pathway | More urinary NaCl, Ca²⁺ and Mg²⁺<br>gradient and dilution both impaired<br>extra distal Na⁺ delivery can raise K⁺/H⁺ loss and produce hypokalemic alkalosis | R7 RLS p. 12<br>R16 RLS pp. 22–25<br>R17 RLS pp. 3–6<br>R26 RLS pp. 9, 27 |
| Thiazides<br>Gitelman/NCC loss | DCT NCC | More urinary NaCl and downstream K⁺/H⁺ loss, but less urinary Ca²⁺ in the lecture's chronic balance model. Thiazide/Gitelman patterns can waste Mg²⁺ through distal TRPM6 effects. Urine dilution is impaired more than concentration | R7 RLS pp. 13–14<br>R17 RLS pp. 7–12<br>R26 RLS pp. 29, 33–35 |
| Amiloride/triamterene<br>Liddle ENaC gain of function | Principal-cell ENaC | Blocking ENaC reduces electrogenic Na⁺ uptake and K⁺/H⁺ secretion, risking hyperkalemia/acidosis<br>Liddle does the opposite and is aldosterone-independent. Amiloride can limit lithium entry through ENaC in the course model | R7 RLS pp. 14–16<br>R17 RLS pp. 13–16 |
| Spironolactone/eplerenone and other MR antagonism<br>aldosterone excess or deficiency | Principal-cell MR regulation of ENaC, ROMK and pump | MR block reduces Na⁺ conservation and K⁺ secretion, unlike direct ENaC pore block<br>primary/secondary aldosterone excess favors K⁺ loss, while deficiency favors K⁺ retention | R8 RLS p. 6<br>R17 RLS pp. 17–20 |
| V2 antagonism, lithium-associated nephrogenic DI, or central DI | Collecting-duct ADH/AQP2 water pathway | V2 block lowers water uptake. Central DI means insufficient hormone<br>nephrogenic DI means inadequate kidney response despite hormone. Lithium also uses ENaC entry in the R17 teaching | R8 RLS pp. 9, 33–36<br>R17 RLS pp. 16, 21–23 |
| Glomerular injury, CKD, or tubular injury | Filter barrier, functional nephron mass, or PT | Protein/RBC leak and/or lower filtered volume in glomerular disease<br>fewer functioning nephrons limit acid and fixed-solute excretion<br>PT injury can cause glycosuria, aminoaciduria and bicarbonate loss despite a different filtration picture | R3 RLS p. 25<br>R12 RLS pp. 47–62<br>R14 RLS pp. 21–32 |
| CaSR, claudin, TRPV5, TRPM6, or EGF-pathway defects<br>selected Mg-wasting drugs | TAL/DCT divalent transport | FHH lowers urinary Ca despite high serum Ca<br>activating CaSR/claudin loss and loops waste Ca/Mg at TAL<br>Gitelman, TRPM6 or EGF-pathway impairment and certain drugs waste Mg at DCT | R26 RLS pp. 14, 27–39 |

![[Renal/Other/Media/Solute Handling/R17 RLS p07.webp|750]]

*RLS p. 7, R17 · Sites and mechanisms of diuretic action*

![[Renal/Other/Media/Solute Handling/R17 RLS p24.webp|750]]

*RLS p. 24, R17 · General effects of diuretics*

## How to use a urine result without overclaiming

1. Ask what reached the filter and whether the measured *total plasma* concentration represents the filterable fraction. Protein-bound Ca²⁺ and Mg²⁺ illustrate why the denominator matters. (R3 RLS pp. 11–19 · R26 RLS pp. 4, 24)
2. Compare urinary excretion with filtered load only for a substance with justified filterability, then identify net reabsorption or secretion. The R3 Notes p. 16 table reports **net** handling, not every opposing transport event. (R3 RLS pp. 17–19 · Notes p. 16)
3. Localize the pattern. Glucose plus amino acids plus bicarbonate loss suggests PT · NaCl/Ca/Mg wasting suggests TAL · NaCl loss with hypocalciuria and Mg loss suggests DCT · K⁺/H⁺ changes point to late distal delivery and ENaC/intercalated cells. These are taught pattern associations, not standalone diagnoses. (R6 RLS pp. 22–28 · R7 RLS pp. 12–16 · R12 RLS pp. 54–62 · R26 RLS pp. 27–35)
4. Separate urine amount from serum concentration and the patient's volume/ADH state. A high serum Na⁺ does not alone identify total-body Na⁺ content, and a dilute urine cannot be read without water intake, ADH response, and medullary-gradient context. (R8 RLS pp. 9, 13 · R23 RLS pp. 6–18 · R24 RLS pp. 5–20)

## RLS figure atlas

*Complete or verified RLS pages grouped by reasoning task. Provenance and hashes are in `Renal/Other/Media/Solute Handling/figure-provenance.json`.*

### Filter and clearance

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R1.1 RLS p07 complete.webp|700]]

*RLS p. 7, R1.1 · Glomerular Filtration Barrier Layers*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R1.1 RLS p08 complete.webp|700]]

*RLS p. 8, R1.1 · Glomerular Filtration Barrier Size and Charge Selectivity*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R3 RLS p09 complete.webp|700]]

*RLS p. 9, R3 · Glomerular Fluid Filtration*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R3 RLS p11 complete.webp|700]]

*RLS p. 11, R3 · Solute Filtration and Reflection Coefficient*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R3 RLS p16 complete.webp|700]]

*RLS p. 16, R3 · Clearance Criteria for Measuring GFR*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R3 RLS p18 complete.webp|700]]

*RLS p. 18, R3 · Clearance Change with Tubular Reabsorption*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R4 RLS p06 complete.webp|700]]

*RLS p. 6, R4 · Renal Plasma Flow and PAH Clearance*

### Proximal transport

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R6 RLS p07 complete.webp|700]]

*RLS p. 7, R6 · Index of Concentration and Fractional Fluid Reabsorption*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R6 RLS p08 complete.webp|700]]

*RLS p. 8, R6 · Index of Concentration for Reabsorption and Secretion*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R6 RLS p09 complete.webp|700]]

*RLS p. 9, R6 · Proximal Tubule Concentration Profiles*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R6 RLS p13 complete.webp|700]]

*RLS p. 13, R6 · Proximal Tubule Reabsorption Pathways*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R6 RLS p15 complete.webp|700]]

*RLS p. 15, R6 · Peritubular Capillary Solute Reabsorption and Secretion*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R6 RLS p24 complete.webp|700]]

*RLS p. 24, R6 · Proximal Tubule Chloride Transport*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R6 RLS p26 complete.webp|700]]

*RLS p. 26, R6 · Proximal Tubule Amino Acid and Drug Transport*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R6 RLS p28 complete.webp|700]]

*RLS p. 28, R6 · Glucose Filtration Reabsorption and Excretion Curves*

### Gradient and distal transport

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R7 RLS p06 complete.webp|700]]

*RLS p. 6, R7 · Countercurrent Mechanism and Medullary Osmotic Gradient*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R7 RLS p07 complete.webp|700]]

*RLS p. 7, R7 · Sodium Chloride and Urea Contributions to the Medullary Gradient*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R7 RLS p14 complete.webp|700]]

*RLS p. 14, R7 · Distal Tubule NCC and ENaC Transporters*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R7 RLS p18 complete.webp|700]]

*RLS p. 18, R7 · Nephron Transporter Summary*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R7 RLS p19 complete.webp|700]]

*RLS p. 19, R7 · Diuretic Effects on Potassium and Acid Base Balance*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R8 RLS p06 complete.webp|700]]

*RLS p. 6, R8 · Aldosterone Mechanism in Principal Cells*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R8 RLS p16 complete.webp|700]]

*RLS p. 16, R8 · Renal Potassium Regulation*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R8 RLS p35 complete.webp|700]]

*RLS p. 35, R8 · ADH Aquaporin and Urea Transport*

### Acid-base and drugs

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R9 RLS p17 complete.webp|700]]

*RLS p. 17, R9 · Renal Acid Base Regulation Overview*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R9 RLS p18 complete.webp|700]]

*RLS p. 18, R9 · Proximal Tubule Bicarbonate Reabsorption*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R9 RLS p20 complete.webp|700]]

*RLS p. 20, R9 · Collecting Duct New Bicarbonate Generation*

![[Renal/Other/Media/Solute Handling/Complete RLS Pages/R9 RLS p21 complete.webp|700]]

*RLS p. 21, R9 · Titratable Acid Excretion*

![[Renal/Other/Media/Solute Handling/R16 RLS p22.webp|700]]

*RLS p. 22, R16 · Source figure*

![[Renal/Other/Media/Solute Handling/R17 RLS p09.webp|700]]

*RLS p. 9, R17 · Source figure*

### Calcium and magnesium

![[Renal/Other/Media/Solute Handling/R26 RLS p07.webp|700]]

*RLS p. 7, R26 · Source figure*

![[Renal/Other/Media/Solute Handling/R26 RLS p10.webp|700]]

*RLS p. 10, R26 · Source figure*

![[Renal/Other/Media/Solute Handling/R26 RLS p24.webp|700]]

*RLS p. 24, R26 · Source figure*

![[Renal/Other/Media/Solute Handling/R26 RLS p26.webp|700]]

*RLS p. 26, R26 · Source figure*

## Source notes and deeper links

- This is a navigational synthesis of professor material, not a new outside textbook
- Percentages are rounded course examples with different denominators, so they are not added as independent exact mass-balance measurements
- Specific gaps are a full urate transporter map, exact segmental handling for citrate, oxalate, and sulfate, and a molecular secretory-carrier assignment for every named drug

*Further reading:* [[Renal/Lecture/R1 - Kidney Structure, Renal Histology and Osmolarity/R1 - Detailed Notes.md|R1 filter]] · [[Renal/Lecture/R3 - Filtration & GFR (Physiology)/R3 - Detailed Notes.md|R3 filtration and clearance]] · [[Renal/Lecture/R4 - Renal Plasma Flow (Physiology)/R4 - Detailed Notes.md|R4 PAH]] · [[Renal/Lecture/R6 - Proximal Tubule (Physiology)/R6 - Detailed Notes.md|R6 proximal tubule]] · [[Renal/Lecture/R7 - Countercurrent Mechanism, Distal Tubule & Collecting Duct (Physiology)/R7 - Detailed Notes.md|R7 loop and distal]] · [[Renal/Lecture/R8 - ADH and Aldosterone (Physiology)/R8 - Detailed Notes.md|R8 hormones]] · [[Renal/Lecture/R9 - Acid-Base Regulation (Physiology)/R9 - Detailed Notes.md|R9 acid-base]] · [[Renal/Lecture/R16 - Diuretics I (Pharmacology)/R16 - Detailed Notes.md|R16 diuretics I]] · [[Renal/Lecture/R17 - Diuretics II (Pharmacology)/R17 - Detailed Notes.md|R17 diuretics II]] · [[Renal/Lecture/R26 - Serum Calcium & Magnesium Regulation (Pathophysiology)/R26 - Detailed Notes.md|R26 calcium and magnesium]]

[[Renal/Study Material/Concepts/Renal Clearance and Solute Handling|Clearance equations]] · [[Renal/Study Material/Concepts/Diuretic Segment and Electrolyte Logic|Drug segment logic]] · [[Renal/Study Material/Concepts/Renal Calcium and Magnesium Transport|Divalent transport]] · [[Renal/Study Material/Concepts/Renal Acid-Base Handling|Acid-base handling]] · [[Renal/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]]
