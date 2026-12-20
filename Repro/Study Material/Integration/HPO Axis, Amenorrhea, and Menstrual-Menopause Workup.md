---
title: HPO Axis, Amenorrhea, and Menstrual-Menopause Workup
type: integration
system: Repro
status: complete
exam_unit: Final
exam_priority: high
domains:
  - physiology
  - pathology
  - diagnostics
  - pharmacology
lectures:
  - R1
  - R3
  - R4
  - R13
  - R19
  - R20
  - R25
  - R30
cssclasses:
  - study-guide
---

# HPO Axis, Amenorrhea, and Menstrual-Menopause Workup

> [!summary]
> Ovarian cycling depends on **two-cell/two-gonadotropin steroidogenesis** (**LH** on theca → androgens; **FSH** on granulosa → aromatase → estradiol) driven by **pulsatile GnRH**. Evaluate **amenorrhea** (or oligomenorrhea) in strict sequence: **exclude pregnancy (β-hCG) → screen TSH & prolactin → progestin withdrawal challenge → FSH/LH** (separating **hypergonadotropic ovarian failure [POI/menopause, FSH >30]** from **hypogonadotropic hypothalamic/pituitary suppression**, **PCOS/PMOS**, and **outflow Asherman/Müllerian obstruction**), and pair estrogen-progestin pharmacotherapy to symptoms, VTE risk, and endometrial protection.

## Mental model

All menstrual-axis questions trace back to three checkpoints:
1. **Two-cell, two-gonadotropin steroidogenesis & midcycle switch:** LH stimulates **theca** cholesterol → androgens (**17α-hydroxylase / 17,20-desmolase**); FSH drives **granulosa aromatase** to convert androgens into **17β-estradiol** and secretes **inhibin B** (selectively suppressing FSH). Sustained high estradiol triggers the **LH surge → ovulation**, followed by luteal **progesterone** (secretory endometrium). Falling luteal progesterone + estradiol triggers menses.
2. **GnRH pulsatility governs gonadotropin release:** **Pulsatile GnRH** stimulates FSH/LH; **continuous GnRH agonists** ([[Repro/Other/Study Material/Drugs/Leuprolide|leuprolide]], [[Repro/Other/Study Material/Drugs/Goserelin|goserelin]]) cause an initial flare followed by receptor desensitization and suppression.
3. **Systematic amenorrhea localization (from the compartment outward):** First exclude **pregnancy**; next screen **TSH** (low T<sub>4</sub> raises TRH → raises prolactin → suppresses GnRH) and **prolactin** (>30 suppresses GnRH); then test endogenous estrogen + outflow patency with a **progestin challenge** before measuring **FSH/LH**.

```mermaid
flowchart TD
    A["Amenorrhea / Oligomenorrhea<br/>(exclude pregnancy β-hCG first)"] --> B["Check TSH & Prolactin"]
    B -->|"High TSH"| C["Primary Hypothyroidism<br/>(↑ TRH → ↑ PRL → ↓ GnRH)"]
    B -->|"High PRL (>30 ng/mL)"| D["Prolactinoma / D2 Blocker<br/>(Galactorrhea, headache, visual loss)<br/>Treat: Bromocriptine / Cabergoline"]
    B -->|"TSH & PRL Normal"| E["Progestin Withdrawal Challenge"]
    E -->|"Withdrawal Bleed (+)"| F["Anovulation (Estradiol present)<br/><b>PCOS/PMOS</b> (↑ androgens, insulin resist.)<br/>Protect endometrium; <b>Clomiphene</b> for fertility"]
    E -->|"No Bleed (-)"| G["Check FSH, LH, Estradiol"]
    G -->|"High FSH (>30) + Low E2"| H["<b>Ovarian Failure (Hypergonadotropic)</b><br/><b>POI (<40y)</b>: karyotype (Turner), FMR1<br/><b>Menopause</b>: clinical dx; ↑↑ FSH"]
    G -->|"Low/Normal FSH + Low E2"| I["<b>Hypothalamic / Pituitary</b><br/>Anorexia/exercise/stress (FHA), Kallmann,<br/><b>Sheehan</b> (postpartum PPH, no lactation)"]
    G -->|"Normal FSH + Normal E2<br/>+ No Bleed after E+P"| J["<b>Outflow / Endometrial Defect</b><br/><b>Asherman</b> (post-curettage, multiple HSG defects)<br/>Imperforate hymen / Transverse septum / MRKH"]
```

