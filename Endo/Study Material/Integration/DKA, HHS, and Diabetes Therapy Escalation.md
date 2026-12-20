---
title: DKA, HHS, and Diabetes Therapy Escalation
type: integration
system: Endo
status: complete
exam_unit: Final
exam_priority: high
domains:
  - physiology
  - pathology
  - diagnostics
  - pharmacology
lectures:
  - E28
  - E29
  - E31
  - E32
  - E35
  - EX.11
cssclasses:
  - study-guide
---

# DKA, HHS, and Diabetes Therapy Escalation

> [!summary]
> Severe insulin deficiency paired with counter-regulatory hormone excess drives **osmotic diuresis** and **unrestrained ketogenesis (DKA)**, whereas residual endogenous insulin in type 2 diabetes suppresses ketosis while permitting extreme hyperosmolar dehydration (**HHS**). Treat DKA in strict sequence (**IV normal saline first → verify/replace K<sup>+</sup> → IV regular insulin → dextrose when glucose falls**), and select chronic T2DM agents by **cardiorenal and weight goals** (metformin, SGLT2 inhibitors, GLP-1/GIP agonists) while anticipating signature drug traps.

## Mental model

Diabetes management spans two complementary timelines:
1. **Acute hyperglycemic crises (DKA vs. HHS):** Hyperglycemia >~180 mg/dL exceeds proximal tubular reabsorption, causing glycosuria, osmotic diuresis, hypovolemia, and hyperosmolality. Only **absolute/near-absolute insulin absence** unleashes hormone-sensitive lipase and hepatic β-oxidation into **high-anion-gap ketoacidosis (DKA)**. Because insulin drives K<sup>+</sup> into cells (Na<sup>+</sup>/H<sup>+</sup> and Na<sup>+</sup>/K<sup>+</sup> exchange), total-body K<sup>+</sup> is always depleted even when admission serum K<sup>+</sup> looks normal or high.
2. **Chronic T2DM therapy escalation:** Move from **first-line lifestyle + statin + metformin** (E29) toward **goal-first organ protection** (E31): **SGLT2 inhibitors** for heart failure and CKD, **GLP-1/dual GIP-GLP-1 agonists** for ASCVD, obesity, and CKD, and basal/prandial insulin when oral/injectable agents fail or severe symptomatic hyperglycemia persists.

```mermaid
flowchart TD
    A{"Hyperglycemic Emergency<br/>(Polyuria, Dehydration)"} -->|"pH ≤7.3, ↓ HCO3,<br/>AG >12, ↑ ketones"| B["<b>DKA</b> (usually T1DM;<br/>or SGLT2i euglycemic DKA)"]
    A -->|"Glucose often >600,<br/>Posm >320, mild/absent ketones"| C["<b>HHS</b> (T2DM;<br/>residual insulin prevents ketosis)"]
    B --> D["<b>1. IV Normal Saline first</b><br/>(restore perfusion before insulin)"]
    C --> D
    D --> E{"<b>2. Check Serum K+</b>"}
    E -->|"Severely low (<3.3)"| F["Hold insulin & replace K+ first<br/>(avoid lethal arrhythmia)"]
    E -->|"Not severely low"| G["<b>3. IV Regular Insulin</b><br/>(≥1h after fluids; no pediatric bolus)<br/>+ K+/PO4 monitoring"]
    G --> H["<b>4. Add Dextrose</b> when glucose falls;<br/>bridge to SC basal-bolus once alert,<br/>pH >7.3, HCO3 >18, β-OHB <10 mg/dL"]
```

## Master synthesis

### 1. Diagnostic & Acute Crisis Comparison

