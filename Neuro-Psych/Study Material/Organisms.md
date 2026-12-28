---
title: Organism Review
type: organism-index
system: Neuro-Psych
status: complete
cssclasses:
  - study-guide
aliases:
  - "Neuro-Psych - Organisms Mentioned"
  - "Neuro-Psych - Organism Review"
---

# Organism Review

[[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]] · [[Neuro-Psych/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]] · [[Neuro-Psych/Study Material/Conditions/Comparator/Condition Comparators|Condition Comparators]] · [[Neuro-Psych/Study Material/Drugs/Drug Comparator|Drug Comparator]]

> [!summary] How to use this note
> This is an **organism-centered synthesis of NP1.1–NP1.10 and NP2.1–NP2.33**, not a lecture log. Start with the rapid review and CSF table, then use the lesion maps. Each fact links to the note that supports it. "Comparator only" means the detail appears in a condition comparator sheet but not in a canonical lecture note.

## Exam-priority rapid review

| Organism/group | Neuro-Psych association | Best discriminator | Source |
|---|---|---|---|
| *Streptococcus pneumoniae* | Bacterial meningitis | Dexamethasone reduces **hearing loss** | [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]] |
| *Neisseria meningitidis* | Bacterial meningitis | Named with *S. pneumoniae*; PMN-rich, very low glucose CSF | [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]] |
| HSV-1 | Temporal lobe encephalitis | **CSF RBCs, medial temporal DWI restriction**, HSV PCR; empiric IV acyclovir | [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]] |
| *Cryptococcus* | Indolent chronic meningitis | **Opening pressure >35–40 cm H2O**, CrAg+, often afebrile | [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]] |
| JC virus | PML | Reactivation with immunosuppression; screen before natalizumab | [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]] |
| Toxoplasmosis | AIDS brain abscesses; congenital infection | Ring-enhancing lesions; **diffuse** calcifications plus chorioretinitis | [[Neuro-Psych/Lecture/NP1.3 Neurodevelopment, Critical Periods, Malformations, and Neurosurgical Emergencies - Detailed Notes\|NP1.3]], [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]] |
| CMV | Congenital infection | **Periventricular** calcifications plus sensorineural hearing loss | [[Neuro-Psych/Lecture/NP1.3 Neurodevelopment, Critical Periods, Malformations, and Neurosurgical Emergencies - Detailed Notes\|NP1.3]] |
| *Taenia solium* | Neurocysticercosis | Dying cyst triggers edema and seizures | [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]] |
| Syphilis | Neurosyphilis, tabes dorsalis | Argyll Robertson pupils; dorsal column loss; RPR in dementia workup | [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes\|NP1.2]], [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]], [[Neuro-Psych/Lecture/NP2.5 Neurodegenerative Disorders and Dementias I - Detailed Notes\|NP2.5]] |
| *Campylobacter* | Guillain-Barré syndrome | Bloody diarrhea 2–4 weeks earlier; high protein with normal WBC | [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes\|NP1.2]] |
| *Clostridium botulinum* | Infant botulism | Honey or soil; constipation, ptosis, sluggish pupils; **flaccid** | [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes\|NP1.2]], [[Neuro-Psych/Lecture/NP1.4 Receptor Theory, Neurotransmitters, Reticular Formation, and Anesthetics - Detailed Notes\|NP1.4]] |
| Tetanus toxin | Rigid paralysis | Blocks GABA/glycine release; *risus sardonicus* | [[Neuro-Psych/Lecture/NP1.4 Receptor Theory, Neurotransmitters, Reticular Formation, and Anesthetics - Detailed Notes\|NP1.4]] |
| Prions | CJD | Rapid dementia, myoclonus, **CSF RT-QuIC** | [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]], [[Neuro-Psych/Lecture/NP2.6 Neurodegenerative Diseases and Proteinopathies II - Detailed Notes\|NP2.6]] |

## High-yield comparison maps

### CNS infection retrieval flow

> [!note] Purpose
> This organizes the associations taught in the block. It does not replace blood cultures, imaging, or lumbar puncture, and suspected bacterial meningitis is treated before results return.

