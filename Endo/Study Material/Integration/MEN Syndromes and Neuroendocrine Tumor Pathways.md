---
title: MEN Syndromes and Neuroendocrine Tumor Pathways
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
  - E17
  - E18
  - E25
  - EX.9
cssclasses:
  - study-guide
---

# MEN Syndromes and Neuroendocrine Tumor Pathways

> [!summary]
> Hereditary **MEN syndromes** split into tumor-suppressor loss (**MEN 1** *MEN1*/menin, **MEN 4** *CDKN1B*/p27, **HPT-JT** *CDC73*/parafibromin) versus **activating *RET* receptor tyrosine kinase mutations** (**MEN 2A** and **MEN 2B**). Whenever **medullary thyroid carcinoma (MTC)** or **MEN 2** appears, **offer germline *RET* testing** and **always exclude pheochromocytoma before thyroid surgery**—then treat pheochromocytoma with **α-blockade (phenoxybenzamine) BEFORE β-blockade** to prevent unopposed α-mediated hypertensive crisis.

## Mental model

Neuroendocrine and hereditary endocrine tumor questions resolve along two tracks:
1. **Germline genetics → syndrome clustering → prophylactic/surgical rule:**
   - **MEN 1 ("3 Ps"):** *MEN1* (11q13, menin tumor suppressor) → **Parathyroid** (~90%, multigland, *no* carcinoma), **Pancreatic NETs** (gastrinoma/ZES, insulinoma, VIPoma, glucagonoma), **Pituitary** (prolactinoma, GH adenoma).
   - **MEN 2A vs. MEN 2B (*RET* gain-of-function RTK, 10q11.2):** Both cause **MTC** (calcitonin, Congo red amyloid) and **pheochromocytoma** (metanephrines). **MEN 2A** adds **parathyroid hyperplasia** (20–30%, hypercalcemia/stones); **MEN 2B** spares the parathyroids (**normal Ca<sup>2+</sup>**) and adds **mucosal neuromas (lips/tongue)** + **marfanoid habitus** + early aggressive MTC.
2. **Secreted peptide/amine → syndrome fingerprint:** Functional pancreatic NETs, carcinoid tumors, paragangliomas, and neuroblastomas are diagnosed by pairing the clinical triad with their exact biochemical marker.

```mermaid
flowchart TD
    A{"Hereditary Endocrine /<br/>NET Presentation"} -->|"Parathyroid + Pituitary +<br/>Pancreatic NET (ulcers/hypoglycemia)"| B["<b>MEN 1</b> (MEN1 / menin, 11q13)<br/>or milder <b>MEN 4</b> (CDKN1B / p27)"]
    A -->|"MTC (↑ calcitonin, amyloid)<br/>± neck mass / diarrhea"| C["Germline <b>RET</b> testing (10q11.2)<br/><b>EXCLUDE PHEO FIRST</b> (metanephrines!)"]
    C -->|"Pheo + ↑ Ca2+ (parathyroid)"| D["<b>MEN 2A</b> (Sipple · codon 634)<br/>Prophylactic thyroidectomy"]
    C -->|"Pheo + mucosal neuromas +<br/>marfanoid + normal Ca2+"| E["<b>MEN 2B</b> (exon 16)<br/>Early aggressive MTC"]
    C -->|"Pheochromocytoma confirmed"| F["<b>α-blockade FIRST (phenoxybenzamine)</b><br/>then β-blocker (propranolol) → Surgery"]
    A -->|"Parathyroid carcinoma (10–15%)<br/>+ jaw fibro-osseous lesion"| G["<b>HPT-JT</b> (CDC73 / parafibromin)"]
    A -->|"GI/Bronchial flushing, wheezing,<br/>diarrhea, right heart murmur"| H["<b>Carcinoid</b> (serotonin → ↑ 5-HIAA)"]
```

## Master synthesis

### 1. Hereditary Endocrine & Parathyroid/Adrenal Tumor Syndromes (All Autosomal Dominant)

