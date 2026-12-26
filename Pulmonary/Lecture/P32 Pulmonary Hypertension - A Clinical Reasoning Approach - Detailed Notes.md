---
title: P32 - Pulmonary Hypertension - A Clinical Reasoning Approach - Detailed Notes
lecture_id: P32
module: Pulmonary
system: Pulmonary
exam_unit: Unit 3 - Obstructive, Restrictive, Vascular, Neoplastic and Acute Failure
type: detailed-lecture-note
status: complete
source_manifest: Pulmonary/Other/Production/P32 - Pulmonary Hypertension - A Clinical Reasoning Approach/lecture-manifest.json
cssclasses:
  - study-guide
---

# P32 — Pulmonary Hypertension: A Clinical Reasoning Approach

> [!summary] Lecture in one minute
> **Pulmonary hypertension (PH)** is a hemodynamic state; **pulmonary arterial hypertension (PAH)** is one pre-capillary phenotype. Start with mPAP, PAWP, PVR, and the five clinical groups—then treat the mechanism. Echo estimates probability and RV effect, but right-heart catheterization (RHC) confirms the phenotype and wedge pressure before PAH therapy. In Group 1 PAH, combine risk assessment with vasoreactivity and four therapeutic pathways to reach a sustained low-risk state.

## Learning objectives
- Distinguish PH from PAH and pre-capillary from post-capillary physiology.
- Use the five-group framework to organize causes and treatment direction.
- Recognize clinical, radiographic, echocardiographic, and hemodynamic clues.
- Confirm and phenotype PH with RHC, including a PVR calculation.
- Use multidimensional risk and the endothelin, NO–cGMP, prostacyclin, and activin pathways to guide treatment.

## Sources reconciled
- Authentic Pulmonary Hypertension RLS: 63 slides, text-extracted and visually inspected in full.
- Lecture transcript: 11 pages, reviewed in full; added the lecturer's clinical reasoning, safety warnings, pediatric examples, and explicit study guidance.
- User Lecture Slides: 32 pages, visually inspected in full; unique typed annotations and clinical explanations were retained.
- The threshold is shown as **≥20 mmHg** in one source graphic and spoken once as “greater than or equal to 20,” while the quiz-oriented spoken line and final take-home use **>20 mmHg**. This source-level wording difference is preserved rather than silently harmonized.
- No enriched RLS or lecture-specific slide derivative was created.

## Rapid hemodynamic workflow

```mermaid
---
title: "Pulmonary Hypertension Hemodynamic and Grouping Workflow — P32"
---
flowchart TD
 A[Progressive or disproportionate exertional dyspnea] --> B[History, exam, ECG, CXR]
 B --> C[Echo estimates PH probability and RV effect]
 C --> D[Search for Group 2 left-heart, Group 3 lung/hypoxia, Group 4 CTEPH, and systemic associations]
 D --> E[V/Q scan when CTEPH must be excluded]
 E --> F[Expert-center right-heart catheterization]
 F --> G{mPAP above the lecture threshold?}
 G -->|No| H[PH not hemodynamically confirmed]
 G -->|Yes| I{PAWP <=15 mmHg?}
 I -->|No| J[Post-capillary PH: usually Group 2]
 I -->|Yes| K{PVR >2 WU?}
 K -->|Yes| L[Pre-capillary PH]
 K -->|No| M[Elevated pressure without a high-resistance pre-capillary phenotype]
 L --> N[Determine Group 1, 3, 4, or 5 before therapy]
 N --> O[Risk-stratified treatment and follow-up]
```

## Hemodynamic language—and why it is a safety issue
The lecture's current PH definition is a resting mean pulmonary-artery pressure around the **20-mmHg boundary**: the sources alternate between ≥20 and >20 as noted above; the former threshold was 25 mmHg. PAH is a **pre-capillary** phenotype with elevated mPAP, PAWP ≤15 mmHg, and PVR >2 Wood units.

\[
PVR = \frac{mPAP-PAWP}{CO}
\]

