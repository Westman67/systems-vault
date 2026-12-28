---
title: NP2.8 Synaptic Plasticity, Learning, and Memory - Detailed Notes
lecture_id: NP2.8
module: Neuro-Psych
system: Neuro-Psych
exam_unit: Exam 2 Unit 4 - Motor Systems, Neurodegeneration, Epilepsy, and Special Senses
exam_priority: high
lecturer: Patric K. Stanton, PhD
type: detailed-lecture-note
status: complete
source_manifest: Neuro-Psych/Other/Production/NP2.8 - Synaptic Plasticity, Learning, and Memory/lecture-manifest.json
cssclasses:
  - study-guide
---

# NP2.8 — Synaptic Plasticity, Learning, and Memory

> [!summary] Lecture in one minute
> Human memory separates anatomically into consciously accessible **declarative (explicit)** memory (episodic and semantic, encoded by the hippocampus and midline thalamus and consolidated to distributed neocortex) and unconscious **procedural (implicit)** memory (motor skills, habits, priming, puzzles, probabilistic learning, and classical conditioning via striatum, cerebellum, and amygdala), a double dissociation proved by Henry Molaison (H.M.). At the synaptic level, **NMDA receptors** serve as **Hebbian coincidence detectors** via voltage-dependent **$\text{Mg}^{2+}$ block**, triggering $\text{Ca}^{2+}$ influx, **CaMKII** activation, and **AMPA receptor insertion** for **long-term potentiation (LTP)**—with nitric oxide retrograde signaling, CREB transcription, and protein synthesis sustaining late consolidation—balanced by low-frequency (1 Hz) **phosphatase-driven AMPA removal (LTD)**.

> [!important] Exam & board cues
> - **Declarative vs. Procedural localization:** Remembering facts (semantic) or personal events (episodic) requires the **hippocampal formation and midline thalamus**; riding a bike, mirror writing, Tower of Hanoi, word priming (`MOT → MOTEL`), and probabilistic weather forecasting rely on **basal ganglia (caudate/striatum) and cerebellum** (**impaired in Huntington and Parkinson disease**).
> - **H.M. vignette:** Bilateral medial temporal lobe resection caused **anterograde amnesia for post-surgical declarative episodes**, while sparing IQ, short-term memory, remote memories **>10 years** old, and **all procedural learning**.
> - **Classical vs. Contextual fear conditioning:** Tone (CS) + shock (**US**) converges in the **lateral amygdala (LA)** → central nucleus (CE) → PAG (freezing), lateral hypothalamus (↑BP), and PVN (stress hormones). Classical fear LTP resides in the **amygdala ONLY**; **contextual fear conditioning** adds the **hippocampus**.
> - **NMDA vs. AMPA in LTP:** **NMDA receptors** (requiring glutamate + glycine/D-serine + depolarization to relieve **$\text{Mg}^{2+}$ block**) mediate **LTP induction**, **NOT maintenance**. **AMPA receptor insertion** (GluR1 remodeling expanding the PSD-95 scaffold) mediates **LTP expression**.
> - **Late LTP & LTD contrast:** Blocking **protein synthesis** or **DNA transcription** turns LTP into decaying potentiation (CREB + spine molecular tags solve the "postal service problem"). **1 Hz stimulation** yields small $\text{Ca}^{2+}$ influx → **protein phosphatases** → **AMPA internalization (LTD)**.
> - **Clinical NMDA plasticity:** **Aβ oligomers** and blast TBI impair LTP (**memantine** partially rescues AD LTP); **neuropathic pain** reflects maladaptive spinal/brain LTP; epilepsy causes interneuron loss → hippocampal sclerosis; stroke causes NMDA $\text{Ca}^{2+}$ excitotoxicity.

## 1. Learning Paradigms, Memory Taxonomy & Processing Dynamics

Studies in *Aplysia californica* defined two major forms of behavioral learning:

- Non-associative learning (single stimulus): **Habituation** diminishes responses to repeated non-harmful stimuli (repeated siphon touch reduces gill withdrawal), whereas **sensitization** amplifies responses to subsequent stimuli after one noxious electric shock.
- Associative learning (paired stimuli): In **classical (Pavlovian) conditioning**, pairing a neutral **conditioned stimulus (CS)** with an **unconditioned stimulus (US)** trains the CS alone to elicit the conditioned response; **operant conditioning** pairs a neutral behavior with reward. Repeated CS-alone exposure drives **extinction**, yet a single US re-exposure triggers **reinstatement**—proving the association was suppressed rather than erased (central to relapse in addiction and PTSD).

