---
title: R5 - Autoregulation & Renal Hemodynamics (Physiology) - Detailed Notes
lecture_id: R5
module: Renal
system: Renal
exam_unit: Unit 1 - Physiology and Acid-Base Foundations
type: detailed-lecture-note
status: complete
source_manifest: Renal/Other/Production/R5 - Autoregulation & Renal Hemodynamics (Physiology)/lecture-manifest.json
cssclasses:
  - study-guide
---

# R5 — Autoregulation & Renal Hemodynamics (Physiology)

> [!summary] Lecture in one minute
> - Renal plasma flow (RPF) and GFR remain relatively stable across the lecture's approximately 80–180 mmHg mean-arterial-pressure range, rather than following pressure one-for-one
> - Afferent arteriolar myogenic tone and macula-densa tubuloglomerular feedback (TGF) provide the major controls
> - Low distal NaCl triggers afferent dilation through NO/PGE₂/PGI₂ and renin–AngII-supported efferent constriction · high NaCl favors ATP→adenosine/A1-mediated afferent constriction and less renin, allowing efferent dilation
> - Vasoactive factors can support or overwhelm these responses, especially during severe volume loss

## Learning objectives

- Explain the pressure–RPF/GFR autoregulation graph and the illustrative 180-to-225-L/day calculation
- Locate and distinguish the three juxtaglomerular-apparatus (JGA) cell types · compare afferent myogenic control with NaCl-sensing TGF
- Trace both low- and high-macula-densa-NaCl feedback pathways and explain how excess dietary Na⁺ can still be excreted
- Predict the lecture-specific effects of sympathetic activation, catecholamines, endothelin, adenosine, AngII, NO, prostaglandins, and ANP on RPF/GFR and Na⁺ handling
- Apply the mechanisms to Mr. Krank and the separate severe-hemorrhage example without inventing patient measurements

## Sources reconciled

- The authentic 42-page RLS, 12-page professor Notes, 28-page user-curated Lecture Slides, four transcript parts, and four-page professor Quiz were reviewed, including graphs, figures, annotations, reveals, and answer options
- Full paths, page counts, and hashes are in the [[Renal/Other/Production/R5 - Autoregulation & Renal Hemodynamics (Physiology)/lecture-manifest.json|manifest]]
- Three user-made RLS captures are present in `Picture Quiz/Renal/Manual/R5` · their presence does not mean a quiz has been generated or capture coverage certified

> [!warning] Source and inference limits
> - The RLS and transcript speak of GFR being maintained “constant,” while the plotted 80–180 mmHg plateau is not perfectly flat · treat it as *relatively* stable
> - The lecturer's fixed-wall-tension version of Laplace's law is explicitly a memory aid, not a complete physical derivation
> - Mr. Krank's standing pressure cannot establish a measured MAP or exact autoregulation threshold · the lecturer infers that autoregulation is nearing its limit
> - The separate Sebastian Bellin example is presented as likely acute kidney injury, but no individual creatinine or urine-output measurements are supplied
> - The user-curated slide adds specific AKI cutoffs that are recorded below as slide content, not independently verified clinical criteria

## Core teaching

### Why autoregulation is needed

- The RLS uses **GFR about 180 L/day (125 mL/min by direct conversion · the lecturer also rounds to about 120 mL/min)**, an illustrative **3 L circulating plasma** filtered about **60 times/day**, **178.5 L/day** tubular reabsorption, **117 L/day** proximal-tubule reabsorption, and **1.5 L/day** urine
- If mean arterial pressure rose from **100 to 125 mmHg** and GFR hypothetically rose proportionally by 25%, filtration would be **225 L/day**
- Holding reabsorption artificially fixed at 178.5 L/day would leave **46.5 L/day** urine
- This is a counterfactual illustration of why flow and filtration must be buffered · the lecturer acknowledges reabsorption could also change
- Glomerular-capillary hydrostatic pressure, not systemic pressure itself, is the force pushing plasma across the filter, a distinction highlighted in the Lecture Slides. (RLS p. 5 · transcript Part 2 p. 1 · Lecture Slides p. 3.)