## Master synthesis

### 1. Amenorrhea, Menstrual Disorders, and Menopause Patterns

| Disorder | FSH / LH & Estradiol | Key discriminator / mechanism | Management as taught |
|---|---|---|---|
| **Functional hypothalamic amenorrhea (FHA)** | **↓** LH, **↓/↔** FSH, **↓** E<sub>2</sub> | Anorexia, excessive exercise, stress (**↓ leptin, ↑ cortisol**) suppress pulsatile GnRH; prepubertal-like state; diagnosis of exclusion | Restore energy balance (CBT, diet, reduce exercise) + **E+P replacement** to protect bone |
| **Prolactinoma / Hyperprolactinemia** | **↓** LH/FSH, **↓** E<sub>2</sub>, **↑ PRL (>30)** | Suppresses GnRH; 5 symptoms: **galactorrhea, amenorrhea, infertility, headache, visual field loss**; rule out antipsychotics/hypothyroidism | **Dopamine agonist** (bromocriptine/cabergoline); surgery only if medical therapy fails |
| **PCOS / PMOS** | **↔/↑** LH:FSH, **↔** E<sub>2</sub> (unopposed) | ≥2 of 3: androgen excess, ovulatory dysfunction, polycystic ovaries; **insulin resistance in ≥75%**; unopposed E<sub>2</sub> → **endometrial hyperplasia/cancer risk** | Weight loss/[[Endo/Other/Study Material/Drugs/Metformin\|metformin]], OCPs or cyclic progestin (protect endometrium), **[[Repro/Other/Study Material/Drugs/Clomiphene\|clomiphene]]** first-line for ovulation induction |
| **Primary ovarian insufficiency (POI)** | **↑↑ FSH (>30)**, **↓** E<sub>2</sub> | Ovarian failure **<40 years**; screen **karyotype (Turner mosaic)** and **FMR1 premutation (55–200 CGG)**; autoimmune | Hormone replacement + counseling |
| **Menopause** | **↑↑ FSH**, **↓ E<sub>2</sub>** (adipose **estrone** dominates) | Oocytes lost by **atresia (not ovulation)**; **clinical diagnosis** (day 3 FSH >10 heralds decline); ↑ osteoclastic bone loss + GSM | **MHT only for intolerable vasomotor/GSM symptoms** (**timing hypothesis**); **[[Repro/Other/Study Material/Drugs/Paroxetine\|paroxetine]]** (FDA-approved nonhormonal) or [[Repro/Other/Study Material/Drugs/Veozah\|veozah]] (NK3 antagonist); local estrogen for GSM |
| **Sheehan syndrome** | **↓** FSH/LH, **↓** E<sub>2</sub>, **↓ PRL** | Postpartum hemorrhage → ischemic pituitary necrosis; ask **whether patient could breastfeed** | Pituitary hormone replacement |
| **Asherman syndrome** | **↔** FSH/LH, **↔** E<sub>2</sub> | Intrauterine adhesions post-curettage (66% miscarriage, 21% postpartum); **fails E+P withdrawal**; **multiple HSG filling defects** (vs. single defect = polyp/fibroid) | Hysteroscopic lysis of adhesions + IUD + high-dose estrogen |
| **Primary vs. secondary dysmenorrhea** | Normal ovulatory cycles | Primary = excess **prostaglandins**; Secondary = **endometriosis, fibroids, PID, cysts, IUD** | Primary: NSAIDs (ibuprofen/naproxen) or OCPs; Secondary: treat underlying cause |

### 2. Sex Hormone & Contraceptive Pharmacology