| Feature | Type 1 DM | Type 2 DM | DKA | HHS |
|---|---|---|---|---|
| **Pathophysiology** | Autoimmune β-cell destruction (**HLA-DR3 / HLA-DR4**); stages 1–3; ~5–10% | Insulin resistance + progressive β-cell exhaustion; ~90% | Severe insulin lack + counter-regulatory surge (glucagon, cortisol, epi, GH) | Relative insulin resistance; **enough insulin suppresses lipolysis/ketogenesis** |
| **Lab signature** | Low C-peptide; islet autoantibodies | Early ↑ insulin/C-peptide; late decline | Hyperglycemia (or **near-normal on SGLT2i**), **↑ anion gap metabolic acidosis**, ↑ β-hydroxybutyrate/urine ketones | Extreme glucose (often >600–842 mg/dL) and **high osmolality** (>320–340 mOsm/kg); minimal/no ketosis |
| **Diagnosis cutoffs (DM)** | **FPG ≥126 mg/dL** (×2), **2h OGTT ≥200 mg/dL**, **HbA1c ≥6.5%**, or **random ≥200 + symptoms** | Same; urine dipstick misses glucose until >~240 mg/dL | Admission E35 example: glucose 415, Na 132 (correct for glucose!), K 4.2, **HCO<sub>3</sub> 9, AG 27, pH 7.2** | Larger fluid deficit than DKA; usually older (>65) over days |
| **Primary therapy** | Basal (**glargine/degludec**) + mealtime rapid analog (**lispro/aspart/glulisine**); **teplizumab** delays Stage 2→3 | Diet/exercise + **statin** + **metformin** / **SGLT2i** / **GLP-1 agonist** by comorbidities | **IV NS first** → K<sup>+</sup> check/replacement → **IV regular insulin** → SC transition | **Aggressive IV fluids first** (larger deficit) → IV regular insulin & K<sup>+</sup> → treat trigger (e.g., infection) |

### 2. Chronic Antidiabetic Pharmacotherapy & Step 1 Escalation

| Class (examples) | Mechanism & glycemic pattern | Weight / Hypoglycemia | Organ benefit & key clinical role | Signature adverse effect / trap |
|---|---|---|---|---|
| **Biguanides** ([[Endo/Other/Study Material/Drugs/Metformin\|metformin]]) | ↓ hepatic gluconeogenesis, ↑ peripheral sensitivity; fasting > postprandial | Neutral/loss; **no hypoglycemia alone** | **First-line oral T2DM** (E29); **↓ 39% MI (UKPDS)** | GI upset; **lactic acidosis** (Black Box — **contraindicated if eGFR <30**); treat severe acidosis with NaHCO<sub>3</sub>/HD |
| **SGLT2 inhibitors** ([[Endo/Other/Study Material/Drugs/Empagliflozin\|empagliflozin]], [[Endo/Other/Study Material/Drugs/Dapagliflozin\|dapagliflozin]], [[Endo/Other/Study Material/Drugs/Canagliflozin\|canagliflozin]]) | Block S1 PCT glucose reabsorption (lowers threshold ~180→90 mg/dL); insulin-independent | **Loss**; low hypoglycemia alone | **Proven ↓ HF & ↓ CKD progression** (dapagliflozin/empagliflozin approved in HF **without DM**) | Genital mycotic infections, UTI, **Fournier's gangrene**, **euglycemic DKA**, amputation risk (canagliflozin) |
| **GLP-1 / GIP agonists** ([[Endo/Other/Study Material/Drugs/Semaglutide\|semaglutide]], [[Endo/Other/Study Material/Drugs/Exenatide\|exenatide]], [[Endo/Other/Study Material/Drugs/Tirzepatide\|tirzepatide]]) | Glucose-dependent insulin ↑, ↓ glucagon, ↓ gastric emptying, ↑ hypothalamic satiety | **Substantial loss**; low hypoglycemia alone | **Proven ↓ MACE & kidney risk** (semaglutide ~11% weight loss; tirzepatide dual GLP-1/GIP + OSA) | GI nausea/vomiting, rare pancreatitis, **thyroid C-cell tumor boxed warning** (avoid in **MTC / MEN 2**) |
| **DPP-4 inhibitors** ([[Endo/Other/Study Material/Drugs/Sitagliptin\|sitagliptin]], linagliptin) | Inhibit DPP-4 breakdown of endogenous GLP-1/GIP; postprandial | **Weight neutral**; low hypoglycemia alone | Oral, well-tolerated alternative when weight loss not required | Nasopharyngitis/URI; **reduce dose in CKD** (except **linagliptin**) |
| **Sulfonylureas** ([[Endo/Other/Study Material/Drugs/Glyburide\|glyburide]], glipizide) | Block β-cell K<sub>ATP</sub> (SUR subunit) → depolarization → Ca<sup>2+</sup> influx → insulin | **Weight gain**; **high prolonged hypoglycemia** | Inexpensive insulin secretagogue; avoid in elderly/renal impairment | **Prolonged hypoglycemia** (rescue with **octreotide**); **propranolol masks tachycardia/tremor** |
| **Thiazolidinediones** ([[Endo/Other/Study Material/Drugs/Pioglitazone\|pioglitazone]]) | Nuclear **PPARγ** agonist → adipose/muscle insulin sensitivity | **Weight gain** (fat + fluid); no hypoglycemia alone | **Slow onset (weeks–months)**; useful in MASH | **Worsens/precipitates CHF**; fractures; bladder cancer (pioglitazone); CYP2C8 interactions (gemfibrozil/rifampin) |
| **Insulins & Amylin** ([[Endo/Other/Study Material/Drugs/Insulin\|insulin]], [[Endo/Other/Study Material/Drugs/Pramlintide\|pramlintide]]) | Receptor tyrosine kinase (**PI3K/Akt**) → GLUT4 translocation, anabolic uptake, ↓ glucagon | **Weight gain**; **high hypoglycemia** | **IV regular** (DKA/hyperkalemia); **lispro/aspart/glulisine** (meal, 5–15 min); **glargine/degludec** (peakless >24h) | Lipohypertrophy, hypokalemia in DKA; **IM/intranasal glucagon** for unconscious overdose |

