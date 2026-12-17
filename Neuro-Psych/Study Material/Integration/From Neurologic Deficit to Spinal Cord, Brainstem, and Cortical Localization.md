---
title: From Neurologic Deficit to Spinal Cord, Brainstem, and Cortical Localization
type: integration
system: Neuro-Psych
exam_unit: Exam 1 Unit 1 - Neuroanatomy, Tracts, PNS, and Neurodevelopment
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From Neurologic Deficit to Spinal Cord, Brainstem, and Cortical Localization

[[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]] · [[Neuro-Psych/Study Material/Conditions/Comparator/Spinal Cord, Brainstem, and Cerebrovascular Localization Syndromes|Localization Comparator]] · [[Neuro-Psych/Study Material/Study Guide/Neuro-Psych - Comprehensive Study Guide|Comprehensive Study Guide]]

> [!summary] Core reasoning chain (`NP1.1`, `NP1.2`, `NP1.5`, `NP1.6`, `NP2.7`, `NP2.29`)
> On Step 1 / NBME localization vignettes, lock the **anatomical level FIRST** (`Cortex → Brainstem → Spinal Cord → Root/Plexus/PNS → NMJ/Muscle`) using **(1) UMN (`↑reflexes, +Babinski, spasticity`) vs. LMN (`fasciculations, atrophy, ↓reflexes`)**, **(2) ipsilateral vs. contralateral cranial nerves (`Rule of 4`)**, and **(3) tract decussation intersections (`DCML` vs `STT` vs `CST`)**.

## 1. End-to-end localization decision flowchart

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    D["Focal Neurologic Deficit"] --> C{"Cortical Signs (Aphasia,<br/>Neglect, Visual Field, Seizure)?"}
    C -->|"Yes (UMN + Cortical)"| C1["Cerebral Cortex<br/>Broca/Wernicke/Conduction (L)<br/>Hemispatial Neglect (R Parietal)<br/>ACA (Leg) vs MCA (Face/Arm) vs PCA"]
    C -->|"No → Check Cranial Nerves!"| B{"Ipsilateral CN +<br/>Contralateral Body Tract?"}
    B -->|"Yes ('Crossed Deficit')"| B1["Brainstem Level (Rule of 4)<br/>Midbrain (III,IV) · Pons (V–VIII) · Medulla (IX–XII)<br/>4 M's Medial (CST, ML, MLF, III/IV/VI/XII)<br/>4 S's Lateral (STT, Spinocerebellar, Sensory V, Horner)"]
    B -->|"No CNs → Sensory Level or Cord Pattern?"| S{"Symmetric vs Hemisection vs Mixed?"}
    S -->|"Motor + Pain/Temp OR DCML split<br/>(NO facial involvement)"| S1["Spinal Cord Level<br/>Brown-Sequard (ipsi UMN/DCML, contra STT)<br/>Syringomyelia C8-T1 (cape STT + LMN hand)<br/>ASA (spar DCML) · B12 SACD (DCML+CST)"]
    S -->|"Diffuse pure LMN, NMJ fatigability,<br/>or proximal muscle weakness"| P1["PNS / NMJ / Muscle<br/>GBS (ascending + albumino-cytologic diss.)<br/>ALS (UMN+LMN, spares sensory/EOM)<br/>MG (fatigable ocular) vs LEMS (↑ w/ use)"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class C,B,S dec
    class C1,B1,S1,P1 out
```

![[Neuro-Psych/Other/Media/Rule-of-4-illustration-TOTAL.webp|740]]

## 2. Level-by-level localization traps & classic differentials

| Anatomical station | Defining exam pattern | Classic vignette trap | Key comparator note |
|---|---|---|---|
| **Spinal Cord (`NP1.1`, `NP1.2`)** | Distinct **dermatomal sensory level** or **dissociated sensory loss** (`STT` crossed at anterior white commissure vs. uncrossed `CST` & `DCML`) | **`Brown-Séquard`** has contralateral pain/temp loss **1–2 levels BELOW** lesion; **`B12` SACD** combines **CST (`+Babinski`) + DCML (`↑Romberg`) + peripheral neuropathy (`↓ankle jerk`)** | [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes\|NP1.2]] |
| **Peripheral Nerve / Root / `NMJ` (`NP1.2`)** | **`LMN` signs** (hyporeflexia, atrophy, fasciculations) OR **ocular/bulbar fatigability** without sensory level | **Post-*Campylobacter* ascending paralysis + `areflexia`** = **`GBS`** (`↑CSF protein, normal WBC` → **IVIG / PEX, NO steroids!**); **`ALS`** mixes **`UMN + LMN`** while **sparing extraocular muscles, bowel/bladder, and sensation** | [[Neuro-Psych/Lecture/NP2.7 Corticospinal Motor Systems - Detailed Notes\|NP2.7]] |
| **Brainstem (`NP1.5`, `NP2.29`)** | **Crossed cranial nerve + contralateral hemiparesis/hemisensory loss** (`CN` identifies Midbrain III/IV, Pons V–VIII, Medulla IX–XII) | **`PICA (Wallenberg)`** causes **dysphagia/hoarseness (`IX/X Nucleus Ambiguus`) + Horner** with **NO limb weakness**; **`AICA`** adds **ipsilateral `VII` facial droop + `VIII` deafness**; **`Basilar`** = **Locked-In (`vertical gaze/blinking intact!`)** | [[Neuro-Psych/Lecture/NP1.5 Brainstem Syndromes, Visual-Motor Pathways, Coma, and Neuro-Ophthalmology - Detailed Notes\|NP1.5]] |
| **Cerebral Cortex (`NP1.6`, `NP1.8`)** | **Aphasia, apraxia, agnosia, hemineglect (`R parietal`), gaze deviation (`eyes look TOWARD frontal lesion!`)**, seizures | **`Conduction` aphasia (`arcuate fasciculus`)** preserves fluency & comprehension while selectively impairing **repetition**; **`Transcortical`** preserves **repetition** | [[Neuro-Psych/Lecture/NP1.6 Cerebral Cortex Functions, Aphasias, Agnosias, and Apraxias - Detailed Notes\|NP1.6]] |

## Related Lectures & Notes

- [[Neuro-Psych/Lecture/NP1.1 Neurologic Exam, Neuroanatomy, and Spinal Cord Pathways - Detailed Notes|NP1.1 Exam & Tracts]] · [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes|NP1.2 Cord & PNS]] · [[Neuro-Psych/Lecture/NP1.5 Brainstem Syndromes, Visual-Motor Pathways, Coma, and Neuro-Ophthalmology - Detailed Notes|NP1.5 Brainstem]] · [[Neuro-Psych/Lecture/NP1.6 Cerebral Cortex Functions, Aphasias, Agnosias, and Apraxias - Detailed Notes|NP1.6 Cortex & Aphasias]] · [[Neuro-Psych/Lecture/NP2.29 Abnormal Neurologic Exam and Exam 1 Review - Detailed Notes|NP2.29 Review]]
