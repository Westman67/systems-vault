---
title: NP1.4 - Receptor Theory, Neurotransmitters, Reticular Formation, and Anesthetics - Detailed Notes
lecture_id: NP1.4
module: Neuro-Psych
system: Neuro-Psych
exam_unit: Exam 1 Unit 2 - Brainstem, Cortex, Vascular, Infectious, and Autoimmune Neuro
exam_priority: high
lecturer: Dr. C. Andrew Powers; Dr. Leonard
type: detailed-lecture-note
status: complete
source_manifest: Neuro-Psych/Other/Production/NP1.4 - Receptor Theory, Neurotransmitters, Reticular Formation, and Anesthetics/lecture-manifest.json
cssclasses:
  - study-guide
---

# NP1.4 — Receptor Theory, Neurotransmitters, Reticular Formation, and Anesthetics

> [!summary] Lecture in one minute
> - Pharmacodynamics separates **potency (EC50)**, **affinity (Kd)**, and **efficacy (Emax)**: competitive antagonists shift EC50 right without altering Emax, **irreversible antagonists** reduce Emax without altering EC50, **partial agonists** blunt full agonists while capping Emax, **inverse agonists** lower constitutive basal activity, and allosteric modulators tune endogenous gain.
> - Fast CNS excitation uses AMPA/kainate (Na+/K+) and **NMDA** coincidence detectors (**Mg2+ block** + glycine/D-serine); fast inhibition uses **GABA-A** and **glycine** Cl- channels. Presynaptic SNAREs and reversible proton/Na+-coupled transporters are targets of botulinum/tetanus toxins, cocaine, amphetamines, MDMA, TCAs, and SSRIs.
> - The reticular formation spans three brainstem columns (raphe, magnocellular, parvocellular) driving **ARAS** wakefulness via monoamines (silent in REM) and **cholinergic LDT/PPT/basal forebrain** neurons (active in waking and REM), all inhibited by **VLPO GABA/galanin** neurons.
> - Inhalational anesthetic potency is inverse to **MAC**, onset/recovery speed is inverse to the **blood:gas partition coefficient**, and single-bolus IV anesthetic recovery reflects **redistribution** out of the brain rather than metabolism.

> [!important] Exam & board cues
> - Antagonism curves: Competitive (propranolol, atropine, ubrogepant, flumazenil, naloxone) -> Emax unchanged, **EC50 right**; irreversible (phenoxybenzamine pre-op for pheochromocytoma) -> **Emax falls**, EC50 unchanged, requires new receptor synthesis; **functional** (albuterol in asthma, IV diazepam in status epilepticus, IM haloperidol for agitation) opposes via a distinct receptor.
> - Botulinum vs tetanus: **Botulinum** cleaves SNAREs at the NMJ -> **flaccid paralysis**; **tetanus** travels **retrogradely** to cleave SNAREs on spinal GABA/glycine inhibitory terminals -> **rigid paralysis** (*risus sardonicus*).
> - Transporter pharmacology: Cocaine blocks DAT/NET/SERT; **amphetamines** (DAT) and **MDMA** (SERT) collapse the **VMAT H+ gradient** and force plasma-membrane transporters into **reverse efflux**; low extracellular Na+ in stroke reverses **EAAT2**.
> - Metabotropic K+ rules: M2/M4 ACh, 5-HT1A, D2/4, alpha-2, and mu-opioid receptors open **GIRK** channels (slow IPSP); NE via beta/cAMP/PKA closes Ca2+-activated **I_AHP** channels, **decreasing spike frequency adaptation** during arousal.
> - Behavioral state & Percheron stroke: LC (NE) and raphe (5-HT) stop firing in REM, whereas **LDT/PPT (ACh)** fire in **waking and REM**; **Artery of Percheron** occlusion causes bilateral paramedian thalamic/ARAS coma missed on CT/CTA until **MRI** (<4 h tPA window).
> - Anesthetics: **Ketamine** (NMDA NAM, ↑ BP/HR, bronchodilator, intact airway) fits hypotensive trauma/asthma or pediatric burns; **etomidate** preserves cardiac hemodynamics; **propofol** blocks baroreflexes (hypotension); volatiles + succinylcholine trigger **malignant hyperthermia** -> **cooling + dantrolene**.

