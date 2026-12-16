---
title: Congenital Heart Disease and Fetal-to-Neonatal Shunts
type: condition-comparator
system: Cardiovascular
topic: congenital heart disease and fetal circulation
status: active
cssclasses:
  - study-guide
---

# Congenital Heart Disease and Fetal-to-Neonatal Shunts

[[Cardiovascular/Cardiovascular Hub|Cardiovascular Hub]] · [[Cardiovascular/Study Material/Conditions/Comparator/Cardiovascular - Condition Comparators|Condition Comparators]] · [[Cardiovascular/Study Material/Conditions/Cardiovascular - Conditions Quick HY Review|Conditions Quick HY Review]] · [[Cardiovascular/Study Material/Integration/Congenital Heart Disease - Development to Shunt and Repair|CHD Integration]]

> [!info] How to use this note
> - Tracks fetal shunts to adult remnants, neonatal transition (`C0`, `C39`), the hyperoxia test, acyanotic `L→R` shunts, `Eisenmenger` syndrome, cyanotic `R→L` lesions, coarctation, and vascular rings
> - Source-backed course comparisons across `C0` and `C39`, not clinical guidance

## 1. Fetal shunts → postnatal remnants & pharmacologic control (`C0`, `C39`)

| Fetal structure | Fetal function | Postnatal adult remnant | Pharmacologic patency / closure rule |
|---|---|---|---|
| **Placenta / Umbilical vein (`O2 ~80%`)** | Highest fetal `PO2` blood enters IVC | **Ligamentum teres (round ligament)** of liver (umbilical arteries → medial umbilical ligaments) | Placental separation raises neonatal SVR |
| **Ductus venosus** | Shunts umbilical vein blood past liver → IVC | **Ligamentum venosum** | Functional closure after cord clamping |
| **Foramen ovale** | Diverts oxygenated RA blood → LA (preferential coronary/cerebral O₂) | **Fossa ovalis** | Closes functionally when neonatal ↓PVR drops RA pressure below ↑LA pressure |
| **Ductus arteriosus** | Shunts RV pulmonary artery output → descending aorta (`↓PVR` in lung bypass) | **Ligamentum arteriosum** | **Maintain patency (`ductal-dependent` lesion): Alprostadil (`PGE1`)** · **Close symptomatic PDA: Indomethacin / Ibuprofen (NSAID)** |

