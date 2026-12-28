---
title: NP1.3 - Neurodevelopment, Critical Periods, Malformations, and Neurosurgical Emergencies - Detailed Notes
lecture_id: NP1.3
module: Neuro-Psych
system: Neuro-Psych
exam_unit: Exam 1 Unit 1 - Neuroanatomy, Tracts, PNS, and Neurodevelopment
exam_priority: high
lecturer: Patrick Stanton, PhD; Dr. Kelsman; Jared Passapia, MD
type: detailed-lecture-note
status: complete
source_manifest: Neuro-Psych/Other/Production/NP1.3 - Neurodevelopment, Critical Periods, Malformations, and Neurosurgical Emergencies/lecture-manifest.json
cssclasses:
  - study-guide
---

# NP1.3 — Neurodevelopment, Critical Periods, Malformations, and Neurosurgical Emergencies

> [!summary] Lecture in one minute
> - Visual ocular dominance columns (ODCs) require synchronous patterned binocular input during an early **critical period** driven by **NMDA receptor coincidence detection**, **CaMKII/CREB**, and retrograde **BDNF/TrkB** trophic competition; unlike V1, **somatosensory cortex retains lifelong plasticity** capable of reclaiming territory after transient nerve block or whisker loss.
> - Congenital brain malformations sort by developmental timing: **weeks 0–8** cause organogenesis/neural tube defects (anencephaly, encephalocele, holoprosencephaly), **weeks 9–20** disrupt proliferation and **inside-out migration** (lissencephaly, heterotopia, schizencephaly, focal cortical dysplasia -> epilepsy), and **third-trimester** ischemia causes **periventricular leukomalacia (PVL)** and cerebral palsy.
> - Acute neurosurgical triage follows the **Monro-Kellie doctrine**: emergent decompression is indicated for epidural hematoma with **GCS <9, >30 mL, >15 mm thickness, >5 mm midline shift, or anisocoria**, VP shunt malfunction, pituitary apoplexy, and cauda equina syndrome—whereas uncomplicated radiculopathy or slow-growing extra-axial masses are managed conservatively or electively.

> [!important] Exam & board cues
> - Reverse-suture critical period rule: Suturing the left eye shut at **2 wk** (during critical period) and switching to right-eye closure at **2 mo** (after critical period) leaves **only the right eye responsive**; by contrast, **bilateral lid closure delays** the critical period until both eyes open.
> - NMDA receptor double-gate: At resting potential (~ -70 mV), extracellular **Mg2+** plugs the pore; strong postsynaptic depolarization (~ -40 mV) expels Mg2+ to *unlock* the channel, after which **glutamate** opens it for **Ca2+ influx**.
> - BDNF competition trap: Infusing excess **BDNF/NT-3** or blocking V1 NMDA receptors (**AP5**) abolishes ODC segregation; synchronous firing of the *open* eye releases BDNF to sprout active zones while the deprived eye is pruned.
> - CMV vs Toxoplasmosis: Congenital **CMV** causes microcephaly, **periventricular calcifications**, and **sensorineural hearing loss**; **toxoplasmosis** causes **diffuse calcifications**, obstructive hydrocephalus, and **chorioretinitis**.
> - Pediatric vs adult increased ICP: Adults/children show papilledema, **CN VI palsy**, setting-sun eyes, and **Cushing triad** (HTN, bradycardia, irregular breathing); infants show **bulging anterior fontanelle**, splayed sutures, and accelerating **head circumference**.
> - Post-craniotomy seizure/coma workup: Treat ABCs and **empiric IV lorazepam** in parallel with **STAT head CT**, CBC, ABG, electrolytes, and medication review—never delay seizure control waiting for imaging.

> [!note] Source coverage
> Synthesizes LBB11 (Critical Periods in Development and Plasticity), LBB12 (Prenatal and Postnatal Brain Abnormalities), and LBB13 (Neurosurgical Emergencies) complete transcripts and learning objectives. Because the LBB11 (10 MB), LBB12 (4.4 MB), and LBB13 (>12.5 MB, 14.8 MB) slide decks are image-heavy without extractable slide text, imaging pearls and case details are derived directly from faculty explanations and verified vault media.

