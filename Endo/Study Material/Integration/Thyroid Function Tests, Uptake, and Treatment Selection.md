---
title: Thyroid Function Tests, Uptake, and Treatment Selection
type: integration
system: Endo
domains:
  - physiology
  - pathology
  - diagnostics
  - pharmacology
lectures:
  - E10
  - E12
  - E15
  - E18
  - EX.6
  - EX.10
status: complete
cssclasses:
  - study-guide
---

# Thyroid Function Tests, Uptake, and Treatment Selection

> [!summary]
> Screen with **TSH** (the most sensitive test when the pituitary is intact) plus **free T<sub>4</sub>**; split thyrotoxicosis by **24-hour RAIU** (high = overproduction → thioamides/RAI/surgery; low = leakage or exogenous → **beta-blockers only, NO thioamides**), and match drug choice to onset speed, pregnancy trimester, and orbitopathy.

## Mental model

Every thyroid workup connects three layers:
1. **Axis level (TSH vs. free T<sub>4</sub>):** Opposite directions = primary thyroid disease; same direction = central (pituitary/hypothalamic) disease.
2. **Synthesis vs. leakage (RAIU):** High uptake means the gland is actively making hormone (Graves = diffuse; toxic MNG/adenoma = focal hot); low/absent uptake means preformed hormone is leaking out (thyroiditis) or coming from outside (exogenous).
3. **Drug step matches mechanism:** Thioamides block *new* synthesis (TPO) so they take **3–4 weeks** and **do nothing** in destructive thyroiditis; iodide blocks *release* in **1–7 days**; beta-blockers blunt adrenergic symptoms immediately in *every* hyperthyroid state.

![[Endo/Other/Media/Concept Diagrams/Thyroid Lab and Uptake Decision Tree.excalidraw.svg|800]]

*Editable source: [[Endo/Other/Media/Concept Diagrams/Thyroid Lab and Uptake Decision Tree.excalidraw.md|open in Excalidraw]].*

## Master synthesis

| Clinical pattern | TSH | Free T<sub>4</sub> / T<sub>3</sub> | 24h RAIU | Key marker / clue | First-line & mechanism-matched therapy |
|---|---|---|---|---|---|
| **Graves disease** | **↓** | **↑↑** | **High, diffuse** | TRAb/TSI (~90%), TPO (60–80%), proptosis | Beta-blocker + **methimazole** (PTU in 1st trimester) or **I-131 RAI** or surgery *(E15 notes RAI most common in US; E12 lists MMI first; prefer MMI over RAI in active orbitopathy; teprotumumab for orbitopathy)* |
| **Toxic MNG / toxic adenoma** | **↓** | **↑** | **High, focal** | Hot nodule(s) with suppressed surrounding tissue | Beta-blocker + definitive **RAI** or surgery (thioamides do not induce remission) |
| **Subacute / painless thyroiditis** | **↓** early | **↑** early | **Low / absent** | High **thyroglobulin**; tender + high ESR in De Quervain | **Beta-blocker** (plus NSAIDs/steroids for pain); **NO thioamides** (preformed hormone leak) |
| **Exogenous thyrotoxicosis** | **↓** | **↑** | **Absent** | **Low** serum thyroglobulin | Stop exogenous thyroid hormone / supplements; beta-blocker if symptomatic |
| **TSH-secreting pituitary adenoma** | **↑** or **↔** | **↑** | **High** | Pituitary MRI, elevated α-subunit | Pituitary-directed therapy (surgery / somatostatin analog) |
| **Primary hypothyroidism (Hashimoto)** | **↑** | **↓** | Low (not needed) | TPO Ab (>90%), heterogeneous US | **Levothyroxine (T<sub>4</sub>)** once daily empty stomach; monitor by **TSH**; start low/go slow in elderly or CAD |
| **Central hypothyroidism** | **↓** or **↔** | **↓** | Not indicated | Pituitary lesion; **TSH unreliable** | **Levothyroxine** monitored by **free T<sub>4</sub>** (rule out/replace cortisol first!) |
| **Thyroid nodule** | Check TSH first | — | Scan **only if TSH ↓** | Hot = autonomous (rarely malignant); cold = 5–10% cancer → US + FNA | FNA cytology guides surveillance vs. surgery; post-op **thyroglobulin** tracks recurrence (watch anti-Tg interference) |

## Why the pattern occurs

- **Why thioamides lag 3–4 weeks while iodide works in 1–7 days:** Thyroid follicles store weeks of preformed T<sub>4</sub>/T<sub>3</sub> in colloid. Methimazole and PTU inhibit **TPO** (iodination/coupling of *new* hormone) without blocking release of stored colloid. Potassium iodide inhibits organification (Wolff-Chaikoff) *and* colloid proteolysis, rapidly halting hormone release—until the gland escapes after 2–8 weeks.
- **Why serum thyroglobulin separates thyroiditis from exogenous hormone:** Both give low TSH, high free T<sub>4</sub>, and low/absent RAIU, but destructive thyroiditis spills endogenous colloid (**↑ thyroglobulin**), whereas exogenous T<sub>4</sub> suppresses the gland (**↓ thyroglobulin**).
- **Why estrogen/pregnancy raises total T<sub>4</sub> without hyperthyroidism:** Estrogen increases hepatic TBG, so total T<sub>4</sub> rises while **free T<sub>4</sub>** stays normal (euthyroid).