- In the graph, expected unregulated RPF/GFR would climb as MAP rises, but actual curves are much flatter between approximately **80 and 180 mmHg**
- The lecturer says they are not perfectly horizontal
- Outside this range, especially at low pressure or with strong sympathetic constriction, compensation may fail
- The two source-named components are **myogenic response** and **TGF** · the Quiz key calls TGF the major *precise GFR/RPF-regulating* mechanism while still naming both as autoregulation. (RLS pp. 6–8 · Notes p. 3 · transcript Part 2 pp. 1–2 · Quiz p. 4 · Lecture Slides pp. 4–5.)

### Myogenic response and the JGA sensor

- Afferent arteriolar smooth muscle intrinsically contracts when stretched by higher pressure, associated in the Notes with increased membrane Ca²⁺ entry · at lower pressure it relaxes and dilates
- This adjusts upstream resistance and limits transmission of systemic pressure into the glomerular capillary
- The lecturer's simplified **wall tension T = radius × pressure** freezes T to remember high pressure→smaller radius and low pressure→larger radius
- He explicitly warns that this frozen-tension “spin” is not rigorous Laplace physiology
- The source says the efferent arteriole lacks a significant analogous myogenic response · the lecturer says the reason is uncertain and suggests differing Ca²⁺ signaling
- Myogenic tone senses stretch, not whether GFR itself is too high or low. (RLS p. 8 · Notes pp. 3, 5–7 · transcript Part 2 pp. 1–2, 5 · Lecture Slides p. 5.)

- The **macula densa** lies where the end of the thick ascending limb/early distal tubular segment reaches the vascular pole near afferent and efferent arterioles
- It senses **NaCl delivery through its Na⁺–2Cl⁻–K⁺ transporter** and uses that tubular signal as a proxy for filtration
- A lower NaCl load is interpreted as low GFR · a higher load as high GFR in the lecture's scenarios
- The source's stated TGF goal is relatively consistent NaCl delivery to the nephron distal to this checkpoint
- TGF coordinates tubular sensing with arteriolar resistance more precisely than the isolated myogenic response. (RLS pp. 8–10 · Notes pp. 3–4 · transcript Part 2 pp. 2–3 · Lecture Slides pp. 5–6.)

| JGA cell type | Position and taught role |
|---|---|
| Macula densa | Specialized tubular epithelium at the vascular pole<br>senses luminal NaCl and coordinates TGF |
| Juxtaglomerular/granular cells | Modified arteriolar smooth muscle in the source's afferent/efferent walls<br>release renin in response to signals. Macula densa cells do **not** themselves release renin |
| Extraglomerular mesangial cells | Between macula densa and arterioles<br>the transcript says they can relay signaling, while the Notes state their exact role is still being studied |

- In the professor's histology, labels **PT**, **JG cells**, **EA**, **AA**, and **MD cells** locate proximal tubule, granular cells, efferent/afferent arterioles, and the macula densa
- The diagram associates the same three JGA cell types with their positions
- The transcript distinguishes *intraglomerular* mesangial cells, which support capillaries and clear debris, from *extraglomerular* cells at the vascular pole
- These two roles should not be conflated. (RLS pp. 9–10 · Notes pp. 4–5 · transcript Part 2 pp. 2–3 · Lecture Slides p. 6.)

![[Renal/Other/Media/Comprehensive Study Guide - Lecture Slides Photos/R5 - Guide photo 11.webp|600]]

*Lecture Slides Photos, R5 · Juxtaglomerular apparatus cells and their anatomic positions*

- The source's renin cascade is **liver angiotensinogen (stated 453 amino acids) → renin cleavage → AngI (10 amino acids) → ACE in lung and vascular endothelium → AngII (8 amino acids)**
- AngII is a strong vasoconstrictor
- Renin release is the regulated entry point in the lecturer's explanation · AngII also inhibits renin release by feedback. (RLS p. 11 · Notes pp. 5, 9–10 · transcript Part 2 p. 3.)

### Low versus high distal NaCl in TGF