> [!note] Source coverage
> Synthesizes LBB15 (Receptor Theory), LBB16 (Neurotransmitters), LBB17 (Reticular Formation), LBB28 (Inhalational Anesthetics), and LBB29 (Intravenous Anesthetics) transcripts, plus LBB16–LBB17 learning objectives, lecture notes, practice questions, and the Sleeping Wife case. Partial slide decks for LBB15–LBB17 (4.8–9.8 MB) are fully supplemented by complete transcripts and student notes.

---

## Receptor Theory & Pharmacodynamics (LBB15)

Selective drug binding depends on **multiple weak hydrogen bonds and dipole interactions** within a complementary 3D hydrophobic/ionic pocket plus rotational flexibility—giving higher specificity than isolated ionic attraction. Receptors sit at femtomolar levels (~1,000–1,000,000-fold below drug concentrations), so drugs bind reversibly in equilibrium and often achieve maximal effect with small receptor occupancy (**spare receptors** and cascade amplification).

- Potency vs affinity vs efficacy: **EC50** (potency) is the concentration yielding 50% maximal effect (shaped *in vivo* by oral bioavailability); **Kd** (affinity) is 50% occupancy (`Kd ≈ EC50` in ideal bioassays); **Emax** (efficacy) is maximal response.
- Receptor dynamics: Chronic agonists trigger GPCR C-terminal phosphorylation and uncoupling (desensitization/downregulation), whereas chronic antagonists trigger **receptor upregulation** (e.g., beta-blockers).

| Ligand Class | Emax | EC50 | Mechanism & Clinical Prototypes |
|---|---|---|---|
| Full agonist | 100% | Baseline | Stabilizes active receptor state |
| Partial agonist | **<100%** | Matches Kd | Activates alone *and* **blocks full agonists**; less receptor up/downregulation (psilocybin at 5-HT2A; partial beta-agonists limit cardiac O2 use) |
| Competitive antagonist | Unchanged | **Shifts right** | Most common clinically; surmountable (propranolol/metoprolol, atropine/tiotropium/oxybutynin, **ubrogepant** [CGRP], haloperidol [D2], flumazenil, naloxone) |
| Non-competitive / Irreversible | **Decreases** | Unchanged | Covalent alkylation until new receptor synthesis (**phenoxybenzamine** pre-op in **pheochromocytoma**) |
| Functional antagonist | **Decreases** | Unchanged | Opposes via a **distinct receptor** while present (albuterol in asthma, IV diazepam in status epilepticus, IM haloperidol circuit sedation) |
| Inverse agonist | **Below basal** | Varies | Suppresses **constitutive basal activity** (central 1st-gen H1 antihistamines cause sedation; competitive blockers do not lower basal tone) |
| Allosteric modulator (PAM / NAM) | Tunes gain | Shifts curve | Non-orthosteric site modulates endogenous ligand (benzos/ethanol = GABA-A PAM; **memantine** = NMDA NAM) |

- Therapeutic index (**TI = TD50 / ED50**): Wide margins (penicillin) contrast with narrow ones (warfarin), but **TD50/ED50 misleads** when shallow dose–response curves overlap (`TD1/ED50` better reflects toxicity). No single authoritative TI list replaces clinical titration; likewise, biologics (monoclonal antibodies, decoy receptors) carry batch heterogeneity complicating biosimilars vs small molecules.

![[Neuro-Psych/Other/Media/GABA-A-Receptor-Modulators.webp|740]]
*Orthosteric GABA binding (beta–alpha interface) vs positive allosteric modulation by benzodiazepines (alpha–gamma interface, antagonized by flumazenil), barbiturates (transmembrane duration prolongation), etomidate, and zolpidem (Bootcamp.com).*

---

## Neurotransmitters, Synaptic Machinery & Integration (LBB16)

### Intercellular Signaling, Vesicular Packaging & Uptake

