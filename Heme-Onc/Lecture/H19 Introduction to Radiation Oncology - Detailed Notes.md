---
title: H19 Introduction to Radiation Oncology - Detailed Notes
lecture_id: H19
module: Heme-Onc
system: Heme-Onc
exam_unit: Unit 4 - Neoplasia, Oncology and Chemotherapy
exam_priority: medium
lecturer: Mark Hurwitz, M.D., FASTRO, FACRO
type: detailed-lecture-note
status: complete
source_manifest: Heme-Onc/Other/Production/H19 - Introduction to Radiation Oncology/lecture-manifest.json
cssclasses:
  - study-guide
---

# H19 — Introduction to Radiation Oncology

> [!summary] Lecture in one minute
> - **Ionizing radiation (>124 eV)** ejects orbital electrons and destroys cancer cells primarily via **indirect water radiolysis (80%)** generating DNA-damaging free radicals plus **direct DNA double-strand breaks (20%)**, causing **mitotic catastrophe** (or **ceramide-sphingomyelin apoptosis** at high hypofractionated doses).
> - Cancer cells carry **impaired DNA repair** (HR/NHEJ), whereas daily **fractionation** (1.8–2 Gy/day, 5 days/week) gives normal tissues time to repair sublethal DNA damage while tumors accumulate lethal breaks.
> - **External beam RT (teletherapy)** delivers **photons** (workhorse), **electrons** (superficial targets sparing deep structures), or **protons** (**Bragg peak** minimizing exit wash in pediatrics) via **3D-CRT, IMRT, VMAT, IGRT, SBRT, or SRS**; **brachytherapy** places HDR/LDR sources inside/near tumors; **radionuclides** (**Radium-223, Lu-177 PSMA**) treat disseminated disease.
> - Roughly **50–67% of cancer patients** receive RT — as neoadjuvant/adjuvant surgical partner, definitive **organ-preserving** cure (breast, larynx, anus, prostate, cervix), or **palliative** relief of pain, bleeding, cord compression, or obstruction.

> [!important] Exam & board cues
> - **80% Indirect vs. 20% Direct mechanism:** X-rays/photons act mainly through **water radiolysis → free radicals (80%)** rather than direct DNA hits (20%), triggering **mitotic catastrophe**.
> - Units & dose benchmarks: **1 Gray (Gy) = 1 J/kg = 100 cGy** (`1 cGy ≈ 1 CT scan`). Standard fractionation = **180–200 cGy (1.8–2 Gy)/day**; **SBRT/hypofractionation** = **3–20 Gy/fraction** (recruits ceramide apoptosis).
> - Target volumes (smallest → largest): **GTV** (visible gross tumor) ⊂ **CTV** (GTV + microscopic spread/draining nodes) ⊂ **PTV** (CTV + setup & motion margin).
> - Particle & modality selection: Use **electrons** for shallow skin/chest wall/superficial nodes to spare cord or lung; use **protons (Bragg peak)** in **pediatric cancers** to eliminate low-dose exit bath; use **Radium-223** in bone-metastatic CRPC (ALSYMPCA improved median OS).
> - Step 1 / Radiobiology Bridge — **The 4 Rs of Fractionation:** (1) **Repair** of sublethal DNA damage in normal tissue (*explicitly taught by Dr. Hurwitz*), (2) **Redistribution** into radiosensitive **G₂/M**, (3) **Repopulation** of normal tissue, and (4) **Reoxygenation** of hypoxic tumor zones (extending O₂-dependent ROS lifespan — linking H16).

---

## 1. Radiation Physics & Radiobiology

- Excitation vs. ionization:
  - **Excitation:** Raises an orbital electron to a higher energy shell without ejection.
  - **Ionization (>124 eV):** Ejects an orbital electron, generating ions and free radicals.
- Types of ionizing radiation:
  - Electromagnetic photons: X-rays (evacuated tube / linac tungsten target) and gamma rays (radioactive decay); deep-penetrating clinical workhorse.
  - Particulate radiation: **Electrons** (superficial penetration, limited single-locus damage), **protons** (Bragg peak depth control), **alpha particles** (He²⁺ nuclei; stopped by paper, intense local DSBs), neutrons, and heavy carbon ions.