| Step | Low pressure/low NaCl at macula densa | High pressure/high NaCl at macula densa |
|---|---|---|
| Afferent signal | Macula-densa **nNOS→NO** and **COX-2→PGE₂/PGI₂** favor afferent dilation | Macula-densa ATP is converted by ectonucleotidases to adenosine<br>**A1** receptor action constricts afferent arteriole |
| Efferent signal | JG renin rises<br>AngI→AngII preferentially constricts efferent arteriole | Renin and AngII fall<br>efferent arteriole dilates |
| Myogenic reinforcement | Lower pressure favors afferent dilation | Higher pressure favors afferent constriction |
| Net intended effect | Increased RPF/Pgc and restoration of GFR/NaCl delivery | Lower Pgc/GFR and restoration of NaCl delivery toward baseline |

- The arterioles' directions are coordinated by **Pgc**, not identical effects on RPF
- With low NaCl, efferent constriction is described as *mild enough not to cancel the increased inflow from afferent dilation*
- Although AngII is formed near both arterioles, short-lived local NO/PGE₂/PGI₂ counter its afferent constriction · longer-lived AngII reaches the efferent side where it is less opposed
- With high NaCl, afferent constriction is the dominant RPF-lowering action · efferent dilation removes back pressure and further lowers Pgc even though it could by itself raise flow
- The transcript contrasts A1-mediated renal afferent constriction with A2-mediated adenosine dilation in other beds
- As GFR responds, macula-densa NaCl delivery feeds back in the corrective direction. (RLS pp. 12–13 · Notes pp. 5–7 · transcript Part 2 pp. 3–6 · Lecture Slides pp. 7–9.)

- The RLS schematic marks low pressure with less filtration, less NaCl at MD, and a TGF response to raise GFR · the high-pressure schematic reverses the initiating variables and corrective GFR direction
- The colored macula-densa, JG, and extraglomerular-mesangial symbols are positional labels, not proof that all mediators are secreted by every colored cell
- In the high-pressure path, ATP is a precursor to locally active adenosine, not a claim that ATP directly stimulates the A1 receptor. (RLS pp. 12–13 · Lecture Slides pp. 7–9.)

### Why excess dietary sodium can still be excreted

- Maintaining NaCl delivery at the macula densa does *not* lock final urinary Na⁺ excretion
- The source names three routes
- First, TGF is less sensitive to **high** than **low** NaCl delivery, permitting some extra distal spillover
- Second, tubular handling after the macula densa can reduce Na⁺ reabsorption · **aldosterone** is called the principal downstream regulator and promotes reabsorption, while **ANP** opposes it
- Third, over time TGF may reset to respond at a higher NaCl-delivery point · the lecturer says that reset mechanism is not yet understood in the course
- The Lecture Slides' intake/excretion graph shows excretion eventually matching a new intake level, not an instantaneous equality. (RLS p. 14 · Notes p. 8 · transcript Part 2 p. 6 · Lecture Slides p. 10 · [[R2 Fluid Regulation & Fluid Compartments (Physiology) - Detailed Notes|R2]].)

### Vasoactive control and competing effects

- The lecture groups five constrictor categories, **SNS · norepinephrine/epinephrine · endothelin · adenosine · AngII**, and three dilator categories, **NO · prostaglandins · ANP**
- A name alone does not predict net GFR
    - vessel targeted, strength of constriction, and counteracting dilators matter
- Mild efferent-predominant constriction can reduce RPF yet support GFR by raising Pgc · sufficiently strong afferent/preglomerular constriction reduces both RPF and GFR, regardless of a concurrent efferent effect
- Excessive efferent constriction can also raise πgc along the capillary and reverse an initial GFR gain, as R4 taught. (RLS pp. 17, 20–21, 29 · Notes pp. 9–11 · transcript Part 3 pp. 1–4 · Lecture Slides pp. 12, 15.)

