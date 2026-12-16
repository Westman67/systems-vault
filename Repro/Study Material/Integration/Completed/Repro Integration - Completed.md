---
title: Repro Integration - Completed
type: completed-integration
system: Repro
layer: Integration
status: complete
source: Repro/Study Material/Integration/
cssclasses:
  - study-guide
---

# Repro Integration

*Each integration pathway links physiology, embryology, pathology, diagnostics, and pharmacology across multiple Repro lectures into one Step-1-ready decision chain.*

**Bold** marks high-yield points. Arrows show direction of change (`↑` elevated, `↓` decreased, `↔` normal).

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    H["<b>1. HPO & Amenorrhea</b><br/>hCG → TSH/PRL → P4 → FSH"] --> D["<b>2. DSD & Puberty</b><br/>SRY/AMH/T/DHT · Tanner"]
    D --> P["<b>3. Pregnancy, GTD & HTN</b><br/>moles p57 · MgSO4 · fetal flip"]
    P --> G["<b>4. GYN Path & Oncology</b><br/>vaginitis · HPV · ovary markers"]
    G --> B["<b>5. Breast & Endocrine Rx</b><br/>risk ladder · ER/HER2 · SERM/AI"]
    B --> M["<b>6. Male GU & LUT</b><br/>torsion <6h · GCTs · BPH/PSA"]
    classDef a fill:#eaf2ff,stroke:#6366f1,stroke-width:2px,color:#111827
    class H,D,P,G,B,M a