---

## Critical Periods & Activity-Dependent Synaptic Plasticity (LBB11)

### Ocular Dominance Columns & Hubel–Wiesel Deprivation Rules

Before the eyes open, chemical guidance cues establish coarse retinotopy from each retina through adjacent columns of the lateral geniculate nucleus (LGN) up to primary visual cortex (V1, striate cortex), with massive binocular overlap. Once patterned visual input begins, synchronous firing from corresponding retinal points refines V1 into alternating left-eye and right-eye **ocular dominance columns (ODCs)**, separated by **binocular boundary zones** (mediating stereopsis) and sharpened by lateral collateral inhibition.

- Radiolabeled tracing: Injecting tritiated amino acids into one eye results in anterograde transport to LGN and V1, producing alternating bright/dark ODC stripes by 6–13 weeks in kittens (from overlap at eye opening ~10 days).
- Monocular deprivation: Suturing one eye shut during the **critical period** (~10 days to 3–6 weeks in kittens) causes the non-deprived eye to win synaptic competition, expanding its axonal arbors while pruning deprived-eye terminals (**ocular dominance shift**). Adult monocular closure produces no ODC shift.
- Binocular deprivation: Suturing *both* eyes shut keeps V1 in a latent plastic state; opening both eyes weeks later (e.g., day 50) still permits normal ODC formation.
- Reverse-suture exam vignette: If the left eye is sutured shut at 2 weeks and reopened at 2 months while suturing the right eye shut, **only the right eye responds to light** because the critical period closed before the left eye received input.

| Visual Perturbation | Timing | Anatomical & Functional V1 Outcome |
|---|---|---|
| Normal binocular vision | Critical period | Alternating ODCs with **binocular border neurons** supporting depth perception |
| Monocular deprivation | Critical period | Open eye captures V1; deprived eye synapses pruned (amblyopia) |
| Monocular deprivation | Adulthood | No ODC shift; maps already structurally consolidated |
| Binocular deprivation -> delayed opening | Extended window | Critical period waits; normal ODCs develop once both eyes open |
| Early strabismus | Critical period | Misaligned eyes never fire synchronously -> strict monocular columns with **no binocular neurons** |

Higher-order cortical plasticity persists beyond V1: adults with childhood strabismus who undergo extraocular muscle realignment initially experience diplopia from two misaligned V1 maps, then **higher visual areas** fuse perception over weeks (though binocular depth perception remains absent and diplopia returns with fatigue). Similarly, adults wearing upside-down inverting prism glasses (NIH experiments) adapt perceptually over weeks, whereas arbitrary rotational shifts are far harder to learn.

### NMDA Coincidence Detection, LTP/LTD & BDNF Competition

Unlike the neuromuscular junction (NMJ)—where high-frequency tetanus yields only transient (~1 min) post-tetanic potentiation so motor execution stays faithful—central glutamatergic synapses undergo persistent **long-term potentiation (LTP)** and **long-term depression (LTD)** to rewire microarchitecture.

1. Fast basal transmission: Glutamate opens **AMPA receptors** (Na+ influx, K+ efflux), depolarizing the spine.
2. Voltage-dependent Mg2+ unblock: At resting potential (~ -70 mV), extracellular **Mg2+** lodges in the **NMDA receptor** pore like a cork. Convergent synchronous inputs (e.g., in-phase firing from both eyes) depolarize the postsynaptic cell to ~ -40 mV, electrostatically expelling Mg2+ without opening the channel.
3. Coincidence-gated Ca2+ influx: Only synapses simultaneously releasing **glutamate** onto unlocked NMDARs gate **Ca2+ influx**.
4. Kinases vs phosphatases: High Ca2+ influx (high-frequency / in-phase stimulation -> **LTP**) activates **Ca2+/calmodulin-dependent kinase (CaMKII)**, PKC, and PKA -> rapid postsynaptic AMPA insertion, retrograde **nitric oxide (NO)** signaling, and **CREB** phosphorylation driving nuclear gene transcription. Modest Ca2+ influx (low-frequency / out-of-phase stimulation during hyperpolarization -> **LTD**) preferentially activates **phosphatases**, dephosphorylating targets and weakening synapses. Zero activity causes neither LTP nor LTD.
5. Retrograde trophic capture (BDNF / NT-3): CREB transcribes **pro-BDNF**, which travels to the dendritic spine, is cleaved, and is released upon NMDAR activation to bind presynaptic **TrkB receptors**, activating MAP kinase to insert more **SNARE proteins** and enlarge active zones (blocked by **anisomycin**, a protein synthesis inhibitor).