```mermaid
flowchart TD
    A["Suspected CNS infection"] --> B{"Tempo and dominant clue"}
    B -->|"Hours, PMNs, very low glucose"| BM["S. pneumoniae or N. meningitidis"]
    B -->|"Acute, temporal lobe, CSF RBCs"| HS["HSV-1"]
    B -->|"Lymphocytes, normal glucose"| VI["Enterovirus, HSV, flaviviruses"]
    B -->|"Days to weeks, very high opening pressure"| CR["Cryptococcus"]
    B -->|"Other chronic meningitis"| CH["TB, Lyme, syphilis"]
    B -->|"Weeks to months, dementia and myoclonus"| PR["Prion disease"]
    B -->|"Immunocompromised with focal lesions"| IM{"Lesion type"}
    IM -->|"Ring-enhancing"| TX["Toxoplasmosis"]
    IM -->|"Demyelination without enhancement or mass effect"| JC["JC virus, PML"]

    classDef start fill:#dbeafe,stroke:#2563eb,color:#111827;
    classDef decision fill:#fef3c7,stroke:#d97706,color:#111827;
    classDef organism fill:#dcfce7,stroke:#16a34a,color:#111827;
    class A start;
    class B,IM decision;
    class BM,HS,VI,CR,CH,PR,TX,JC organism;
```

The "without enhancement or mass effect" branch for PML is comparator only.

### CSF patterns

All values are from [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]. Normal opening pressure is <18 cm H2O.

| Pattern | Organisms named | Appearance / pressure | Cells | Glucose / protein | Test and action |
|---|---|---|---|---|---|
| Bacterial | *S. pneumoniae*, *N. meningitidis* | Cloudy; high | >1,000–20,000, PMNs | **Undetectable (<5)**; high protein | Gram stain/culture; immediate antibiotics plus dexamethasone |
| Viral | Enterovirus, HSV-1/2, flaviviruses | Clear; normal | Hundreds, lymphocytes; RBCs in HSV | **Normal**; normal or mildly high protein | HSV PCR; empiric IV acyclovir |
| Fungal / chronic | *Cryptococcus*, TB, Lyme, syphilis | Clear; >35–40 in *Cryptococcus* | Hundreds, lymphocytes | Moderately low; high protein | CrAg |

> [!important] Do not wait for the lumbar puncture
> Draw blood cultures and start antimicrobials plus dexamethasone at first suspicion. CT comes before LP when there are focal deficits, altered mentation, or papilledema, but treatment is not delayed. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]], [[Neuro-Psych/Lecture/NP2.26 Primary and Secondary Headaches - Detailed Notes|NP2.26]]

### Congenital infection

| Feature | CMV | Toxoplasmosis | Zika |
|---|---|---|---|
| Calcifications | **Periventricular** | **Diffuse parenchymal** | Not described |
| Head and ventricles | Microcephaly; hydrocephalus ex vacuo | Obstructive hydrocephalus | Secondary microcephaly |
| Signature deficit | Sensorineural hearing loss, epilepsy, delay | Chorioretinitis, delay | Not described |
| Exposure clue | Not described | Maternal contact with cat litter | Not described |

Source: [[Neuro-Psych/Lecture/NP1.3 Neurodevelopment, Critical Periods, Malformations, and Neurosurgical Emergencies - Detailed Notes|NP1.3]].

### Toxins and post-infectious weakness

| Feature | Botulism | Tetanus | *Campylobacter*-associated GBS |
|---|---|---|---|
| Target | SNAREs at the NMJ | SNAREs in spinal inhibitory terminals after retrograde transport | Myelin, nodes of Ranvier, or axons through molecular mimicry |
| Result | No ACh release | No GABA/glycine release | Autoimmune neuropathy |
| Tone | **Flaccid** | **Rigid**, opisthotonus | Areflexia |
| Distinguishing clue | Sluggish pupils, ptosis, constipation in an infant | *Risus sardonicus* | Sensory paresthesias; ascending weakness |
| Treatment or prevention | BabyBIG | Vaccination | IVIG or plasmapheresis; **no corticosteroids** |
| Source | [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes\|NP1.2]], [[Neuro-Psych/Lecture/NP1.4 Receptor Theory, Neurotransmitters, Reticular Formation, and Anesthetics - Detailed Notes\|NP1.4]] | [[Neuro-Psych/Lecture/NP1.4 Receptor Theory, Neurotransmitters, Reticular Formation, and Anesthetics - Detailed Notes\|NP1.4]] | [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes\|NP1.2]] |