## What changes when...

- **Pregnancy:**
  - **1st trimester hyperthyroidism:** Use **PTU** (avoids methimazole embryopathy).
  - **2nd & 3rd trimesters:** Switch to **methimazole** (avoids PTU boxed-warning hepatotoxicity).
  - **Radioactive iodine (I-131):** Strictly **contraindicated** in pregnancy.
- **Thyroid storm:** Combine **thioamide (PTU preferred to also block D1)** + **iodide (given ≥1 hour *after* thioamide so iodine isn't used to synthesize more hormone)** + **high-dose propranolol** (blocks β-receptors + peripheral T<sub>4</sub>→T<sub>3</sub>) + **hydrocortisone** (blocks T<sub>4</sub>→T<sub>3</sub> + covers relative adrenal insufficiency).
- **Myxedema coma:** **IV T<sub>4</sub> load + IV corticosteroids**.
- **Asthma / severe bronchospasm in hyperthyroidism:** Substitute **diltiazem or verapamil** for beta-blockers.
- **Drug interactions with levothyroxine (E15):** Aluminum antacids ↓ absorption; carbamazepine ↑ metabolism; amiodarone ↓ T<sub>4</sub>→T<sub>3</sub> conversion; overreplacement causes subclinical hyperthyroidism → osteoporosis/fractures.
- **Drug & supplement effects in EX.10 (Q2, Q4, Q7):** **Lithium** impairs iodine uptake, organification, and thyroglobulin processing (hypothyroidism); **amiodarone** causes cellular toxicity and inflammatory thyroiditis; high-dose **biotin** interferes with streptavidin-biotin thyroid assays (discontinue and retest after 2–3 days).

## Common confusions and exceptions

- **Agranulocytosis** is the most serious adverse effect of *both* methimazole and PTU (warn patients to stop and check CBC for fever/sore throat).
- **RAI can worsen Graves orbitopathy** by spiking TRAb — use thioamides in active eye disease and counsel smoking cessation.
- **E15 vs. E12 Graves preference:** E15 notes RAI is the most common US treatment, while E12 lists methimazole first, then RAI, then surgery. Both are valid depending on pregnancy, orbitopathy, and patient preference.
- **Thyroid cancer exam scope (E0):** Fine molecular genetics details are not tested, but core types and spread patterns (papillary = lymphatic/Orphan Annie/psammoma; follicular = hematogenous; medullary = C cells/calcitonin/amyloid/RET; anaplastic = aggressive elderly) are high yield.

## Retrieval prompts

- A patient has suppressed TSH, high free T<sub>4</sub>, and absent 24-hour RAIU. Which single lab separates painless thyroiditis from factitious levothyroxine use?
- Why must potassium iodide be given *at least 1 hour after* a thioamide in thyroid storm?
- Why do you monitor levothyroxine with TSH in Hashimoto thyroiditis, but with free T<sub>4</sub> in hypopituitarism?

## Sources

- [[Endo/Lecture/E10 Physiology of the Thyroid Gland - Detailed Notes|E10]] — synthesis, transport, TBG, deiodinases
- [[Endo/Lecture/E12 Autoimmune Thyroid Disorders, Multinodular Goiter - Detailed Notes|E12]] — RAIU sorting, antibodies, Graves/Hashimoto/thyroiditis/MNG
- [[Endo/Lecture/E15 Treatment of Thyroid Disorders - Detailed Notes|E15]] — levothyroxine, MMI vs. PTU, iodide, RAI, thyroid storm, myxedema coma, drug interactions
- [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes|E18]] — nodule TSH→scan→FNA pathway, thyroglobulin follow-up
- [[Endo/Lecture/EX RXBricks/EX.6 All About the Thyroid - Detailed Notes|EX.6]] (review questions 1–10; Q11–Q17 unkeyed) & [[Endo/Lecture/EX RXBricks/EX.10 Unintended Effects of Medications and Supplements on Endocrine System Function and Laboratory Results - Detailed Notes|EX.10]] (review questions 2, 4, 7) — thyroid testing patterns & lithium/amiodarone/biotin effects
- Concepts: [[Endo/Other/Study Material/Concepts/Thyroid Function Test and Uptake Patterns|Thyroid Function Test and Uptake Patterns]], [[Endo/Other/Study Material/Concepts/Antithyroid Drugs and Thyroid Hormone Therapy|Antithyroid Drugs and Thyroid Hormone Therapy]], [[Endo/Other/Study Material/Concepts/Thyroid Hormone Synthesis and Its Interference|Thyroid Hormone Synthesis and Its Interference]], [[Endo/Other/Study Material/Concepts/Thyroid Nodule Work-up and Thyroid Cancer Staging|Thyroid Nodule Work-up and Thyroid Cancer Staging]]

- [[Endo/Lecture/E36 Quiz 2 - Detailed Notes#Question routes by topic|E36 Quiz 2 review]] · Q6, Q13, Q20–Q25 connect thyroid hormone synthesis with thyroid autoimmunity, histologic clues and replacement