- Experimental pharmacology: Infusing the NMDAR antagonist **AP5 (or AP3)** into one V1 hemisphere blocks ODC segregation despite normal upstream LGN mapping. Paradoxically, infusing excess exogenous **BDNF or NT-3** into V1 also prevents ODC formation (yielding an unsegregated "schmear") because both eyes are rescued instead of competing.
- Classic board mechanism check: In monocular deprivation, V1 synapses from the deprived eye are replaced because **synchronous firing of open-eye axons releases BDNF** that stabilizes and expands open-eye terminals, whereas inactive deprived-eye inputs fail to trigger BDNF capture and retract.

### Lifelong Somatosensory Plasticity & Rehabilitation

Unlike V1, **primary somatosensory cortex** (postcentral gyrus, digit maps, rodent **barrel cortex**) retains plasticity throughout life so animals can adapt after digit loss, nerve injury, or whisker plucking.

- Unmasking + NMDAR rewiring: Median nerve section, digit amputation, finger casting, or whisker removal triggers *immediate* cortical takeover by adjacent digits/whiskers via disinhibition of pre-existing **silent collateral synapses**, followed by NMDAR-dependent BDNF competition and sprouting (blocked by AP5).
- Reversibility & phantom limb: Removing a finger cast or regrowing a plucked whisker allows the original input to **reclaim its cortical map**. In **phantom limb syndrome**, touching the amputation stump activates proximal nerves projecting into the preserved cortical hand map.
- Clinical stroke rehabilitation: Trackball training in monkeys expands finger territory; conversely, after motor/sensory cortex stroke, **restraining the intact arm** forces intensive practice of the paretic limb so the healthy hand cannot win NMDAR/BDNF competition for peri-infarct cortex (constraint-induced movement therapy).

---

## Prenatal & Postnatal Brain Abnormalities (LBB12)

Malformation pattern is governed by **developmental timing**: embryonic insults (weeks 0–8) alter gross organogenesis, fetal insults disrupt proliferation, **inside-out migration** (weeks 9–20), or third-trimester wiring/myelination, and postnatal injuries leave fluid-filled **cystic cavities** rather than glial scars because neonatal brains are water-rich and largely unmyelinated (myelination continues to ~age 25).

- Quick neuroimaging rule: On **T2 MRI**, **fluid/CSF is bright** and myelin/fat is dark—ideal for unmyelinated infants; on **T1 MRI**, **fat/myelin is bright** and CSF is dark; on CT, bone, acute blood, and calcium are bright.

### Embryonic & Fetal Structural Malformations