CNS signaling splits into **point-to-point** wiring (predominantly chemical synapses; electrical **gap junctions / connexins** link glia and synchronize cortical inhibitory interneurons at ~40 Hz during focused attention) and **volume ("soup") signaling** (paracrine diffusion of lipophilic NO, CO, and retrograde endocannabinoids via CB1/CB2 GPCRs; blood-borne endocrine hormones; and activity-induced drops in extracellular Na+/Ca2+ or rises in K+ and H+). Establishing a neurotransmitter requires presynaptic presence, Ca2+-dependent release, identity of action, and removal.

In the **tripartite synapse** (presynaptic + postsynaptic + astrocytic wrap), glutamate cannot cross the BBB: glia supply glutamine, which terminals convert back via **mitochondrial glutaminase**. Small-molecule transmitters pack into vesicles (~100 mM) via reversible H+ antiporters powered by a **v-ATPase proton pump**: VGlut (Glu), VGAT (GABA, glycine), **VMAT** (broadly loads DA, NE, E, 5-HT, histamine, even GABA), and VAChT (ACh).

- SNARE exocytosis & toxins: Vesicular synaptobrevin docks with plasma-membrane syntaxin and SNAP-25; Ca2+ binds vesicular **synaptotagmin** (EF-hand sensor) to trigger pore fusion. Botulinum toxins (A–G) cleave NMJ SNAREs -> **flaccid paralysis** (used therapeutically for post-stroke spasticity, dystonia, lip-flip). Tetanus toxin (tetanospasmin) enters the NMJ, undergoes **retrograde transport**, binds gangliosides on spinal GABA/glycine inhibitory terminals, and cleaves their SNAREs -> unopposed motor firing (**rigid paralysis**, opisthotonus, *risus sardonicus*; prevented by vaccination).
- Plasma-membrane uptake transporters (EAAT2 Na+-coupled on glia; DAT, NET, SERT, GAT, GlyT, choline transporter Na+/Cl--coupled on terminals): Substrate-selective and reversible—extracellular Na+ loss in stroke or trauma reverses **EAAT2** to release excitotoxic glutamate.

| Drug | Transporter / Target | Mechanism & Synaptic Outcome |
|---|---|---|
| Cocaine | DAT (also NET, SERT) | Competitive reuptake blockade -> prolongs extracellular DA/NE/5-HT |
| Amphetamines | **DAT substrate + VMAT** | Enters via DAT, collapses vesicular H+ gradient / inhibits VMAT -> cytosolic DA **reverses DAT** efflux |
| MDMA (Ecstasy) | **SERT substrate + VMAT** | Collapses vesicular H+ gradient -> cytosolic 5-HT **reverses SERT** efflux (weaker NE/DA) |
| TCAs | NET & SERT | Inhibit reuptake; secondary amines (**desipramine**) favor NET, tertiary (**clomipramine**) block both |
| SSRIs (fluoxetine, paroxetine) | SERT | Selective 5-HT reuptake inhibition |

![[Neuro-Psych/Other/Media/5-HT-2A.webp|740]]
*Synaptic targets across serotonergic transmission: MDMA (VMAT2 reversal), SSRI/SNRI/TCA (SERT blockade), MAOI/RIMA, and 5-HT2A partial agonists (LSD, psilocybin) vs antagonists.*

### Ionotropic Glutamate, GABA-A/Glycine & Synaptic Integration

| Feature | Non-NMDA (AMPA / Kainate) | NMDA Receptor | GABA-A & Glycine Receptors |
|---|---|---|---|
| Structure & ions | Tetrameric; **Na+, K+** (reverses ~0 mV) | Tetrameric; **Na+, K+, Ca2+** | Pentameric; **Cl-** (reverses ~ -80 to -82 mV) |
| Kinetics & voltage | Fast; **non-rectifying** (opens at all Vm) | Slower than AMPA; **rectifying** (**Mg2+ block** at rest) | Fast IPSPs (at **Vm = -120 mV**, opening Cl- *depolarizes* toward -80 mV) |
| Co-transmitter & drugs | None; blocked by CNQX | Needs astrocyte **glycine or D-serine**; blocked by APV | GABA-A: benzos/barbs enhance current; **picrotoxin/bicuculline** = convulsants. Glycine (spinal cord): **strychnine** = spasms |
| Functional role | Drives routine EPSPs | **Coincidence detector** (Glu + ~30 mV depolarization) -> plasticity | Prevents runaway cortical/spinal excitation |