| Agent / Class | Mechanism & key site | Clinical use | Key safety rule / trap |
|---|---|---|---|
| **Combined estrogen–progestin (OCPs)** ([[Repro/Other/Study Material/Drugs/Ethinyl Estradiol\|ethinyl estradiol]] + [[Repro/Other/Study Material/Drugs/Norgestrel\|norgestrel]]/[[Repro/Other/Study Material/Drugs/Norethindrone\|norethindrone]]/[[Repro/Other/Study Material/Drugs/Drospirenone\|drospirenone]]) | Suppresses GnRH/FSH/LH surge (prevents ovulation), thickens cervical mucus, thins endometrium; ↑ SHBG (improves acne) | Contraception, dysmenorrhea, endometriosis, PCOS endometrial protection | **17-ethinyl group gives oral activity & ↑ VTE risk** (avoid in migraine w/ aura, smokers >35, VTE, HTN; **depression history is NOT a contraindication**); progestin-only (POP, implant, LNG-IUD) if estrogen contraindicated |
| **Progestin-only & emergency contraception** ([[Repro/Other/Study Material/Drugs/Levonorgestrel\|levonorgestrel]], [[Repro/Other/Study Material/Drugs/Medroxyprogesterone Acetate\|DMPA]], [[Repro/Other/Study Material/Drugs/Ulipristal Acetate\|ulipristal]], copper IUD) | Thickens mucus / blocks LH surge (ulipristal = selective PR modulator); copper IUD impairs sperm/implantation | Safe when estrogen contraindicated; emergency contraception | DMPA causes weight gain, irregular bleeding, **bone density loss after >2 years** |
| **[[Repro/Other/Study Material/Drugs/Clomiphene\|Clomiphene]]** | SERM blocking hypothalamic ER negative feedback → ↑ GnRH/FSH/LH | **First-line ovulation induction in PCOS** | Multiple gestations, hot flashes, visual changes |
| **[[Repro/Other/Study Material/Drugs/Repro - Mifepristone\|Mifepristone]] + [[Repro/Other/Study Material/Drugs/Misoprostol\|misoprostol]]** | Competitive PR antagonist (decidual breakdown) + PGE<sub>1</sub> analog (uterine contraction/cervical ripening) | Medical pregnancy termination | High-dose mifepristone also antagonizes glucocorticoid receptors |
| **[[Repro/Other/Study Material/Drugs/Danazol\|Danazol]]** | 17-alkylated androgen suppressing midcycle LH/FSH & C1-INH modulation | Endometriosis, hereditary angioedema | Masculinization (irreversible voice deepening), hepatotoxicity/hepatic adenomas |
| **[[Repro/Other/Study Material/Drugs/Menopausal Hormone Therapy\|MHT]] & osteoporosis drugs** ([[Repro/Other/Study Material/Drugs/Conjugated Estrogens\|conjugated estrogens]], [[Repro/Other/Study Material/Drugs/Estradiol\|estradiol]], [[Repro/Other/Study Material/Drugs/Bisphosphonates\|bisphosphonates]], [[Repro/Other/Study Material/Drugs/Denosumab\|denosumab]], [[Repro/Other/Study Material/Drugs/Raloxifene\|raloxifene]]) | Estrogen + **mandatory progestin if uterus intact**; bisphosphonates (osteoclast apoptosis) / denosumab (RANKL Ab) | Intolerable hot flashes/GSM; postmenopausal osteoporosis | **Unopposed estrogen → endometrial hyperplasia/carcinoma**; MHT does **not** prevent CVD or dementia (increased risk if started late) |

## Why the pattern occurs

- **Why hypothyroidism causes amenorrhea and galactorrhea:** Low T<sub>3</sub>/T<sub>4</sub> removes negative feedback on the hypothalamus, raising **TRH**. TRH stimulates pituitary lactotrophs alongside thyrotrophs, elevating **prolactin**, which directly inhibits pulsatile GnRH secretion.
- **Why OCPs do NOT delay menopause:** Ovarian primordial follicles are lost continuously throughout reproductive life via **atresia**, independent of ovulation; suppressing ovulation with combined OCPs does not preserve the ovarian pool.
- **Why unopposed estrogen in PCOS, obesity, or estrogen-only MHT causes bleeding and cancer:** Without luteal or exogenous **progesterone** to induce secretory differentiation and regulated shedding, continuous estrogen drives sustained endometrial proliferation → hyperplasia with atypia → Type I endometrioid carcinoma.