- Mechanisms of cancer cell kill:
  1. **Indirect action (~80%):** Photons split H₂O (**radiolysis**) → hydroxyl free radicals bind and break DNA → **double-strand DNA breaks (DSBs)**.
  2. **Direct action (~20%):** Ejected electrons strike DNA directly → DSBs.
  3. Cell-death pathways: Unrepaired DSBs cause **mitotic catastrophe** (failed mitosis in tumors lacking HR/NHEJ) or cell-cycle arrest; at **high doses per fraction** (SBRT/SRS), the **ceramide–sphingomyelin pathway** directly triggers **apoptosis**.
- Dosing & **Biologically Effective Dose (BED)**:
  - Absorbed dose: **1 Gray (Gy) = 1 J/kg = 100 cGy** (`1 cGy ≈ 1 CT scan`).
  - Prescription factors: Intent (curative > palliative), burden (gross > microscopic), tumor radiosensitivity (sensitive: **seminoma, lymphoma**; resistant: **melanoma, renal cell carcinoma**), and normal-tissue tolerance.
  - BED integrates total dose, fraction size, and tissue **α/β ratio** (prostate cancer has a **low α/β ratio** resembling late-responding normal tissues, supporting hypofractionation).

### Fractionation & The 4 Rs of Radiobiology

Most EBRT runs **once daily, 5 days/week (Monday–Friday)** over 1 day to 8 weeks; weekend breaks and daily fractionation lower late toxicity.

| Factor | Mechanism During Fractionated RT | Clinical Consequence |
|---|---|---|
| **Repair** *(core lecture concept)* | Normal cells repair sublethal DSBs efficiently between daily fractions; tumors have defective HR/NHEJ | Widens therapeutic window; spares organs at risk (OARs) |
| **Redistribution** *(Step 1 bridge)* | Surviving cycling cells advance from radioresistant S phase into sensitive **G₂/M** before the next fraction | Synchronizes tumor cells for greater kill on subsequent doses |
| **Repopulation** *(Step 1 bridge)* | Surviving normal stem cells divide to heal mucosa/skin between fractions | Prevents acute tissue breakdown (excessive treatment delays allow tumor repopulation) |
| **Reoxygenation** *(links H16 oxygen effect)* | Shrinkage of oxygenated outer rim restores blood/O₂ to hypoxic tumor core | **O₂ stabilizes free radicals**, shifting hypoxic resistant cells back to radiosensitive |

---

## 2. Radiation Delivery Modalities & Planning Workflow

| Modality | Technology & Energy Profile | Clinical Niche & Key Advantage |
|---|---|---|
| Conventional 2D EBRT | Fluoroscopic X-rays + hand-poured **Cerrobend** lead-alloy blocks | Historical baseline; wide margins, greater OAR dose |
| **3D Conformal RT (3D-CRT)** | CT/MRI 3D anatomy + motorized **multileaf collimators (MLCs)**; static beams | Shapes fields to tumor while shielding OARs (breast tangents, palliative AP/PA bone) |
| **IMRT & VMAT** | Inverse planning + dynamic MLC "beamlets" + **DVH**; VMAT arcs continuously | Sculpts high dose around concave/curved targets (e.g., rectal/esophageal cancer sparing heart/LAD) |
| **IGRT** | Electronic portal imaging, **cone-beam CT (CBCT)**, ultrasound, fiducial seeds, intrarectal balloon | Tracks daily setup/organ motion ("IMRT = paintbrush; IGRT = keeping the canvas still") → tighter margins |
| **SBRT & SRS** | Ultra-high dose/fraction (**3–20 Gy/fx**; **SRS** = single fraction within 1–2 mm) | **>90% local control** for small/well-defined CNS, spine, or Stage I lung lesions; shorter course |
| **Electron Beam** | Rapid shallow dose drop-off from linac (bypasses tungsten target) | Skin cancers, post-mastectomy chest wall, superficial neck nodes sparing lung/spinal cord |
| **Proton Beam** | **Bragg peak** deposits minimal entry dose, peaks at target depth, drops abruptly to zero | Eliminates low-dose exit wash → **pediatric malignancies** (less growth/secondary-tumor toxicity) |
| **Brachytherapy** | Sealed sources inside/on tumor (interstitial seeds, intracavitary Gyn tandem & ovoids, surface mold); **LDR vs. HDR** | High local dose escalation with steep inverse-square fall-off (prostate, cervical cancer) |
| **Systemic Radionuclides** | **Radium-223** (Ca-mimetic α-emitter) & **Lutetium-177 PSMA** | Disseminated bone/PSMA-avid prostate Ca (**ALSYMPCA**: Radium-223 improved OS **14.0 vs. 11.2 mo**) |