PAWP approximates left-sided filling pressure. A high wedge suggests post-capillary pulmonary venous hypertension, commonly from LV diastolic/systolic or valvular disease. A normal wedge plus elevated PVR supports pre-capillary vascular disease. The distinction is clinically critical: dilating the pulmonary circulation when left-sided filling pressure is high can deliver more blood to a congested left heart and precipitate pulmonary edema. Group 2 disease is much more common than Group 1 PAH.

## The five clinical groups
| Group | Core mechanism | Lecture examples and qualifiers | Treatment direction |
|---|---|---|---|
| **1 — PAH** | Small pulmonary-artery arteriopathy | Idiopathic; heritable/BMPR2; congenital heart disease; connective-tissue disease such as scleroderma or lupus; HIV; portal hypertension; drugs/toxins; schistosomiasis; persistent PH of the newborn | Confirm pre-capillary physiology and exclude competing groups before PAH-specific therapy. |
| **2 — Left-heart disease** | Elevated left-sided filling pressure | Mitral or aortic valve disease, LV cardiomyopathy, diastolic dysfunction, pulmonary venous obstruction, cor triatriatum | Treat the left-heart/venous problem; indiscriminate pulmonary vasodilation can cause edema. |
| **3 — Lung disease/hypoxia** | Hypoxic vasoconstriction, parenchymal disease, and loss/pruning of vascular bed | COPD, fibrosis/ILD, combined fibrosis-emphysema, less often cystic fibrosis, developmental lung disease | Treat lung disease and oxygenation; a selected vascular phenotype may require expert therapy. |
| **4 — Pulmonary-artery obstruction** | Chronic organized thromboembolic obstruction after unresolved PE/DVT | CTEPH; physically obstructed vascular territories | V/Q screening, then evaluate surgery, balloon pulmonary angioplasty, and/or disease-specific medication; mechanical treatment can be dramatically effective. |
| **5 — Multifactorial/unclear** | Multiple incompletely defined mechanisms | Hematologic disease including sickle cell disease, glycogen-storage disease, and other systemic disorders | Identify and treat the underlying mechanism with expert input. |

Drug/toxin screening matters. Definite associations in the RLS include aminorex, benfluorex, dasatinib, dexfenfluramine, fenfluramine, methamphetamine, and toxic rapeseed oil. The broader “possible” list contains other stimulants, interferons, anticancer agents, leflunomide, L-tryptophan, phenylpropanolamine, and hepatitis-C antivirals. Exposure is a clue, not by itself a diagnosis.

## Pulmonary vascular remodeling and ventricular interdependence
Group 1 PAH is a small-vessel arteriopathy: vasoconstriction, smooth-muscle/medial hypertrophy, intimal proliferation, fibrosis, inflammation, and advanced plexiform lesions progressively narrow the vascular lumen. Endothelin signaling rises while nitric-oxide–cGMP and prostacyclin signaling fall. Proliferative activin signaling becomes excessive relative to antiproliferative BMPR2 signaling.

The RV initially hypertrophies to compensate for rising afterload, then dilates, develops tricuspid regurgitation, and uncouples from the pulmonary circulation. In a normal short-axis view the LV is round and the RV crescentic. With severe pressure loading, the RV enlarges and becomes the dominant round chamber; the septum bows into the LV, “pancaking” it and reducing LV filling and systemic output. Lowering RV pressure can move the septum back and improve LV filling. In advanced failure, this ventricular interaction can also produce secondary left-sided filling difficulty and pulmonary congestion.

## Natural history and recognition
Before effective therapy, idiopathic PAH carried very poor survival in the historical cohorts shown: adult median survival was roughly 2.5 years and pediatric survival roughly 10 months. Etiology changes prognosis. Eisenmenger physiology may permit longer survival because the right-to-left shunt decompresses the RV, although at the cost of cyanosis.

PH is often mistaken for deconditioning, asthma, COPD, or routine cardiac disease; the lecturer described a median diagnostic delay still exceeding one year. The hallmark is **progressive exertional limitation**—the patient may tolerate flat walking yet become markedly breathless when hurrying or climbing stairs. Syncope reflects inability to augment stroke volume and cardiac output across a fixed pulmonary vascular load, even when heart rate rises.