| Stage & Window | Disorder / Mechanism | Imaging & Key Pathophysiologic Features | Clinical Presentation & Management |
|---|---|---|---|
| Embryonic (0–8 wk) | Anencephaly | Severe rostral NTD (**prosencephalon** fails to develop); absent forebrain on prenatal ultrasound | Intact brainstem neonatal reflexes briefly, incompatible with sustained life; **folate** prevents NTDs |
| Embryonic (0–8 wk) | Encephalocele (meningoencephalocele) | Cranial defect (most often occipital; **temporal lobe** defects cause epilepsy) with herniated brain/meninges | Compatible with life; surgically repairable; look for temporal encephaloceles in refractory epilepsy |
| Embryonic (0–8 wk) | Holoprosencephaly (HPE) | Prosencephalon fails to cleave into two hemispheres: **alobar** (worst: single ventricle, no falx) -> semilobar -> lobar | Large chromosomal deletions, maternal diabetes, alcohol; **midline defects** (**cyclopia**, cardiac anomalies) |
| Early Fetal (Proliferation / Destruction) | Microcephaly vs Craniosynostosis | Primary (low neuron count: chromosomal, FAS, diabetes) vs secondary (**Zika**, hypoxia, mitochondrial). **Craniosynostosis** = normal brain restricted by fused sutures | Small head usually reflects small brain except craniosynostosis (requires neurosurgical suture release) |
| Early Fetal (Proliferation / Flow) | Macrocephaly, Aqueductal Stenosis & Hemimegalencephaly | Familial (>99th percentile; check parents, recall 1960s white-boy growth curves); **aqueductal stenosis** dilates lateral + 3rd ventricles; **hemimeg** enlarges one hemisphere + gyri with midline shift | Aqueductal stenosis -> **obstructive hydrocephalus** (endoscopic opening/shunt). Hemimeg -> contralateral spasticity + severe focal epilepsy |
| Early Fetal (1st Trimester) | Dandy-Walker Malformation | **Vermian agenesis/hypoplasia** + **massive cystic enlargement of 4th ventricle** into posterior fossa (hemispheres preserved) | May be **asymptomatic until adulthood** (incidental MRI); always screen for coexisting anomalies |

![[Neuro-Psych/Other/Media/Chiari-2-Malformations.webp|740]]
*Bootcamp diagram of Chiari II malformation showing neural tube defect (myelomeningocele) paired with small posterior fossa crowding, caudal brainstem/cerebellar tonsillar displacement through the foramen magnum, and obstructive hydrocephalus—complementing LBB12–LBB13 neural tube, CSF obstruction, and herniation principles.*

### Neuronal Migration (Weeks 9–20), TORCH & Third-Trimester Wiring

Progenitor cells proliferate around the ventricles and migrate radially outward in an **inside-out sequence** (deep layers settle first; late insults spare deep layers and distort the superficial cortex). Because aberrant cortical wiring short-circuits easily, **epilepsy is the common denominator across migration disorders**.

| Timing / Category | Disorder | Pathologic & Radiologic Signature | Clinical Clues |
|---|---|---|---|
| Migration (9–20 wk) | Lissencephaly / Pachygyria | Smooth ("bald") cortex or broad flat gyri (resembles normal 2nd-trimester fetal brain) | Early **infantile spasms** progressing to **Lennox-Gastaut syndrome (LGS)** and severe delay |
| Migration (9–20 wk) | Gray matter heterotopia | Arrested cortical neurons in white matter: subependymal/periventricular nodules vs broad subcortical band | Periventricular often incidental on migraine MRI; subcortical causes **refractory epilepsy** |
| Migration (9–20 wk) | Schizencephaly | Full-thickness **gray-matter–lined cleft** ("fjord") from ventricle to pia (sporadic: tobacco, alcohol, infection) | Focal seizures / epilepsy and motor deficits matching cleft location |
| Migration (9–20 wk) | Polymicrogyria | Excessive tiny gyri creating blurred cortical ribbon; often co-occurs with lissencephaly/Dandy-Walker | Epilepsy and developmental delay |
| Migration (9–20 wk) | Focal Cortical Dysplasia (FCD) | Focal disorganized cortex (Types I, IIa, IIb; IIb shows **transmantle track** from ventricle + blurred gray-white junction) | Major cause of **surgically curable focal epilepsy** (often subtle/MRI-negative) |
| Migration / Fetal | Congenital CMV | Microcephaly, **periventricular CT calcifications**, hydrocephalus ex vacuo | **Most common cause of congenital/acquired sensorineural hearing loss** + epilepsy/delay |
| Migration / Fetal | Congenital Toxoplasmosis | Maternal cat litter exposure -> **diffuse parenchymal calcifications**, obstructive **hydrocephalus** | **Chorioretinitis**, hydrocephalus, developmental delay |
| 3rd Trimester Wiring | Periventricular Leukomalacia (PVL) | Hypoxic-ischemic white-matter softening/cysts in **preterm infants (<34 wk, peak ~30 wk)** (e.g., maternal sepsis) | **Most common cause of cerebral palsy (CP)** (static motor weakness/spasticity; symptoms emerge as milestones require myelination) |
| 3rd Trimester Wiring | Corpus Callosum Agenesis (ACC) | Complete early ACC vs isolated partial dysgenesis (thin/incomplete callosum on sagittal MRI) | Complete ACC often syndromic (ID, seizures); isolated partial dysgenesis frequently **asymptomatic** |

