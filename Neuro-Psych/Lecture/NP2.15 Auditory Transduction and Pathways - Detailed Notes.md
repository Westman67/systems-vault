---
title: NP2.15 Auditory Transduction and Pathways - Detailed Notes
lecture_id: NP2.15
module: Neuro-Psych
system: Neuro-Psych
exam_unit: Exam 2 Unit 4 - Motor Systems, Neurodegeneration, Epilepsy, and Special Senses
exam_priority: medium
lecturer: Dr. William Ross
type: detailed-lecture-note
status: complete
source_manifest: Neuro-Psych/Other/Production/NP2.15 - Auditory Transduction and Pathways/lecture-manifest.json
cssclasses:
  - study-guide
---

# NP2.15 — Auditory Transduction and Pathways

> [!summary] Lecture in one minute
> Airborne sound waves enter the pinna, undergo **~200-fold pressure amplification** across the tympanic membrane and middle-ear ossicles to overcome the air-fluid impedance mismatch at the oval window, and establish a frequency-specific traveling wave along the basilar membrane (**base = narrow/stiff = high frequency**; **apex = wide/floppy = low frequency**). Differential anchoring between the basilar and tectorial membranes shears hair-cell stereocilia against **high-$\text{K}^+$ (+85 mV) endolymph**, directly opening tip-link mechanosensitive channels in microseconds so **$\text{K}^+$ influx** depolarizes the cell, triggers basal $\text{Ca}^{2+}$-dependent **glutamate** release onto CN VIII, and exits passively into perilymph. Inner hair cells supply **95%** of auditory nerve afferents, while outer hair cells provide active metabolic amplification; cochlear hair cells do not regenerate, so damage causes permanent sensorineural hearing loss.

> [!important] Exam & board cues
> - Ear impedance matching: Without the outer ear (~30–100× near 3 kHz) and middle ear (~200× pressure gain via a **35× area ratio** from tympanic membrane to stapes footplate plus malleus/incus lever), ~99.9% of acoustic energy would reflect at the fluid-filled oval window. The **stapes** is the smallest bone in the human body.
> - Unique endolymph driving force: Endolymph in the **scala media** (maintained by the **stria vascularis**) is the only extracellular fluid with **high $\text{K}^+$ (160 mM)**, low $\text{Na}^+$ (1 mM), and a **+85 mV** endocochlear potential—creating a ~130 mV inward driving force into the hair cell (−45 mV) so **$\text{K}^+$ enters at the apex and exits at the base** into low-$\text{K}^+$ perilymph (0 mV) without hair-cell $\text{Na}^+/\text{K}^+$-ATPase.
> - Basilar membrane tonotopy: **"BASE = HIGH"** (narrow, stiff base near oval window encodes high frequencies up to ~20 kHz; wide, floppy apex near helicotrema encodes low frequencies down to ~20 Hz). Presbycusis hits the base first, causing progressive high-frequency hearing loss.
> - Direct mechanical gating & kinocilium: Microsecond transduction latency excludes second messengers. Stereocilia contain actin cores (NOT true cilia); the **kinocilium** (the only true cilium) disappears postnatally in cochlear hair cells but persists in vestibular hair cells.
> - Inner vs. outer hair cells: **IHCs** (1 row, ~10 afferents each, **95% of CN VIII axons**) are the primary sensory transducers and encode intensity by axon recruitment plus firing rate. **OHCs** (3 rows, extensive efferents from the **superior olivary complex**) act as metabolically active mechanical amplifiers abolished under anoxia.
> - Frequency & localization coding: Low frequencies (<4 kHz) use **phase locking** and the **volley principle** (overcoming the ~500 Hz single-fiber refractory ceiling); >4 kHz relies on **tonotopic place coding** plus sustained **DC receptor potential** depolarization. Horizontal localization uses biophysical **interaural time differences (ITD ≥10 $\mu$s)** compared in the **superior olivary nucleus**; vertical localization uses **pinna spectral filtering** plus learned experience.

## 1. Sound Physics & Directional Localization

