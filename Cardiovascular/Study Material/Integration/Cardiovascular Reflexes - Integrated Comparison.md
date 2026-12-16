---
title: Cardiovascular Reflexes — Integrated Comparison
type: integration
tags:
  - integration
  - cardiovascular-reflexes
  - autonomic
modules:
  - Blood Pressure Control
  - Cardiac Output and Venous Return
  - Microcirculation
status: active
system: Cardiovascular
cssclasses:
  - study-guide
---
# Cardiovascular Reflexes — Integrated Comparison

> [!summary]
> These reflexes are easiest to distinguish by the **variable that threatens homeostasis**. The
> [[Baroreceptor Reflex|baroreflex]] buffers ordinary acute changes in arterial pressure;
> [[Chemoreceptor Reflex|peripheral chemoreceptors]] defend gas exchange and become a pressor backup in
> profound hypotension; the [[Bainbridge Reflex|Bainbridge reflex]] clears excess central volume; the
> [[Cushing Reflex|Cushing response]] raises arterial pressure when intracranial pressure threatens cerebral
> perfusion; and the [[Muscle Metaboreflex|muscle metaboreflex]] helps match cardiovascular output to
> contracting muscle.

## Mental model

Each reflex can be reconstructed as:

**regulated threat → sensor → afferent signal → integrator → autonomic output → cardiac/vascular effect → correction**

The shared final variables are:

$$BP = CO \times TPR = HR \times SV \times TPR$$

The reflexes differ mainly in **what is sensed** and **which component of this equation must change**.

## Master comparison — sensors and pathways

| Reflex | Primary threat sensed | Receptor and location | Trigger | Afferent / integrator | Physiologic purpose |
|---|---|---|---|---|---|
| **[[Baroreceptor Reflex\|Arterial baroreflex]]** | Arterial pressure/stretch | Stretch receptors in **carotid sinuses** and **aortic arch** | Acute ↑ or ↓ [[Mean Arterial Pressure\|MAP]]; [[Pulse Pressure\|pulse pressure]] also affects firing | Carotid → **CN IX**; aortic arch → **CN X**; both → [[Nucleus Tractus Solitarius\|NTS]] | Beat-to-beat buffering of arterial pressure |
| **[[Chemoreceptor Reflex\|Peripheral chemoreflex]]** | Arterial gases and pH; extreme hypoperfusion | **Carotid bodies** and **aortic bodies** | **↓PO₂**, ↑PCO₂, ↓pH; also **BP <60 mmHg** through receptor hypoperfusion/hypoxia | **CN IX/X → NTS** | Primarily increase ventilation; in severe hypotension, provide a pressor rescue and preserve cerebral/coronary flow |
| **[[Bainbridge Reflex\|Bainbridge reflex]]** | Central volume / atrial filling | Low-pressure stretch receptors at **veno-atrial junctions and right atrial wall** | ↑Volume → ↑[[Venous Return\|VR]] → ↑right atrial pressure/stretch | **Vagal afferents → medulla** | Raise HR to move extra volume forward and prevent venous, atrial, and pulmonary “damming” |
| **[[Cushing Reflex\|Cushing response]]** | Threatened cerebral perfusion | Central response to cerebral vessel compression and local ↑PCO₂/↑H⁺ | Marked ↑intracranial pressure → ↓cerebral blood flow | **Central chemoreceptor/CNS ischemic response**; no separate peripheral afferent limb is specified in the vault | Raise MAP to restore **CPP = MAP − ICP** |
| **[[Muscle Metaboreflex\|Muscle metaboreflex]]** | Metabolic products of contraction | Sensory endings on contracting muscle fibers | Accumulating contraction metabolites | Muscle sensory input → CNS → ↑sympathetic activity; the specific afferent nerve is **not specified in the vault** #needs-review; tracked in the central register | Raise and redistribute cardiovascular output during exercise |

## Master comparison — outputs

**Legend:** ↑ increase · ↓ decrease · ↔ variable/context-dependent · `—` not specified by the mapped vault sources.

| Reflex and activating condition | Vagal output | Sympathetic output | HR | Contractility / SV | Arterioles / TPR | Veins / VR | Net pressure or flow consequence |
|---|---:|---:|---:|---:|---|---|---|
| **Baroreflex: ↑BP** | ↑ | ↓ | ↓ | ↓ | Vasodilation → ↓TPR | Venodilation → ↓VR | **Depressor response:** BP falls toward set point |
| **Baroreflex: ↓BP** | ↓ | ↑ | ↑ | ↑ | Vasoconstriction → ↑TPR | Venoconstriction → ↑VR | **Pressor response:** BP rises toward set point |
| **Peripheral chemoreflex** | ↑ to heart | ↑ | **↓ primary**; lung inflation produces a secondary ↑ | — | Vasoconstriction → ↑TPR | — | ↑Ventilation; pressor redistribution toward brain and heart in severe hypotension |
| **Bainbridge: ↑RAP/stretch** | ↓ efferent | ↑ | **↑** | — | — | Trigger begins with ↑VR; downstream venous response not specified | Extra central volume is moved forward |
| **Cushing: ↑ICP** | Secondary baroreflex contribution | ↑ primary | **↓ secondary** | — | Vasoconstriction → ↑TPR | — | **↑BP/wide PP** restores CPP; late irregular breathing completes the triad |
| **Muscle metaboreflex during exercise** | — | **↑** | ↑ | ↑SV | ↑TPR in inactive beds, while active-muscle local dilation opposes constriction | Venoconstriction → ↑VR | ↑CO, modest ↑MAP, and redistribution to active muscle/heart |

## Why the apparently contradictory patterns occur

### Hypertension with bradycardia in the Cushing response

The BP rise and slow HR come from **two serial reflexes**, not one contradictory output:

**↑ICP → cerebral ischemic pressor response → ↑SNA → ↑TPR/↑BP → baroreflex → bradycardia**.

Thus, hypertension is the **primary rescue response** and bradycardia is the **secondary baroreflex**.

### The chemoreflex can lower and raise HR

The primary cardiac effect is **vagal bradycardia**, while the increased ventilation/lung inflation it
provokes produces a **secondary tachycardic pulmonary-inflation effect**. The mapped lecture therefore
states the **net direct chemoreceptor effect as ↓HR**, while warning that breathing changes can push HR the
other way.

### Exercise raises sympathetic activity but active muscle dilates

The [[Muscle Metaboreflex]] and central command raise whole-body sympathetic activity. This constricts
inactive muscle, gut, and kidney and constricts veins, but metabolites in **working muscle** produce
[[Functional Hyperemia|functional hyperemia]] strong enough to override the constrictor influence locally.
The reflex redistributes flow; it does not require every vascular bed to move in the same direction.

### Volume and pressure reflexes may compete

A rapid volume load raises right-atrial stretch and activates Bainbridge tachycardia, but any accompanying
rise in arterial pressure can activate baroreflex bradycardia. The vault states that the two jointly set
beat-to-beat HR but does **not** provide a universal rule that one always dominates.

During inspiration they instead **converge**:

1. ↑VR to the right heart → ↑RA stretch → Bainbridge → **↑HR**.
2. Pulmonary pooling → ↓left-heart filling/SV → ↓arterial pressure → baroreflex pressor → **↑HR**.

This is the reflex basis of [[Respiratory Sinus Arrhythmia]].

## Which reflex dominates?

| Scenario | Dominant organizing response | Why |
|---|---|---|
| Ordinary acute BP fluctuation within roughly **60–200 mmHg** | **Baroreflex** | It is the primary short-term pressure buffer and is most sensitive near normal MAP |
| Severe hemorrhage with **BP <60 mmHg** | **Peripheral chemoreflex pressor rescue** | The baroreflex is no longer functional below its operating range; chemoreceptor hypoperfusion drives sympathetic vasoconstriction |
| Rapid fluid infusion or marked ↑VR/↑RAP | **Bainbridge contribution** | The initiating disturbance is central volume/atrial stretch rather than arterial pressure |
| Markedly elevated ICP | **Cushing pressor response**, then secondary baroreflex | MAP must rise to preserve CPP; the resulting hypertension produces bradycardia |
| Dynamic exercise | **Central command + muscle metaboreflex**, with local metabolic control | Output and redistribution must rise despite active-muscle vasodilation; ordinary pressure buffering continues in the background |
| Inspiration in normal breathing | **Bainbridge + baroreflex converge** | Right-heart filling rises while left-heart filling and arterial pressure transiently fall |

> [!important]
> “Dominance” means the response that best explains the **initiating disturbance and net pattern**. Several
> reflexes can be active simultaneously, and a later reflex may be responding to the first reflex's output.

## Common confusions and exceptions

- **Carotid sinus ≠ carotid body:** sinus = arterial stretch/baroreceptor; body = gases/pH/chemoreceptor.
- **Bainbridge senses volume, not arterial pressure.** Elevated RAP may reflect infusion/exercise, but also
  right-heart failure or pulmonary embolism.
- **Baroreceptor firing follows pressure directly:** ↑BP → ↑firing → depressor output. The sympathetic
  response moves in the opposite direction from receptor firing.
- **Central chemoreceptor details and the detailed Cushing mechanism are marked off-exam** in the mapped C9
  lecture, even though they remain useful for integration.
- **Exercise TPR is a net result.** Local dilation and sympathetic constriction occur simultaneously in
  different beds; the vault describes overall TPR as falling at peak dynamic exercise and as dependent on
  intensity.

## Cardio Pictures supplement

> [!info]
> Supplemental visuals from `Other/Cardio Pictures`; professor lecture content remains authoritative.

![[Barp and chemor.webp|900]]
*Course-aligned supplemental visual — Barp and chemor.*


## Retrieval prompts

1. A patient has severe hypotension below the baroreceptor operating range. Which sensor becomes the pressor
   backup, and where is flow preferentially preserved?
2. Why does the Cushing response produce both hypertension and bradycardia?
3. Predict the HR direction during inspiration using both atrial stretch and arterial pressure.
4. Why can sympathetic activity rise during exercise while resistance falls in working muscle?
5. Distinguish carotid sinus, carotid body, and veno-atrial receptor stimuli without using their names.

## Sources

- C9-1 - Blood Pressure Control - Baroreceptor Reflex and Autonomic Control — baroreflex arc, operating range, and autonomic effectors
- C9-2 - Blood Pressure Control - Chemoreceptor and Bainbridge Reflexes and Integrative Heart-Rate Control — chemo/Bainbridge arcs and their interaction during respiration
- C9-3 - Blood Pressure Control - Vasovagal Syncope, Cerebral Circulation, and Long-Term Regulation — cerebral perfusion and Cushing sequence
- C9-4 - Blood Pressure Control - Skeletal Muscle Circulation and Exercise — muscle metaboreflex and exercise redistribution
- [[Baroreceptor Reflex]] · [[Chemoreceptor Reflex]] · [[Bainbridge Reflex]] · [[Cushing Reflex]] · [[Muscle Metaboreflex]] — maintained concept notes
- [[Nucleus Tractus Solitarius]] · [[Autonomic Control of Heart Rate]] · [[Respiratory Sinus Arrhythmia]] — shared integration and effector context

## Related integration

- [[Exercise - Integrated Cardiovascular Response]] — shows the metaboreflex, Bainbridge contribution,
  regional flow control, and autonomic effectors operating together during exercise