### Where the organism localizes

| Site | Organism | Consequence | Source |
|---|---|---|---|
| Medial temporal lobe and hippocampus | HSV-1 | Confusion, temporal seizures | [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]] |
| Trigeminal ganglion | HSV-1/2 latency | Reactivation source | [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]] |
| Dorsal root ganglia | VZV latency | Dermatomal shingles | [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]] |
| Ophthalmic division (V1) | Herpes zoster | Herpes zoster ophthalmicus | [[Neuro-Psych/Lecture/NP2.24 Trigeminal and Occipital Neuralgia - Detailed Notes\|NP2.24]] |
| Dorsal columns | Syphilis (tabes); HIV vacuolar myelopathy | Loss of vibration and proprioception, positive Romberg | [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes\|NP1.2]] |
| Bilateral paraventricular thalamus | West Nile virus | Coma | [[Neuro-Psych/Lecture/NP1.5 Brainstem Syndromes, Visual-Motor Pathways, Coma, and Neuro-Ophthalmology - Detailed Notes\|NP1.5]] |
| Anterior horn | Polio (comparator only) | Pure LMN weakness | [[Neuro-Psych/Study Material/Conditions/Comparator/Spinal Cord, Brainstem, and Cerebrovascular Localization Syndromes\|Spinal comparator]] |

## Bacteria

### Bacterial meningitis organisms

> [!summary] Rapid recall
> About 15% mortality, with herniation possible within hours. ***S. pneumoniae* and *N. meningitidis*** are the lecture-named organisms.

- Continue dexamethasone for *S. pneumoniae*, where it reduces hearing loss. Stop it if another organism grows. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]
- An unarousable or focal patient needs a CNS workup even when pneumonia or influenza already explains the fever. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]
- Obtain an echocardiogram in CNS abscess or bacteremic meningitis to look for endocarditis. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]

**Age-based organisms (comparator only)** from the [[Neuro-Psych/Study Material/Conditions/Comparator/CNS Infections, Demyelination, Neuro-Oncology, and Neurocritical Care|CNS infection comparator]]:

| Age | Organisms | Ampicillin added? |
|---|---|---|
| Neonate | Group B streptococcus, *E. coli* K1, *Listeria* | Yes |
| Child/adult | *S. pneumoniae*, *N. meningitidis* | Only in pregnancy |
| Elderly | Same as adult, plus *Listeria* | Yes |

The base regimen listed there is vancomycin + ceftriaxone + dexamethasone.

> [!warning] Abbreviation and regimen checks
> **GBS** means group B streptococcus in the meningitis table but Guillain-Barré syndrome in [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes|NP1.2]]. The comparator lists ceftriaxone for every age group, including neonates. No lecture note confirms that neonatal regimen, so verify it before relying on it.

### Brain and epidural abscess: no species named

- Spread is hematogenous, contiguous (about 50% from the ear), or post-procedural. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]
- Brain abscesses larger than a few mm to 1 cm need drainage. Spinal epidural abscess needs emergent decompression. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]

### Syphilis

> [!summary] Rapid recall
> Chronic meningitis, cranial neuropathies, gummas, tabes dorsalis, and pupils that **accommodate but do not react to light**.

- Tabes dorsalis is a posterior cord syndrome with sensory ataxia and preserved strength. [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes|NP1.2]], [[Neuro-Psych/Lecture/NP2.29 Abnormal Neurologic Exam and Exam 1 Review - Detailed Notes|NP2.29]]
- RPR belongs in the reversible dementia workup. [[Neuro-Psych/Lecture/NP2.5 Neurodegenerative Disorders and Dementias I - Detailed Notes|NP2.5]], [[Neuro-Psych/Lecture/NP2.6 Neurodegenerative Diseases and Proteinopathies II - Detailed Notes|NP2.6]]
- Neurosyphilis is also a listed cause of miosis on the mental status exam. [[Neuro-Psych/Lecture/NP1.9 Psychiatric Interview, Mental Status Exam, Development, ASD, and ADHD - Detailed Notes|NP1.9]]
- Shooting pains and Charcot joints are comparator only: [[Neuro-Psych/Study Material/Conditions/Comparator/Spinal Cord, Brainstem, and Cerebrovascular Localization Syndromes|Spinal comparator]].

