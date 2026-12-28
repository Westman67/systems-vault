---
title: IM24 - Serology, Immunodiagnosis Lab, and EBM Diagnostic Accuracy - Detailed Notes
lecture_id: IM24
module: Immunology
system: Immunology
exam_unit: Exam 1 Unit 3 - Immunodeficiency, Hypersensitivity, Autoimmunity, Transplant, and EBM
exam_priority: high
lecturer: Carl Hamby, PhD; EBM Bridge Faculty
type: detailed-lecture-note
status: complete
source_manifest: Immunology/Other/Production/IM24 - Serology, Immunodiagnosis Lab, and EBM Diagnostic Accuracy/lecture-manifest.json
cssclasses: [study-guide]
---

# IM24 — Serology, Immunodiagnosis Lab, and EBM Diagnostic Accuracy

> [!summary] Lecture in one minute
> - **Direct vs. indirect serology:** direct assays identify microbial or cell-bound antigen (QuickVue RSV lateral flow, direct Coombs), whereas indirect assays quantify serum antibodies (Rubella IgM/IgG ELISA, Lyme two-tier testing, indirect Coombs), reported as the reciprocal titer.
> - **ABO IgM vs. Rh(D) IgG:** anti-A/B are gut-flora-primed IgM (do not cross placenta → rare/mild ABO HDN), whereas anti-Rh(D) is protein-primed IgG (crosses placenta → erythroblastosis fetalis, prevented by RhoGAM in the 3rd trimester or ≤ 72 h postpartum).
> - **Specimen & two-tier accuracy:** NPA outperforms NPS and NPW in QuickVue RSV (98.5% vs 92.3% vs 82.6% sensitivity), negative rapid RSV needs HeLa culture + DFA, Rubella IgM+/IgG± flags primary fetal risk, and CDC 2019 Lyme pairs sensitive EIA with Line immunoblot (≥ 2/3 IgM; ≥ 5/10 IgG bands).
> - **Prevalence vs. PPV/NPV:** raising prevalence from 5% to 40% (with 90% sensitivity/specificity) lifts PPV from 33% to 86% while sensitivity and specificity stay constant, explaining false-positive traps in low-prevalence rapid screening.
> - **Decision metrics:** LR+ > 10 rules in (SpPin) and LR− ≤ 0.1 rules out (SnNout) on Fagan nomograms; Cohen κ corrects categorical agreement for chance; lowering an ROC cutoff increases sensitivity and NPV while reducing specificity and PPV.

> [!important] Exam & board cues
> - **Rubella ELISA atlas erratum:** darker yellow color indicates a **HIGHER antibody titer** (greater enzyme-substrate conversion), NOT lower reactivity.
> - **Lyme IgG+/IgM− & Stage 1 limits:** IgG+/IgM− cannot distinguish active late Lyme from resolved past infection, and early Stage 1 sensitivity is only **35.2%**, so erythema migrans is treated clinically without waiting for seroconversion.
> - **Diagnostic study biases:** ICU-vs-healthy controls inflate accuracy (**spectrum bias**); biopsying only test-positives causes **verification bias**; unblinded reference reading causes **review bias**.
> - **Rule-out vs. rule-in pairing:** screening/rule-out demands high sensitivity (**SnNout**, LR− ≤ 0.1); confirmatory rule-in demands high specificity (**SpPin**, LR+ ≥ 10).
> - **Validity vs. reliability:** an uncalibrated scale is reliable but invalid; widely bouncing creatinine values (1.8–3.2 mg/dL) that average near truth are valid on average but unreliable.

> [!note] Source coverage
> Integrates *ID&HD 39: Immunology Lab 1 — Serology & Immunodiagnosis* (Carl Hamby, PhD + Lab Manual Exercises 1–4) and *ID&HD 16 / EBM Diagnostic Accuracy Bridge* (EBM Faculty), uniting ABO/Rh agglutination, RSV rapid antigen performance, Rubella and Lyme serodiagnostics, and EBM study appraisal/biostatistics.

## Serologic Core Principles and Hemagglutination Blood Typing

**Direct serology** detects target antigen directly (or patient-bound autoantibody on patient cells), whereas **indirect serology** detects free antibodies in patient serum; **antibody titer** equals the highest reciprocal serum dilution producing a positive reaction. Universal precautions (gloves, eye protection, surface disinfection, red biohazard sharps containers) apply to all blood/fluid handling.

### Exercise 1: Slide Agglutination and Hemolytic Disease of the Newborn (HDN)

Mixing patient RBCs with anti-A, anti-B, and anti-D typing antisera produces visible clumping within 2 minutes:

- **ABO vs. Rh(D) immunochemistry:** Anti-A and anti-B are IgM antibodies stimulated by cross-reactive bacterial polysaccharides (TI-2 antigens) in gut flora; because IgM cannot cross the placenta, ABO incompatibility rarely causes severe HDN. Confirm type O blood by **reverse typing** (patient serum agglutinates both typed A and typed B RBCs). Conversely, Rh(D) is a protein antigen (prevalent in ~85% White, 90–95% Black, 98–99% Asian individuals) that triggers thymus-dependent IgG class-switching.
- **HDN / Erythroblastosis fetalis & RhoGAM:** Delivery or fetomaternal hemorrhage sensitizes an Rh⁻ mother carrying an Rh⁺ fetus; anti-D IgG crosses the placenta in subsequent Rh⁺ pregnancies, causing fetal hemolysis and hydrops. Administering **RhoGAM** (exogenous anti-RhD IgG) in the 3rd trimester and within 72 h postpartum clears fetal Rh⁺ RBCs before maternal sensitization.
- **Transfusion incompatibility:** Mismatched RBC transfusion activates complement and deposits RBC debris in alveolar and glomerular capillaries, producing fever, chills, urticaria, and shock within 1–24 hours.

![[Immunology/Other/Media/Coombs-Test.webp|720]]

*Direct vs. indirect Coombs (antiglobulin) testing: direct Coombs detects maternal anti-Rh IgG already bound to newborn RBCs; indirect Coombs detects unbound anti-D IgG in maternal serum.*

## Exercise 2: QuickVue RSV Membrane Immunoassay

In a February bronchiolitis outbreak, Infant A (10 months, wheezing, 102.5 °F) and Infant B (5 months, daycare exposure, RR 60/min, bilateral wheezing and crackles) undergo **QuickVue RSV** lateral-flow testing—a direct antigen test capturing RSV fusion (F) protein between red-bead anti-RSV antibodies (Test line T) and control goat IgG capturing blue beads (Control line C). Blue C + pink/red T = positive; blue C alone = negative; absent C = invalid.

| Specimen Source (vs. Culture + DFA) | Sample (*n*) | Sensitivity | Specificity | PPV | NPV | FPR | FNR |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Nasopharyngeal Aspirate (NPA)** | 237 | 98.5% | 92.3% | 83.9% | 99.3% | 7.7% | 1.4% |
| **Nasopharyngeal Swab (NPS)** | 275 | 92.3% | 92.4% | 55.8% | 99.1% | 7.6% | 7.7% |
| **Nasopharyngeal Wash (NPW)** | 289 | 82.6% | 90.5% | 86.2% | 87.9% | 9.5% | 17.4% |

**NPA outperforms NPS and NPW** overall (though wash had the highest PPV). Because QuickVue sensitivity misses ~2–17% of cases, a negative rapid test requires confirmatory **HeLa cell culture + direct fluorescent antibody (DFA)** staining; management remains supportive (isolation, strict handwashing, no routine antivirals or antibiotics).

> [!important] Low-prevalence PPV trap
> Even with 95% specificity, screening 1,000,000 patients at 5% RSV prevalence yields 50,000 true positives (if 100% sensitive) and 50,000 false positives—dropping **PPV to 50%**.

## Exercise 3: Rubella IgM and IgG ELISA

Rubella (German measles) causes mild rash in adults yet severe congenital rubella syndrome (CRS)—classically **cataracts, patent ductus arteriosus (PDA), and microcephaly/sensorineural deafness**—when acquired in early pregnancy. Optimal serology is collected 1–2 weeks post-rash (after viremia clears) using separate 96-well rubella-antigen plates probed for IgM (appears 4–15 d post-rash, fades by 36–70 d, rarely persists > 180 d) and IgG (peaks 2–4 wk, lifelong; maternal reinfection produces a harmless IgG boost without IgM). *(Erratum: darker yellow absorbance signifies a higher antibody titer.)*

| NYC Case | Anti-Rubella IgM | Anti-Rubella IgG | Clinical Interpretation & Action |
| :--- | :--- | :--- | :--- |
| **Patient 1** | 1:80 (+) | 1:20 (+) | Recent primary infection — fetus at high CRS risk |
| **Patient 2** | 0 (−) | 1:320 (+) | Past infection / vaccinated immunity — fetus protected |
| **Patient 3** | 0 (−) | 0 (−) | Susceptible — avoid exposure; administer live MMR AFTER delivery |
| **Patient 4** | 1:40 (+) | 1:80 (+) | Recent primary infection — fetus at high CRS risk |