## Why the pattern occurs

- **Why fluids MUST precede insulin in DKA:** Severe osmotic diuresis depletes intravascular volume and drives prerenal azotemia. Giving insulin before restoring volume shifts glucose and water back *into* cells, risking vascular collapse and worsening hypokalemia. Waiting ≥1 hour after IV normal saline (and avoiding an IV insulin bolus in children) stabilizes perfusion and prevents abrupt osmotic shifts/cerebral edema.
- **Why admission potassium looks normal despite massive K<sup>+</sup> depletion:** Acidemia and insulin lack shift K<sup>+</sup> *out* of cells while osmotic diuresis wastes K<sup>+</sup> in urine. Starting IV regular insulin immediately drives K<sup>+</sup> back intracellularly (via Na<sup>+</sup>/H<sup>+</sup> activation and Na<sup>+</sup>/K<sup>+</sup>-ATPase), precipitating fatal arrhythmias unless K<sup>+</sup> is checked and replaced.
- **Why SGLT2 inhibitors cause euglycemic DKA:** Continued proximal tubular glycosuria keeps plasma glucose artificially near normal (<250 mg/dL) even while reduced insulin doses and elevated glucagon drive full ketoacidosis.

## What changes when...

- **Patient has T2DM + established ASCVD or high CV risk:** Prioritize **GLP-1 receptor agonist** (semaglutide, liraglutide, dulaglutide) or **SGLT2 inhibitor** with proven CV benefit alongside **high-intensity statin** + aerobic exercise/weight loss.
- **Patient has T2DM + HFrEF/HFpEF or albuminuric CKD:** Prioritize an **SGLT2 inhibitor** (plus **ACEi/ARB** such as ramipril → switch to losartan if cough develops; **finerenone** also slows diabetic kidney progression per E31). Avoid **TZDs** (fluid retention worsens CHF) and stop **metformin** if eGFR <30.
- **Patient on a sulfonylurea develops confusion on a non-selective β-blocker (propranolol):** Neurogenic adrenergic warnings (**tachycardia, tremor**) are masked while neuroglycopenia proceeds; treat hypoglycemia and use **octreotide** if recurrent after dextrose in sulfonylurea overdose.
- **Subcutaneous insulin pump failure + vomiting:** Pumps infuse *only* rapid-acting insulin with zero basal depot; even brief interruption triggers rapid **DKA**.
- **Hypovolemic hyperglycemic crisis:** Use **IV regular insulin**, not subcutaneous insulin, because vasoconstriction delays depot absorption until fluids restore perfusion (flooding circulation later).
- **Stage 2 Type 1 DM (autoantibodies + dysglycemia before clinical onset):** **Teplizumab** (anti-CD3 mAb) delays progression to Stage 3 T1D (from age 8 per E31).