- How a Linear Accelerator (Linac) creates photons: RF power generator accelerates electrons from an **electron gun** down a waveguide onto a **tungsten target**, emitting **Bremsstrahlung photons** shaped by the MLC (removing the target yields an electron beam).
- Radiation Oncology Care Path (6 steps):
  1. Consultation: Multidisciplinary shared decision-making (need for RT, curative vs. palliative intent, sequencing with surgery/chemo, target volumes, technique/dose).
  2. Simulation: Custom immobilization (**Alpha-cradle** foam, **Vac-Lok** bag, or **Aquaplast** thermoplastic face/neck mask) → planning CT (± PET/MRI fusion) → **3 alignment tattoos** (or mask marks).
  3. Contouring: **GTV** (visible gross disease) → **CTV** (+ microscopic spread & draining lymph nodes) → **PTV** (+ setup & respiratory/organ motion margin), plus OARs.
  4. Treatment planning & evaluation: With **dosimetrists** and **medical physicists**, assess **isodose curves** and **Dose-Volume Histograms (DVHs)** to confirm PTV coverage within OAR tolerance.
  5. Treatment delivery: Daily IGRT alignment + fractionated delivery.
  6. Follow-up: Long-term monitoring of local control and late effects.

---

## 3. Multidisciplinary Roles & Clinical Indications

The oncology triad — Medical Oncologist (6 yr: 3 IM + 3 Heme/Onc), Surgical Oncologist (6+ yr, site-subspecialized), and **Radiation Oncologist** (5 yr: 1 intern + 4 Rad Onc, board-certified for **all anatomic sites**) — works as equal partners:

- Local/regional vs. systemic roles:
  - Hematologic malignancies: Chemotherapy is primary (systemic); RT serves selectively (TBI conditioning, sanctuary sites, focal lymphoma).
  - Solid tumors: Surgery or RT provides local/regional control; chemotherapy treats systemic micrometastases and acts as a **radiosensitizer** (e.g., **cisplatin** inhibits DNA repair synergistically with RT).
- Three core indications for radiation therapy:
  1. **Complement to Surgery:** **Neoadjuvant RT** downstages tumors for resection; **adjuvant RT** eradicates microscopic tumor-bed/nodal cells (breast, soft-tissue sarcoma, malignant glioma, uterine, rectal, esophageal cancer).
  2. **Definitive Curative RT (Organ Preservation / Inoperable):** Achieves survival comparable to surgery when unresectable, medically inoperable, or morbid (**prostate, cervix, larynx [preserves voice], pharynx, anus [preserves sphincter], bladder, lung**, plus oligometastatic consolidation).
  3. **Palliative RT:** Symptom relief in advanced incurable cancer:
     - Pain: Bone metastases.
     - Neurologic deficits: Spinal cord compression, brain metastases.
     - Bleeding: Bladder, cervix, lung tumors.
     - Obstruction: **SVC syndrome**, airway, esophagus, bile ducts.

---

## Lecture Slide Visuals

| ![[Heme-Onc/Other/Media/H19/When people hear the word “radiation” they often think… - Diagram (p15).webp\|340]] | ![[Heme-Onc/Other/Media/H19/When people hear the word “radiation” they often think… - Diagram (p15) (2).webp\|340]] |
|---|---|
| *Lecture Slides, H19 · When people hear the word “radiation” they often think…, p. 15* | *Lecture Slides, H19 · When people hear the word “radiation” they often think…, p. 15* |

| ![[Heme-Onc/Other/Media/H19/External Beam - Histology (p17).webp\|340]] | ![[Heme-Onc/Other/Media/H19/The “Evolution” of Radiation Therapy - Gross (p20).webp\|340]] |
|---|---|
| *Lecture Slides, H19 · External Beam, p. 17* | *Lecture Slides, H19 · The “Evolution” of Radiation Therapy, p. 20* |

| ![[Heme-Onc/Other/Media/H19/Multileaf Collimation - Histology (p21).webp\|340]] | ![[Heme-Onc/Other/Media/H19/Multileaf Collimation - Gross (p21).webp\|340]] |
|---|---|
| *Lecture Slides, H19 · Multileaf Collimation, p. 21* | *Lecture Slides, H19 · Multileaf Collimation, p. 21* |

| ![[Heme-Onc/Other/Media/H19/Simulation - Gross (p24).webp\|340]] | ![[Heme-Onc/Other/Media/H19/Sometimes a More Complex Intensity-Modulated Radiation Therapy - Gross (p29).webp\|340]] |
|---|---|
| *Lecture Slides, H19 · Simulation, p. 24* | *Lecture Slides, H19 · Sometimes a More Complex Intensity-Modulated Radiation Therapy (IMRT) Plan is Necessary, p. 29* |