## Exercise 4: Lyme Disease Two-Tiered Serology

A **22-year-old Westchester landscaper** developed July fever, headache, stiff neck (aseptic meningitis, negative CSF Gram stain/culture), multiple erythema migrans (EM) lesions (seen in ~80% of early Lyme disease), and a prior popliteal "spider bite." Under **CDC 2019 modified two-tiered testing**, Tier 1 runs a high-sensitivity whole-cell/recombinant EIA (patient LIV = 4.75; positive > 1.1, equivocal 0.8–1.09, negative < 0.8), followed by either a second specific EIA or Immunoblot:

- **Line immunoblot vs. Western blot:** Line blots pre-spray purified recombinant *Borrelia burgdorferi* B31 antigens onto nitrocellulose strips, reducing gel-migration variability and subjective grading.
- **CDC blot positivity rules:** IgM positive = ≥ 2 of 3 bands (23, 39, 41 kDa; patient 2/3 +); IgG positive = ≥ 5 of 10 bands (18, 23, 28, 30, 39, 41, 45, 58, 66, 93 kDa; patient 10/10 +).
- **Stage sensitivity & pitfalls:** Sensitivity climbs with time—Stage 1 (3–30 d): 35.2%, Stage 2 (early disseminated): 77.3%, Stage 3 (late): 95.9%, with specificity 99.5% (healthy) / 99.2% (non-Lyme controls). Acute Stage 1 EM is treated clinically (oral doxycycline) rather than delayed for seroconversion; late neurologic/joint disease requires IV ceftriaxone. IgG⁺/IgM⁻ persists for years and cannot differentiate active late infection from cured past infection.

## Evidence-Based Medicine (EBM): Diagnostic Accuracy

### Study Validity, Bias, and Validity vs. Reliability

Validity (accuracy) measures closeness to truth, whereas reliability (precision/reproducibility) measures consistency across repeated measurements: an uncalibrated sphygmomanometer is reliable but invalid; serum creatinine bouncing between 1.8 and 3.2 mg/dL (true value 2.5) is valid on average but unreliable. Critical appraisal requires five checks: (1) representative disease spectrum (ICU cases vs healthy students introduces spectrum bias), (2) accepted reference ("gold") standard, (3) blinding of test and reference readers (review bias), (4) uniform verification in short timeframe (verification bias), and (5) prespecified thresholds with raw 2×2 counts.

### Sensitivity, Specificity, Predictive Values, and Likelihood Ratios

From a standard 2×2 table (`TP, FP, FN, TN`):
- **Prevalence-independent properties:** Sensitivity = `TP / (TP + FN)` and Specificity = `TN / (TN + FP)`. 95% confidence intervals (CIs) quantify sampling precision.
- **Prevalence-dependent post-test probabilities:** PPV = `TP / (TP + FP)` and NPV = `TN / (FN + TN)`. For a test with 90% sensitivity and 90% specificity, raising prevalence from 5% to 40% increases **PPV from 33% to 86%** (note `Prevalence ≈ Incidence × Duration`).
- **Likelihood Ratios & Fagan nomogram:** `LR+ = Sensitivity / (1 − Specificity)` rules in disease (**SpPin**; `LR+ > 10` shifts probability strongly, e.g., `LR+ ≈ 23` raises 20% → ~90%). `LR− = (1 − Sensitivity) / Specificity` rules out disease (**SnNout**; `LR− ≤ 0.1` shifts probability strongly, e.g., `LR− ≈ 0.08` drops 25% → ~3%).

### Agreement (Cohen κ), ROC Curves, and Clinical Task Selection

Simple % agreement ignores chance agreement; **Cohen κ** (0–1, categorical data) corrects for chance (`κ ≥ 0.80` excellent, `0.60–0.80` good, `0.20–0.60` fair–moderate [e.g., 2×2 counts 60/10/15/15 give 75% agreement yet κ = 0.42], `< 0.20` poor). Continuous measurements instead use intraclass correlation coefficient (ICC).

An **ROC curve** plots Sensitivity (TPR) vs 1 − Specificity (FPR) across every cutoff. Area under the curve (AUC) indexes global discrimination (0.5 random, 0.5–0.7 poor, 0.7–0.8 fair, 0.8–0.9 good, > 0.9 outstanding; e.g., Test A 0.88 outperforms Test B 0.72). **Lowering a diagnostic cutoff** (e.g., HbA1c 7.2 → 5.6 → 3.9 mmol/L: Sens 54% → 87% → 97% while Spec drops 97% → 72% → 23%) increases TP and FP while decreasing TN and FN—raising Sensitivity and NPV while lowering Specificity and PPV.