| Syndrome | Gene, locus & mechanism | Endocrine tumors & penetrance | Key clinical / surgical rule |
|---|---|---|---|
| **MEN 1 (Wermer)** | ***MEN1* (menin)**, 11q13 — **tumor suppressor loss** | **Parathyroid (~90%, multigland)**, **Pancreatic NETs** (gastrinoma > insulinoma), **Anterior pituitary** (PRL, GH); angiofibromas, collagenomas, meningiomas | Hyperparathyroidism without parathyroid carcinoma; screen Ca<sup>2+</sup> from childhood |
| **MEN 2A (Sipple)** | ***RET* (c-RET)**, 10q11.2 (exons 10–11, **codon 634** in ~85%) — **gain-of-function RTK** | **MTC** (C-cell hyperplasia → carcinoma), **Pheochromocytoma** (often bilateral), **Parathyroid hyperplasia (20–30%)** | Genotype–phenotype correlation guides **prophylactic thyroidectomy**; exclude pheo before neck surgery |
| **MEN 2B** | ***RET***, 10q11.2 (**exon 16**) — **gain-of-function RTK** | **Early aggressive MTC**, **Pheochromocytoma**, **mucosal neuromas (lips/tongue, 100%)**, **marfanoid habitus**; **normal Ca<sup>2+</sup>** | **No parathyroid involvement**; mucosal neuromas often appear early before pheo |
| **MEN 4** | ***CDKN1B* (p27)**, 12p13 — **tumor suppressor loss** (G1/S block lost) | Parathyroid (~75%, usually **single adenoma**, no carcinoma), pituitary, pancreas | Mimics MEN 1 clinically but **later and milder** |
| **HPT-JT** | ***CDC73* (parafibromin)**, chr 1 — **tumor suppressor loss** | **Parathyroid adenoma (85–90%) & carcinoma (10–15%)**, **jaw fibro-osseous lesions**, renal & uterine tumors | Suspect in parathyroid carcinoma (70–100% of sporadic parathyroid carcinomas also carry *CDC73* mutations) |
| **VHL / NF1 / Familial PGL** | ***VHL*** (3p, ↑ HIF-1α), ***NF1*** (17q), ***SDHD/C/B*** | **Pheochromocytoma** (VHL + retinal/CNS hemangioblastoma + RCC + PNET; NF1 + café-au-lait + neurofibromas + Lisch nodules) & extra-adrenal **paraganglioma** (*SDHx*) | 30–40% of pheo/paraganglioma are hereditary; lifelong biochemical & genetic follow-up |

### 2. Functional Neuroendocrine & Catecholamine Tumors

| Tumor | Cell / Hormone | Hallmark clinical & lab fingerprint | Key discriminator / trap |
|---|---|---|---|
| **Medullary thyroid carcinoma (MTC)** | Parafollicular **C cells** → **calcitonin** (+ CEA) | Firm thyroid nodule, cervical nodes, **amyloid stroma (Congo red)**, ↓/↔ Ca<sup>2+</sup>, secretory diarrhea if large | **Radioiodine (I-131) & thyroglobulin are useless** (not follicular cells); test germline *RET* in **100% of patients** (~25% hereditary) |
| **Pheochromocytoma / Paraganglioma** | Adrenal medulla / **sympathetic chain chromaffin** → **epinephrine, norepinephrine** | Paroxysmal **headache, palpitations, diaphoresis, hypertension**; **Zellballen** nests; ↑ **plasma free / 24h urinary metanephrines** | Malignant only if **metastatic** (not histology); **α-blocker before β-blocker** |
| **Neuroblastoma** | Pediatric neural crest (adrenal/sympathetic) → **VMA & HVA** | Child <5 y, **midline-crossing abdominal mass**, **raccoon eyes**, opsoclonus-myoclonus, small round blue cells (**Homer-Wright pseudorosettes**) | **N-myc (*MYCN*) amplification** = unfavorable; stage 4S can regress spontaneously (unlike Wilms tumor, which does not cross midline) |
| **Insulinoma** | Islet **β-cells** → **insulin + C-peptide** | Fasting hypoglycemia (**Whipple triad**), resolves with eating; **↑ insulin + ↑ C-peptide + negative sulfonylurea screen** | Contrast with **exogenous insulin** (**↑ insulin + ↓ C-peptide**) and sulfonylurea overdose (**↑ C-peptide + positive SU screen**) |
| **Gastrinoma** | Pancreas / duodenum → **gastrin** | Refractory peptic ulcers (**Zollinger-Ellison syndrome**), diarrhea | Most common functional PNET in **MEN 1** |
| **Glucagonoma** | Islet **α-cells** → **glucagon** | **Necrolytic migratory erythema** (painful erythematous rash with central clearing on lower abdomen/thighs), new DM, weight loss | Distinguishing skin lesion |
| **VIPoma (Verner-Morrison)** | Pancreatic non-β cells → **VIP** | **WDHA syndrome**: profuse **W**atery **D**iarrhea, **H**ypokalemia, metabolic acidosis (↓ HCO<sub>3</sub>), **A**chlorhydria | Differentiated from carcinoid (flushing/wheezing/5-HIAA) |
| **Somatostatinoma** | Islet **δ-cells** → **somatostatin** | **Diabetes**, **steatorrhea**, **gallstones** (cholelithiasis) | Inhibits insulin, pancreatic enzymes, and CCK/gallbladder contraction |
| **Carcinoid tumor/syndrome** | GI (ileum/appendix) or bronchial neuroendocrine → **serotonin (5-HT)** | **Flushing, watery diarrhea, wheezing/bronchospasm**, **right-sided heart valve disease (tricuspid murmur)**; ↑ **24h urinary 5-HIAA** | Requires liver metastases (or bronchial primary) so serotonin bypasses hepatic first-pass inactivation; spares left heart unless lung/PFO |

## Why the pattern occurs