| Factor and setting | Mechanism, qualifier, and taught outcome |
|---|---|
| SNS | Renal nerves arise in the course's **T12–L2** description. Basal tone and mild baroreflex activation have modest effects<br>*severe* acute hemorrhage, volume contraction, defense response, or exercise strongly constricts pre- and postglomerular vessels, reducing RPF/GFR and redistributing flow. Norepinephrine at JG **β-adrenergic/β₁** receptors can increase renin. Carotid/aortic/renal baroreceptors and atrial stretch receptors are mentioned. The transcript says parasympathetic renal influence on RPF/GFR is uncertain and omitted from its model |
| Circulating norepinephrine/epinephrine | Adrenal-medullary catecholamines parallel severe SNS activation and constrict renal vessels through **α-adrenergic** mechanisms, with little basal/mild effect in the lecturer's model |
| Endothelin | Low basal endothelial expression but potent, longer-lived injury-associated constriction<br>vascular damage, toxemia, AKI, pregnancy, and acidosis are named contexts. Cyclosporine and iodinated contrast are named triggers in the RLS/transcript. Particularly preglomerular constriction reduces RPF/GFR<br>the course notes susceptibility rather than inevitability of contrast-associated kidney injury. Physiological basal role is stated to be incompletely understood |
| Adenosine | Macula-densa ATP→adenosine stimulates afferent **A1** receptors in high-NaCl TGF, decreasing RPF/GFR. **A2** receptor-mediated dilation elsewhere is a contrast, not the afferent TGF pathway |
| AngII | During reduced pressure/volume, low-NaCl TGF and SNS β₁→renin raise AngII. Afferent NO/prostaglandins buffer constriction, so mild AngII acts mainly at the efferent arteriole, raising Pgc and preserving GFR despite some RPF reduction<br>systemic vasoconstriction also supports pressure. High constrictor levels or severely low flow can defeat this simple benefit. AngII promotes renal Na⁺ reabsorption directly via Na⁺/H⁺ exchange, Na⁺/HCO₃⁻ cotransport, and Na⁺/K⁺ ATPase, and indirectly via adrenal aldosterone<br>the purpose is volume conservation while filtering waste |
| NO | Macula-densa **nNOS** produces NO for low-NaCl afferent dilation<br>vascular **eNOS** supplies background dilation and counters basal AngII/SNS constriction |
| PGE₂/PGI₂ | COX-dependent prostaglandins dilate afferent/preglomerular vessels during TGF and counter constrictors. NSAIDs, with ibuprofen and aspirin named in the Notes, inhibit this protection<br>unopposed constriction can lower RPF/GFR and, with sustained exposure in susceptible settings, contribute to the lecture's analgesic-nephropathy mechanism. The transcript gives an illustrative onset as little as one week in susceptible people, not a universal latency. Bradykinin is also named as a dilator but described as less important under basal conditions |
| ANP | Atrial stretch during volume expansion releases ANP. It dilates afferent and constricts efferent arterioles, favoring GFR, while reducing downstream Na⁺ reabsorption and renin/aldosterone<br>the Notes also name increased vasa-recta flow, medullary gradient washout, and reduced Na⁺/H⁺ exchanger, Na⁺/K⁺ ATPase, NCC, and ENaC activity. This supports natriuresis/water loss and lowers volume/pressure |

- The NSAID and cyclosporine mentions are **class/example mechanisms**, not individually developed drug regimens
- The course's “analgesic nephropathy” wording is retained, but no patient-specific risk estimate or dosing advice is supplied. (RLS pp. 18, 24–26 · Notes pp. 9–10 · transcript Part 3 pp. 1–6 · Lecture Slides pp. 13, 17–19.)

- **AngII and ANP can both favor GFR, but for opposite volume goals.** Low-volume AngII preserves filtration *and* increases Na⁺ reabsorption · high-volume ANP promotes filtration *and* decreases Na⁺ reabsorption
- With high BP, TGF would constrict afferent and dilate efferent to restrain GFR, while ANP does the reverse and **blunts rather than necessarily abolishes** TGF so excess Na⁺ can be filtered and excreted
- The extent depends on atrial stretch and ANP release
- The Notes' ANP schematic makes the two opposing arteriole arrows explicit. (RLS pp. 23, 26–29 · Notes pp. 10–12 · transcript Part 3 pp. 4–6 · Lecture Slides pp. 16, 19.)