## What changes when...

- **Primary amenorrhea with cyclic pelvic pain and urinary retention:** Look for **outflow obstruction** (**imperforate hymen** with bluish bulging membrane and hematocolpos vs. **transverse vaginal septum** with normal hymen and no Valsalva bulge).
- **Postmenopause vs. perimenopause estrogen source:** Before menopause, ovarian granulosa cells produce **estradiol**; after menopause, peripheral adipose **aromatase** converts adrenal/ovarian **androstenedione into estrone**.
- **Osteoporosis prophylaxis/treatment choices:** **Bisphosphonates** (avoid in renal insufficiency or esophageal disease) or **denosumab** (RANKL monoclonal antibody) or **raloxifene** (bone agonist, breast/uterus antagonist; carries VTE risk).

## Common confusions and exceptions

- **Amenorrhea definitions differ slightly across lectures:** R3 defines primary amenorrhea as no cycle by age 16 and secondary as ≥3 months stopped; R19 defines primary as no menses by age 15 (normal secondary sex characteristics) or 13 (no puberty) and secondary as ≥6 months or ≥3 cycles missed.
- **Asherman vs. Sheehan after postpartum/pregnancy events:** Both present with secondary amenorrhea; **Asherman** follows curettage (normal hormones, fails E+P challenge, multiple HSG defects), whereas **Sheehan** follows severe **postpartum hemorrhage** with **inability to lactate** (panhypopituitarism).
- **Cross-system link:** See [[Endo/Endo Hub|Endo Hub]] (`E4`, `E5`, `E8`, `E10`, `E19`, `E34`) for pituitary prolactinoma management, thyroid axis regulation, and metabolic bone pharmacology.

## Retrieval prompts

- A 24-year-old athlete has 8 months of amenorrhea, negative β-hCG, normal TSH/prolactin, no bleed after medroxyprogesterone, and low FSH/LH/estradiol. What is the mechanism, diagnosis of exclusion, and two-part treatment?
- Why does a patient with PCOS who receives chronic estrogen-only therapy (or no progestin) face increased endometrial cancer risk, and how does clomiphene restore ovulation?
- How do you separate Asherman syndrome from Sheehan syndrome using history and the estrogen-progestin withdrawal test?

## Sources

- [[Repro/Lecture/R1 Female Physiology - Detailed Notes|R1]] · [[Repro/Lecture/R3 Physiology of the Menstrual Cycle - Detailed Notes|R3]] · [[Repro/Lecture/R4 Menopause - Detailed Notes|R4]] · [[Repro/Lecture/R13 Puberty and Transgender Health - Detailed Notes|R13]] · [[Repro/Lecture/R19 Clinical Gyn Primary and Secondary Amenorrhea - Detailed Notes|R19]] · [[Repro/Lecture/R20 Sex Hormones Pharm - Detailed Notes|R20]] · [[Repro/Lecture/R25 Sex Hormones Pharmacology III - Detailed Notes|R25]] · [[Repro/Lecture/R30 Mystery Illness - Detailed Notes|R30]]
- Comparators & Concepts: [[Repro/Study Material/Conditions/Comparator/Menstrual and Endocrine Disorders|Menstrual and Endocrine Disorders]], [[Repro/Study Material/Drugs/Repro - Drug Comparator|Repro - Drug Comparator]], [[Repro/Study Material/Drugs/Repro - Hormone Comparator|Repro - Hormone Comparator]], [[Repro/Other/Study Material/Concepts/Amenorrhea Algorithm Progestin Challenge and FSH|Amenorrhea Algorithm Progestin Challenge and FSH]], [[Repro/Other/Study Material/Concepts/HPG Axis Feedback and Pulsatility|HPG Axis Feedback and Pulsatility]]