| Clinical Task | Patient Population | Priority Performance Metrics |
| :--- | :--- | :--- |
| **Screening** | Asymptomatic | High Sensitivity, acceptable Specificity, LR− ~0.2–0.3 |
| **Rule-Out** | Symptomatic, low/moderate probability | Very high Sensitivity, LR− ≤ 0.1 (SnNout) |
| **Rule-In / Confirmation** | Suspected disease | Very high Specificity, LR+ ≥ 10 (SpPin) |
| **Initial Diagnosis** | Undifferentiated symptomatic | Balanced Sensitivity/Specificity, high AUC |
| **Monitoring** | Confirmed diagnosis | High reliability (ICC/κ) and responsiveness to change |

## Lecture Slide Visuals

| ![[Immunology/Other/Media/IM24/Reliability and Precision Precision and reliability are closely - Diagram (p11).webp\|340]] | ![[Immunology/Other/Media/IM24/Reliability and Precision Precision and reliability are closely - Diagram (p11) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM24 · Reliability and Precision Precision and reliability are closely related because both describe, p. 11* | *Lecture Slides, IM24 · Reliability and Precision Precision and reliability are closely related because both describe, p. 11* |

| ![[Immunology/Other/Media/IM24/Rule-In – Can I confidently confirm the disease For ruling in - Diagram (p21).webp\|340]] | ![[Immunology/Other/Media/IM24/Enjoy the lab! - Diagram (p11).webp\|340]] |
|---|---|
| *Lecture Slides, IM24 · Rule-In – Can I confidently confirm the disease For ruling in disease, the focus is on, p. 21* | *Lecture Slides, IM24 · Enjoy the lab!, p. 11* |

| ![[Immunology/Other/Media/IM24/EXERCISE 1 - Histology (p12).webp\|340]] | ![[Immunology/Other/Media/IM24/EXERCISE 1 - Diagram (p12).webp\|340]] |
|---|---|
| *Lecture Slides, IM24 · EXERCISE 1, p. 12* | *Lecture Slides, IM24 · EXERCISE 1, p. 12* |

| ![[Immunology/Other/Media/IM24/ID&HD 39 - Laboratory 1 - Serology & Immunodiagnosis - Diagram (p21).webp\|340]] | ![[Immunology/Other/Media/IM24/ID&HD 39 - Laboratory 1 - Serology & Immunodiagnosis - Diagram (p21) (2).webp\|340]] |
|---|---|
| *Lecture Slides, IM24 · ID&HD 39 - Laboratory #1 - Serology & Immunodiagnosis, p. 21* | *Lecture Slides, IM24 · ID&HD 39 - Laboratory #1 - Serology & Immunodiagnosis, p. 21* |

| ![[Immunology/Other/Media/IM24/Exercise 3 Testing for Rubella infection - Gross (p29).webp\|340]] | ![[Immunology/Other/Media/IM24/Exercise 3 Testing for Rubella infection - Diagram (p29).webp\|340]] |
|---|---|
| *Lecture Slides, IM24 · Exercise 3 Testing for Rubella infection, p. 29* | *Lecture Slides, IM24 · Exercise 3 Testing for Rubella infection, p. 29* |

| ![[Immunology/Other/Media/IM24/Exercise 3 Rubella ELISA results IgG plate 1 2 3 4 - Histology (p31).webp\|340]] | ![[Immunology/Other/Media/IM24/Exercise 3 Rubella ELISA results IgG plate 1 2 3 4 - Diagram (p31).webp\|340]] |
|---|---|
| *Lecture Slides, IM24 · Exercise 3 Rubella ELISA results IgG plate 1 2 3 4, p. 31* | *Lecture Slides, IM24 · Exercise 3 Rubella ELISA results IgG plate 1 2 3 4, p. 31* |

| ![[Immunology/Other/Media/IM24/Exercise 4 Serodiagnosis of Lyme disease - Histology (p35).webp\|340]] | ![[Immunology/Other/Media/IM24/Lyme disease IgM line immunoblot results - EM (p40).webp\|340]] |
|---|---|
| *Lecture Slides, IM24 · Exercise 4 Serodiagnosis of Lyme disease, p. 35* | *Lecture Slides, IM24 · Lyme disease IgM line immunoblot results, p. 40* |

## Navigation

- [[Immunology/Immunology Hub|Immunology Hub]]
- [[Immunology/Lecture/Lecture Index|Lecture Index]]
- [[Immunology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Immunology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Immunology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