![[Neuro-Psych/Other/Media/Drug-MoA-at-synapses.webp|740]]
*Excitatory glutamatergic (AMPA/kainate/NMDA) vs inhibitory GABAergic (GABA-A Cl- channel) synaptic pharmacology, including modulators featured here and in Exam 2 antiseizure therapy.*

- NMJ vs CNS summation: Skeletal muscle gets 1 excitatory motor axon with hundreds of active zones (**>30 mV unitary EPP**, high safety factor, no summation needed). CNS neurons integrate >100–1,000s of excitatory/inhibitory inputs of **<1 mV unitary EPSP** each, requiring spatial/temporal summation at the **axon initial segment**.

### Metabotropic GPCRs & Neuropeptide Co-Transmitters

Seven-transmembrane **GPCRs** signal over hundreds of milliseconds to tens of seconds (~50% of prescription drugs target GPCRs), supporting amplification, divergence, convergence, cross-coupling, and gene expression:

- GIRK opening (slow IPSP): M2/M4 ACh, 5-HT1A, D2/D4, alpha-2, and mu-opioid receptors liberate **G-beta/gamma** to open inward-rectifying K+ channels, hyperpolarizing neurons and lowering membrane resistance.
- I_AHP inhibition (arousal modulation without changing resting Vm): Ca2+-activated K+ (**I_AHP**) channels open only after spike-driven Ca2+ influx, causing **spike frequency adaptation (SFA)**. During attention, NE acts on beta receptors -> AC -> cAMP -> PKA in hippocampal pyramidal neurons to turn off I_AHP, **decreasing SFA** so cells fire continuously to support memory encoding.
- Small molecules vs neuropeptides: Small molecules are synthesized/packaged into small clear vesicles docked at active zones (released by single spikes). **Neuropeptides** (Substance P, vasopressin, oxytocin, VIP, NPY, endorphins/enkephalins, orexin/hypocretin) are translated in the **soma** as pre-propeptides, cleaved by convertases in the Golgi, carried in **large dense-core vesicles** away from active zones, and require **repetitive firing (bulk Ca2+)** to act over seconds–days (plasticity timescale).

---

## Reticular Formation & Arousal Systems (LBB17)

The reticular formation forms scattered cell fields inside the brainstem core fiber meshwork from spinal cord to thalamus, organized into three columns: **midline Raphe ("seam")**, **medial Magnocellular**, and **lateral Parvocellular**. Its five major functions are: (1) arousal (**ARAS** via midline/reticular thalamus, basal forebrain, hypothalamus), (2) posture/tone (medial and lateral reticulospinal tracts), (3) autonomic visceral control, (4) orofacial/eye coordination and emotional expression, and (5) pain gating.

| Level | Reticular Landmarks | Functional & Clinical Correlate |
|---|---|---|
| Caudal medulla | Raphe pallidus & obscurus -> ventral horn; **Ventrolateral reticular area** (parvocellular around DMV & N. Ambiguus) | Swallowing, vomiting, baroreceptor reflex, cough/sneeze/hiccup, and **pre-Bötzinger respiratory generator**; tonsillar herniation -> **lethal central apnea** |
| Rostral medulla | **Nucleus raphe magnus** (PAG-driven dorsal horn 5-HT); Gigantocellular nucleus | Raphe magnus suppresses pain; gigantocellular -> **lateral reticulospinal tract** (inhibits extensor alpha/gamma MNs, excites flexors; atonia in sleep/REM) |
| Caudal pons | **PPRF** (between CN VI & VII); peri-CN VII parvocellular zone | **PPRF** drives horizontal saccades; bilateral limbic input to peri-CN VII preserves **emotional smiling** after motor-cortex stroke impairs voluntary smile |
| Rostral pons | Peri-CN V parvocellular; magnocellular field | Chewing coordination; **medial reticulospinal tract** excites antigravity extensors |

