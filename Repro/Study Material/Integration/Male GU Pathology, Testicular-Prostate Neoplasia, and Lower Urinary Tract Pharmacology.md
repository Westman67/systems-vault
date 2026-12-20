---
title: Male GU Pathology, Testicular-Prostate Neoplasia, and Lower Urinary Tract Pharmacology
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
  - R2
  - R8
  - R11
  - R15
  - R16
  - R22
  - R23
  - R24
  - R29
  - R31
  - R32
cssclasses:
  - study-guide
---

# Male GU Pathology, Testicular-Prostate Neoplasia, and Lower Urinary Tract Pharmacology

> [!summary]
> Acute scrotal pain splits immediately on **cremasteric reflex and Doppler flow**: **testicular torsion** (bell-clapper deformity, high-riding, absent cremasteric reflex & Doppler flow) demands **detorsion within 6 hours**, whereas **epididymo-orchitis** shows normal/increased flow and age-stratified organisms (<35 *Chlamydia/Neisseria*; >35 *E. coli/Pseudomonas*). **Painless testicular masses** require **radical inguinal orchiectomy (NEVER transscrotal biopsy)** and sort by **AFP / β-hCG / LDH**; **prostate adenocarcinoma** (peripheral zone, absent **p63** basal cells, **dominant Gleason pattern first**) contrasts with **BPH** (transition zone); and lower urinary tract pharmacology targets smooth-muscle **α<sub>1A</sub>**, detrusor **M<sub>3</sub> vs. β<sub>3</sub>**, and **5α-reductase**.

## Mental model

Male GU and lower urinary tract problems integrate anatomy, pathology, and autonomic receptor control:
1. **Scrotal emergencies & masses (R11, R16, R22, R31, R32):** Distinguish ischemic surgical emergencies (**torsion**, **Fournier gangrene**, **ischemic priapism**) from infectious (**epididymitis**) and structural (**hydrocele** [transilluminates], **varicocele** [pampiniform plexus, mostly left], **indirect vs. direct hernia**). Any solid painless intratesticular mass is malignant until proven otherwise.
2. **Prostate & bladder cancer (R9, R15, R16, R22):** **BPH** enlarges the periurethral **transition zone** (no cancer link); **prostate adenocarcinoma** arises in the posterior **peripheral zone**, lacks **p63 basal cells**, and is graded by **Gleason primary + secondary pattern**. **Urothelial carcinoma** presents with painless gross/microscopic hematuria (smoking, cyclophosphamide, aromatic amines), while chronic irritation (*Schistosoma*, stones) predisposes to **SCC** and dome **urachal** remnants predispose to **adenocarcinoma**.
3. **Lower urinary tract autonomic receptors (R23, R24):** Sympathetic **α<sub>1A</sub>** (**G<sub>q</sub> → PLC → IP<sub>3</sub> → ↑ Ca<sup>2+</sup>**) contracts prostate/bladder-neck smooth muscle (blocked by **tamsulosin**); sympathetic **β<sub>3</sub>** (norepinephrine) relaxes the detrusor (activated by **mirabegron**); parasympathetic **M<sub>3</sub>** contracts the detrusor (blocked by **oxybutynin/trospium** or **botulinum toxin A**).

```mermaid
flowchart TD
    A{"GU / Scrotal Presentation"} -->|"Acute Scrotal Pain"| B{"Cremasteric Reflex & Doppler Flow"}
    B -->|"Absent cremasteric, high-riding,<br/>absent Doppler flow"| C["<b>Testicular Torsion</b><br/>(Intravaginal = bell clapper, age 12–14;<br/>Extravaginal = neonate)<br/><b>Emergent detorsion <6 hours!</b>"]
    B -->|"Intact reflex, +Prehn, ↑ flow,<br/>fever / pyuria"| D["<b>Epididymo-orchitis</b><br/><35y: Chlamydia / Gonorrhea<br/>>35y: E. coli / Pseudomonas"]
    B -->|"Diabetic/obese perineal pain,<br/>bullae, crepitus"| E["<b>Fournier Gangrene</b><br/>Emergent debridement + broad Abx"]
    A -->|"Painless Testicular Mass<br/>(↑ risk w/ cryptorchidism)"| F["<b>Radical Inguinal Orchiectomy</b><br/>(NEVER transscrotal biopsy!)<br/><b>Seminoma</b>: radiosensitive, PLAP, ↑ LDH<br/><b>Yolk Sac</b>: ↑ AFP, Schiller-Duval<br/><b>Choriocarcinoma</b>: ↑↑ β-hCG, hemorrhagic"]
    A -->|"LUTS / Elevated PSA"| G{"Prostate Zone, Biopsy & PSA"}
    G -->|"Transition zone, intact p63 basal cells"| H["<b>BPH</b> → Tamsulosin (α1A) ± Finasteride (5αR)"]
    G -->|"Peripheral zone, LOST p63 basal cells"| I["<b>Prostate Adenocarcinoma</b><br/>Gleason (3+4 vs 4+3), osteoblastic bone mets<br/>ADT: Leuprolide + -lutamide ± Abiraterone"]
```

