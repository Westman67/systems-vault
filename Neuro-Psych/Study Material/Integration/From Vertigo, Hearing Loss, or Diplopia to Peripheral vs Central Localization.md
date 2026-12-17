---
title: From Vertigo, Hearing Loss, or Diplopia to Peripheral vs Central Localization
type: integration
system: Neuro-Psych
exam_unit: Exam 2 Unit 4 - Motor Systems, Neurodegeneration, Epilepsy, and Special Senses
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From Vertigo, Hearing Loss, or Diplopia to Peripheral vs Central Localization

[[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]] · [[Neuro-Psych/Study Material/Conditions/Comparator/Auditory, Vestibular, Neuro-Ophthalmology, and Autonomic-Bladder Syndromes|Special Senses Comparator]] · [[Neuro-Psych/Study Material/Conditions/Comparator/Spinal Cord, Brainstem, and Cerebrovascular Localization Syndromes|Brainstem Comparator]]

> [!summary] Core reasoning chain (`NP1.5`, `NP2.15`, `NP2.17`, `NP2.29`)
> Special senses questions always resolve by separating **end-organ/CN VIII peripheral** lesions from **brainstem/cerebellar/cortical central** lesions: use **`HINTS`** (`Head Impulse + Nystagmus + Skew`) in continuous vertigo, **episode duration + hearing loss** in recurrent vertigo, **Weber/Rinne** for conductive vs. sensorineural hearing loss, and **pupil reactivity + `MLF`/gaze direction** for diplopia.

## 1. End-to-end vertigo, hearing & diplopia triage flow

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    V{"Vertigo, Hearing Loss,<br/>or Diplopia?"}
    V -->|"Vertigo: Seconds on Head Turn<br/>No Hearing Loss"| BPPV["BPPV (Canalithiasis)<br/>Dix-Hallpike → Epley Maneuver"]
    V -->|"Vertigo: Min–Hours + Tinnitus<br/>+ Low-Freq SNHL"| MEN["Meniere (Endolymphatic Hydrops)<br/>Low-Salt Diet + Diuretic"]
    V -->|"Acute Continuous Vertigo (Days)"| H{"HINTS + CNS Signs?"}
    H -->|"Abnormal HIT, Unidirectional Nystagmus,<br/>No Skew, Suppressed by Fixation"| PER["Vestibular Neuritis (no SNHL)<br/>or Labyrinthitis (+ SNHL)"]
    H -->|"NORMAL HIT, Direction-Changing,<br/>Vertical Skew, Horner/Crossed Tracts"| CEN["CENTRAL POSTERIOR STROKE!<br/>PICA (Wallenberg) vs AICA (VII+VIII)<br/>STAT MRI/CTA + Stroke Pathway"]
    V -->|"Diplopia / Ptosis / Pupil"| DIP["CN III Blown Pupil = PComm/Uncal Herniation<br/>CN III Spared Pupil = DM/HTN Ischemic<br/>MLF INO (Intact Convergence) = MS / Stroke<br/>Horner (Ptosis/Miosis) = Carotid Diss. / Pancoast"]
    classDef act fill:#fde8e8,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class CEN act
    class V,H dec
    class BPPV,MEN,PER,DIP out
```

![[Neuro-Psych/Other/Media/Vertigo.webp|700]]

## 2. Diagnostic localization rules & clinical traps (`NP1.5`, `NP2.15`, `NP2.17`)

| Clinical clue | Peripheral mechanism | Central mechanism & urgency |
|---|---|---|
| **Acute vertigo + Head Impulse Test (`HIT`)** | **`ABNORMAL HIT`** (`corrective refixation saccade toward weak ear`) + unidirectional horizontal nystagmus (`vestibular neuritis`) | **`NORMAL HIT` + bidirectional nystagmus OR vertical `skew` deviation** → **Brainstem/Cerebellar (`PICA/AICA`) stroke** (`more sensitive than early MRI!`) |
| **Unilateral hearing loss + Weber/Rinne** | **Conductive (`Weber to BAD ear, BC > AC`)**: cerumen, otitis, otosclerosis · **Sensorineural (`Weber to GOOD ear, AC > BC`)**: presbycusis (`high freq`), `4 kHz` noise, **CPA vestibular schwannoma (`S100+, bilateral = NF2`)** | **Unilateral lesion ABOVE the cochlear nuclei NEVER causes unilateral deafness** because central auditory pathways project bilaterally! |
| **Horizontal gaze deviation** | **`PPRF` / Abducens nucleus (pons)**: impaired ipsilateral gaze → **eyes look AWAY from pontine stroke** (toward paralyzed hemiparetic limbs) | **Frontal Eye Field (`FEF` cortex)**: destructive stroke → **eyes look TOWARD cortical lesion** (`away from hemiparesis`); **seizure FEF** drives eyes **AWAY** from focus |
| **Acute painful third nerve palsy** | Microvascular diabetes/HTN ischemia (`core somatic fibers` hit, **`pupil SPARED`**) | Outer parasympathetic fiber compression (**`BLOWN dilated pupil`**) = **`PComm` aneurysm** or **uncal herniation** → STAT vascular imaging! |
| **Monocular vs. Chiasm vs. Tract/Radiation** | **Optic nerve**: monocular blindness + **`RAPD` (`Marcus Gunn`)** (`MS` optic neuritis, `GCA` AION) | **Chiasm (`pituitary` / `craniopharyngioma`)**: bitemporal · **Meyer loop (`temporal`)**: superior `"pie in sky"` · **Baum (`parietal`)**: inferior · **PCA occipital**: homonymous **macular-sparing** |

## Related Lectures & Notes

- [[Neuro-Psych/Lecture/NP1.5 Brainstem Syndromes, Visual-Motor Pathways, Coma, and Neuro-Ophthalmology - Detailed Notes|NP1.5 Brainstem & Neuro-Ophth]] · [[Neuro-Psych/Lecture/NP2.15 Auditory Transduction and Pathways - Detailed Notes|NP2.15 Auditory]] · [[Neuro-Psych/Lecture/NP2.17 Vestibular System and Vertigo - Detailed Notes|NP2.17 Vestibular]] · [[Neuro-Psych/Lecture/NP2.29 Abnormal Neurologic Exam and Exam 1 Review - Detailed Notes|NP2.29 Review]]