Sound consists of longitudinal atmospheric pressure waves traveling at ~340 m/s (~5 s/mile). Human hearing spans **20 Hz to 20,000 Hz** across six orders of magnitude in pressure, with peak sensitivity at **~4 kHz** matching the 100–10,000 Hz human speech spectrum and frequency discrimination finer than 0.1%. Because perceived loudness scales logarithmically with sound pressure, intensity is expressed in decibels: $\text{dB} = 20 \times \log_{10}(P / P_0)$, where $P_0$ is the detection threshold at 4 kHz (~1 billionth of atmospheric pressure; even painful sounds change atmospheric pressure by <0.01%).

- Clinical dB benchmarks: Ticking watch (~20 dB), conversation at 3 ft (~70 dB), car horn (~100 dB), pneumatic drill (**120 dB — hair cell damage threshold**), and loud rock music (**130 dB — pain threshold**).
- Horizontal localization (ITD): Sounds off the midline arrive at the near ear first. Phase-locked auditory nerve spikes preserve microsecond timing for binaural comparison in the **superior olivary nucleus**, detecting **interaural time differences (ITD) down to ~10 $\mu$s** (maximum ~700 $\mu$s in adults), yielding 1–2° spatial resolution via a purely biophysical mechanism.
- Vertical localization (spectral filtering): Arrival time between the two ears changes little along the vertical midline. Instead, pinna contours selectively reflect and filter incoming sound, creating elevation-dependent frequency spectra that the auditory cortex learns to map to vertical direction through experience (**adaptive, non-biophysical learning**).

## 2. Outer, Middle & Inner Ear Mechanics

| Ear Compartment | Core Structures | Mechanical / Transduction Role | High-Yield Functional Detail |
|---|---|---|---|
| Outer ear | Pinna, concha, external auditory meatus | Sound capture, ~30–100× resonant gain (~3 kHz), elevation filtering, protection | Concha funnels speech frequencies onto the tympanic membrane |
| Middle ear | Tympanic membrane; malleus, incus, **stapes**; stapedius & tensor tympani | **Impedance matching** (~200-fold pressure gain); acoustic protection reflex | Tympanic membrane is **~35× larger** than stapes footplate; malleus/incus = levers, stapes = piston at oval window; reflex stiffens ossicles against loud sounds |
| Inner ear (cochlea) | Scala vestibuli, scala media, scala tympani; **organ of Corti** | Mechanical traveling wave → graded receptor potential → CN VIII spikes | **Round window** acts as pressure-release valve for incompressible fluid wave |

![[Neuro-Psych/Other/Media/Inner-ear-cochlea.webp|740]]

*Bony and membranous labyrinth with cochlear cross-section showing scala vestibuli, scala media (organ of Corti between tectorial and basilar membranes), and scala tympani.*

The cochlea coils 2.5 turns (~33 mm uncoiled) around the bony **modiolus** and shares continuous fluid continuity with the vestibular labyrinth. When the stapes piston drives pressure into the incompressible fluid at the oval window, the wave travels up the **scala vestibuli**, crosses the **helicotrema** at the apex, returns down the **scala tympani**, and dissipates at the round window—deflecting the **basilar membrane** along the way.

| Cochlear Compartment | Fluid Type | Key Ionic Profile & Voltage | Clinical / Physiological Role |
|---|---|---|---|
| Scala vestibuli & scala tympani | **Perilymph** | High $\text{Na}^+$ (150 mM), low $\text{K}^+$ (4 mM), **0 mV** | Bathes hair-cell base; allows passive $\text{K}^+$ exit down electrochemical gradient |
| Scala media (cochlear duct) | **Endolymph** *(stria vascularis)* | **High $\text{K}^+$ (160 mM)**, low $\text{Na}^+$ (1 mM), **+85 mV** | Only high-$\text{K}^+$ extracellular fluid in body; **stria vascularis** generates +85 mV endocochlear potential |
| Hair cell interior | Intracellular fluid | High $\text{K}^+$ (130 mM), low $\text{Na}^+$ (5 mM), **−45 mV** | +85 mV outside vs. −45 mV inside creates **~130 mV inward $\text{K}^+$ driving force** |

## 3. Basilar Membrane Tonotopy & Active Amplification

Structural stiffness and width vary continuously along the basilar membrane, turning the cochlea into a biological Fourier frequency analyzer:

- **Base (near oval window/stapes):** Narrow and stiff; resonates maximally to **high frequencies** (up to ~20 kHz)—like short, high-tension piano strings.
- **Apex (near helicotrema):** Wide and floppy/compliant; resonates maximally to **low frequencies** (20–100 Hz)—like long, loose piano strings.
- Traveling wave & active feedback: Peak basilar membrane displacement is tiny (~100 nm), with log peak frequency proportional to distance along the membrane; complex sounds generate multiple simultaneous peaks. Importantly, **outer hair cells** provide metabolically active positive feedback that amplifies and sharpens basilar membrane resonance—an energy-dependent gain abolished under anoxia (which is why Georg von Békésy missed it in cadaveric cochleae).

## 4. Organ of Corti & Hair-Cell Mechanotransduction

Sitting atop the basilar membrane, the **organ of Corti** contains one row of inner hair cells (IHCs) and three rows of outer hair cells (OHCs) beneath the overhanging **tectorial membrane**. Because the basilar and tectorial membranes hinge at different anchor points, vertical basilar membrane oscillation produces a lateral **shearing motion** that bends the apical hair-cell bundles back and forth while the cell bodies remain stationary.

![[Neuro-Psych/Other/Media/Hair-cell-transduction.webp|740]]

*Mechanoelectrical transduction: stereocilia deflection toward the tallest stereocilium tenses tip links to open apical channels, admitting $\text{K}^+$ (and $\text{Ca}^{2+}$) from endolymph to depolarize the hair cell.*

- Stereocilia vs. kinocilium: Hair-cell stereocilia are stiff actin-core microvilli (NOT true cilia) arranged in a staircase that bends at the base; thresholds approach **~0.3 nm** (thermal Brownian limit), saturating around ±1° along the bundle's axis of symmetry. The single **kinocilium** is the only true ciliary structure and disappears postnatally in cochlear hair cells (while persisting in vestibular hair cells).
- Transduction cascade (microsecond latency = direct mechanical gating, no second messenger):
  1. Deflection toward the tallest stereocilium increases tension on fine **tip links** bridging adjacent stereocilia.
  2. Tip-link tension directly pulls open mechanically gated apical cation channels within microseconds.
  3. High-$\text{K}^+$ (+85 mV) endolymph drives **$\text{K}^+$ influx** into the hair cell (−45 mV), depolarizing the receptor membrane (and releasing basal $\text{Ca}^{2+}$ influx via voltage-gated $\text{Ca}^{2+}$ channels).
  4. Basal $\text{Ca}^{2+}$ triggers graded **glutamate** exocytosis onto CN VIII afferents (hair cells are **non-spiking** analog sensors) and simultaneously opens basal **$\text{Ca}^{2+}$-activated $\text{K}^+$ channels**, allowing $\text{K}^+$ to exit passively into low-$\text{K}^+$ perilymph (0 mV)—recycling $\text{K}^+$ without hair-cell $\text{Na}^+/\text{K}^+$-ATPase.

| Hair Cell Population | Rows & Proportion | Innervation Pattern | Primary Functional Role |
|---|---|---|---|
| Inner Hair Cells (IHCs) | 1 row; **95% of CN VIII axons** | **~10 afferents per IHC** (1 axon contacts 1 IHC); sparse efferents | Primary sensory transducers encoding loudness (recruitment + rate) and pitch |
| Outer Hair Cells (OHCs) | 3 rows; ~5% of axons | 1 afferent per OHC; **extensive efferents from superior olivary complex** | Active mechanical amplifiers increasing basilar membrane gain and dynamic range |

## 5. Neural Coding & Sensorineural Hearing Loss

The receptor potential is a nonlinear (sigmoidal) function of bundle displacement, enabling different coding strategies across frequency and amplitude:

- Low frequencies (<1–2 kHz): Hair-cell membrane potential tracks each sinusoidal cycle (**AC phase locking**), driving phase-locked CN VIII firing used for ITD sound localization.
- Intermediate frequencies (up to ~4 kHz): Individual axons cannot fire faster than **~500 Hz** due to their absolute refractory period. Under the **volley principle**, different auditory axons fire on alternating cycles at the same locked phase so the brainstem reconstructs frequencies up to ~4 kHz from the population sum.
- High frequencies (>4 kHz): Membrane capacitance prevents cycle-by-cycle tracking, so the sigmoidal receptor nonlinearity generates a **sustained DC depolarization** that maintains glutamate release while frequency is decoded via **tonotopic place ("labeled-line") coding**—further sharpened by frequency-tuned **$\text{K}^+$ channel isoforms** (electrical resonance) along the cochlea.
- Intensity (loudness) coding: Each IHC synapses with ~10 spiral ganglion afferents spanning different activation thresholds. Soft sounds recruit only low-threshold fibers; louder sounds release more glutamate to recruit higher-threshold fibers and raise firing rates.
- Hair cell loss & clinical correlation: Human cochlear hair cells lack meaningful regenerative capacity, so damage from **noise ≥120 dB**, aging (**presbycusis**—basal high-frequency loss first), **ototoxic drugs** (aminoglycosides, cisplatin—often injuring OHCs first), or labyrinthine infections causes permanent **sensorineural hearing loss (SNHL)**. Hearing aids amplify sound for residual hair cells, whereas **cochlear implants** bypass destroyed hair cells entirely to stimulate auditory nerve fibers directly. At the bedside, conductive loss (e.g., cerumen, otosclerosis) lateralizes Weber to the affected ear with BC > AC on Rinne, whereas SNHL lateralizes to the intact ear with AC > BC; above the cochlear nuclei, bilateral brainstem projections ensure a unilateral central lesion never causes unilateral deafness.

## Lecture Slide Visuals

| ![[Neuro-Psych/Other/Media/NP2.15/LBB15 Auditory Transduction & Pathways - Diagram (p6).webp\|340]] | ![[Neuro-Psych/Other/Media/NP2.15/LBB15 Auditory Transduction & Pathways - Diagram (p8).webp\|340]] |
|---|---|
| *Lecture Slides, NP2.15 · LBB15 Auditory Transduction & Pathways, p. 6* | *Lecture Slides, NP2.15 · LBB15 Auditory Transduction & Pathways, p. 8* |

| ![[Neuro-Psych/Other/Media/NP2.15/LBB15 Auditory Transduction & Pathways - Diagram (p10).webp\|340]] | ![[Neuro-Psych/Other/Media/NP2.15/LBB15 Auditory Transduction & Pathways - Diagram (p11).webp\|340]] |
|---|---|
| *Lecture Slides, NP2.15 · LBB15 Auditory Transduction & Pathways, p. 10* | *Lecture Slides, NP2.15 · LBB15 Auditory Transduction & Pathways, p. 11* |

| ![[Neuro-Psych/Other/Media/NP2.15/LBB15 Auditory Transduction & Pathways - Diagram (p12).webp\|340]] | ![[Neuro-Psych/Other/Media/NP2.15/LBB15 Auditory Transduction & Pathways - EM (p19).webp\|340]] |
|---|---|
| *Lecture Slides, NP2.15 · LBB15 Auditory Transduction & Pathways, p. 12* | *Lecture Slides, NP2.15 · LBB15 Auditory Transduction & Pathways, p. 19* |

| ![[Neuro-Psych/Other/Media/NP2.15/LBB15 Auditory Transduction & Pathways - Diagram (p21).webp\|340]] | ![[Neuro-Psych/Other/Media/NP2.15/LBB15 Auditory Transduction & Pathways - Diagram (p22).webp\|340]] |
|---|---|
| *Lecture Slides, NP2.15 · LBB15 Auditory Transduction & Pathways, p. 21* | *Lecture Slides, NP2.15 · LBB15 Auditory Transduction & Pathways, p. 22* |

![[Neuro-Psych/Other/Media/NP2.15/LBB15 Auditory Transduction & Pathways - Diagram (p27).webp|480]]
*Lecture Slides, NP2.15 · LBB15 Auditory Transduction & Pathways, p. 27*

## Navigation

- [[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]]
- [[Neuro-Psych/Lecture/Lecture Index|Lecture Index]]
- [[Neuro-Psych/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]
- [[Neuro-Psych/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Neuro-Psych/Lecture/NP2.17 Vestibular System and Vertigo - Detailed Notes|NP2.17 — Vestibular System and Vertigo]]
- [[Neuro-Psych/Study Material/Conditions/Comparator/Auditory, Vestibular, Neuro-Ophthalmology, and Autonomic-Bladder Syndromes|Auditory, Vestibular, Neuro-Ophthalmology, and Autonomic-Bladder Syndromes]]
- [[Neuro-Psych/Study Material/Integration/From Vertigo, Hearing Loss, or Diplopia to Peripheral vs Central Localization|From Vertigo, Hearing Loss, or Diplopia to Peripheral vs Central Localization]]