### Postnatal Neonatal Brain Insults

- Germinal Matrix / Intraventricular Hemorrhage (GMH/IVH): Friable subependymal germinal matrix capillaries rupture in **premature neonates (~28 wk)** during blood pressure fluctuations; screened by **head ultrasound through the anterior fontanelle**. Grade I (germinal matrix only) -> Grade II (intraventricular without dilation) -> Grade III (ventricular dilation) -> Grade IV (parenchymal extension) -> CP, epilepsy, and post-hemorrhagic hydrocephalus (clot obstructs CSF outflow).
- Hypoxic-Ischemic Encephalopathy (HIE): Global hypoxia in **full-term (40 wk) neonates** (e.g., placental abruption) destroys metabolically active **basal ganglia** and cortex, leaving cystic encephalomalacia. **Therapeutic hypothermia (32–34 °C)** improves survival and neurologic preservation; mild–moderate HIE shows high neuroplastic recovery with intensive family stimulation.
- Kernicterus & Perinatal Stroke: Unconjugated hyperbilirubinemia stains basal ganglia yellow unless treated with **UV phototherapy** (preventing CP/deafness). Perinatal stroke (e.g., cystic left MCA infarct) frequently stems from physiological **placental clotting at birth** embolizing via fetal/cardiac shunts, congenital heart disease, or prothrombotic states.

---

## Neurosurgical Emergencies & Spine Triage (LBB13)

The central surgical principle is **mass effect**: under the Monro-Kellie doctrine (skull holds fixed brain + CSF + blood with ~100–120 mL buffering reserve), once compensation fails, **small volume increments spike ICP exponentially**—and conversely, removing a small hematoma volume drops ICP precipitously.

### Intracranial Hemorrhage, Elevated ICP & Craniectomy

- Imaging choice: **Non-contrast head CT** is fast and sensitive for acute **hyperdense blood** and midline shift in trauma; MRI defines parenchymal lesions, vasogenic edema (T2), and eloquent anatomy (T1 central sulcus omega hand knob).
- Hematoma compartments: Epidural (between skull and dura), subdural (bridging veins beneath dura), intraparenchymal (IPH), and subarachnoid (SAH).
- Epidural hematoma surgical thresholds: Operate emergently for **GCS <9**, hematoma volume **>30 mL (cc)**, **anisocoria** (blown CN III pupil from uncal compression), thickness **>15 mm**, or **midline shift >5 mm** (watch **temporal EDH** and bleeding disorders like hemophilia closely). Small EDHs without deficit or shift (e.g., GCS 14) warrant close observation.
- Diffuse injury & refractory ICP (**normal <22 mmHg**): Medical escalation includes HOB elevation, loosening tight C-collars, **bedside EVD (ventriculostomy)** to drain CSF, **mannitol or hypertonic saline**, hypothermia, and **barbiturates**/sedation to lower metabolic demand. **Decompressive craniectomy** removes a **~12 cm bone flap** and opens dura so brain swells outward (**primary** upfront if **midline shift >5 mm** in trauma; **secondary** if ICP stays >22 mmHg despite medical therapy).
- Post-craniotomy unresponsiveness + gaze deviation + seizure: Loss of consciousness requires bilateral cortex, bilateral thalami, or brainstem disruption. Work up structural (post-op hematoma on CT, large-vessel stroke on MRI, DAI in high-energy trauma) and non-structural (opioid bolus -> **naloxone**, hypercarbia on ABG, hypoperfusion/MI on BP/ECG/troponin, seizure) causes *while* protecting ABCs and giving **empiric IV lorazepam (Ativan)** -> second-line ASMs before waiting for CT results.