### Lyme disease

- A listed cause of chronic lymphocytic meningitis and a dementia mimic. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]], [[Neuro-Psych/Lecture/NP2.6 Neurodegenerative Diseases and Proteinopathies II - Detailed Notes|NP2.6]]
- **Psychiatric link:** exclude neuro-Lyme by LP in catatonia. [[Neuro-Psych/Lecture/NP1.10 Personality Disorders, Defense Mechanisms, Mood Disorders, and Antidepressants-Anxiolytics - Detailed Notes|NP1.10]]

### Tuberculosis

- Subacute meningitis over weeks, with lymphocytic CSF and tuberculomas. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]], [[Neuro-Psych/Lecture/NP2.26 Primary and Secondary Headaches - Detailed Notes|NP2.26]]
- RIPE plus steroids is comparator only: [[Neuro-Psych/Study Material/Conditions/Comparator/CNS Infections, Demyelination, Neuro-Oncology, and Neurocritical Care|CNS infection comparator]].

### *Clostridium botulinum*

- Spores colonize infants who lack mature gut flora. Sources are raw honey before age 1 and soil or dust. [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes|NP1.2]]
- Aminoglycosides can worsen neuromuscular weakness. [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes|NP1.2]]
- **Therapeutic toxin:** spasticity, dystonia, overactive bladder, sialorrhea, and chronic migraine only (not episodic). [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes|NP1.2]], [[Neuro-Psych/Lecture/NP2.26 Primary and Secondary Headaches - Detailed Notes|NP2.26]]

### Tetanus

- Tetanospasmin travels retrogradely to spinal inhibitory terminals, leaving motor neurons unopposed. [[Neuro-Psych/Lecture/NP1.4 Receptor Theory, Neurotransmitters, Reticular Formation, and Anesthetics - Detailed Notes|NP1.4]]
- The lecture names the toxin, not the bacterial species.

### *Campylobacter*

- About 70% of GBS follows an infection, classically *Campylobacter* bloody diarrhea. [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes|NP1.2]]
- **Single breath count <15** signals ICU-level respiratory risk. [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes|NP1.2]]
- Albuminocytologic dissociation is only about 50% sensitive on day 1. A normal early LP does not exclude GBS. [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes|NP1.2]]
- The species *C. jejuni*, and CMV, EBV, and Zika as other triggers, are comparator only: [[Neuro-Psych/Study Material/Conditions/Comparator/Spinal Cord, Brainstem, and Cerebrovascular Localization Syndromes|Spinal comparator]].

## Viruses

### Herpes simplex virus

> [!important] Association
> Fever, confusion, and temporal seizures with CSF RBCs. Start IV acyclovir before the PCR returns.

| Feature | HSV-1 encephalitis | Autoimmune encephalitis |
|---|---|---|
| MRI pattern | Asymmetric medial temporal, insula, cingulate | Often bilateral, symmetric limbic |
| DWI restriction | **83.3%** | 5.3% |
| CSF | Higher WBC; may contain RBCs | Mild pleocytosis or normal |
| Clinical | High fever, headache | Sleep-wake reversal, movement signs |

Source: [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]].

- MRI can be normal early in 5–20% of HSV cases. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]
- **Post-HSV autoimmune disease:** about 27% of anti-NMDAR encephalitis follows HSV, so new psychosis or catatonia after HSV should raise that possibility. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]
- **Olfactory hallucinations** suggest temporal lobe seizures or HSV encephalitis. [[Neuro-Psych/Lecture/NP2.23 Schizophrenia and Psychotic Disorders - Detailed Notes|NP2.23]]
- HSV also appears in the medical exclusion lists for depression and dementia. [[Neuro-Psych/Lecture/NP1.10 Personality Disorders, Defense Mechanisms, Mood Disorders, and Antidepressants-Anxiolytics - Detailed Notes|NP1.10]], [[Neuro-Psych/Lecture/NP2.6 Neurodegenerative Diseases and Proteinopathies II - Detailed Notes|NP2.6]]
- HSV-2 as a cause of mild aseptic meningitis is comparator only.

### Varicella-zoster virus