```

*Schematic · the six cross-lecture Repro reasoning chains*

## 1. HPO axis, amenorrhea, and menstrual-menopause workup

*Trace two-cell steroidogenesis and pulsatile GnRH into the stepwise amenorrhea algorithm and estrogen/progestin drug selection*

> [!abstract]
> - Exclude pregnancy first, screen **TSH and prolactin** (>30 suppresses GnRH), run a **progestin withdrawal challenge** (+ = anovulation/PCOS), then split by **FSH/LH** (↑ FSH = POI/menopause; ↓ FSH = FHA/prolactinoma/Sheehan; normal + fails E+P = Asherman/outflow).
> - Premenopausal estrogen = **estradiol**; postmenopausal estrogen = adipose-derived **estrone**; oocytes decline via **atresia** (OCPs do not delay menopause).
> - Unopposed estrogen drives **endometrial hyperplasia/Type I carcinoma** (add progestin if uterus intact); **clomiphene** induces ovulation in PCOS; **paroxetine** is the FDA-approved nonhormonal therapy for vasomotor symptoms.

*Full pathway:* [[Repro/Study Material/Integration/HPO Axis, Amenorrhea, and Menstrual-Menopause Workup|HPO Axis, Amenorrhea, and Menstrual-Menopause Workup]] · [[Repro/Study Material/Conditions/Comparator/Menstrual and Endocrine Disorders|Menstrual and Endocrine Disorders]] · [[Repro/Study Material/Drugs/Repro - Drug Comparator|Repro - Drug Comparator]] · [[Repro/Study Material/Drugs/Repro - Hormone Comparator|Repro - Hormone Comparator]]

## 2. Sex differentiation, DSD, and puberty pathways

*Use fetal testicular AMH, testosterone, and DHT—plus independent adrenarche vs. gonadarche—to localize every DSD and puberty disorder*

> [!abstract]
> - **Sertoli AMH** regresses Müllerian ducts (uterus/tubes); **Leydig testosterone** preserves Wolffian ducts; **5α-reductase DHT** virilizes external genitalia.
> - **Complete AIS** (46,XY, no uterus, scant pubic hair, ↑↑ T) vs. **MRKH** (46,XX, no uterus, normal pubic hair, normal female T) vs. **5α-reductase deficiency** (46,XY, virilizes at puberty) vs. **21-OH CAH** (46,XX, ↑ 17-OHP) vs. **Turner (45,X)** / **Klinefelter (47,XXY)** / **Swyer (46,XY, streak gonads, uterus present)**.
> - **Nocturnal pulsatile GnRH** starts gonadarche; start **continuous GnRH agonists** in central precocious puberty only at Tanner 2–3 and protect bone mineralization.

*Full pathway:* [[Repro/Study Material/Integration/Sex Differentiation, DSD, and Puberty Pathways|Sex Differentiation, DSD, and Puberty Pathways]] · [[Repro/Study Material/Conditions/Comparator/Disorders of Sex Development|Disorders of Sex Development]] · [[Repro/Study Material/Conditions/Comparator/Urogenital Malformations|Urogenital Malformations]]

## 3. Pregnancy physiology, placental pathology, GTD, and hypertensive disorders

*Connect placental hormones and maternal/neonatal transitions with obstetric bleeding, molar genetics, and pregnancy hypertension management*

> [!abstract]
> - **hCG** rescues the corpus luteum; **hPL** drives insulin resistance; **progesterone** causes respiratory alkalosis; first breath drops PVR below SVR to close the **foramen ovale** and **ductus arteriosus** (**neonates respond to hypoxia with bradycardia**).
> - **Complete mole** (46,XX/XY all paternal, no fetus, **p57 lost**, 15–20% GTN) vs. **partial mole** (69,XXX/XXY, fetal parts, **p57 retained**) vs. **choriocarcinoma** (hemorrhagic, no villi, ↑↑ β-hCG); **previa** (painless) vs. **abruption** (painful) vs. **accreta**.
> - **Preeclampsia w/ severe features / eclampsia / HELLP:** **IV MgSO<sub>4</sub>** (calcium gluconate antidote) + **IV labetalol / hydralazine / PO nifedipine** + **delivery**.

*Full pathway:* [[Repro/Study Material/Integration/Pregnancy Physiology, Placental Pathology, GTD, and Hypertensive Disorders|Pregnancy Physiology, Placental Pathology, GTD, and Hypertensive Disorders]] · [[Repro/Study Material/Conditions/Comparator/Gestational Trophoblastic Disease and Early Pregnancy|Gestational Trophoblastic Disease and Early Pregnancy]] · [[Repro/Study Material/Conditions/Comparator/Hypertensive Disorders of Pregnancy|Hypertensive Disorders of Pregnancy]]

## 4. Vulvovaginal infections, uterine-ovarian pathology, and GYN oncology

*Sort lower genital discharge and HPV-driven dysplasia, separate Type I vs. Type II endometrial cancer, and match ovarian tumors to their markers*

> [!abstract]
> - **Vaginitis:** *Candida* (curd-like, pH <4.5, "shish kebab"), BV (fishy, pH >4.5, clue cells), *Trichomonas* (yellow-green, pH >4.5, strawberry cervix), HSV (triple-M, near-term neonatal risk).
> - **HPV 6/11** (condyloma acuminatum) vs. **HPV 16/18** (E6→p53, E7→Rb at transformation zone; **visible cervical lesion = biopsy**; **classic HPV+ VIN** vs. **differentiated HPV-/p53+ VIN**; **DES → vaginal clear cell CA**).
> - **Type I endometrioid** (estrogen, *PTEN*, Lynch) vs. **Type II serous** (*TP53*); **Ovarian:** high-grade serous (**STIC**, *BRCA1/2*, CA-125), dysgerminoma (**LDH**), yolk sac (**AFP, Schiller-Duval**), granulosa cell (**inhibin, Call-Exner**), fibroma (**Meigs syndrome**), Krukenberg (**signet-ring**).

*Full pathway:* [[Repro/Study Material/Integration/Vulvovaginal Infections, Uterine-Ovarian Pathology, and GYN Oncology|Vulvovaginal Infections, Uterine-Ovarian Pathology, and GYN Oncology]] · [[Repro/Study Material/Conditions/Comparator/Vulvovaginal Infections and Lesions|Vulvovaginal Infections and Lesions]] · [[Repro/Study Material/Conditions/Comparator/Uterine and Ovarian Conditions|Uterine and Ovarian Conditions]] · [[Repro/Study Material/Conditions/Comparator/Repro - Reproductive Cancers|Repro - Reproductive Cancers]]

## 5. Breast pathology, risk stratification, and surgical-hormonal therapy

*Pair TDLU histology and the benign-to-invasive risk ladder with ER/PR/HER2 receptor testing and menopausal endocrine drug selection*

> [!abstract]
> - **Core needle biopsy** establishes invasion + **ER/PR/HER2** (even **1–5% ER** is ER+); **axillary node status** is the #1 prognostic factor; **inflammatory CA** (dermal lymphatics, *peau d'orange*) mimics mastitis.
> - **Risk ladder:** Nonproliferative (1×) → proliferative w/o atypia (1.5–2×) → ADH/ALH (4–5×) → **LCIS** (E-cadherin loss, bilateral risk marker) vs. **DCIS** (precursor); **ILC** shows single-file cords & E-cadherin loss.
> - **Premenopausal ER+:** **tamoxifen** (watch endometrial CA & VTE); **postmenopausal ER+:** **aromatase inhibitors** (watch osteoporosis); **HER2+:** **trastuzumab**; **triple-negative:** chemo + **pembrolizumab**.

*Full pathway:* [[Repro/Study Material/Integration/Breast Pathology, Risk Stratification, and Surgical-Hormonal Therapy|Breast Pathology, Risk Stratification, and Surgical-Hormonal Therapy]] · [[Repro/Study Material/Conditions/Comparator/Skin and Breast Development|Skin and Breast Development]] · [[Repro/Study Material/Conditions/Comparator/Repro - Reproductive Cancers|Repro - Reproductive Cancers]]

## 6. Male GU pathology, testicular-prostate neoplasia, and lower urinary tract pharmacology

*Triage acute scrotal emergencies, diagnose testicular and prostate tumors safely, and select autonomic/antimicrobial LUT agents*

> [!abstract]
> - **Testicular torsion** (absent cremasteric + absent Doppler flow → **detorsion <6 h**) vs. **epididymitis** (<35 *Chlamydia/Neisseria*; >35 *E. coli*) vs. **Fournier gangrene**; **right-sided/non-reducing varicocele** → rule out RCC.
> - **Painless testicular mass:** **radical inguinal orchiectomy (never transscrotal biopsy)**; **seminoma** (↑ LDH, radiosensitive) vs. **NSGCTs** (yolk sac ↑ AFP, choriocarcinoma ↑↑ β-hCG).
> - **Prostate CA** (peripheral zone, lost **p63** basal cells, **dominant Gleason first**) vs. **BPH** (transition zone; **tamsulosin + finasteride**); **ADT** covers GnRH-agonist flare with **`-lutamide`**; **oxybutynin (M<sub>3</sub>) vs. mirabegron (β<sub>3</sub>)** for urge incontinence; **nitrofurantoin/fosfomycin** for lower UTI only.

*Full pathway:* [[Repro/Study Material/Integration/Male GU Pathology, Testicular-Prostate Neoplasia, and Lower Urinary Tract Pharmacology|Male GU Pathology, Testicular-Prostate Neoplasia, and Lower Urinary Tract Pharmacology]] · [[Repro/Study Material/Conditions/Comparator/Scrotal and Testicular Conditions|Scrotal and Testicular Conditions]] · [[Repro/Study Material/Conditions/Comparator/Urinary Tract Infection and Incontinence|Urinary Tract Infection and Incontinence]]