### Return to Mr. Krank and the severe-hemorrhage comparison

- Mr. Krank's five days of isosmotic diarrhea produced severe volume contraction
- The RLS repeats age **65**, weight **165→145 lb** (75 kg initially), standing BP **87/59**, pulse **112/min**, respirations **27/min**, 24-hour urine **250 mL**, serum Na⁺ **140 mEq/L**, and increased RBC concentration, with dry mucosa, poor skin turgor, and lethargy
- Before compensation, reduced EABV and systemic pressure reduce renal perfusion and **RPF**, lower Pgc, and reduce filtration
- The lecturer also expects FF to rise because RPF falls more than GFR, increasing glomerular πgc and further opposing filtration
- These are course inferences · no RPF/GFR/FF value was directly measured in the case. (RLS pp. 3, 32–35 · transcript Parts 1 and 4 pp. 1–2 · Lecture Slides pp. 21–22.)

- Autoregulation attempts **afferent dilation** through low-NaCl macula-densa NO/PGE₂/PGI₂ and the low-pressure myogenic response, plus **mild efferent constriction** via JG renin→AngII · systemic AngII also supports BP
- The RLS options for the arteriole pair are both constrict, both dilate, afferent constrict/efferent dilate, or afferent dilate/efferent constrict, with the **last** selected
- The case's standing BP is near the lecture's lower effective range, so the professor says GFR remains reduced despite active compensation
- Severe ongoing depletion and SNS-driven generalized constriction can overwhelm it
- This does not establish a formal AKI diagnosis from his supplied case values alone. (RLS pp. 36–39 · transcript Part 4 pp. 2–3 · Lecture Slides pp. 23–25.)

- The separate RLS story identifies Sebastian Bellin as a survivor of the March 2016 Brussels airport attack and states he lost about **50% of his blood**, leading to hypovolemic shock
- The lecturer predicts intense SNS, catecholamine, and endothelin activity, global renal vasoconstriction, greatly reduced RPF/GFR, and *probable* acute kidney injury
- RLS p. 41 describes abrupt GFR reduction, rising serum creatinine, and low urine output over hours to a few days, but no measured case labs are given
- Lecture Slides p. 27 separately lists creatinine ≥0.3 mg/dL rise within 48 h, ≥1.5× baseline within 7 days, or urine output <0.5 mL/kg/h for ≥6 h as its AKI criteria
- Those exact thresholds are preserved as **user-curated slide content**, not independently validated or applied to this person. (RLS pp. 40–41 · transcript Part 4 p. 3 · Lecture Slides pp. 26–27.)

### Professor self-assessment quiz

- The answer key is **1 A, 2 B, 3 C, 4 C, 5 C, 6 D, 7 B, 8 C, 9 B, 10 A, 11 C, 12 C, 13 B, 14 D, 15 D, 16 D**
- The table preserves the question-specific alternatives so a distractor is not mistaken for teaching. (Quiz pp. 1–4.)