### Hydrocephalus, VP Shunt Malfunction & Pituitary Apoplexy

Hydrocephalus (~1 in 1,000 births) is a **clinical diagnosis** (ventriculomegaly *plus* elevated ICP), distinct from **ventriculomegaly ex vacuo** (enlarged ventricles passively filling post-stroke atrophy at normal pressure).

- Pediatric vs Infant ↑ ICP: Older children/adults exhibit papilledema, CN III palsy (blown pupil, ptosis), **CN VI palsy** (long intracranial path makes CN VI sensitive to global ICP), **setting-sun eyes** (upgaze limitation), **Cushing triad** (hypertension + bradycardia + altered respirations), lethargy, vomiting, and posturing. Infants with open sutures show a **tense/bulging anterior fontanelle**, splayed sutures, **rapid head circumference growth**, irritability, poor feeding, and apneic/bradycardic spells.
- VP shunt evaluation & management: Catheter typically enters right frontal (anterior to coronal suture, sparing motor strip and left language cortex) or occipital horn -> pressure-regulated pop-off valve -> peritoneal (or pleural/atrial) cavity. **~40% fail within 1–2 years** (kink, disconnection, occlusion, or overdrainage causing subdural hematoma/hygroma). Workup combines history (parents recognize prior failure symptoms), tubing exam (fluid tracking/leak), head CT (larger ventricles than baseline are pathognomonic, though stiff ventricles can fail without enlarging), shunt series X-rays, shunt reservoir tap (opening pressure + CSF Gram stain/culture/counts), and abdominal imaging + WBC/ESR/CRP/procalcitonin for **infected abdominal pseudocyst**. Mechanical failure -> revise blocked segment; **infection** -> **remove all hardware** + temporary **EVD** + IV antibiotics -> replace after clearance.
- Pituitary apoplexy (40yo sudden headache, vision loss, CN III palsy): Acute hemorrhage/infarction into a sellar mass compresses the **optic chiasm** and **cavernous sinus** (CN III, **CN VI [most medial]**, CN IV). Requires urgent **transsphenoidal endoscopic decompression** (unlike medically responsive prolactinoma or slow radiation) with Endocrinology (**panhypopituitarism**, critical **DDAVP/vasopressin** replacement), Ophthalmology, and ENT co-management.

### Spinal Emergencies vs Conservative Back Pain

| Clinical Scenario | Localization & Hallmark Signs | Management Strategy |
|---|---|---|
| Cervical/Thoracic Myelopathy | Cord compression (T2 cord signal change, retropulsed fracture, stenosis) -> hand clumsiness, gait imbalance, **UMN hyperreflexia** | Surgical decompression (+/- realignment and pedicle-screw/cage fusion if unstable) |
| Conus Medullaris Syndrome | Cord termination compression -> symmetric **saddle anesthesia**, early bowel/bladder dysfunction, mixed UMN/LMN | **Neurosurgical emergency** — urgent decompression |
| Cauda Equina Syndrome | Lumbar disc/mass compressing roots below conus -> **saddle anesthesia**, asymmetric LE weakness (e.g., ankle drop), bowel/bladder dysfunction | **Neurosurgical emergency** — immediate ED MRI and urgent decompression |
| Lumbar Stenosis (Neurogenic Claudication) | Degenerative spondylosis/ligament thickening -> leg/back pain walking **relieved by leaning forward ("shopping cart sign")** | Conservative care first; elective decompression if progressive/refractory |
| Uncomplicated Radiculopathy | Foraminal stenosis or small disc herniation -> dermatomal pain/paresthesia **without weakness or incontinence** | **No emergency ED transfer**: rest, PT, NSAIDs, muscle relaxant, epidural/foraminal steroid injection; refer if progressive deficit |