### Monoaminergic, Cholinergic & Sleep–Wake Systems

Alphanumeric `A` (DA/NE) and `B` (5-HT) designations reflect cells crossing classic nuclear borders:

| System (Marker) | Cell Groups | Projections | State Firing & Clinical Links |
|---|---|---|---|
| Histamine (HA) | **Tuberomammillary nucleus (TMN)** (hypothalamus) | Widespread cortex, thalamus, ARAS | Wake-active; antihistamines cause sedation |
| Norepinephrine (tyrosine hydroxylase) | **Locus coeruleus (LC, A6)** (>50% of brain NE, pons); Lateral tegmental (A7) | LC -> cortex, hippocampus, thalamus, cord; A7 -> brainstem/cerebellum | Active waking, ↓ NREM, **silent in REM**; ↓ I_AHP aids focus/memory |
| Dopamine (tyrosine hydroxylase) | Midbrain **SNpc (A9)**, **VTA (A10)**, RRF (A8) (3–4x more cells than LC, **restricted** targets) | **Nigrostriatal** (A9 -> caudate/putamen); **Mesolimbic** (A10/8 -> NAc, cingulate, mOFC, hippocampus/amygdala); **Mesocortical** (A10/8 -> PFC) | A9 loss = Parkinson; drugs boost VTA (1 cocaine dose alters excitation for days); **D2 blockers** treat positive schizophrenia symptoms; mesocortical hypofunction -> negative symptoms |
| Serotonin (tryptophan hydroxylase) | **Raphe B1–B9** (largest = midbrain **dorsal raphe**; median raphe; pontis/magnus/pallidus/obscurus) | Global ("virtually every cubic micron"): dorsal -> cortex/striatum; median -> hippocampus/septum; magnus -> dorsal horn | Active waking, ↓ NREM, **silent in REM**; SSRIs treat depression/OCD/panic/bulimia; **LSD** = 5-HT2 agonist |
| Acetylcholine (ChAT) | **Basal forebrain** (**Nucleus Basalis of Meynert** -> neocortex; medial septum/diagonal band -> hippocampus; striatal interneurons); **Mesopontine LDT/PPT** (around SCP) -> thalamus, SN/VTA | Cortex, hippocampus, thalamus, brainstem | **Active in BOTH waking and REM sleep** (drives REM), ↓ in NREM |

- Sleep switch & Percheron coma: **Ventrolateral preoptic nucleus (VLPO)** GABA/galanin neurons inhibit all wake centers to initiate NREM sleep. In the "Sleeping Wife" case (43F sudden unrousable snoring, constricted pupils, Narcan failure, bilateral ankle clonus, normal CT/CTA), **MRI** at 3.5 h catches **bilateral paramedian thalamic/midbrain ARAS infarction** from a single **Artery of Percheron** (PCA variant, PFO embolus) -> IV tPA <4 h yields full recovery.

---

## General Anesthetics: Inhalational & Intravenous (LBB28–LBB29)

Balanced anesthesia combines IV induction, N2O/volatile gas, opioids, and muscle relaxants. Sedation progresses from minimal (anxiolysis, normal verbal response: N2O, oral benzos) -> moderate/conscious (purposeful response, intact airway: **midazolam + fentanyl** or propofol + local) -> deep -> general anesthesia (unarousable, airway/ventilation/pressor support). Surgical premedications include opioids (blunt CV pain reflexes), benzos (anxiolysis/amnesia), famotidine (↓ gastric acid), metoclopramide (empty stomach in emergent cases), **glycopyrrolate** (peripheral antimuscarinic drying secretions without CNS entry; atropine crosses BBB), H1 blockers (allergy prophylaxis + sedation), and **ondansetron/granisetron** (5-HT3 CTZ antiemetics).

### Inhalational Anesthetics (LBB28)

Volatiles depress thalamocortical networks; by the **Meyer–Overton rule**, potency tracks **lipid solubility** via hydrophobic membrane insertion that enhances **GABA-A Cl- influx** and inhibits excitatory Na+/Ca2+ channels (not reversed by flumazenil).