- Dermatomal pain precedes the vesicular rash by 1–2 days. Treat with valacyclovir plus neuropathic pain therapy. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]
- Shingles is a neuropathic pain example, and gabapentin or pregabalin treats postherpetic neuralgia. [[Neuro-Psych/Lecture/NP2.13 Antiseizure Medications - Detailed Notes|NP2.13]], [[Neuro-Psych/Lecture/NP2.25 Pain Physiology and Pain in Context - Detailed Notes|NP2.25]]

### HIV

- **Brain:** HIV-associated neurocognitive disorder, a subcortical dementia with apathy. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]], [[Neuro-Psych/Lecture/NP2.5 Neurodegenerative Disorders and Dementias I - Detailed Notes|NP2.5]]
- **Cord:** vacuolar myelopathy with posterior column loss. [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes|NP1.2]]
- **Opportunistic disease:** toxoplasmosis in AIDS; PML in immunocompromised patients. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]
- **Tumor:** primary CNS lymphoma in immunocompromised patients. [[Neuro-Psych/Lecture/NP2.30 Neuropathology of Nervous System Tumors - Detailed Notes|NP2.30]]
- **Headache red flag:** HIV with a new headache warrants urgent imaging and LP. [[Neuro-Psych/Lecture/NP2.26 Primary and Secondary Headaches - Detailed Notes|NP2.26]]
- **Substance use:** methadone treatment lowers HIV seroconversion. [[Neuro-Psych/Lecture/NP2.3 Substance Use Disorder Treatments - Detailed Notes|NP2.3]]

### JC virus

- About 40% of people are seropositive at baseline. Disease reflects reactivation. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]
- PML is also on the MS mimic list. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]

### Epstein-Barr virus

- Associated with MS and described as **necessary but not sufficient**; more than 90% of people are exposed. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]

### Measles

- Childhood infection can cause delayed, fatal SSPE with myoclonic jerks, ataxia, and spasticity. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]

### Other named viruses

| Virus | Role in this block | Source |
|---|---|---|
| Enterovirus | Viral meningitis; "#1" ranking is comparator only | [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]] |
| Flaviviruses | Viral meningitis/encephalitis | [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]] |
| West Nile virus | Bilateral thalamic coma | [[Neuro-Psych/Lecture/NP1.5 Brainstem Syndromes, Visual-Motor Pathways, Coma, and Neuro-Ophthalmology - Detailed Notes\|NP1.5]] |
| Zika | Secondary microcephaly | [[Neuro-Psych/Lecture/NP1.3 Neurodevelopment, Critical Periods, Malformations, and Neurosurgical Emergencies - Detailed Notes\|NP1.3]] |
| CMV | Congenital infection; see the table above | [[Neuro-Psych/Lecture/NP1.3 Neurodevelopment, Critical Periods, Malformations, and Neurosurgical Emergencies - Detailed Notes\|NP1.3]] |
| Influenza | Systemic encephalopathy; GBS risk far exceeds vaccine risk | [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes\|NP1.2]], [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes\|NP1.7]] |
| HPV | Named only for minor self-consent to vaccination in New York | [[Neuro-Psych/Lecture/NP1.9 Psychiatric Interview, Mental Status Exam, Development, ASD, and ADHD - Detailed Notes\|NP1.9]] |
| Adeno-associated virus | Gene-therapy vector for SMA and DMD, not a pathogen here | [[Neuro-Psych/Lecture/NP1.2 Spinal Cord Syndromes and Adult-Pediatric PNS Disorders - Detailed Notes\|NP1.2]] |

## Parasites

### Toxoplasmosis

- **AIDS:** ring-enhancing abscesses; undercooked pork or lamb is the named exposure. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]
- **Congenital:** cat litter exposure. [[Neuro-Psych/Lecture/NP1.3 Neurodevelopment, Critical Periods, Malformations, and Neurosurgical Emergencies - Detailed Notes|NP1.3]]
- It belongs in the ring-enhancing differential with glioblastoma, abscess, and metastasis (comparator only).

### *Taenia solium*

| Stage | Appearance | Clinical meaning |
|---|---|---|
| Vesicular | Intact cyst | Before the severe host reaction |
| **Colloidal vesicular** | Dying parasite | Severe edema and seizures |
| Nodular calcified | Calcified remnant | Late stage |

Source: [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]].

## Fungi