## Common confusions and exceptions

- **Metformin vs. goal-first escalation (E29 vs. E31):** E29 teaches metformin as universal first-line oral therapy; E31 clinician perspective replaces automatic metformin monotherapy with **comorbidity-driven first-line SGLT2i or GLP-1 agonist** in patients with HF, CKD, or ASCVD.
- **Endogenous vs. exogenous insulin hypoglycemia:** Both produce hypoglycemia and elevated insulin; **high C-peptide** (with negative sulfonylurea screen) = **insulinoma**, whereas **low C-peptide** = **exogenous insulin**.
- **Annual complication screening timing (E31):** Screen retina, kidney (urine albumin/Cr ratio — confirm 2 of 3 over 3–6 months), and feet **at diagnosis in T2DM**, vs. **starting 5 years after diagnosis in T1DM**.
- **Cross-system links:** See [[Renal/Renal Hub|Renal Hub]] for SGLT2 tubular physiology, diabetic nephropathy, and contrast with diabetes insipidus; see [[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] for statin, ACEi/ARB, and SGLT2i heart-failure protection.

## Retrieval prompts

- A 9-year-old presents with DKA (glucose 415, HCO<sub>3</sub> 9, AG 27, K<sup>+</sup> 4.2 mEq/L). What two errors occur if you start an IV regular insulin bolus immediately upon triage?
- Why can an SGLT2 inhibitor patient present with severe metabolic acidosis (AG 24) and blood glucose of 195 mg/dL?
- How does a clinician's initial drug selection differ for T2DM complicated by HFrEF versus T2DM complicated by prior stroke and BMI 36?

## Sources

- [[Endo/Lecture/E28 Physiology of the Endocrine Pancreas - Detailed Notes|E28]] — islet physiology, insulin signaling, effects of insulin deficiency, C-peptide, incretin effect
- [[Endo/Lecture/E29 Medical Treatment of Diabetes - Detailed Notes|E29]] — insulin preparations, oral/injectable classes, UKPDS, Fournier's gangrene, octreotide, lactic acidosis
- [[Endo/Lecture/E31 Diabetes from a Clinician's Perspective - Detailed Notes|E31]] — diagnostic criteria, monogenic/pancreatogenic DM, goal-first SGLT2i/GLP-1 selection, complication screening
- [[Endo/Lecture/E32 Interactive Case-Based Diabetes Review - Detailed Notes|E32]] — staged prediabetes → T2DM → HHS progression, ACEi cough → ARB switch
- [[Endo/Lecture/E35 General Management of Diabetes and Diabetic Ketoacidosis - Detailed Notes|E35]] — pediatric DKA step-by-step protocol and transition criteria
- [[Endo/Lecture/EX RXBricks/EX.11 Diabetes Mellitus Pathophysiology, Diagnosis, Management and Complications - Detailed Notes|EX.11]] (Q1–Q11) — HbA1c, HLA-DR3/DR4, DKA vs. HHS, β-blocker masking, drug matching
- Comparators & Concepts: [[Endo/Study Material/Conditions/Comparator/Diabetes Mellitus|Diabetes Mellitus]], [[Endo/Study Material/Drugs/Endo - Drug Comparator|Endo - Drug Comparator]], [[Endo/Other/Study Material/Concepts/Type 1 Versus Type 2 Diabetes Mellitus|Type 1 Versus Type 2 Diabetes Mellitus]], [[Endo/Other/Study Material/Concepts/Oral Antihyperglycemic Drug Mechanisms|Oral Antihyperglycemic Drug Mechanisms]]