Symptoms include exertional dyspnea, fatigue, chest pressure, presyncope/syncope, edema, and abdominal fullness. Examination may show a loud P2, RV heave, tricuspid- or pulmonic-regurgitation murmurs, elevated JVP, hepatosplenomegaly, ascites, and edema. Look for associated-disease clues such as telangiectasias or tightened skin in connective-tissue disease.

## Diagnostic sequence
1. **Suspect:** history, examination, ECG, and chest radiograph.
2. **Estimate probability:** echo plus ECG are first-line screening/probability tools; echo evaluates RV size/function, septal flattening, and TR-derived pressure clues.
3. **Find the group:** PFTs, chest radiograph, and CT identify lung disease; evaluate left-heart and systemic causes.
4. **Do not miss Group 4:** the lecturer called V/Q scanning the **most sensitive** test for chronic thromboembolic disease. Contrast CT is useful for proximal clot but can miss the chronic perfusion pattern.
5. **Confirm and phenotype:** every patient being considered for PAH treatment requires RHC. Echo cannot reliably establish left filling pressure.

### Test patterns
- **ECG:** right-axis deviation, right-atrial enlargement, RV hypertrophy/strain; a normal tracing does not exclude PH.
- **CXR:** enlarged central pulmonary arteries with vascular pruning and dark peripheral lung; lateral films may show the enlarged RV filling the retrosternal space.
- **PFT:** Group 1 PAH may have near-normal spirometry/volumes but a reduced DLCO because the vascular bed is obstructed. DLCO below about 45% predicted is an adverse clue and should raise concern for PVOD, systemic-sclerosis PAH, or substantial parenchymal disease.
- **Echo:** estimates probability and RV impact; it does not replace catheterization or accurately provide PAWP.
- **RHC:** directly measures RA, RV, PA, and wedge pressures, cardiac output, PVR, and saturations for shunt assessment.

In the case calculation, mPAP 34 mmHg, PAWP 9 mmHg, and CO 4 L/min yield PVR = (34−9)/4 = **6.25 WU**, establishing pre-capillary PH. Hemodynamics still do not prove Group 1 until other causes are excluded.

## Risk assessment and treatment target
Use a multidimensional profile: symptom progression, syncope/right-heart failure, WHO functional class, 6-minute walk/CPET, BNP or NT-proBNP, RA/RV imaging and pericardial effusion, plus RAP, cardiac index, and SvO₂. A high-risk patient may require direct admission because rapid decompensation is possible. Baseline assessment uses three strata; follow-up uses four. The goal is not merely “better”: it is a sustained **low-risk state**, described in the lecture as <5% one-year mortality, with better exercise capacity, quality of life, RV function, and survival.

Low-risk reference clues include FC I–II, 6MWD >440 m, BNP <50 ng/L or NT-proBNP <300 ng/mL, RA area <18 cm² without pericardial effusion, RAP <8 mmHg, cardiac index ≥2.5 L/min/m², and SvO₂ >65%. These details remain useful reference material, but the lecturer explicitly said not to memorize the entire low-risk table. The case patient—FC III, near-syncope, 6MWD 310 m, elevated NT-proBNP, RV enlargement, and low cardiac index—was not low risk.

## Treatment
### Supportive care
Expert-center follow-up, education, activity and pregnancy counseling, immunization, and comorbidity care accompany targeted therapy. Diuretics address RV-failure fluid retention. Digoxin may be considered with abnormal RV function. Continuous oxygen is used when arterial oxygen is consistently low. Monitor and correct iron deficiency/anemia when appropriate.

### Vasoreactivity and high-dose calcium-channel blockers
During RHC, inhaled nitric oxide tests acute vasoreactivity. A positive response lowers mPAP by ≥10 mmHg to an absolute mPAP ≤40 mmHg while cardiac output is unchanged or increased. Only about 7% of idiopathic PAH patients are durable robust responders; systemic-sclerosis PAH is virtually never vasoreactive in the data shown. A true responder may remain well on high-dose CCB for decades—the added Lecture Slides cite a patient maintained for roughly 2.5 decades.