### *Cryptococcus*

- Indolent over days to weeks, often **afebrile**, with papilledema or hydrocephalus. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]
- Comparator only: CD4 <100, India ink, soap-bubble lesions, and amphotericin B plus flucytosine followed by fluconazole.

### PJP prophylaxis

- Named only as an add-on: PJP prophylaxis is recommended with prolonged prednisone ≥60 mg during autoimmune encephalitis treatment. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]]

## Prions

Prions are misfolded proteins, not organisms. They are included because the lecture teaches them with CNS infections.

| Feature | Sporadic CJD (~85%) | Variant CJD (BSE-linked) |
|---|---|---|
| Age and survival | Median death ~68 years; 4–5 months | Median death 28 years; 13–14 months |
| Presentation | Rapid dementia, early neurologic signs | Psychiatric symptoms, painful dysesthesias |
| EEG | ~1 Hz periodic sharp waves | Sharp waves often absent |
| MRI | Caudate head signal and cortical ribboning | **Pulvinar sign** (>75%) |
| Pathology | Rare or absent florid plaques | Abundant florid plaques; prions in lymphoid tissue |

Source: [[Neuro-Psych/Lecture/NP2.6 Neurodegenerative Diseases and Proteinopathies II - Detailed Notes|NP2.6]].

- Spongiform change occurs **without neuroinflammation**, unlike other neurodegenerative diseases. [[Neuro-Psych/Lecture/NP2.6 Neurodegenerative Diseases and Proteinopathies II - Detailed Notes|NP2.6]]
- RT-QuIC is the definitive ante-mortem test. CSF 14-3-3 is nonspecific. [[Neuro-Psych/Lecture/NP2.6 Neurodegenerative Diseases and Proteinopathies II - Detailed Notes|NP2.6]]
- Kuru is named as a prion disease resistant to cooking. [[Neuro-Psych/Lecture/NP2.11 Parkinson and Neurodegenerative Pharmacology - Detailed Notes|NP2.11]]

## Source-resolution guardrails

- **Species left unnamed:** the Neuro-Psych notes use "syphilis," "Lyme," "TB," "tetanus toxin," and "toxoplasmosis." This review does not add species names to them.
- **Whipple disease** appears only as a dementia mimic, with no organism named. [[Neuro-Psych/Lecture/NP2.6 Neurodegenerative Diseases and Proteinopathies II - Detailed Notes|NP2.6]]
- **Vestibular neuritis and narcolepsy** have viral or post-viral associations with no virus identified: [[Neuro-Psych/Study Material/Conditions/Comparator/Auditory, Vestibular, Neuro-Ophthalmology, and Autonomic-Bladder Syndromes|Vestibular comparator]] and [[Neuro-Psych/Lecture/NP2.20 Sleep Physiology and Sleep Disorders - Detailed Notes|NP2.20]].
- **Infective endocarditis** matters as a source of CNS infection and as a thrombolysis exclusion because of mycotic aneurysms. No organism is named. [[Neuro-Psych/Lecture/NP1.7 CNS Infections, Autoimmune Demyelination, and Encephalitis - Detailed Notes|NP1.7]], [[Neuro-Psych/Lecture/NP1.8 Cerebrovascular Anatomy, Ischemic Stroke, and Intracranial Hemorrhage - Detailed Notes|NP1.8]]
- **Tapeworm infestation** in the psychosis lecture is a somatic delusion example, not an infection. [[Neuro-Psych/Lecture/NP2.23 Schizophrenia and Psychotic Disorders - Detailed Notes|NP2.23]]
- **Rabies** does not appear in the surveyed lecture or comparator notes, so it has no entry here.

## Provenance and maintenance

- Scope: 43 canonical notes (NP1.1–NP1.10, NP2.1–NP2.33) and the Neuro-Psych condition comparator sheets. No outside source was added.
- Merge new organism teaching into these profiles and tables rather than appending lecture-by-lecture blocks.
- Related: [[Neuro-Psych/Study Material/Conditions/Comparator/Neurodegenerative Disorders, Dementias, and Movement Disorders|Neurodegenerative comparator]] · [[Neuro-Psych/Study Material/Mnemonics|Mnemonics]] · [[Neuro-Psych/Lecture/Lecture Index|Lecture Index]]