Spine instability causes **mechanical pain worse upright/loaded and improved supine** (or acute traumatic kyphotic malalignment). Slow-growing extra-axial tumors (e.g., large bifrontal meningioma) in an intact outpatient do not require emergency surgery because the brain adapts gradually, whereas acute LOC or new focal deficits demand immediate intervention.

---

## Lecture Slide Visuals

| ![[Neuro-Psych/Other/Media/NP1.3/LBB11 Critical Periods in Development and Plasticity Notes - EM (p26).webp\|340]] | ![[Neuro-Psych/Other/Media/NP1.3/LBB13 Neurosurgical Emergencies Notes - Diagram (p2).webp\|340]] |
|---|---|
| *Lecture Slides, NP1.3 · LBB11 Critical Periods in Development and Plasticity Notes, p. 26* | *Lecture Slides, NP1.3 · LBB13 Neurosurgical Emergencies Notes, p. 2* |

| ![[Neuro-Psych/Other/Media/NP1.3/Epidural hematoma (EDH) - Histology (p8).webp\|340]] | ![[Neuro-Psych/Other/Media/NP1.3/LBB13 Neurosurgical Emergencies Notes - Diagram (p10).webp\|340]] |
|---|---|
| *Lecture Slides, NP1.3 · Epidural hematoma (EDH), p. 8* | *Lecture Slides, NP1.3 · LBB13 Neurosurgical Emergencies Notes, p. 10* |

| ![[Neuro-Psych/Other/Media/NP1.3/LBB13 Neurosurgical Emergencies Notes - Diagram (p17).webp\|340]] | ![[Neuro-Psych/Other/Media/NP1.3/LBB13 Neurosurgical Emergencies Notes - Diagram (p18).webp\|340]] |
|---|---|
| *Lecture Slides, NP1.3 · LBB13 Neurosurgical Emergencies Notes, p. 17* | *Lecture Slides, NP1.3 · LBB13 Neurosurgical Emergencies Notes, p. 18* |

| ![[Neuro-Psych/Other/Media/NP1.3/LBB13 Neurosurgical Emergencies Notes - Diagram (p21).webp\|340]] | ![[Neuro-Psych/Other/Media/NP1.3/Remove and replace infected shunt - Diagram (p32).webp\|340]] |
|---|---|
| *Lecture Slides, NP1.3 · LBB13 Neurosurgical Emergencies Notes, p. 21* | *Lecture Slides, NP1.3 · Remove and replace infected shunt, p. 32* |

| ![[Neuro-Psych/Other/Media/NP1.3/LBB13 Neurosurgical Emergencies Notes - Diagram (p36).webp\|340]] | ![[Neuro-Psych/Other/Media/NP1.3/LBB13 Neurosurgical Emergencies Notes - Diagram (p48).webp\|340]] |
|---|---|
| *Lecture Slides, NP1.3 · LBB13 Neurosurgical Emergencies Notes, p. 36* | *Lecture Slides, NP1.3 · LBB13 Neurosurgical Emergencies Notes, p. 48* |

## Navigation

- Hub & Index: [[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]] · [[Neuro-Psych/Lecture/Lecture Index|Lecture Index]]
- Study Guides: [[Neuro-Psych/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]] · [[Neuro-Psych/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- Sibling Lectures: [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes|NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders]] · [[Neuro-Psych/Lecture/NP1.4 Receptor Theory, Neurotransmitters, Reticular Formation, and Anesthetics - Detailed Notes|NP1.4 Receptor Theory, Neurotransmitters, Reticular Formation, and Anesthetics]]
- Conditions & Integration: [[Neuro-Psych/Study Material/Conditions/Comparator/CNS Infections, Demyelination, Neuro-Oncology, and Neurocritical Care|CNS Infections, Demyelination, Neuro-Oncology, and Neurocritical Care]] · [[Neuro-Psych/Study Material/Integration/From Neurologic Deficit to Spinal Cord, Brainstem, and Cortical Localization|From Neurologic Deficit to Spinal Cord, Brainstem, and Cortical Localization]]