High-dose CCB is reserved for a positive responder with idiopathic, heritable, or drug-associated PAH. Reassess in 3–4 months, including RHC, and continue only with FC I–II and near-normal hemodynamics. Never give empiric high-dose CCB therapy to a nonresponder.

### Four therapeutic pathways
| Pathway | Drug classes/examples | Key lecture considerations |
|---|---|---|
| **Endothelin** | ERAs: bosentan, ambrisentan, macitentan | Endothelin is a potent vasoconstrictor. Edema, nasal congestion, anemia; avoid pregnancy; monitor hemoglobin and liver function as indicated. |
| **NO–cGMP** | Inhaled NO; PDE5 inhibitors sildenafil/tadalafil; sGC stimulator riociguat | PDE5i: headache, flushing, dyspepsia, epistaxis; avoid nitrates or riociguat. Riociguat can cause hypotension/dizziness and must not be combined with nitrates/PDE5i. |
| **Prostacyclin** | Epoprostenol, treprostinil, iloprost; receptor agonist selexipag | Potent vasodilation; headache, flushing, jaw pain, GI effects, cough with inhaled forms. Abrupt interruption of parenteral prostanoid can be fatal. |
| **Activin signaling** | Sotatercept | Rebalances excessive activin/proliferation relative to BMPR2 antiproliferative signaling; the lecturer described it as a major recent advance. Monitor platelets/hemoglobin; bleeding/epistaxis, telangiectasia, diarrhea, headache; avoid pregnancy. |

BMPR2 mutation was taught as the most common known genetic cause; the spoken prevalence was approximately 7% with the qualifier that current estimates may be higher. Most non-vasoreactive patients require pathway combinations selected by risk, route feasibility, adverse effects, and comorbidity. Parenteral prostacyclin is especially important in high-risk disease. If low risk is not achieved, escalate and do not delay transplant evaluation. The full medication grid and treatment-landscape slide were explicitly **not** assigned for memorization; retain the four pathways and representative distinctions instead.

### Decompression and pediatric physiology
- **Balloon atrial septostomy:** creates a right-to-left “pop-off,” preserving output at the cost of desaturation; used as palliation or a bridge to transplant.
- **Potts shunt:** connects pulmonary artery to descending aorta, preferentially preserving oxygen delivery to the head and coronaries while the lower body becomes cyanotic; reserved for extreme failure/bridge situations and used less often since newer therapy.
- **Persistent pulmonary hypertension of the newborn:** failure of neonatal PVR to fall over the first 4–6 weeks; inhaled NO is useful, with ECMO for extreme disease.
- **Developmental lung disease/prematurity:** an underdeveloped pulmonary vascular bed is a major pediatric phenotype in the lecturer's program and may improve with growth and respiratory support.

## Organisms Mentioned
| Group | Organism as taught | Taxonomic resolution | Role | Lecture context | Source location(s) |
|---|---|---|---|---|---|
| Virus | HIV | broader group/common label | Comparator | Associated condition in Group 1 PAH. | RLS pp. 7, 14 |
| Virus | hepatitis C virus | broader group/common label | Incidental mention | Direct-acting hepatitis-C antivirals appear in the possible drug/toxin association list; the virus itself is not otherwise taught. | RLS p. 15 |
| Parasite | schistosomiasis | broader group/common label | Comparator | Parasitic disease label associated with Group 1 PAH; no genus or species is inferred. | RLS pp. 7, 14 |

## Lecture visuals