- **Why α-blockade MUST precede β-blockade in pheochromocytoma:** Blocking β<sub>2</sub>-mediated peripheral vasodilation while α<sub>1</sub> receptors remain unblocked leaves circulating catecholamines (especially norepinephrine) driving unopposed α<sub>1</sub> vasoconstriction → sudden severe **hypertensive crisis** and pulmonary edema. Start **phenoxybenzamine** (irreversible α-blocker) first, then add **propranolol** for tachycardia/arrhythmias.
- **Why MTC requires pheochromocytoma exclusion *before* thyroidectomy:** Undiagnosed MEN 2 pheochromocytoma releases massive catecholamines under anesthesia induction or surgical manipulation, causing fatal intraoperative hypertensive crisis.
- **Why C-peptide splits hypoglycemia causes:** Proinsulin cleaves into equimolar **insulin + C-peptide**. Exogenous pharmaceutical insulin lacks C-peptide (**↓ C-peptide**), whereas insulinoma and sulfonylureas stimulate endogenous β-cell secretion (**↑ C-peptide**).

## What changes when...

- **Thyroid cancer follow-up by cell of origin (E18):**
  - **Follicular-derived** (papillary/follicular): keep TSH suppressed, follow **thyroglobulin** (check anti-Tg antibodies), image/ablate with **I-123 / I-131** (except dedifferentiated **anaplastic** or many oncocytic tumors that lose NIS uptake; *BRAF* V600E anaplastic responds to **dabrafenib + trametinib**).
  - **C-cell derived (MTC):** follow **calcitonin and CEA** (not thyroglobulin); **I-131 does not work**; offer germline *RET* testing.
- **MEN 2 genotype–phenotype correlation (E17/E18):** Specific *RET* codon mutations (e.g., codon 634 in MEN 2A vs. exon 16 M918T in MEN 2B) predict MTC aggressiveness and guide timing of **prophylactic total thyroidectomy** in asymptomatic carrier relatives (whereas MEN 1, MEN 4, and HPT-JT lack reliable genotype–phenotype correlation).
- **Carcinoid syndrome heart valves:** Serotonin released from GI carcinoids reaches the liver via portal blood and is inactivated by hepatic MAO; once **liver metastases** (or primary bronchial tumors) dump serotonin into systemic venous return, it fibroses **right-sided valves (tricuspid regurgitation / pulmonic stenosis)** before lung MAO clears it from blood reaching the left heart.

## Common confusions and exceptions

- **MEN 2B has normal calcium:** Unlike MEN 1 (~90%) and MEN 2A (20–30%), **MEN 2B does NOT involve the parathyroids**.
- **Parathyroid carcinoma diagnosis (E17):** Pleomorphism, mitoses, and fibrous bands occur in benign adenomas; carcinoma requires **unequivocal vascular, lymphatic, perineural, or adjacent-structure invasion or metastasis**—and raises suspicion for **HPT-JT (*CDC73*)**, *not* MEN 1/2A/4.
- **EX.9 Q13 erratum note:** One explanation line in EX.9 Q13 mislabels high insulin + low C-peptide as "endogenous"; the keyed answer and pathophysiology correctly identify **low C-peptide = exogenous insulin**.
- **Cross-system links:** See [[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] for hypertensive crisis management, α/β-receptor pharmacology, and carcinoid right-sided valvular lesions.

## Retrieval prompts

- A 28-year-old with a thyroid nodule, marfanoid habitus, and tongue neuromas has elevated calcitonin and elevated plasma free metanephrines. What syndrome and mutation explain these findings, why is serum calcium normal, and what three steps must happen before thyroid surgery?
- Compare the fasting lab panel (glucose, insulin, C-peptide, sulfonylurea screen) for insulinoma versus surreptitious insulin injection versus glyburide misuse.
- Why does a benign-appearing midgut carcinoid rarely cause flushing or a tricuspid systolic murmur until liver metastases develop?

## Sources

- [[Endo/Lecture/E17 Parathyroid Pathology and MEN 1 Syndrome - Detailed Notes|E17]] — MEN 1, MEN 2A, MEN 4, HPT-JT, parathyroid carcinoma invasion rule
- [[Endo/Lecture/E18 Thyroid Neoplasms - Histopath Molecular Genetics - Detailed Notes|E18]] — MTC cell of origin, calcitonin/CEA vs. Tg, mandatory *RET* testing & pheo screen, thyroid cancer contrasts
- [[Endo/Lecture/E25 Adrenal Pathology - Detailed Notes|E25]] — pheochromocytoma, α-before-β blockade, VHL/NF1/SDHx, neuroblastoma vs. ACC
- [[Endo/Lecture/EX RXBricks/EX.9 Multiple Endocrine Neoplasia Syndromes and Neuroendocrine Tumors - Detailed Notes|EX.9]] (Q1–Q14) — MEN 1/2A/2B, carcinoid, paraganglioma, insulinoma/glucagonoma/VIPoma/gastrinoma/somatostatinoma, neuroblastoma
- Comparators & Concepts: [[Endo/Study Material/Conditions/Comparator/MEN Syndromes and Neuroendocrine Tumors|MEN Syndromes and Neuroendocrine Tumors]], [[Endo/Other/Study Material/Concepts/MEN Syndromes and Neuroendocrine Tumors Compared|MEN Syndromes and Neuroendocrine Tumors Compared]], [[Endo/Other/Study Material/Concepts/Parathyroid Tumors and Familial Hyperparathyroidism|Parathyroid Tumors and Familial Hyperparathyroidism]]