Human memory divides into two anatomically distinct systems and flows sequentially from sensory input (**~4.5 digits** full visual report; ~7-digit STM span) through **short-term memory** (seconds–minutes, physiologic synaptic changes) into **long-term memory** (days–years, structural synaptic changes):

| Memory System | Subtypes & Consciousness | Representative Tasks | Primary Neural Substrates | Key Disease Correlates |
|---|---|---|---|---|
| Declarative (Explicit) | **Episodic** & **Semantic**; conscious | Current president (semantic); where you heard election news (episodic) | **Hippocampal formation** (CA1–CA3, DG, subiculum, entorhinal/perirhinal/parahippocampal) + **midline thalamus** → neocortex (>10 yr) | **H.M. anterograde amnesia**; Alzheimer disease |
| Procedural (Implicit) | Motor skills, habits, priming, puzzles, probabilistic classification, conditioning; unconscious | Riding a bike, mirror writing, Tower of Hanoi, `MOT → MOTEL` priming, weather task | **Basal ganglia (caudate/striatum)**, **cerebellum** (eyeblink), **amygdala** (fear), neocortex (priming) | **Impaired in Huntington & Parkinson disease**; spared in H.M. |

- Reconstructive memory & Seven Sins: Memory is reconstructive rather than photographic (Neisser's Challenger study showed accounts diverged markedly between 1 day and 2.5 years). Schacter's Seven Sins comprise **transience** (fading over time), **absent-mindedness** (inattentive encoding), **blocking** (tip-of-the-tongue), **misattribution** (wrong source, increases with age), **suggestibility** (implanted false memories across repeated interviews, Loftus), **bias** (expectations distort recall), and **persistence** (intrusive recall).
- Reconsolidation: Re-accessing a consolidated long-term memory temporarily renders it plastic and labile so new associations can update it—explaining false memory susceptibility and offering therapeutic leverage in PTSD and addiction.

## 2. Neural Substrates, Case of H.M. & Fear Conditioning

Long-term CNS storage follows three rules: (1) physical **synaptic strength alteration** (Hebbian synapses, since a neuron integrates ~30,000 excitatory inputs), (2) **distributed cortical storage** (Lashley's lesion deficits scaled with cortical volume rather than specific site), and (3) **separable neural substrates**.

- Henry Molaison (H.M.): Underwent bilateral medial temporal lobe resection at age 27 (amygdala, uncus, parahippocampal gyrus, anterior two-thirds of hippocampus) for intractable generalized seizures. Post-operatively he retained normal intelligence, intact short-term memory, and remote memories >10 years prior, yet developed profound **anterograde declarative amnesia** (forgetting people within minutes and failing to recognize current photos of himself). Conversely, he learned **mirror writing, Tower of Hanoi, eyeblink conditioning, and word-stem priming** without consciously recalling having done them.
- Declarative network: Encoding new declarative memories recruits the hippocampal formation, midline thalamus, amygdala, hypothalamus, olfactory bulb, and prefrontal cortex before gradual consolidation into distributed neocortex.

| Fear Paradigm | Sensory & Convergence Circuit | Critical Output Pathways | Essential Brain Substrates |
|---|---|---|---|
| Classical fear conditioning | Tone **CS** (auditory thalamus/cortex) + shock **US** (somatosensory thalamus/cortex) converge at **lateral nucleus of amygdala (LA)** | LA → **central nucleus (CE)** → **PAG** (freezing), **lateral hypothalamus** (↑BP), **PVN** (stress hormones) | **Amygdala LTP ONLY** (amygdala calcification abolishes human GSR fear conditioning; fMRI tracks fearful faces) |
| Contextual fear conditioning | Novel chamber environment paired with shock; immediate freezing upon return without cue | Same CE fear effector outputs | **Amygdala + Hippocampus** (hippocampus encodes environmental context) |

## 3. Hippocampal Trisynaptic Circuit & Hebbian Synapse

Donald Hebb (1949) postulated that when axon A persistently helps fire cell B, metabolic or growth changes strengthen A's efficiency (**"neurons that fire together, wire together"**). Because no single synapse discharges a neuron alone, Hebbian plasticity requires **coincident pre- and postsynaptic synchrony** and selectively strengthens only active pathways.

The **hippocampus (Cornu Ammonis)** is three-layered **allocortex** (molecular, pyramidal, polymorphic layers vs. six-layered neocortex), structurally conserved across rodents and humans. Its **trisynaptic circuit** forms a recurrent excitatory loop:

```text
Parahippocampal / Entorhinal Cortex
   │  (1) Perforant path (pierces hippocampal fissure)
   ▼
Dentate Gyrus (granule cells)
   │  (2) Mossy fibers
   ▼
CA3 Pyramidal Neurons ──► Fimbria / Fornix (to midbrain & hindbrain)
   │  (3) Schaffer collaterals  [Primary NMDA-LTP research synapse]
   ▼
CA1 Pyramidal Neurons ──► Alveus / Angular bundle ──► Subiculum ──► Cingulate Cortex (Loop)
```

This loop amplifies hippocampal output to instruct neocortical consolidation (until long-term memories become hippocampus-independent), yet makes the hippocampus intrinsically vulnerable to **hyperexcitation**—losing local inhibitory interneurons triggers seizures, **hippocampal sclerosis**, and progressive memory deficits.

## 4. Molecular Mechanisms of LTP, AMPA Trafficking & LTD

In hippocampal slices, submaximal Schaffer collateral stimulation every 30 s measures baseline **EPSP slope**. A brief high-frequency tetanus induces **long-term potentiation (LTP)** lasting hours in slices and days to weeks in vivo.

- NMDA receptor ("Hebbian molecule"): An ionotropic glutamate receptor (obligatory NR1 + NR2A/NR2B subunits; permeable to $\text{Ca}^{2+}, \text{Na}^+, \text{K}^+$) requiring glutamate plus **glycine/D-serine co-agonist**. At resting potential, extracellular **$\text{Mg}^{2+}$ blocks the pore**; strong postsynaptic depolarization relieves the $\text{Mg}^{2+}$ block, allowing **coincidence-detected $\text{Ca}^{2+}$ entry**. Blockers include physiologic $\text{Mg}^{2+}$, **memantine**, and experimental antagonists (APV, MK-801, ifenprodil [NR2B], $\text{Zn}^{2+}$).

| Plasticity Phase | Trigger & Signaling Cascade | Pre- & Postsynaptic Expression | Key Experimental Proof |
|---|---|---|---|
| Induction (seconds) | High-frequency glutamate + depolarization relieves NMDA $\text{Mg}^{2+}$ block → $\text{Ca}^{2+}$ binds calmodulin | Activates **CaMKII** (most important), PKC, PKA, tyrosine kinases | Blocked by NMDA antagonists (APV, MK-801); NMDA **NOT needed for maintenance** |
| Early LTP (minutes–hours) | Kinase phosphorylation + retrograde **nitric oxide (NO)** diffusion to presynaptic terminal | **GluR1-containing AMPA receptors inserted** postsynaptically; NO/cGMP enlarges active zone & glutamate release | LTP expression = **AMPA insertion** (not NMDA insertion) |
| Late LTP (hours–weeks) | $\text{Ca}^{2+}$/CaMKII/PKA phosphorylate **CREB** → nuclear gene transcription + mRNA translation | Synapse growth proteins travel to tagged active spines ("postal service cones in the road"); enlarged **PSD-95** scaffold holds non-GluR1 AMPARs | **Protein synthesis or DNA transcription inhibitors** convert LTP to decaying potentiation |
| LTD (sustained weakening) | **Low-frequency (1 Hz)** stimulation → small NMDA $\text{Ca}^{2+}$ influx | Activates **protein phosphatases** (not kinases) → dephosphorylation & **AMPA internalization** + smaller PSD-95 scaffold | Prevents synaptic saturation; preserves constant mean brain synaptic strength while storing patterns |

## 5. In Vivo Proof & Dysfunctional NMDA Plasticity in Disease

In the **Morris water maze**, wild-type mice rapidly learn a submerged platform's spatial location via visual wall cues, whereas mutant mice with **$\text{Ca}^{2+}$-non-activatable CaMKII** fail both hippocampal LTP and spatial memory retention—providing in vivo evidence that LTP drives declarative learning.

| Clinical Disorder | Plasticity & NMDA Dysfunction | Mechanistic & Therapeutic Correlate |
|---|---|---|
| Alzheimer disease | **Aβ oligomers impair LTP** and cause synaptic loss | **Memantine** (voltage-dependent NMDA blocker) partially rescues LTP; early biomarkers (~20 yr pre-dementia) enable timely intervention |
| Schizophrenia | **NMDA receptor hypofunction** | Restoring normal NMDA receptor set point is a therapeutic goal |
| Parkinson & Huntington disease | Altered corticostriatal plasticity + caudate degeneration | **Procedural memory preferentially impaired** alongside cognitive deficits |
| Neuropathic pain | Maladaptive LTP ("consolidated pain memory") | Spinal and supraspinal central sensitization persists after tissue heals |
| Depression & Addiction | ↓ mPFC plasticity ("learned helplessness") vs. **maladaptive NAc/PFC LTP** | Enhancing mood-circuit plasticity (depression) vs. disrupting drug-cue LTP (addiction) |
| Epilepsy & Stroke | Interneuron loss → hippocampal sclerosis; **massive ischemic glutamate → $\text{Ca}^{2+}$ excitotoxicity** | GABAergic interneuron protection (epilepsy); NMDA blockade strategies (stroke) |
| Blast TBI | Disrupts LTP machinery similarly to Aβ | Environmental insult impairing synaptic plasticity |

## Lecture Slide Visuals

| ![[Neuro-Psych/Other/Media/NP2.8/LBB8 Plasticity Learning and Memory - Diagram (p18).webp\|340]] | ![[Neuro-Psych/Other/Media/NP2.8/Allocortex means old cortex, such as the hippocampus, and it has - Diagram (p20).webp\|340]] |
|---|---|
| *Lecture Slides, NP2.8 · LBB8 Plasticity Learning and Memory, p. 18* | *Lecture Slides, NP2.8 · Allocortex means old cortex, such as the hippocampus, and it has fewer, p. 20* |

| ![[Neuro-Psych/Other/Media/NP2.8/LBB8 Plasticity Learning and Memory - Diagram (p22).webp\|340]] | ![[Neuro-Psych/Other/Media/NP2.8/LBB8 Plasticity Learning and Memory - Diagram (p24).webp\|340]] |
|---|---|
| *Lecture Slides, NP2.8 · LBB8 Plasticity Learning and Memory, p. 22* | *Lecture Slides, NP2.8 · LBB8 Plasticity Learning and Memory, p. 24* |

| ![[Neuro-Psych/Other/Media/NP2.8/Over your entire time in med school, the mean synaptic strength - Diagram (p28).webp\|340]] | ![[Neuro-Psych/Other/Media/NP2.8/LBB8 Plasticity Learning and Memory - EM (p30).webp\|340]] |
|---|---|
| *Lecture Slides, NP2.8 · Over your entire time in med school, the mean synaptic strength in you, p. 28* | *Lecture Slides, NP2.8 · LBB8 Plasticity Learning and Memory, p. 30* |

![[Neuro-Psych/Other/Media/NP2.8/LBB8 Plasticity Learning and Memory - Diagram (p34).webp|480]]
*Lecture Slides, NP2.8 · LBB8 Plasticity Learning and Memory, p. 34*

## Navigation

- [[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]]
- [[Neuro-Psych/Lecture/Lecture Index|Lecture Index]]
- [[Neuro-Psych/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
- [[Neuro-Psych/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Neuro-Psych/Lecture/NP2.6 Neurodegenerative Diseases and Proteinopathies II - Detailed Notes|NP2.6 — Neurodegenerative Diseases and Proteinopathies II]]
- [[Neuro-Psych/Lecture/NP2.10 Parkinson Disease and Huntington Disease - Detailed Notes|NP2.10 — Parkinson Disease and Huntington Disease]]
- [[Neuro-Psych/Lecture/NP2.11 Parkinson and Neurodegenerative Pharmacology - Detailed Notes|NP2.11 — Parkinson and Neurodegenerative Pharmacology]]
- [[Neuro-Psych/Study Material/Conditions/Comparator/Neurodegenerative Disorders, Dementias, and Movement Disorders|Neurodegenerative Disorders, Dementias, and Movement Disorders]]
- [[Neuro-Psych/Study Material/Drugs/Neurodegenerative, Headache, and Sleep Pharmacotherapy|Neurodegenerative, Headache, and Sleep Pharmacotherapy]]

## Lecture visuals

> [!example]- Source lecture pages
> ![[Neuro-Psych/Other/Media/NP2.8/LBB8 Plasticity Learning and Memory  - p32.webp|720]]
> *LBB8 Plasticity Learning and Memory .pdf, PDF p. 32*
>
> ![[Neuro-Psych/Other/Media/NP2.8/LBB8 Plasticity Learning and Memory  - p28.webp|720]]
> *LBB8 Plasticity Learning and Memory .pdf, PDF p. 28*
>
> ![[Neuro-Psych/Other/Media/NP2.8/LBB8 Plasticity Learning and Memory  - p20.webp|720]]
> *LBB8 Plasticity Learning and Memory .pdf, PDF p. 20*