| No | Tested distinction and printed alternatives | Key |
|---|---|---|
| 1 | Decrease both GFR and RPF: increased afferent resistance / increased Kf / increased MAP / increased efferent resistance | A |
| 2 | Higher MD NaCl: no afferent-resistance change / lower renin / no Pgc change / higher renin from JG stretch | B |
| 3 | AngII efferent constriction: higher RPF / no GFR effect / higher FF / lower efferent-end πgc | C |
| 4 | Falling arterial pressure: lower SNS with higher renal resistance / higher renin with efferent dilation / higher renin with increased efferent resistance / SNS-driven afferent dilation | C |
| 5 | ACE inhibitor in mildly volume-contracted, high-renin patient: higher systemic BP / higher RPF and GFR / lower GFR / no GFR effect | C |
| 6 | Major precise autoregulator: carotid reflex / myogenic / prostaglandin / TGF | D<br>myogenic still contributes |
| 7 | Largest GFR reduction on doubling: Pgc / πgc / Bowman's oncotic pressure / MAP | B |
| 8 | FF: constant ~19% / GFR/(1−hematocrit) / GFR/RPF / GFR/RBF | C |
| 9 | RPF: poorly autoregulated / largely unchanged as MAP 100→150 / GFR plus RBC volume / unaffected by severe efferent constriction | B |
| 10 | *Incorrect* JGA statement: macula densa directly releases renin with high flow / senses NaCl / specialized tubular epithelium / contributes to GFR autoregulation | A<br>JG cells release renin |
| 11 | Drug raises GFR without changing net filtration pressure: higher Pgc / lower RPF / higher Kf / higher efferent resistance / higher afferent resistance | C |
| 12 | Two-fold efferent resistance: lower Bowman's hydrostatic pressure / higher Kf / higher GFR / unchanged filtration | C in the simple, non-severe source model |
| 13 | Renal circulation: GFR rise makes plasma volume fall greatly / afferent arteriole controls Pgc / most renal flow to medulla for glomeruli / kidneys receive 50% of CO / afferent branches to peritubular capillaries | B |
| 14 | Primary ANP trigger: higher AngII / higher renal interstitial level / lower atrial pressure / higher ECF volume | D |
| 15 | Major force promoting filtration: Kf / peritubular hydraulic pressure / Bowman's oncotic pressure / glomerular-capillary hydrostatic pressure / endothelial fenestration size | D |
| 16 | Low-pressure TGF response: MD-derived NO / PGE₂ / PGI₂ / all three | D |

## Emphasized Exam Content

- The lecturer says the low-pressure autoregulatory arteriole response and its mediators are mechanisms students “need to know.” Transcript Part 4 p. 2 · RLS pp. 12, 39
- The lecturer says students should be familiar with the five constrictor and three dilator categories and their RPF/GFR effects, including the competing effects of AngII, SNS, NO/prostaglandins, and ANP. Transcript Part 3 p. 1 · RLS pp. 17–29

## Not Required

- No explicit lecturer statement excludes a particular R5 topic from assessment. The frozen-tension Laplace example is labeled a mnemonic, not a complete derivation · the unmeasured cases and user-slide AKI thresholds should not be promoted beyond their source scope

## Processing status

- Source manifest: `Renal/Other/Production/R5 - Autoregulation & Renal Hemodynamics (Physiology)/lecture-manifest.json`
- Source review: eight PDF sources and three user-made RLS captures reviewed
- Material uncertainties: patient-specific AKI cannot be verified from supplied measurements · user-slide diagnostic thresholds are preserved as attributed slide content only
- Last validation: 2026-10-02

## Related

- [[Renal/Other/Study Material/Study Guide/Renal - Running Study Guide|Running Study Guide]] · [[Renal/Other/Study Material/Topics/Renal - Physiology|Renal - Physiology]] · [[Renal/Other/Study Material/Topics/Renal - Pharmacology|Renal - Pharmacology]] · [[Renal/Other/Study Material/Topics/Renal - Clinical|Renal - Clinical]] · [[Renal/Other/Study Material/Topics/Renal - Diagnostics|Renal - Diagnostics]] · [[Renal/Other/Study Material/Concepts/Tubuloglomerular Feedback and the JGA|Tubuloglomerular Feedback and the JGA]] · [[Renal/Other/Study Material/Concepts/Vasoactive Control of Renal Filtration|Vasoactive Control of Renal Filtration]] · [[Renal/Study Material/Integration/Volume Contraction and Glomerular Filtration|Volume Contraction and Glomerular Filtration]] · [[Renal/Lecture/Lecture Index|Lecture Index]]

## Mnemonics

> Added from external reference libraries (First Aid 2023, GuruPrep); not part of the lecture. Trust the lecture where they differ. Full lists: [[Renal/Study Material/Mnemonics|Mnemonics]].

- **ACE = Angiotensin II Constricts Efferent** (Renal hemodynamics): Angiotensin II preferentially constricts efferent arteriole; ACE inhibition dilates it. *(GuruPrep p.230, Nephrology)*