- Key PK rules: **MAC** (inspired % immobilizing 50% of patients) is **inverse to potency** (high MAC = low potency). **Blood:gas partition coefficient** governs induction and recovery speed (low blood:gas = fast saturation -> **fast induction and emergence**); high cardiac output slows induction. Minimal metabolism avoids toxic halide byproducts.

| Agent | MAC / Blood:Gas & Kinetics | Advantages | Adverse Effects & Toxicities |
|---|---|---|---|
| Nitrous oxide (N2O) | **MAC >100%** (needs >=30% O2); very low blood:gas -> rapid on/off | Analgesic; dental anxiolysis (**no escort needed**); stable BP/HR/breathing; no uterine relaxation | Expands **closed gas cavities** (bowel, inner ear); **diffusion hypoxia** on emergence (give O2); **oxidizes vitamin B12** (anemia/neuropathy/teratogenicity in chronic OR exposure) |
| Sevoflurane | Low blood:gas; rapid on/off | Pleasant non-irritating odor -> **pediatric mask induction**; preserves baroreceptors | Malignant hyperthermia trigger |
| Desflurane | MAC 6–7%; **fastest modern volatile** | Fast daycare emergence; preserves baroreceptors | **Airway irritant** (coughing/laryngospasm -> IV induction first) |
| Isoflurane | Intermediate/fast | Preserves baroreceptors/CO | Airway irritant; potential myocardial ischemia in CAD |
| *Obsolete:* Halothane / Methoxyflurane / Enflurane | High blood:gas; metabolized | Historical only | **Halothane**: catecholamine arrhythmias + **hepatic necrosis**; **Methoxyflurane**: fluoride **nephrotoxicity**; Enflurane: EEG spikes |

- Malignant hyperthermia (~1:12,000): Halogenated volatiles + **succinylcholine** (depolarizing nAChR agonist cleared by plasma pseudocholinesterase) trigger massive SR Ca2+ release in **RyR1** or L-type Ca2+ channel variants -> rigidity, HTN, tachycardia, hyperthermia, lactic acidosis. Treat immediately: stop triggers, cool, give **IV dantrolene** (RyR1 blocker), correct acidosis/electrolytes.

### Intravenous Anesthetics (LBB29)

Lipophilic IV agents enter the brain in seconds; single-bolus recovery stems from **redistribution to muscle and fat, NOT metabolism** (e.g., propofol lasts 5–10 min despite `t1/2` 4–23 h). Reduce doses in low cardiac output and **elderly patients** (midazolam concentration for unresponsiveness drops from ~600 ng/mL at age <40 to <200 ng/mL at age 80).

| IV Agent | Primary MOA | Hemodynamics & Airway | Key Clinical Uses & Side Effects |
|---|---|---|---|
| Propofol (prodrug **fospropofol** = water-soluble) | GABA-A PAM | **Marked hypotension** (blocks baroreceptor reflex); respiratory depression | **"Milk of amnesia"** (15–45 s onset, 5–10 min); **antiemetic** + mild euphoria; discard unused emulsion vial |
| Etomidate | GABA-A PAM | **Most hemodynamically stable** (minimal BP/HR/respiratory change) | Fragile cardiac patients (3–12 min); causes injection pain, **myoclonus**, and **severe PONV** |
| Ketamine | **NMDA open-channel NAM** | **Increases BP & HR**; **bronchodilation**; **intact airway reflexes** | **Dissociative** analgesia + amnesia; IV or IM (**hypotensive/asthmatic trauma**, **pediatric burns**); adult/elderly emergence hallucinations/delirium |
| Midazolam (vs diazepam) | GABA-A PAM (alpha–gamma; **flumazenil** antidote) | Minimal CV effect; potentiates volatiles/opioids | **Water-soluble** (painless IV/IM, rapid BBB entry, short `t1/2`) + amnesia; **diazepam** uses **propylene glycol** (painful IV, thrombophlebitis, no IM) |
| Dexmedetomidine | Central **alpha-2 agonist** | ↓ sympathetic outflow; **preserves respiratory drive** | Sedation + analgesia for **prolonged ICU ventilation** |
| Thiopental (obsolete) | GABA-A PAM (barbiturate) | ↓ BP + reflex tachycardia; lethal respiratory arrest | **Contraindicated in porphyria** |
| Fentanyl / Remifentanil | **Mu-opioid agonist** (**naloxone** antidote) | Blunts painful sympathetic surges ("railroad tracks") | Short redistribution duration for intense surgical pain |

