---
title: Energy Homeostasis, Fuel Switching, and Anti-Obesity Therapy
type: integration
system: Endo
domains:
  - physiology
  - pathophysiology
  - pharmacology
  - clinical
lectures:
  - E20
  - E21
  - E22
  - EX.12
status: complete
cssclasses:
  - study-guide
---

# Energy Homeostasis, Fuel Switching, and Anti-Obesity Therapy

> [!summary]
> Short-term fuel selection is governed by the **insulin-to-glucagon/catecholamine ratio** (glycogen → fatty acids → ketones), while long-term body weight is defended by **hypothalamic appetite circuits** (ghrelin vs. leptin/insulin/PYY/GLP-1). Caloric restriction triggers neurohormonal adaptation that drives weight regain—explaining why modern incretin therapies (**semaglutide, tirzepatide**) outperform lifestyle alone.

## Mental model

Think of energy homeostasis on **two time horizons**:
1. **Minutes-to-days (fuel switching — E20):** Preserve blood glucose for the brain and RBCs while shifting muscle/liver to fat and eventually ketones. Only the **liver** (and kidney in prolonged starvation, 20–30%) exports glucose to blood; **muscle glycogen** is strictly local; **glucose can become fat, but fat cannot become glucose**.
2. **Weeks-to-years (body-weight defense — E21/E22):** Adipose stores signal long-term sufficiency via **leptin**, while gut hormones (**ghrelin** for hunger; **PYY, GLP-1, CCK, insulin** for satiety) gate meal size. Losing weight drops leptin and resting energy expenditure, triggering a biologic push back toward the defended set-point unless pharmacotherapy or surgery resets the signal.

![[Endo/Other/Media/Concept Diagrams/Fuel Switching Timeline.excalidraw.svg|800]]

*Editable source: [[Endo/Other/Media/Concept Diagrams/Fuel Switching Timeline.excalidraw.md|open in Excalidraw]].*

## Master synthesis

### Part A: Fuel-switching states (E20 & EX.12)

| State | Dominant hormones | Primary fuel | Key physiological rule |
|---|---|---|---|
| **Fed** | **↑ Insulin**, ↓ glucagon | Glucose → glycogen & fat | Only **adipose and skeletal muscle** express insulin-dependent **GLUT4** |
| **Early fasting (12–18 h)** | ↓ Insulin, **↑ glucagon** | **Hepatic glycogenolysis** | Liver glycogen exports glucose; glucagon acts on liver, **not** skeletal muscle |
| **Prolonged fasting (>2–3 days)** | ↓↓ Insulin, ↑↑ glucagon | **Fatty acids**, then **ketones** | Brain adapts to ketones over ~2–3 days; kidney supplies 20–30% of glucose in long starvation; RQ drops from ~1.0 toward ~0.7 |
| **Sprint (high intensity)** | **Epinephrine** | **Muscle glycogen** | Fat alone supports only ~50% of maximal effort |
| **Prolonged steady exercise** | ↓ Insulin, ↑ glucagon + catecholamines | Glycogen → **fatty acids** | Plasma glucose stays constant while insulin falls |

### Part B: Appetite signaling & where anti-obesity drugs intervene (E21, E22 & EX.12)

| Signal / Drug class | Site & mechanism | Net clinical effect (placebo-subtracted) | Key safety limit / exam cue |
|---|---|---|---|
| **Ghrelin** *(endogenous)* | Stomach → stimulates hypothalamic NPY neurons; rises ~30 min pre-meal & with sleep loss | Hunger (↑↑ in **Prader-Willi syndrome**) | Inhibited by PYY |
| **Leptin & Insulin** *(endogenous)* | Fat (long-term) & pancreas (short-term) → arcuate nucleus; inhibit NPY | Satiety (ventromedial nucleus = satiety; lateral nucleus = hunger) | Weight loss drops leptin + adaptive thermogenesis → regain |
| **Orlistat** | GI lumen: **pancreatic lipase inhibitor** (~30% fat unabsorbed) | ~4% at 1 yr | Fecal fat GI events, **fat-soluble vitamin (A, D, E, K) loss** |
| **Sympathomimetics** | CNS: ↑ norepinephrine | 2–10 kg | Approved **3 months**; insomnia, palpitations, HTN |
| **Naltrexone / bupropion** | Hypothalamus: activates **POMC** neurons & blocks POMC autoinhibition (sustains α-MSH) | ~6.3% at 56 wk | Uncontrolled HTN, chronic opioid use, angle-closure glaucoma |
| **Phentermine / topiramate** | CNS: ↑ NE + GABA/glutamate modulation + carbonic anhydrase inhibition | ~9% at 108 wk | **Cleft lip/palate**, glaucoma, metabolic acidosis |
| **Liraglutide / Semaglutide** | **GLP-1 receptor agonist**: ↓ hypothalamic appetite, slows gastric emptying, ↑ insulin, ↓ glucagon | ~6.1% (lira) / **~13%** (sema) | Transient nausea/GI symptoms *(weekly or oral for sema)* |
| **Tirzepatide** | **Dual GIP + GLP-1 receptor agonist** | **~18%** | GI events during dose escalation |
| **Orforglipron** | Oral nonpeptide GLP-1 agonist | ~9% | GI side effects |
| **Bariatric surgery** *(benchmark)* | Anatomic + gut hormone shift | **25–35%** | Highest durability & magnitude |