## 2. Hyperoxia test & shunt triage (`C39`)

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    NB{"Neonatal hypoxemia / central cyanosis"}
    NB -->|"100% FiO2 Hyperoxia Test<br/>(ABG arterial PaO2!)"| HX{"Post-oxygen arterial PaO2?"}
    HX -->|"PaO2 >150 mmHg"| PULM["Pulmonary / parenchymal cause<br/>(RDS, pneumonia, TTN, sepsis)"]
    HX -->|"PaO2 remains <100 mmHg<br/>(fixed R→L shunt)"| CY{"Check timing, CXR & femoral pulses"}
    CY -->|"Early deep cyanosis, 'egg-on-a-string',<br/>parallel circulations"| TGA["D-TGA (give PGE1 + balloon<br/>atrial septostomy for mixing!)"]
    CY -->|"Boot-shaped heart, systolic ejection murmur,<br/>squat relieves 'tet' spell"| TOF["Tetralogy of Fallot<br/>Knee-chest / Squatting ↑SVR → ↓R→L"]
    CY -->|"Absent/weak femoral pulses,<br/>differential cyanosis (blue feet)"| COA["Critical Pre-ductal Coarctation<br/>(PGE1 to keep ductus open!)"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class NB,HX,CY dec
    class PULM,TGA,TOF,COA out
```

## 3. Acyanotic `L→R` vs. cyanotic `R→L` & obstructive lesions (`C39`)

| Lesion | Anatomical defect & syndrome link | Murmur / X-ray / bedside hallmark | Physiology & intervention |
|---|---|---|---|
| **[[Cardiovascular/Study Material/Concepts/Ventricular Septal Defect\|Ventricular Septal Defect (VSD)]]** | **Most common CHD overall** (membranous septum most common; fetal alcohol association) | **Harsh holosystolic murmur at LLSB** (± thrill; **smaller defect = louder!**) | `L→R` shunt → LV + LA volume overload → **↑pulmonary blood flow** → later **Eisenmenger** if large unrepaired |
| **[[Cardiovascular/Study Material/Concepts/Atrial Septal Defect\|Atrial Septal Defect (ASD)]]** | **`Ostium secundum`** (~80% most common) vs. `ostium primum` (AV canal / Down syndrome) vs. `sinus venosus` (PAPVR) | **Wide, fixed-split S2** (across inspiration & expiration!) + systolic ejection murmur (pulmonic flow); paradoxical emboli | `L→R` shunt → RA + RV dilation + pulmonary overcirculation; close to prevent right HF/AF/Eisenmenger |
| **[[Cardiovascular/Study Material/Concepts/Patent Ductus Arteriosus\|Patent Ductus Arteriosus (PDA)]]** | Persistent fetal communication (congenital rubella, prematurity); **normal left-to-right** becomes **differential cyanosis (blue lower extremities)** if Eisenmenger develops | **Continuous "machine-like" murmur** loudest at left infraclavicular area (`LUSB`) | **Close with indomethacin** (in premature infants without ductal-dependent lesion); **avoid indomethacin if R→L / ductal-dependent (`TOF/TGA/HLHS/CoA`)!** |
| **AV Canal Defect (Endocardial Cushion)** | Complete ASD primum + inlet VSD + common AV valve | Strongly associated with **Trisomy 21 (Down syndrome)** | Early pulmonary vascular remodeling → early surgical repair |
| **[[Cardiovascular/Study Material/Concepts/Tetralogy of Fallot\|Tetralogy of Fallot (TOF)]]** | **Most common cyanotic CHD overall**; anterosuperior **infundibular septum deviation** → (1) **RVOT/pulmonic stenosis**, (2) **RVH**, (3) **Overriding aorta**, (4) **VSD** | **Boot-shaped heart** (upturned RV apex + concave PA segment); **crescendo–decrescendo systolic ejection murmur** (RVOT severity sets cyanosis) | **Tet spells**: **↓SVR or ↑infundibular spasm → ↑R→L shunt**; treat with **knee-chest / squatting (↑SVR)**, **O₂, morphine, fluids, phenylephrine/β-blocker** |
| **[[Cardiovascular/Study Material/Concepts/D-Transposition of the Great Arteries\|D-TGA]]** | Failure of **aorticopulmonary septum to spiral** → aorta from RV, PA from LV (**2 parallel circulations**; maternal diabetes association) | **"Egg-on-a-string"** narrow mediastinum on CXR; severe **immediate neonatal cyanosis** | Lethal unless **mixing** exists (**PDA / ASD / VSD**) → **PGE1 immediately + Rashkind balloon atrial septostomy** → arterial switch |
| **Truncus Arteriosus / TAPVR / Tricuspid Atresia** | **Truncus**: single great vessel overriding VSD (`22q11` DiGeorge); **TAPVR**: pulmonary veins drain to systemic vein ("snowman" CXR); **Tricuspid atresia**: absent TV + hypoplastic RV (`needs ASD + VSD/PDA`) | All cause **neonatal central cyanosis** (`5 T's`: Truncus, Transposition, Tricuspid atresia, TOF, TAPVR) | **Mixing / shunting** essential until definitive surgical staged repair |
| **[[Cardiovascular/Study Material/Concepts/Coarctation of the Aorta\|Coarctation of the Aorta]]** | Juxtaductal aortic narrowing (**Turner syndrome** + **bicuspid aortic valve**); **pre-ductal** (infantile, lower-body cyanosis) vs. **post-ductal** (adult, collateral intercostals) | **Upper > lower extremity BP** + weak/delayed **femoral pulses (`brachial-femoral delay`)**; **rib notching** (posterior intercostal collaterals, >5 yr) & **"3 sign"** | Pre-ductal infantile shock/differential cyanosis → **PGE1** + surgical repair |
| **Vascular Rings** (`C39`) | Abnormal aortic arch regression compressing trachea/esophagus (**double aortic arch most common**) | Pediatric **stridor**, wheeze, barky cough, or **dysphagia** | Surgical division of non-dominant arch / ligamentum |
| **[[Cardiovascular/Study Material/Concepts/Eisenmenger Syndrome\|Eisenmenger Syndrome]]** | Untreated large `L→R` shunt (`VSD/ASD/PDA`) → reactive pulmonary arteriole hypertrophy → pulmonary vascular resistance exceeds systemic (`PVR > SVR`) → **shunt reverses `R→L`** | **Late-onset cyanosis**, digital **clubbing**, secondary erythrocytosis | Once Eisenmenger is established, simple defect closure is contraindicated (heart–lung transplant consideration) |

## 4. Related

[[Cardiovascular/Lecture/C0 M1 Cardiovascular Foundations Bridge Review - Detailed Notes|C0 M1 Bridge]] · [[Cardiovascular/Lecture/C39 Congenital Heart Disease - Detailed Notes|C39 Congenital Heart Disease]] · [[Cardiovascular/Study Material/Integration/Congenital Heart Disease - Development to Shunt and Repair|CHD Integration]] · [[Pulmonary/Study Material/Conditions/Comparator/Upper Airway, Sleep-Disordered Breathing, and Congenital Lung Anomalies|Pulmonary Congenital Comparator]]