---

## Lecture Slide Visuals

| ![[Neuro-Psych/Other/Media/NP1.4/LBB17 Reticular Formation Notes - Diagram (p2).webp\|340]] | ![[Neuro-Psych/Other/Media/NP1.4/LBB17 Reticular Formation Notes - Diagram (p5).webp\|340]] |
|---|---|
| *Lecture Slides, NP1.4 · LBB17 Reticular Formation Notes, p. 2* | *Lecture Slides, NP1.4 · LBB17 Reticular Formation Notes, p. 5* |

| ![[Neuro-Psych/Other/Media/NP1.4/LBB17 Reticular Formation Notes - Diagram (p6).webp\|340]] | ![[Neuro-Psych/Other/Media/NP1.4/LBB17 Reticular Formation Notes - Diagram (p13).webp\|340]] |
|---|---|
| *Lecture Slides, NP1.4 · LBB17 Reticular Formation Notes, p. 6* | *Lecture Slides, NP1.4 · LBB17 Reticular Formation Notes, p. 13* |

| ![[Neuro-Psych/Other/Media/NP1.4/LBB17 Reticular Formation Notes - Diagram (p15).webp\|340]] | ![[Neuro-Psych/Other/Media/NP1.4/LBB17 Reticular Formation Notes - Diagram (p16).webp\|340]] |
|---|---|
| *Lecture Slides, NP1.4 · LBB17 Reticular Formation Notes, p. 15* | *Lecture Slides, NP1.4 · LBB17 Reticular Formation Notes, p. 16* |

| ![[Neuro-Psych/Other/Media/NP1.4/LBB17 Reticular Formation Notes - Diagram (p21).webp\|340]] | ![[Neuro-Psych/Other/Media/NP1.4/LBB17 Reticular Formation Notes - Diagram (p22).webp\|340]] |
|---|---|
| *Lecture Slides, NP1.4 · LBB17 Reticular Formation Notes, p. 21* | *Lecture Slides, NP1.4 · LBB17 Reticular Formation Notes, p. 22* |

| ![[Neuro-Psych/Other/Media/NP1.4/LBB17 Reticular Formation Notes - Diagram (p26).webp\|340]] | ![[Neuro-Psych/Other/Media/NP1.4/LBB17 Reticular Formation Notes - Diagram (p27).webp\|340]] |
|---|---|
| *Lecture Slides, NP1.4 · LBB17 Reticular Formation Notes, p. 26* | *Lecture Slides, NP1.4 · LBB17 Reticular Formation Notes, p. 27* |

## Navigation

- Hub & Index: [[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]] · [[Neuro-Psych/Lecture/Lecture Index|Lecture Index]]
- Study Guides: [[Neuro-Psych/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]] · [[Neuro-Psych/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- Sibling Lectures: [[Neuro-Psych/Lecture/NP1.3 Neurodevelopment, Critical Periods, Malformations, and Neurosurgical Emergencies - Detailed Notes|NP1.3 Neurodevelopment, Critical Periods, Malformations, and Neurosurgical Emergencies]] · [[Neuro-Psych/Lecture/NP1.5 Brainstem Syndromes, Visual-Motor Pathways, Coma, and Neuro-Ophthalmology - Detailed Notes|NP1.5 Brainstem Syndromes, Visual-Motor Pathways, Coma, and Neuro-Ophthalmology]]
- Drugs & Pharmacology: [[Neuro-Psych/Study Material/Drugs/CNS Neurotransmitters, Receptor Pharmacology, and Toxidromes|CNS Neurotransmitters, Receptor Pharmacology, and Toxidromes]] · [[Neuro-Psych/Study Material/Drugs/Opioids, Non-Opioid Analgesics, and General Anesthetics|Opioids, Non-Opioid Analgesics, and General Anesthetics]]