> [!example]- Original RLS slides
> ![[Pulmonary/Other/Media/P32/Pulmonary arterial hypertension arteriopathy - RLS p8.webp|720]]
> *P32 RLS, PDF p. 8 · Pulmonary arterial hypertension arteriopathy*
>
> ![[Pulmonary/Other/Media/P32/Right-heart strain on ECG - RLS p23.webp|720]]
> *P32 RLS, PDF p. 23 · Right-heart strain on ECG*
>
> ![[Pulmonary/Other/Media/P32/Central pulmonary-artery enlargement with peripheral pruning - RLS p24.webp|720]]
> *P32 RLS, PDF p. 24 · Central pulmonary-artery enlargement with peripheral pruning*
>
> ![[Pulmonary/Other/Media/P32/Right-ventricular pressure overload on echocardiography - RLS p25.webp|720]]
> *P32 RLS, PDF p. 25 · Right-ventricular pressure overload on echocardiography*
>
> ![[Pulmonary/Other/Media/P32/Mismatched perfusion defects suggesting chronic thromboembolic PH - RLS p27.webp|720]]
> *P32 RLS, PDF p. 27 · Mismatched perfusion defects suggesting chronic thromboembolic PH*
>
> ![[Pulmonary/Other/Media/P32/Survival advantage in long-term CCB responders - RLS p49.webp|720]]
> *P32 RLS, PDF p. 49 · Survival advantage in long-term CCB responders*
>
> ![[Pulmonary/Other/Media/P32/Four therapeutic pathways in PAH - RLS p53.webp|720]]
> *P32 RLS, PDF p. 53 · Four therapeutic pathways in PAH*
>
> ![[Pulmonary/Other/Media/P32/Potts shunt physiology - RLS p60.webp|720]]
> *P32 RLS, PDF p. 60 · Potts shunt physiology*

## Emphasized Exam Content
- **P32-EMPH-01:** The updated PH threshold around 20 mmHg is quiz-relevant; preserve the source's ≥20-versus->20 wording difference.
- **P32-EMPH-02:** Distinguish PH from PAH and pre-capillary from post-capillary physiology; the wrong vasodilator phenotype can cause pulmonary edema.
- **P32-EMPH-03:** Use the five PH groups before treatment.
- **P32-EMPH-04:** V/Q scanning is the most sensitive screening test for chronic thromboembolic disease.
- **P32-EMPH-05:** Echo estimates probability, but RHC confirms the diagnosis and wedge pressure before PAH treatment.
- **P32-EMPH-06:** Risk assessment is multidimensional and treatment aims for a sustained low-risk state.

## Not Required
- **P32-EMPH-07:** Do not memorize every numeric cell in the detailed low-risk table; understand how the variables combine.
- **P32-EMPH-08:** Do not memorize the full medication-grid/treatment-landscape slide; retain the pathway logic and major representative distinctions.

## Processing status
- Source review: complete across 63 RLS slides, 11 transcript pages, and 32 user Lecture Slides pages.
- Source manifest: `Pulmonary/Other/Production/P32 - Pulmonary Hypertension - A Clinical Reasoning Approach/lecture-manifest.json`
- Pictures by Lecture and RLS Picture Quiz provenance revalidated against the renamed external source.
- Last validation: 2026-09-09.

## Related
- [[Pulmonary/Other/Study Material/Study Guide/Pulmonary - Running Study Guide|Pulmonary Running Study Guide]]
- [[How hemodynamics distinguish PH PAH and pre-capillary from post-capillary disease|PH hemodynamics]]
- [[How the five pulmonary hypertension groups organize the differential|Five-group classification]]
- [[How multidimensional risk assessment guides PAH treatment|Risk-guided PAH therapy]]
- [[How pathology and imaging together diagnose and stage pulmonary thromboembolic disease and pulmonary hypertension|Pulmonary vascular integration]]
- [[Sotatercept]]
- [[Pulmonary/Other/Study Material/Topics/Pulmonary - Physiology|Pulmonary - Physiology]] · [[Pulmonary/Other/Study Material/Topics/Pulmonary - Pathology|Pulmonary - Pathology]] · [[Pulmonary/Other/Study Material/Topics/Pulmonary - Diagnostics|Pulmonary - Diagnostics]] · [[Pulmonary/Other/Study Material/Topics/Pulmonary - Clinical|Pulmonary - Clinical]] · [[Pulmonary/Other/Study Material/Topics/Pulmonary - Pharmacology|Pulmonary - Pharmacology]]