## Why the pattern occurs

- **Why weight regain happens after dieting:** Fat loss reduces circulating **leptin**, removes inhibition on orexigenic NPY pathways, raises **ghrelin**, lowers satiety hormones (PYY, GLP-1), and triggers **adaptive thermogenesis** (lower resting energy expenditure). The brain defends the higher weight as starvation.
- **Why GLP-1 / GIP agonists break the regain loop:** They supply sustained pharmacologic satiety signaling at the hypothalamus and delay gastric emptying, counteracting the post-weight-loss hunger surge rather than relying on willpower alone.

## Common confusions and exceptions

- **Exam-scope cue (E22):** Detailed leptin→POMC vs. NPY/AgRP molecular cascades are *not* required for the module exam, though knowing POMC activation for **naltrexone/bupropion** and **setmelanotide** (for POMC, PCSK1, LEPR deficiency, or Bardet-Biedl syndrome) is part of E21 pharmacology.
- **Metformin** is *not* an FDA-approved anti-obesity medication in the E21 lecture list.
- **Hypothalamic lesion quick check:** **Lateral** nucleus lesion = anorexia (EX.12 Q2); **Ventromedial** nucleus lesion = hyperphagia/obesity.
- **Pipeline context:** Triple agonists (e.g., **retatrutide**: GLP-1 + GIP + glucagon) and amylin combinations are in development.

## Retrieval prompts

- Why does plasma glucose stay steady during prolonged exercise even though plasma insulin falls?
- A patient loses 12% of body weight by calorie restriction alone and rapidly regains it. Name 3 neurohormonal changes driving that regain.
- Rank orlistat, naltrexone/bupropion, phentermine/topiramate, semaglutide, tirzepatide, and bariatric surgery by approximate weight-loss efficacy, and name one unique safety limit for each.

## Sources

- [[Endo/Lecture/E20 Physiology of Energy Homeostasis - Integration of Metabolism - Detailed Notes|E20]] — fed/fasting/exercise fuel switching, GLUT4, RQ, kidney gluconeogenesis
- [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes|E21]] — FDA-approved anti-obesity drugs, efficacy benchmarks, setmelanotide, pipeline
- [[Endo/Lecture/E22 Body Weight Control - Detailed Notes|E22]] — ghrelin, leptin, PYY, hypothalamic nuclei, adaptive thermogenesis
- [[Endo/Lecture/EX RXBricks/EX.12 Energy Homeostasis, Endocrine Pancreas and Neurohormonal Regulation of Appetite - Detailed Notes|EX.12]] — review questions 1–14 (ghrelin, leptin, adiponectin, VMH/LH nuclei, GLP-1/GIP, sprint/fasting/exercise fuel switching, GLUT4)
- Concepts: [[Endo/Other/Study Material/Concepts/Fuel Use in Fed Fasting and Exercise States|Fuel Use in Fed Fasting and Exercise States]], [[Endo/Other/Study Material/Concepts/Appetite Hormones and Hypothalamic Nuclei|Appetite Hormones and Hypothalamic Nuclei]], [[Endo/Other/Study Material/Concepts/Anti-Obesity Medication Mechanisms and Efficacy|Anti-Obesity Medication Mechanisms and Efficacy]], [[Endo/Other/Study Material/Concepts/Weight Regain and Neurohormonal Adaptation|Weight Regain and Neurohormonal Adaptation]]

- [[Endo/Lecture/E36 Quiz 2 - Detailed Notes#Question routes by topic|E36 Quiz 2 review]] · Q11, Q16, Q19 and Q26–Q29 connect fed/fasting switches, local versus exported glucose, and leptin-linked appetite and energy expenditure