## Master synthesis

### 1. Scrotal, Testicular, Prostate, and Bladder Pathology

| Condition | Defining anatomy / pathology clue | Key lab / imaging / management rule |
|---|---|---|
| **Intravaginal vs. extravaginal torsion** | **Intravaginal (peripubertal 12–14y):** **bell-clapper deformity** (high tunica attachment)<br>**Extravaginal (neonate):** unattached tunica/gubernaculum | Absent cremasteric reflex + absent Doppler flow → **detorsion & bilateral orchiopexy within 6 hours** |
| **Cryptorchidism** | Undescended testis (<1% infants); **3–5× higher germ cell tumor risk** (esp. **seminoma ≥4×**) | Observe until **1 year of age** (spontaneous descent common), then **orchiopexy** (preserves fertility & exam access; reduces but doesn't eliminate cancer risk) |
| **Varicocele vs. Hydrocele** | **Varicocele:** dilated pampiniform plexus (**"bag of worms"**, usually **left** into left renal vein)<br>**Hydrocele:** fluid in tunica vaginalis (**transilluminates**; communicating if patent processus vaginalis) | Sudden **right-sided** or non-reducing varicocele → **rule out retroperitoneal / renal cell carcinoma obstructing IVC/renal vein** |
| **Indirect vs. direct vs. femoral hernia (R32)** | **Indirect:** lateral to inferior epigastric vessels via internal ring (patent processus vaginalis)<br>**Direct:** medial in Hesselbach triangle (**rare** per R32)<br>**Femoral:** below inguinal ligament (high strangulation) | Frequent Step 1 anatomy/radiology question |
| **Testicular GCTs (95% of testicular tumors)** | **Seminoma:** homogeneous, fried-egg cells + lymphocytes, **PLAP/c-KIT+, radiosensitive**, **↑ LDH** (no AFP)<br>**Yolk sac:** **Schiller-Duval bodies, ↑ AFP** (young child)<br>**Choriocarcinoma:** syncytiotrophoblasts + cytotrophoblasts, **hemorrhagic**, **↑↑ β-hCG** (early lung mets; hyperthyroidism/gynecomastia)<br>**Embryonal:** necrotic/hemorrhagic, ↑ AFP/β-hCG | **Radical inguinal orchiectomy** first (transscrotal biopsy seeds scrotal lymphatics → inguinal node spread!); note **lymphatic spread goes to para-aortic nodes** (scrotum goes to superficial inguinal) |
| **Prostate adenocarcinoma vs. BPH** | **BPH:** **transition zone**, glands + stroma, **intact p63 basal cells**<br>**Cancer:** **peripheral zone**, small crowded glands, **single luminal layer / LOST p63 basal cells** | Interpret **PSA by age** (3.9 abnormal at age 40); **dominant Gleason pattern first (4+3 worse than 3+4)**; **osteoblastic bone metastases** |
| **Bladder neoplasia (R15)** | **Urothelial (90%+):** **smoking**, occupational amines, cyclophosphamide; spreads by **local extension**; **staging = #1 prognosis**<br>**Adenocarcinoma:** **base** = cystitis glandularis vs. **dome** = **urachal remnant**<br>**SCC:** chronic irritation / ***S. haematobium*** | **Painless hematuria**; **FISH** = #1 ancillary urine cytology test; cytology best detects **high-grade** lesions |

### 2. Urologic, UTI, and Prostate-Bladder Pharmacology

| Clinical target | Drug(s) & mechanism | Key therapeutic pearl / adverse effect |
|---|---|---|
| **BPH** | **[[Repro/Other/Study Material/Drugs/Repro - Tamsulosin\|Tamsulosin]]** (α<sub>1A</sub>/α<sub>1D</sub> blocker) + **[[Repro/Other/Study Material/Drugs/Finasteride\|finasteride]]** / [[Repro/Other/Study Material/Drugs/Dutasteride\|dutasteride]] (5α-reductase inhibitors) | **Tamsulosin** gives rapid symptom relief (watch orthostatic hypotension, retrograde ejaculation); **5α-RI** shrinks prostate over months, **lowers PSA ~50%**, teratogenic (pregnancy handling) |
| **Advanced prostate cancer (ADT)** | **[[Repro/Other/Study Material/Drugs/Leuprolide\|Leuprolide]] / [[Repro/Other/Study Material/Drugs/Goserelin\|goserelin]]** (continuous GnRH agonists) + **[[Repro/Other/Study Material/Drugs/Androgen Receptor Antagonists\|bicalutamide/enzalutamide]]** (`-lutamide` AR antagonists) + **[[Repro/Other/Study Material/Drugs/Abiraterone\|abiraterone]]** (CYP17 inhibitor) | **Give `-lutamide` BEFORE/WITH GnRH agonist** to block initial **testosterone flare** (prevents spinal cord compression/bone pain); *AR* mutation can flip antagonist → agonist; **abiraterone requires prednisone** |
| **Urge incontinence (overactive bladder)** | **[[Repro/Other/Study Material/Drugs/Oxybutynin\|Oxybutynin]]** / [[Repro/Other/Study Material/Drugs/Trospium\|trospium]] (M<sub>3</sub> antagonists) vs. **[[Repro/Other/Study Material/Drugs/Mirabegron\|mirabegron]]** (β<sub>3</sub> agonist) vs. **[[Repro/Other/Study Material/Drugs/Botulinum Toxin A\|botulinum toxin A]]** (SNARE block) | **Oxybutynin** causes dry mouth, constipation, urinary retention, CNS cognitive impairment (**trospium** = quaternary amine, spares CNS); **mirabegron** can raise BP |
| **Stress incontinence** | Pelvic floor rehab; **[[Repro/Other/Study Material/Drugs/Duloxetine\|duloxetine]]** (SNRI ↑ urethral sphincter tone, off-label) | Contrasted with **pseudoephedrine** (α-agonist; causes HTN/retention) |
| **Uncomplicated vs. complicated UTI** | **Uncomplicated cystitis:** [[Repro/Other/Study Material/Drugs/Nitrofurantoin\|nitrofurantoin]], [[Repro/Other/Study Material/Drugs/Fosfomycin\|fosfomycin]] (MurA), **[[Repro/Other/Study Material/Drugs/Trimethoprim-Sulfamethoxazole\|TMP-SMX]]** (avoid in G6PD / late pregnancy); **[[Repro/Other/Study Material/Drugs/Phenazopyridine\|phenazopyridine]]** (analgesic only)<br>**Pyelonephritis/complicated:** **IV [[Repro/Other/Study Material/Drugs/Ceftriaxone\|ceftriaxone]]** or **[[Repro/Other/Study Material/Drugs/Ciprofloxacin\|ciprofloxacin]]** (DNA gyrase) | **Nitrofurantoin & fosfomycin** achieve urinary levels only (**NOT for pyelonephritis!**); young woman UTI = ***S. saprophyticus***; **sterile pyuria = GU tuberculosis** |
| **Ischemic priapism & stone prevention** | **Priapism (>4h painful erection):** aspiration + intracavernosal **[[Repro/Other/Study Material/Drugs/Phenylephrine\|phenylephrine]]** (α<sub>1</sub> agonist)<br>**Stones:** **[[Repro/Other/Study Material/Drugs/Repro - Hydrochlorothiazide\|hydrochlorothiazide]]** (Ca oxalate; ↓ urine Ca<sup>2+</sup>), **[[Repro/Other/Study Material/Drugs/Allopurinol\|allopurinol]]** (uric acid) | **Ischemic priapism** = urologic emergency (compartment ischemia/fibrosis) |

## Why the pattern occurs

- **Why testicular cancers spread to para-aortic nodes while scrotal skin spreads to superficial inguinal nodes:** Testicular blood supply and lymphatics follow embryologic descent from the dorsal abdomen/renal ridge (**para-aortic nodes**), whereas the scrotal wall is somatic skin draining to **superficial inguinal nodes**—which is why a transscrotal biopsy risks contaminating inguinal lymphatics.
- **Why *AR* antagonist (`-lutamide`) covers GnRH-agonist initiation:** Continuous **leuprolide** initially stimulates pituitary gonadotrophs for 1–2 weeks before receptor desensitization, spiking **LH/FSH and testosterone** (tumor flare). Blocking peripheral androgen receptors prevents flare-induced spinal cord compression or urinary obstruction.
- **Why left varicocele is far more common than right:** The **left gonadal vein** drains perpendicularly into the high-resistance **left renal vein** (subject to nutcracker compression between SMA and aorta), whereas the right gonadal vein drains obliquely directly into the low-pressure **IVC**.

## What changes when...

- **Patient on finasteride has a serum PSA of 2.8 ng/mL:** Because 5α-reductase inhibitors shrink prostate epithelium and cut PSA roughly in half after ~6 months, a PSA of 2.8 corresponds to an effective untreated PSA ~5.6 and still warrants evaluation.
- **Older diabetic/obese man with severe perineal pain, bullae, and subcutaneous crepitus:** **Fournier gangrene** (polymicrobial necrotizing fasciitis) — surgical emergency requiring immediate debridement + broad-spectrum IV antibiotics.
- **Patient with ED taking sildenafil (PDE-5 inhibitor) develops chest pain:** **Nitrates are strictly contraindicated** (synergistic ↑ cGMP → profound refractory hypotension).

## Common confusions and exceptions

- **SGLT2i trap across systems:** Remember **Fournier's gangrene** in older diabetic men (R22) also carries a specific FDA boxed warning with SGLT2 inhibitors (`Endo` E29).
- **Hydronephrosis/urinary retention in young female vs. older male:** In an adolescent female with primary amenorrhea + cyclic pain + acute urinary retention, think **imperforate hymen / hematocolpos** (R19); in an older male, think **BPH** or prostate cancer.
- **Cross-system link:** See [[Renal/Renal Hub|Renal Hub]] (`R15`, `R16`, `R28`, `R29`, `R33`) for renal cell carcinoma (left renal vein thrombus → varicocele), urinary tract nephrolithiasis, and thiazide calcium handling.

## Retrieval prompts

- A 13-year-old boy wakes with sudden severe left scrotal pain, nausea, high-riding testis, and absent cremasteric reflex. What deformity underlies this, what is the salvage time window, and how would findings differ in a 24-year-old with *Chlamydia* epididymitis?
- Why must an androgen receptor antagonist accompany the first weeks of leuprolide therapy in metastatic prostate cancer?
- A 28-year-old man has a painless firm right testicular mass; why is radical inguinal orchiectomy performed instead of transscrotal needle biopsy?

## Sources

- [[Repro/Lecture/R2 Male Physiology - Detailed Notes|R2]] · [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes|R8]] · [[Repro/Lecture/R9 Reproductive Histology - Detailed Notes|R9]] · [[Repro/Lecture/R11 GU Gyn Anatomy Physiology Through Imaging - Detailed Notes|R11]] · [[Repro/Lecture/R15 GU Pathology I - Detailed Notes|R15]] · [[Repro/Lecture/R16 GU Pathology II - Detailed Notes|R16]] · [[Repro/Lecture/R22 Clinical GU I - Detailed Notes|R22]] · [[Repro/Lecture/R23 Clinical GU II - Detailed Notes|R23]] · [[Repro/Lecture/R24 Pharmacology Therapy for GU Disorders - Detailed Notes|R24]] · [[Repro/Lecture/R25 Sex Hormones Pharmacology III - Detailed Notes|R25]] · [[Repro/Lecture/R29 GU and GI Diseases - Detailed Notes|R29]] · [[Repro/Lecture/R31 Pathology of the GU System Radiology - Detailed Notes|R31]] · [[Repro/Lecture/R32 GU Radiology Cases - Detailed Notes|R32]]
- Comparators & Concepts: [[Repro/Study Material/Conditions/Comparator/Scrotal and Testicular Conditions|Scrotal and Testicular Conditions]], [[Repro/Study Material/Conditions/Comparator/Urinary Tract Infection and Incontinence|Urinary Tract Infection and Incontinence]], [[Repro/Study Material/Conditions/Comparator/Repro - Reproductive Cancers|Repro - Reproductive Cancers]], [[Repro/Study Material/Drugs/Repro - Drug Comparator|Repro - Drug Comparator]], [[Repro/Other/Study Material/Concepts/Testicular Descent and Torsion|Testicular Descent and Torsion]], [[Repro/Other/Study Material/Concepts/Prostate Cancer Risk Stratification and Gleason Grade|Prostate Cancer Risk Stratification and Gleason Grade]]
