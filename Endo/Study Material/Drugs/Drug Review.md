---
title: Drug Review
type: completed-drug
system: Endo
layer: Drugs
status: complete
source: Endo/Study Material/Drugs/
cssclasses:
  - study-guide
aliases:
  - "Endo Drugs - Completed"
---

# Drug Review

*Every individual Drug note is combined here by therapeutic problem and then by drug. Each drug keeps its target, effects, uses, adverse effects, exam trap, and comparison, and every individual note stays linked as the source layer*

**Bold** marks high-yield points. Each drug note carries its own page citations, and they are repeated in the source line under each drug

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["<b>1. Replace insulin and slow T1D</b><br/>teplizumab, insulin, pramlintide"] --> B["<b>2. Drive insulin and incretin tone</b><br/>glyburide, sitagliptin, GLP-1 and GIP agonists"]
    B --> C["<b>3. Lower hepatic output and resistance</b><br/>metformin, pioglitazone"]
    C --> D["<b>4. Block absorption and reabsorption</b><br/>acarbose, SGLT2 inhibitors"]
    D --> E["<b>5. Central dopaminergic agent</b><br/>bromocriptine"]
    E --> F["<b>6. Lower or block cortisol</b><br/>ketoconazole, metyrapone, etomidate, mifepristone"]
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class A,B,C,D,E,F a
```

*Schematic · the six therapeutic problems*

## 1. Replacing insulin and delaying type 1 diabetes

*Type 1 disease is an autoimmune loss of insulin, so the chain starts with the drug that slows the loss and then moves to the drugs that replace and supplement insulin*

### Teplizumab

*Which drug slows autoimmune beta-cell destruction and delays Stage 3 type 1 diabetes*

- **Target and mechanism**
    - **Anti-CD3 monoclonal antibody** (brand **Tzield**) that binds CD3 antigens on T-lymphocytes
    - Slows T-cell-mediated autoimmune destruction of pancreatic beta cells
    - Targets the underlying autoimmune process and does not directly lower blood glucose
- **Effects**
    - Preserves endogenous insulin longer
- **Uses**
    - Delays onset of Stage 3 T1D (overt hyperglycemia) in adults and children >1 year of age with Stage 2 T1D (islet autoimmunity with dysglycemia)
    - Slows insulin decline in children 8 to 17 years of age recently diagnosed with Stage 3 T1D
    - Approved in 2022 for people **aged 8 and older with stage 2**, as 14 days of daily intravenous infusions
    - Average time to stage 3 rises from 24 to 48 months
    - Stage 2 is silent, so it is found mainly by antibody screening of relatives
- **Adverse effects and cautions**
    - **Does not permanently prevent type 1 diabetes**, so patients eventually require insulin replacement
- **Exam trap**
    - **The two lectures differ on the lowest eligible age**
    - Explicitly emphasized as a drug students should be familiar with
- **Compare**
    - The only disease-modifying immunomodulatory drug taught for delaying early type 1 DM progression
    - Particularly beneficial in very young children, whose initial T1D presentation can be severe or catastrophic

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS pp. 4–5, Lecture Slides pp. 4–5, Transcript Part 1 pp. 1–2 · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|E31]] RLS pp. 34–35, Transcript pp. 6–7

### Insulin

*Why is insulin the mainstay of type 1 diabetes and how do the duration categories divide its use*

- **Target and mechanism**
    - Recombinant human insulin and engineered analogs at 100 U/mL standard
    - Activates the transmembrane **receptor tyrosine kinase** through IRS adaptors
    - Triggers IRS phosphorylation, **GLUT4 translocation** in skeletal muscle and adipose tissue, anabolic glycogen, triglyceride, and protein storage, and metabolic gene transcription
    - Drives extracellular potassium into cells through NHE (RLS p. 19) and Na⁺/K⁺-ATPase (LS p. 19)
- **Effects**
    - **Strong reduction in both fasting and postprandial glucose**
- **Uses**
    - **Mainstay in all patients with type 1 DM** and a major therapy in advanced or severe type 2 DM
    - **Regular insulin IV** for hospital emergencies including **diabetic ketoacidosis** (with K⁺ monitoring and replacement) and **severe hyperkalemia** (coupled with glucose infusion)
    - Regular, NPH, 70/30 NPH/regular, and Walmart insulin aspart are available without a prescription in most US states
    - Given under the skin by syringe, pen, or pump, and a hybrid closed loop adjusts pump delivery from CGM data
    - **Hypoglycemia is the main limit on glucose control**, so prescribe glucagon and train family and friends
    - **IV regular insulin in a hypovolemic hyperosmolar crisis**, because a subcutaneous depot absorbs unpredictably
    - Almost never first-line in type 2, though long disease often makes it necessary
    - **A DKA infusion of regular insulin starts after at least 1 hour of fluids, with no bolus in children**
    - Switch to subcutaneous insulin when the patient is alert with pH above 7.3, bicarbonate above 18 mEq/L, and β-hydroxybutyrate below 10 mg/dL
    - 1 unit per 15 g of carbohydrate in the tight-control case
- **Adverse effects and cautions**
    - **Hypoglycemia**, which can be fatal
        - SNS symptoms (tachycardia, sweating, tremor, impending doom) predominate with rapid-acting agents
        - Neurologic symptoms predominate with slow-acting agents and in the elderly
    - **Weight gain** and **lipohypertrophy**, prevented or slowly reversed by rotating injection sites
    - **Hypokalemia in DKA**
    - Rare **insulin edema** (treat with diuretics) and rare **lipodystrophy** and allergic reactions with modern human insulins
    - **Insulin pumps** infuse rapid-acting insulin without a basal depot, so delivery interruption rapidly risks DKA
    - **Emergency rescue** is oral or IV glucose, or **IM or intranasal glucagon** when the patient is unconscious without IV access
- **Exam trap**
    - **Identify the duration categories**, especially rapid-acting, regular, glargine, and degludec
    - Formulation variables (crystal size, zinc, protamine, buffer) are not tested
- **Compare**

| Category | Examples | Onset | Peak | Duration |
|---|---|---|---|---|
| **Rapid-acting analogs** | Lispro, aspart, glulisine | 5–15 min | 1 hr | 3–5 hr |
| **Short-acting regular** | Regular insulin, also a dry powder inhaler | 30 min | 2–3 hr | 5–10 hr |
| **Intermediate protamine complexes** | NPH, NPL, NPA | not stated | not stated | not stated |
| **Long-acting basal analogs** | Glargine and degludec **>24 hr**, detemir **12–24 hr** | peakless | peakless plateau | see examples |

- Rapid-acting insulin covers meals immediately before eating
- Regular insulin is the IV hospital and DKA form

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS pp. 6–19, 48, Lecture Slides pp. 6–19, 48, Transcript Part 1 pp. 2–10, Transcript Part 2 p. 6 · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|E31]] RLS pp. 89–97, Transcript pp. 17–19 · [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes|E32]] RLS pp. 26 and 35, Tran pp. 13, 15, and 19 · [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|E35]] Blank p. 1, Filled pp. 2 and 5

### Pramlintide

*How does an amylin analog lower postprandial glucose without stimulating insulin*

- **Target and mechanism**
    - **Synthetic analog of beta-cell amylin** (islet amyloid polypeptide) that replaces endogenous amylin cosecreted with insulin
    - Does not directly stimulate insulin secretion
    - Slows gastric emptying, suppresses glucagon release to limit hepatic glucose output, and acts on the hypothalamus to increase satiety
- **Effects**
    - **Strong decrease in postprandial glucose** and a mild decrease in fasting glucose
    - Weight loss
- **Uses**
    - FDA-approved adjunct for **insulin-dependent type 1 and type 2 diabetics** with persistent postprandial hyperglycemia
    - Subcutaneous immediately before meals, with a short duration of **150 min**
- **Adverse effects and cautions**
    - **Increased hypoglycemia with exogenous insulin**
    - **GI discomfort** with bloating and reduced appetite, so titrate gradually before meals
- **Exam trap**
    - Amylin is the peptide that forms islet amyloid deposits in type 2 DM
- **Compare**
    - Unlike intestinal incretins (GLP-1, GIP), amylin originates from pancreatic beta cells and does not stimulate insulin secretion
    - An early peptide therapy whose gastric-emptying, satiety, and weight-loss effects parallel modern incretin drugs

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS p. 20, Lecture Slides p. 20, Transcript Part 1 p. 10

| Drug | Core action | Signature caution |
|---|---|---|
| **Teplizumab** | Anti-CD3 slows beta-cell destruction | Delays and does not prevent T1D |
| **Insulin** | Receptor tyrosine kinase activation and GLUT4 translocation | **Hypoglycemia** |
| **Pramlintide** | Amylin replacement slows gastric emptying and glucagon | **Hypoglycemia with insulin** and bloating |

*Further reading:* [[Endo/Other/Study Material/Drugs/Teplizumab|Teplizumab]] · [[Endo/Other/Study Material/Drugs/Insulin|Insulin]] · [[Endo/Other/Study Material/Drugs/Pramlintide|Pramlintide]] · [[Endo/Other/Study Material/Concepts/Type 1 Versus Type 2 Diabetes Mellitus|Type 1 Versus Type 2 Diabetes Mellitus]]

## 2. Driving insulin secretion and incretin tone

*Once the beta cell still works, a drug can force its secretion directly or amplify the gut hormones that make it glucose-dependent*

```mermaid
flowchart TD
    BC["Pancreatic beta cell"] --> SU["<b>Glyburide</b><br/>closes KATP at SUR<br/>glucose-independent insulin release"]
    G["Gut incretins GLP-1 and GIP"] --> DPP["<b>Sitagliptin</b><br/>blocks DPP-4 degradation"]
    G --> AG["<b>Exenatide, semaglutide</b><br/>GLP-1 receptor agonists"]
    G --> DU["<b>Tirzepatide</b><br/>dual GLP-1 and GIP agonist"]
    DPP --> OUT["Glucose-dependent insulin ↑<br/>glucagon ↓"]
    AG --> OUT
    DU --> OUT
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class SU,DPP,AG,DU a
```

*Schematic · where secretagogues and incretin drugs act*

### Glyburide

*How does a second-generation sulfonylurea close the KATP channel and why does it risk prolonged hypoglycemia*

- **Target and mechanism**
    - **Second-generation sulfonylurea** recognized by the **`gl-` prefix**
    - Binds the **SUR (sulfonylurea receptor) subunit** of pancreatic beta-cell ATP-sensitive potassium (KATP) channels
    - Closes the channel and inhibits K⁺ efflux, causing membrane depolarization, voltage-gated Ca²⁺ influx, and insulin exocytosis independent of blood glucose
- **Effects**
    - Moderate decrease in both fasting and postprandial glucose
    - **Weight gain** from raised insulin and **no prevention or slowing of CV disease**
    - Duration of **10–24 hr** (RLS p. 31), with liver metabolism to inactive metabolites and a mild diuretic effect
- **Uses**
    - **Third-line add-on to metformin** in type 2 DM when functional beta cells remain
    - 15% lose an initial good response, with little evidence of delaying T2DM progression
    - **Contraindicated** in type 1 DM, pregnancy, stress, surgery, infection, and renal or hepatic impairment, and stopped below eGFR 30 per the RLS p. 26 chart
- **Adverse effects and cautions**
    - **Severe long-lasting hypoglycemia**, especially in elderly patients
        - Treat with oral or IV glucose
        - Consider **octreotide**, a somatostatin analog that inhibits pancreatic insulin release, in severe overdose
    - **Weight gain**, nausea, vomiting, GI discomfort, and rashes
    - Second-generation SUs (**glyburide, glipizide, glimepiride**) are thought to pose less CV risk than obsolete first-generation SUs (**tolbutamide**), which may impair adaptive ischemic preconditioning
- **Exam trap**
    - **Octreotide for severe sulfonylurea overdose**
- **Compare**
    - Shorter-acting non-sulfonylurea **glinides** share the KATP mechanism for mealtime postprandial control
    - **Repaglinide** lasts 4–5 hr and **nateglinide** lasts <4 hr

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS pp. 26, 31–32, Lecture Slides pp. 31–33, Transcript Part 1 pp. 16–17, Transcript Part 2 p. 1 · [[Endo/Lecture/EX RXBricks/EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes|EX.11]] · [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes|E6]]

### Sitagliptin

*How does blocking incretin breakdown with an oral drug compare with the injected GLP-1 peptides*

- **Target and mechanism**
    - **Orally active DPP-4 inhibitor** recognized by the **`-gliptin` suffix**
    - Inhibits circulating dipeptidyl peptidase 4 and prevents inactivation of endogenous GLP-1 and GIP
- **Effects**
    - Moderate decrease in postprandial glucose and a mild decrease in fasting glucose
    - **Weight neutral** and not a cause of weight loss
- **Uses**
    - **Oral first-line add-on to metformin** in type 2 DM, also combined with TZDs or sulfonylureas
    - Multiple fixed-dose combination pills are available
- **Adverse effects and cautions**
    - Generally well tolerated with low toxicity
    - Increased nasopharyngitis and upper respiratory tract infections
    - **Hypoglycemia with sulfonylureas**
    - Renally eliminated, so reduce the dose in renal insufficiency (at half dose on the RLS p. 26 CKD chart)
- **Exam trap**
    - Recognize the `-gliptin` suffix and contrast the weight neutrality of DPP-4 inhibitors with the weight loss of incretin peptide agonists
- **Compare**
    - Classmates include **saxagliptin, alogliptin, vildagliptin, and linagliptin**
    - **Linagliptin** is given at normal doses in CKD and needs no renal dose adjustment
    - Distinguished from GLP-1 receptor agonists by **oral nonpeptide dosing**, **lower efficacy**, and **weight neutrality**

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS pp. 26, 28, 30, Lecture Slides pp. 26, 28, 30, Transcript Part 1 pp. 15–16 · [[Endo/Lecture/EX RXBricks/EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes|EX.11]]

### Exenatide

*What does the prototype GLP-1 receptor agonist do and what is its boxed warning*

- **Target and mechanism**
    - **First introduced GLP-1 receptor agonist**, a reptilian GLP-1 analog resistant to DPP-4 and recognized by the **`-tide` suffix**
    - Directly activates GLP-1 receptors to increase glucose-dependent insulin release, suppress glucagon, delay gastric emptying (insulin-sparing), and lower hypothalamic appetite
- **Effects**
    - **Strong decrease in postprandial glucose** and a mild decrease in fasting glucose
    - Weight loss and reduced CV morbidity and mortality
- **Uses**
    - **First-line add-on class to metformin** in type 2 DM, and an adjunct with sulfonylureas
    - Given subcutaneously BID before meals, or once weekly as extended-release **Bydureon**
    - The case added it after metformin
- **Adverse effects and cautions**
    - Common GI discomfort, which also helps reduce appetite
    - Rare **pancreatitis**, so avoid in patients with a history of pancreatic problems
    - **Increased hypoglycemia with sulfonylureas**
    - **Boxed warning for thyroid C-cell tumors in rodents**, so avoid in personal or family history of MTC or MEN2
- **Exam trap**
    - One of the three representative incretin peptide drugs to recognize
- **Compare**
    - The reptilian-derived prototype highlighted alongside semaglutide and tirzepatide

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS pp. 28–29, Lecture Slides pp. 28–29, Transcript Part 1 pp. 14–15 · [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes|E32]] RLS p. 27

### Semaglutide

*How does a fatty-acid-modified GLP-1 analog reach weekly and oral dosing and why does it matter for weight and kidney outcomes*

- **Target and mechanism**
    - **DPP-4-resistant synthetic GLP-1 analog** with a fatty acid attachment, recognized by the **`-tide` suffix**
    - Activates GLP-1 receptors to raise glucose-dependent insulin release, suppress glucagon, delay gastric emptying, and reduce hypothalamic appetite
    - The fatty acid side chain enhances albumin binding to prolong circulating half-life, paralleling insulin detemir
- **Effects**
    - **Strong decrease in postprandial glucose** and a mild decrease in fasting glucose
    - Approved for weight loss, with **~13% placebo-subtracted** weight loss, and reduces CV morbidity and mortality
- **Uses**
    - **First-line add-on to metformin** in type 2 DM and FDA-approved for weight loss
    - **Once-weekly subcutaneous** or **daily oral** tablet, with no food or water for **30 min** after the oral dose
    - Subcutaneous Ozempic lists cardiovascular events and kidney progression
    - Subcutaneous Wegovy lists weight, cardiovascular events, and **MASH with fibrosis**
    - Chosen for an obese type 2 patient with albuminuria, for weight, cardiovascular, and kidney benefit
- **Adverse effects and cautions**
    - Common GI discomfort and rare pancreatitis, so avoid with a pancreatic history
    - **Hypoglycemia with sulfonylureas**
    - **Boxed warning for thyroid C-cell tumors in rodents**, contraindicated in MTC or MEN2
- **Exam trap**
    - Keyed with metformin in a poll for CV mortality benefit
    - One of the three representative incretin drugs to know
- **Compare**
    - **Uniquely available as both a once-weekly injection and a daily oral GLP-1 receptor agonist tablet**

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS pp. 28–29, 44, Lecture Slides pp. 28–29, 44, Transcript Part 1 pp. 14–15, Transcript Part 2 p. 6 · [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes|E21]] · [[Endo/Lecture/EX RXBricks/EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes|EX.11]] · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|E31]] RLS pp. 86, 88, Transcript pp. 16–17 · [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|E35]] Filled p. 8

### Tirzepatide

*What does adding GIP agonism to GLP-1 agonism change*

- **Target and mechanism**
    - **Dual GLP-1 and GIP receptor agonist** recognized by the **`-tide` suffix**
    - Simultaneously activates both receptors to stimulate glucose-dependent insulin release, inhibit glucagon, slow gastric emptying, and strongly suppress hypothalamic appetite
- **Effects**
    - **Strong decrease in postprandial glucose** and a mild decrease in fasting glucose
    - Enhanced hypothalamic appetite suppression and FDA-approved weight loss, with **~18% placebo-subtracted** weight loss
- **Uses**
    - **First-line add-on class to metformin** in type 2 DM and FDA-approved weight loss in patients with type 2 DM, and for obesity
    - Mounjaro lists cardiovascular events, and Zepbound lists weight and **obstructive sleep apnea**
    - Weight loss on it can reduce the need for CPAP
    - Offered as a dual agonist with large weight loss, and its slides add cardiovascular benefit
- **Adverse effects and cautions**
    - Shares incretin class toxicities
        - Common GI discomfort
        - Rare pancreatitis, so avoid with a pancreatic history
        - **Hypoglycemia with sulfonylureas**
        - **Rodent thyroid C-cell tumor boxed warning**, so avoid in MTC or MEN2
- **Exam trap**
    - One of the three representative incretin peptides to recognize
- **Compare**
    - Distinguished from single-receptor GLP-1 analogs (exenatide, liraglutide, semaglutide) by **dual GLP-1 and GIP agonism** and greater hypothalamic appetite suppression

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS p. 29, Lecture Slides p. 29, Transcript Part 1 p. 15 · [[Endo/Lecture/E21 Obesity Medicine - Detailed Notes|E21]] · [[Endo/Lecture/E22 Body Weight Control - Detailed Notes|E22]] · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|E31]] RLS pp. 86, 88, Transcript pp. 16–17 · [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|E35]] Filled p. 8, RLS p. 16

| Drug | Target | Glycemic effect | Weight | Signature caution |
|---|---|---|---|---|
| **Glyburide** | KATP channel at SUR | Moderate fall in fasting and postprandial glucose | **Gain** | **Severe prolonged hypoglycemia** |
| **Sitagliptin** | DPP-4 | Moderate fall in postprandial glucose | **Neutral** | Low toxicity and URI |
| **Exenatide** | GLP-1 receptor | Strong fall in postprandial glucose | Loss | Pancreatitis and **C-cell boxed warning** |
| **Semaglutide** | GLP-1 receptor | Strong fall in postprandial glucose | Loss, **~13%** | Pancreatitis and **C-cell boxed warning** |
| **Tirzepatide** | GLP-1 and GIP receptors | Strong fall in postprandial glucose | Loss, **~18%** | Pancreatitis and **C-cell boxed warning** |

*Further reading:* [[Endo/Other/Study Material/Drugs/Glyburide|Glyburide]] · [[Endo/Other/Study Material/Drugs/Sitagliptin|Sitagliptin]] · [[Endo/Other/Study Material/Drugs/Exenatide|Exenatide]] · [[Endo/Other/Study Material/Drugs/Semaglutide|Semaglutide]] · [[Endo/Other/Study Material/Drugs/Tirzepatide|Tirzepatide]] · [[Endo/Other/Study Material/Concepts/Oral Antihyperglycemic Drug Mechanisms|Oral Antihyperglycemic Drug Mechanisms]] · [[Endo/Other/Study Material/Concepts/Anti-Obesity Medication Mechanisms and Efficacy|Anti-Obesity Medication Mechanisms and Efficacy]]

## 3. Lowering hepatic output and insulin resistance

*When insulin is present but poorly used, the next drugs reduce glucose production or improve tissue sensitivity rather than force secretion*

### Metformin

*Why is a biguanide the first-line drug for type 2 diabetes*

- **Target and mechanism**
    - **Biguanide** with two linked guanidine groups
    - Decreases hepatic glucose output through inhibited gluconeogenesis and glycogenolysis, increases peripheral glucose uptake, and reduces insulin resistance
    - Detailed molecular mechanism (indirect AMPK activation, mitochondrial complex I inhibition, guanidine cofactor interference, GI tract actions) remains unclear and is **not tested**
- **Effects**
    - Moderate decrease in fasting glucose and a mild decrease in postprandial glucose
    - **Weight neutral or weight loss** and proven CV and mortality reduction in UKPDS
    - Lowers triglycerides and LDL cholesterol
- **Uses**
    - **Standard first-line oral therapy for type 2 DM**, commonly combined with other classes
    - Can delay type 2 DM progression in obese patients with impaired glucose tolerance
    - Used **off-label in PCOS** to treat infertility and lower androgens
    - Added to lifestyle change in selected people with prediabetes, such as age 25–59, BMI 35 or higher, fasting glucose 110 mg/dL or higher or A1c 6.0% or higher, or prior gestational diabetes
    - **No longer started in every patient with type 2**, and chosen first by heart, kidney, and weight goals
    - Lowers progression from prediabetes to diabetes, but less than lifestyle change, and the case used it first for type 2
    - Restarted only after checking eGFR, with no use below 30 and no new starts at 30–44 in the slide table
- **Adverse effects and cautions**
    - **Euglycemic** alone, with no hypoglycemia in monotherapy or in non-diabetics, but it can enhance hypoglycemia combined with insulin or sulfonylureas
    - Common GI upset with anorexia, nausea, and vomiting, so titrate the dose slowly
    - Rare fatal **lactic acidosis** under a **Black Box Warning**
    - **Contraindicated** at **eGFR <30 mL/min/1.73 m²**, with dose reduction and no new starts at eGFR 30–44 and monitoring every 3–6 months at 45–59
    - Also contraindicated in hepatic impairment, alcohol abuse, and cardiac or respiratory insufficiency
    - **Sodium bicarbonate** increases plasma pH in lactic acidosis, and severe cases may require hemodialysis
- **Exam trap**
    - **UKPDS 39% MI reduction**
    - UKPDS showed a 0.6% HbA1c drop over 10 yr with **32% lower diabetes endpoints, 42% lower diabetes deaths, 36% lower all-cause mortality, and 39% lower MI**
- **Compare**
    - Three major advantages over sulfonylureas of being euglycemic, weight neutral or weight-losing, and CV protective

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS pp. 22–27, 44, 46, Lecture Slides pp. 22–27, 44, 46, Transcript Part 1 pp. 11–14, Transcript Part 2 p. 6 · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|E31]] RLS pp. 37, 88, Transcript pp. 7, 17 · [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes|E32]] RLS pp. 17 and 27 · [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|E35]] RLS p. 16, Filled p. 8

### Pioglitazone

*How does a nuclear receptor drug redistribute fat and why does it fail in heart failure*

- **Target and mechanism**
    - **Thiazolidinedione (TZD) insulin sensitizer** that activates nuclear **PPARγ** heterodimerized with RXR-α
    - Regulates transcription of insulin-responsive glucose and lipid metabolism genes, so onset is slow
    - Expressed mainly in adipose tissue yet lowers glucose largely by increasing skeletal muscle insulin sensitivity, hypothesized through reduced adipose inflammatory cytokines such as TNF-α
- **Effects**
    - **Slow onset over weeks to months** and hepatic **CYP2C8** metabolism
    - Mainly decreases fasting glucose, with a mild postprandial effect, and is **euglycemic** alone
    - Lowers triglycerides, slightly raises HDL, lowers LDL, and shifts visceral fat to subcutaneous depots
    - 16-week fat topography CT showed visceral fat falling from 140.0 to 105.1 cm², subcutaneous fat rising from 144.3 to 204.7 cm², FPG falling 184 to 117 mg/dL, and HbA1c falling 7.3% to 6.5% despite total weight gain (67.4 to 69.2 kg)
- **Uses**
    - **Second-line add-on to metformin** in type 2 DM
    - Remains usable across CKD Stages 1–5 on the RLS p. 26 chart
    - Among choices for MASLD or MASH
    - Avoided if possible because of fluid retention, weight gain, and heart failure
- **Adverse effects and cautions**
    - **Weight gain** from fluid retention and adipose mass
    - **Congestive heart failure**, with the drug contraindicated in CHF and in direct contrast with SGLT2 inhibitors
    - **Osteoporosis and bone fractures in women**, because PPARγ biases mesenchymal stem cells toward adipocytes over osteoblasts (LS p. 35)
    - Rare **bladder cancer**
    - Increases hypoglycemia only when combined with sulfonylureas or insulin
    - **CYP2C8 interactions** with a dose reduction for inhibitors such as **gemfibrozil** and a dose increase for inducers such as **rifampin**
- **Exam trap**
    - Keyed in a poll as the antidiabetic class acting through a nuclear receptor with a multi-week delay in onset
- **Compare**
    - Classmates are **rosiglitazone**, with restricted US use because of possible increased MI and stroke, and **troglitazone**, withdrawn from the US market for hepatotoxicity

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS pp. 26, 34–36, 45, Lecture Slides pp. 34–36, 45, Transcript Part 2 pp. 1–3, 6 · [[Endo/Lecture/EX RXBricks/EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes|EX.11]] · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|E31]] RLS p. 88 · [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|E35]] Filled p. 8, RLS p. 16

| Drug | Target | Onset and effect | Weight and fluid | Signature caution |
|---|---|---|---|---|
| **Metformin** | Hepatic gluconeogenesis and glycogenolysis | Euglycemic with moderate fall in fasting glucose | **Neutral or loss** | **Lactic acidosis** and eGFR <30 |
| **Pioglitazone** | PPARγ with RXR-α | **Slow over weeks to months** | **Gain and fluid retention** | **CHF**, fractures in women, bladder cancer |

*Further reading:* [[Endo/Other/Study Material/Drugs/Metformin|Metformin]] · [[Endo/Other/Study Material/Drugs/Pioglitazone|Pioglitazone]] · [[Endo/Other/Study Material/Concepts/Oral Antihyperglycemic Drug Mechanisms|Oral Antihyperglycemic Drug Mechanisms]]

## 4. Blocking glucose absorption and renal reabsorption

*The last diabetes group works outside the beta cell and the liver, in the gut lumen and in the proximal tubule*

```mermaid
flowchart LR
    GUT["Gut lumen<br/>starch to monosaccharides"] --> AC["<b>Acarbose</b><br/>blocks α-glucosidase"]
    PT["Proximal tubule S1<br/>90% of filtered glucose"] --> SG["<b>SGLT2 inhibitors</b><br/>canagliflozin, dapagliflozin, empagliflozin"]
    AC --> R1["Delayed glucose absorption<br/>insulin-sparing"]
    SG --> R2["Glycosuria threshold<br/>~180 to ~90 mg/dL"]
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class AC,SG a
```

*Schematic · gut and kidney sites of action*

### Acarbose

*Why does blocking carbohydrate digestion in the gut lower glucose without changing insulin secretion*

- **Target and mechanism**
    - **Intestinal α-glucosidase inhibitor**, paired with **miglitol**
    - Inhibits brush-border α-glucosidase through its acarviosine active site containing cyclohexitol and amino sugar
    - Prevents cleavage of complex starches, oligosaccharides, and disaccharides into absorbable monosaccharides
- **Effects**
    - Delayed glucose entry reduces acute insulin demand, an **insulin-sparing** effect
- **Uses**
    - Lesser-used oral agent for postprandial glycemic control in type 2 DM
    - Oral and taken **before meals**
    - Stopped below eGFR 30 mL/min/1.73 m² (RLS p. 26 CKD chart)
- **Adverse effects and cautions**
    - Undigested carbohydrates pass distally and cause **flatulence, diarrhea, and abdominal pain** that limit compliance
    - May increase hypoglycemia risk with concurrent sulfonylureas
- **Exam trap**
    - A lesser-used mealtime agent whose GI fermentation side effects curb real-world use
- **Compare**
    - Acts entirely within the GI lumen and does not alter insulin secretion or tissue insulin sensitivity

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS pp. 26, 41, Lecture Slides pp. 26, 41, 43, Transcript Part 2 pp. 4–5

### Canagliflozin

*What outcome data and warning define this SGLT2 inhibitor*

- **Target and mechanism**
    - **SGLT2 inhibitor** recognized by the **`-gliflozin` suffix**
    - Blocks proximal tubular SGLT2, which handles 90% of filtered glucose reabsorption, and drops the glycosuria threshold from ~180 to ~90 mg/dL
    - Produces insulin-independent glucosuria and osmotic diuresis
- **Effects**
    - Lowers blood glucose, blood pressure, and body weight
    - **CANVAS Program** (n = 5,795 versus placebo n = 4,347)
        - Primary CV events **HR 0.86**
        - Heart failure hospitalization **HR 0.67**
        - Albuminuria progression **HR 0.73**
        - Renal composite **HR 0.60**, covering a 40% eGFR reduction, renal-replacement therapy, or renal death
- **Uses**
    - Type 2 DM management with proven cardiovascular, heart failure, and renal-protective outcomes
    - Lists cardiovascular events and kidney progression
    - Called a modest glucose lowerer with large heart failure and kidney benefit
    - Offered in type 2 with high cardiovascular risk and albuminuria
- **Adverse effects and cautions**
    - **Fournier's gangrene**, a rare necrotizing infection of the genitals and perineum, keyed as the most serious adverse effect
    - Genital fungal infections, UTIs, dehydration, **ketoacidosis** (euglycemic DKA), and increased risk of lower limb amputation reported with some SGLT2 inhibitors
    - Renally excreted, so reduce the dose and expect lost glucose-lowering efficacy in renal impairment
- **Exam trap**
    - **Poll answer Fournier's gangrene**
- **Compare**
    - The CANVAS forest plot (RLS p. 40) specifically adds **renal protection** alongside CV and heart failure benefit

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS pp. 37–38, 40, 47, Lecture Slides pp. 37–38, 40, 47, Transcript Part 2 pp. 3–4, 6 · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|E31]] RLS pp. 87–88, Transcript p. 17 · [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|E35]] Filled p. 8

### Dapagliflozin

*Which SGLT2 inhibitor is approved for heart failure even without diabetes*

- **Target and mechanism**
    - **SGLT2 inhibitor** recognized by the **`-gliflozin` suffix**
    - Blocks proximal tubular SGLT2, which handles 90% of filtered glucose reabsorption, and lowers the glycosuria threshold from **~180 to ~90 mg/dL**
    - Promotes insulin-independent urinary glucose excretion and osmotic diuresis
- **Effects**
    - Lowers blood glucose, blood pressure, and body weight
    - Cardiovascular morbidity and mortality benefits
- **Uses**
    - Type 2 DM management as an add-on to metformin
    - **FDA-approved for heart failure therapy even without diabetes mellitus** (RLS p. 40, Tran 2 p. 4)
    - Lists heart failure hospitalization, plus heart failure outcomes and kidney progression with or without diabetes
    - Called a modest glucose lowerer with large heart failure and kidney benefit
    - Offered in type 2 with high cardiovascular risk and albuminuria
    - Its filled handout also credits it with fewer major adverse cardiovascular events, which the indication table does not list
- **Adverse effects and cautions**
    - Shares class risks of polyuria, polydipsia, dehydration, genital fungal infections, UTIs, rare **Fournier's gangrene**, lower limb amputation reported with some agents, and **ketoacidosis** (euglycemic DKA)
    - Renally excreted, so reduce the dose and expect reduced glucose-lowering efficacy in renal impairment
- **Exam trap**
    - **The named SGLT2 inhibitor approved for non-diabetic heart failure** (RLS p. 40, Tran 2 p. 4)
- **Compare**
    - Shows the expansion of SGLT2 inhibitors beyond diabetes into cardiovascular and heart failure medicine

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS pp. 37–38, 40, Lecture Slides pp. 37–38, 40, Transcript Part 2 pp. 3–4 · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|E31]] RLS pp. 87–88, Transcript p. 17 · [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|E35]] Filled p. 8

### Empagliflozin

*Which SGLT2 inhibitor carries the survival data from EMPA-REG OUTCOME*

- **Target and mechanism**
    - **Sodium-glucose cotransporter 2 (SGLT2) inhibitor** in the diuretic class, recognized by the **`-gliflozin` suffix**
    - Inhibits SGLT2 in the proximal renal tubule (S1 segment), which handles 90% of filtered glucose reabsorption
    - Lowers the glycosuria threshold from ~180 mg/dL to ~90 mg/dL and produces an insulin-independent osmotic diuresis
- **Effects**
    - Lowers blood glucose, blood pressure, and body weight
    - **EMPA-REG OUTCOME**
        - CV death **HR 0.62**
        - All-cause death **HR 0.68**
        - Heart failure hospitalization **HR 0.65**
        - Primary CV **HR 0.86**
- **Uses**
    - Type 2 DM management as a popular add-on to metformin and FDA-approved to lower cardiovascular disease risk in diabetics
    - Renally excreted, so reduce the dose in renal impairment, and glucose-lowering efficacy declines as filtered glucose falls
    - Lists cardiovascular events, and cardiovascular death and heart failure hospitalization plus kidney progression with or without diabetes
    - Called a modest glucose lowerer with large heart failure and kidney benefit
    - Offered in type 2 with high cardiovascular risk and albuminuria
- **Adverse effects and cautions**
    - Polyuria, polydipsia, dehydration, urinary tract infections, and **genital fungal infections**
    - **FDA warning for Fournier's gangrene**, a rare necrotizing genital or perineal infection
    - Increased risk of **ketoacidosis**, even in type 2 DM, precipitated by dehydration, systemic infection, or insulin dose changes and characteristically **euglycemic DKA** on LS p. 38
    - Increased risk of lower limb amputation reported with some SGLT2 inhibitors
- **Exam trap**
    - EMPA-REG OUTCOME survival curves and the safety warnings for ketoacidosis and Fournier's gangrene
- **Compare**
    - **SGLT2 inhibitors promote diuresis and reduce heart failure hospitalization, whereas TZDs retain fluid and worsen CHF**

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS pp. 37–39, 44, Lecture Slides pp. 37–39, 44, Transcript Part 2 pp. 3–4, 6 · [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|E31]] RLS pp. 87–88, Transcript p. 17 · [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|E35]] Filled p. 8

| Drug | Site | Defining data | Signature caution |
|---|---|---|---|
| **Acarbose** | Gut α-glucosidase | Insulin-sparing delay in absorption | **Flatulence, diarrhea, abdominal pain** |
| **Canagliflozin** | Proximal tubule SGLT2 | CANVAS **HR 0.86** CV and **HR 0.60** renal | **Fournier's gangrene** |
| **Dapagliflozin** | Proximal tubule SGLT2 | **Heart failure approval without diabetes** | Class risks including euglycemic DKA |
| **Empagliflozin** | Proximal tubule SGLT2 | EMPA-REG CV death **HR 0.62** | Fournier's gangrene and euglycemic DKA |

*Further reading:* [[Endo/Other/Study Material/Drugs/Acarbose|Acarbose]] · [[Endo/Other/Study Material/Drugs/Canagliflozin|Canagliflozin]] · [[Endo/Other/Study Material/Drugs/Dapagliflozin|Dapagliflozin]] · [[Endo/Other/Study Material/Drugs/Empagliflozin|Empagliflozin]] · [[Endo/Other/Study Material/Concepts/Oral Antihyperglycemic Drug Mechanisms|Oral Antihyperglycemic Drug Mechanisms]]

## 5. A central dopaminergic agent

*One drug links the diabetes drugs to the pituitary, because the same D2 agonist treats prolactinoma and carries a controversial diabetes indication*

### Bromocriptine

*How can a dopamine agonist carry a large CV result with only a modest HbA1c effect*

- **Target and mechanism**
    - **Dopamine D2 receptor agonist**, in a rapid-release formulation (**CYCLOSET**) for DM2
    - Hypothesized to produce a brief morning surge that resets central and sympathetic circadian rhythms regulating insulin sensitivity and hepatic glucose production, and the exact mechanism is unclear and controversial
    - Also suppresses pituitary prolactin secretion in prolactinomas, a cross-lecture connection with cabergoline (LS p. 42)
- **Effects**
    - **55% decrease in 12-month composite MI, stroke, or CV death** (p < 0.05) despite only modest HbA1c lowering
- **Uses**
    - FDA-approved in 2011 as monotherapy or combination therapy for type 2 DM, one of the first agents approved under FDA cardiovascular outcome rules
    - Low-dose oral dosing **within 2 hr of waking on an empty stomach**, staying upright ~30 min
- **Adverse effects and cautions**
    - **Nausea, vomiting, and headache**
    - Inconvenient morning dosing requirement
- **Exam trap**
    - Named alongside SGLT2 inhibitors in a poll as a DM2 drug with reported CV morbidity and mortality reduction, while the **mechanism is controversial and clinical skepticism is stressed**
- **Compare**
    - Unique among antidiabetic drugs in showing a large reported CV reduction with only modest glucose or HbA1c lowering

*Sources* [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] RLS pp. 42, 44, Lecture Slides pp. 42–44, Transcript Part 2 pp. 5–6 · [[Endo/Lecture/E6 Medical Treatment of Pituitary Disorders - Detailed Notes|E6]] · [[Endo/Lecture/E9 Physiologist and Clinician Mini-Case Study Review - Detailed Notes|E9]]

*Further reading:* [[Endo/Other/Study Material/Drugs/Bromocriptine|Bromocriptine]] · [[Endo/Study Material/Drugs/Hormone Comparator|Hormone Comparator]]

## 6. Lowering or blocking cortisol

*Hypercortisolism has its own problem and its own drug logic, because the drugs either inhibit steroidogenic enzymes or block the glucocorticoid receptor*

```mermaid
flowchart TD
    CH["Cholesterol"] --> E17["17α-hydroxylase and C17–20 lyase"]
    CH --> E11["11β-hydroxylase"]
    E17 --> KE["<b>Ketoconazole</b><br/>lowers cortisol and androgens"]
    E11 --> ME["<b>Metyrapone</b><br/>↑ ACTH and 11-deoxycortisol"]
    E11 --> ET["<b>Etomidate</b><br/>rapid IV suppression"]
    GR["Glucocorticoid receptor"] --> MI["<b>Mifepristone</b><br/>competitive GR antagonist<br/>cortisol stays high"]
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class KE,ME,ET,MI a
```

*Schematic · enzyme and receptor targets in hypercortisolism*

### Ketoconazole

*Which steroidogenesis inhibitor is the medical option when surgery is delayed or has failed*

- **Target and mechanism**
    - **Steroidogenesis inhibitor** that inhibits **CYP17α hydroxylase and C17–20 lyase**
    - Lowers cortisol and androgen synthesis while initially preserving aldosterone
    - Higher doses inhibit additional steroidogenic enzymes
- **Effects**
    - Lowers cortisol over weeks
- **Uses**
    - Medical cortisol reduction in Cushing syndrome when surgery is delayed, inappropriate, or unsuccessful
- **Adverse effects and cautions**
    - **Slow onset over weeks**
    - **Hepatotoxicity**
    - **Gynecomastia or reduced libido** from antiandrogenic effects
- **Exam trap**
    - **Aldosterone is initially preserved** while cortisol and androgens fall
- **Compare**
    - Slower than metyrapone and etomidate

*Sources* [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes|E27]] RLS p. 22, Lecture Slides p. 22, transcript pp. 9–10

### Metyrapone

*What does inhibiting 11β-hydroxylase do to cortisol, ACTH, and the precursors*

- **Target and mechanism**
    - **Steroidogenesis inhibitor** that is a relatively selective inhibitor of **11β-hydroxylase**
    - Lowers cortisol and increases ACTH and 11-deoxycortisol
- **Effects**
    - Rapid cortisol reduction
- **Uses**
    - **Rapid cortisol reduction** and **HPA-axis function testing**
    - Called a pregnancy option
- **Adverse effects and cautions**
    - **Androgen shunting**
    - **Hypertension** from accumulation of mineralocorticoid-active precursors
- **Exam trap**
    - **ACTH and 11-deoxycortisol rise** when 11β-hydroxylase is blocked
- **Compare**
    - Relatively selective, in contrast with ketoconazole and higher-dose etomidate

*Sources* [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes|E27]] RLS pp. 23–24, Lecture Slides pp. 23–24, transcript p. 10

### Etomidate

*When is an IV anesthetic used to suppress cortisol*

- **Target and mechanism**
    - **Steroidogenesis inhibitor and IV anesthetic**
    - **Subhypnotic doses inhibit 11β-hydroxylase**
    - Higher doses also inhibit 17α-hydroxylase and cholesterol side-chain cleavage
- **Effects**
    - Rapid suppression of cortisol
- **Uses**
    - **Rapid IV suppression in severe emergency hypercortisolism**
- **Adverse effects and cautions**
    - **Off-label**, not a long-term solution, and may cause adrenal suppression
- **Exam trap**
    - Not a long-term solution
- **Compare**
    - The only IV agent in the group and the one reserved for emergencies

*Sources* [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes|E27]] RLS p. 25, Lecture Slides p. 25, transcript p. 10

### Mifepristone

*Why can cortisol stay high on a drug that treats hypercortisolism*

- **Target and mechanism**
    - **Glucocorticoid receptor antagonist**
    - Competitive GR antagonist that favors an inactive heat-shock-protein–receptor complex without lowering cortisol production
- **Effects**
    - Blocks cortisol action and does not lower cortisol production
- **Uses**
    - **Korlym** preparation is taught for Cushing-related hyperglycemia, especially with inoperable disease and diabetes
- **Adverse effects and cautions**
    - **Loss of negative feedback means cortisol can remain high**
    - **Exclude pregnancy** because of progesterone-receptor antagonism
- **Exam trap**
    - **Mifeprex is the pregnancy-termination preparation**
- **Compare**
    - The only receptor antagonist in the group, with the others acting on steroidogenic enzymes

*Sources* [[Endo/Lecture/E27 Corticosteroids Medical Treatment of Hypercortisolism - Detailed Notes|E27]] RLS p. 26, Lecture Slides p. 26, transcript pp. 10–11

| Drug | Target | Onset or setting | Signature caution |
|---|---|---|---|
| **Ketoconazole** | CYP17α hydroxylase and C17–20 lyase | Slow over weeks, when surgery fails or is delayed | **Hepatotoxicity** and antiandrogenic effects |
| **Metyrapone** | 11β-hydroxylase | Rapid, also HPA-axis testing | **Androgen shunting** and hypertension |
| **Etomidate** | 11β-hydroxylase at subhypnotic doses | **Rapid IV in emergencies** | Off-label and adrenal suppression |
| **Mifepristone** | Glucocorticoid receptor | Cushing-related hyperglycemia | **Cortisol stays high** and exclude pregnancy |

*Further reading:* [[Endo/Other/Study Material/Drugs/Ketoconazole|Ketoconazole]] · [[Endo/Other/Study Material/Drugs/Metyrapone|Metyrapone]] · [[Endo/Other/Study Material/Drugs/Etomidate|Etomidate]] · [[Endo/Other/Study Material/Drugs/Endo - Mifepristone|Endo - Mifepristone]] · [[Endo/Study Material/Drugs/Drug Comparator|Drug Comparator]]

## Drug-to-adverse-effect map

*Each signature caution points back to the section that explains the drug, so the map doubles as a final retrieval check*

| Adverse effect or caution | Drugs that carry it | Why |
|---|---|---|
| **Hypoglycemia** | Insulin, pramlintide with insulin, glyburide, and the incretin drugs, sitagliptin, metformin, acarbose, and pioglitazone when combined with sulfonylureas or insulin | Insulin and sulfonylureas act independent of glucose, and the other drugs add to their effect |
| **Weight gain** | Insulin, glyburide, pioglitazone | Raised insulin and fluid retention with adipose mass |
| **Heart failure and fluid retention** | Pioglitazone | PPARγ action, in contrast with SGLT2 inhibitors that reduce heart failure hospitalization |
| **Lactic acidosis** | Metformin | **Black Box Warning** with eGFR <30 as the cutoff |
| **Thyroid C-cell boxed warning and pancreatitis** | Exenatide, semaglutide, tirzepatide | Avoid in MTC or MEN2 and with a pancreatic history |
| **Fournier's gangrene and euglycemic DKA** | Canagliflozin, dapagliflozin, empagliflozin | SGLT2 class warnings |
| **GI intolerance** | Acarbose, pramlintide, metformin, incretin drugs, bromocriptine | Fermentation, delayed emptying, or class effect |
| **Hepatotoxicity** | Ketoconazole | Listed as a distinctive caution |
| **Adrenal suppression and pregnancy exclusion** | Etomidate and mifepristone | Off-label emergency use and progesterone-receptor antagonism |

## Retrieval prompts

- Which drug carries the Poll answer Fournier's gangrene and which carries heart failure approval without diabetes
- Name the one incretin peptide that is also an oral tablet and state its dosing rule
- Which hypercortisolism drug leaves cortisol high, and why
- Contrast pioglitazone with the SGLT2 inhibitors in heart failure
- Why is severe sulfonylurea overdose treated with octreotide

*Further reading:* [[Endo/Other/Study Material/Drugs/Endo Drug Index|Endo Drug Index]] · [[Endo/Study Material/Drugs/Drug Comparator|Drug Comparator]] · [[Endo/Study Material/Drugs/Hormone Comparator|Hormone Comparator]] · [[Endo/Other/Study Material/Topics/Endo - Pharmacology|Pharmacology Topic]]