| ![[Heme-Onc/Other/Media/H19/Image-Guided Treatment Delivery - EM (p31).webp\|340]] | ![[Heme-Onc/Other/Media/H19/Proton Beam Therapy - Histology (p40).webp\|340]] |
|---|---|
| *Lecture Slides, H19 · Image-Guided Treatment Delivery, p. 31* | *Lecture Slides, H19 · Proton Beam Therapy, p. 40* |

| ![[Heme-Onc/Other/Media/H19/What is Brachytherapy “Short distance” therapy using radioactive - Histology (p42).webp\|340]] | ![[Heme-Onc/Other/Media/H19/Interstitial Brachytherapy - Histology (p45).webp\|340]] |
|---|---|
| *Lecture Slides, H19 · What is Brachytherapy “Short distance” therapy using radioactive implant, p. 42* | *Lecture Slides, H19 · Interstitial Brachytherapy, p. 45* |

| ![[Heme-Onc/Other/Media/H19/Example of a Prostate Seed Implant - EM (p46).webp\|340]] | ![[Heme-Onc/Other/Media/H19/Example of a Prostate Seed Implant - EM (p46) (2).webp\|340]] |
|---|---|
| *Lecture Slides, H19 · Example of a Prostate Seed Implant, p. 46* | *Lecture Slides, H19 · Example of a Prostate Seed Implant, p. 46* |

| ![[Heme-Onc/Other/Media/H19/Examples of Intracavitary Brachytherapy - EM (p47).webp\|340]] | ![[Heme-Onc/Other/Media/H19/Surgery The “Historical Standard” - Gross (p52).webp\|340]] |
|---|---|
| *Lecture Slides, H19 · Examples of Intracavitary Brachytherapy, p. 47* | *Lecture Slides, H19 · Surgery The “Historical Standard”, p. 52* |

## Navigation

- [[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Lecture/Lecture Index|Lecture Index]]
- [[Heme-Onc/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]] · [[Heme-Onc/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]] · [[Heme-Onc/Study Material/Conditions/Comparator/Principles of Neoplasia and Inherited Cancer Syndromes|Principles of Neoplasia and Inherited Cancer Syndromes]]
- Related: [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes|H16 Introduction to Clinical Oncology]] · [[Heme-Onc/Lecture/H18 Clinical Oncology Cases and Q&A - Detailed Notes|H18 Clinical Oncology Cases and Q&A]] · [[Heme-Onc/Lecture/H25 Cancer Chemotherapy and Pharmacology of Malignancy - Detailed Notes|H25 Cancer Chemotherapy and Pharmacology of Malignancy]] · [[Heme-Onc/Lecture/H26 Hematology and Oncology NBME Review and Neoplasia TBL - Detailed Notes|H26 Hematology and Oncology NBME Review and Neoplasia TBL]]

## Lecture visuals

> [!example]- Source lecture pages
> ![[Heme-Onc/Other/Media/H19/19 Medical_Student_Rad_Onc_Presentation_03.11.26_1 - p8.webp|720]]
> *19 Medical_Student_Rad_Onc_Presentation_03.11.26_1.pdf, PDF p. 8*
>
> ![[Heme-Onc/Other/Media/H19/19 Medical_Student_Rad_Onc_Presentation_03.11.26_1 - p5.webp|720]]
> *19 Medical_Student_Rad_Onc_Presentation_03.11.26_1.pdf, PDF p. 5*
>
> ![[Heme-Onc/Other/Media/H19/19 Medical_Student_Rad_Onc_Presentation_03.11.26_1 - p46.webp|720]]
> *19 Medical_Student_Rad_Onc_Presentation_03.11.26_1.pdf, PDF p. 46*
>
> ![[Heme-Onc/Other/Media/H19/19 Medical_Student_Rad_Onc_Presentation_03.11.26_1 - p25.webp|720]]
> *19 Medical_Student_Rad_Onc_Presentation_03.11.26_1.pdf, PDF p. 25*
>
> ![[Heme-Onc/Other/Media/H19/19 Medical_Student_Rad_Onc_Presentation_03.11.26_1 - p15.webp|720]]
> *19 Medical_Student_Rad_Onc_Presentation_03.11.26_1.pdf, PDF p. 15*
