---
title: From Mood, Psychosis, or Trauma Timeline to DSM-5-TR Diagnosis and Psychopharmacology
type: integration
system: Neuro-Psych
exam_unit: Exam 2 Unit 6 - Psychosis, Substance Use, Trauma, FND, Forensics, and Behavioral Emergencies
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From Mood, Psychosis, or Trauma Timeline to DSM-5-TR Diagnosis and Psychopharmacology

[[Neuro-Psych/Neuro-Psych Hub|Neuro-Psych Hub]] · [[Neuro-Psych/Study Material/Conditions/Comparator/Mood, Anxiety, Trauma, Personality, and Neurodevelopmental Disorders|Mood & Trauma Comparator]] · [[Neuro-Psych/Study Material/Conditions/Comparator/Psychotic Disorders, Functional Neurologic Disorders, and Psychiatric Emergencies|Psychosis & FND Comparator]] · [[Neuro-Psych/Study Material/Drugs/Antidepressants, Anxiolytics, and Mood Stabilizers|Antidepressants & Mood Stabilizers]]

> [!summary] Core reasoning chain (`NP1.9`, `NP1.10`, `NP2.16`, `NP2.22`, `NP2.23`, `NP2.27`, `NP2.28`)
> Psychiatric board vignettes turn on **(1) medical/substance exclusion & safety triage** (`suicidality, tarasoff violence, delirium`), **(2) exact DSM-5-TR duration thresholds** (`<1 mo` vs `1–6 mo` vs `≥6 mo`; `3 d–1 mo` vs `>1 mo`; `≥4 d` vs `≥7 d`), **(3) mood-vs-psychosis primacy**, and **(4) matching receptor profile to comorbidities & contraindications**.

## 1. End-to-end psychiatric symptom-timeline to drug flow

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    Q["Psychiatric Presentation"] --> S{"Rule Out Substance / Medical /<br/>Delirium + Screen Suicide & Violence FIRST!"}
    S -->|"Psychosis Prominent"| PS["<1 mo: Brief Psychotic<br/>1–6 mo: Schizophreniform<br/>≥6 mo: Schizophrenia (SGA 1st line; Clozapine if ≥2 fail/suicidal)<br/>≥2 wk Psychosis WITHOUT Mood: Schizoaffective<br/>≥1 mo Delusion ONLY: Delusional Disorder"]
    S -->|"Mood Polarity"| MD["Always Check Prior Mania Before SSRI!<br/>≥2 wk ≥5 SIGECAPS: MDD (SSRI / Bupropion / Mirtazapine)<br/>≥4 d no hosp: Bipolar II (Quetiapine/Lurasidone/Lamotrigine)<br/>≥7 d or Hosp/Psychosis: Bipolar I (Lithium/Valproate + SGA)"]
    S -->|"Post-Trauma / Stressor"| TR["Non-life-threatening Stressor <3 mo: Adjustment Disorder<br/>Criterion A Trauma 3 d–1 mo: Acute Stress Disorder<br/>Criterion A >1 mo: PTSD (SSRI/SNRI + Prazosin nightmares + CBT)"]
    S -->|"Inconsistent Neuro Deficit<br/>(Hoover / PNES)"| FND["FND (Unconscious; Empathy + PT + CBT)<br/>vs Factitious (Sick Role) vs Malingering (External Gain)"]
    classDef act fill:#fde8e8,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class S dec
    class PS,MD,TR,FND out
```

![[Neuro-Psych/Other/Media/Schizophrenia-Spectrum.webp|740]]

## 2. Diagnostic separators & targeted pharmacotherapy matching

| Vignette scenario | Critical diagnostic rule | Medication choice & high-yield contraindication |
|---|---|---|
| **First episode MDD vs. Occult Bipolar** (`NP1.10`) | Starting an **SSRI/SNRI** without screening past **hypomania/mania** can trigger a **manic switch** | Bipolar depression → **`Quetiapine, Lurasidone, or Lamotrigine`**; acute mania → **`Lithium / Valproate + SGA`** |
| **MDD comorbidities** (`NP1.10`, `NP2.25`) | Tailor SSRI/atypical profile to patient risk: sexual dysfunction, weight, seizures, neuropathic pain | **Smoker / fatigue / sexual side effects**: **`Bupropion`** (**NEVER in anorexia/bulimia/seizures!**) · **Elderly anorexia/insomnia**: **`Mirtazapine`** · **Chronic pain**: **`Duloxetine`** · **Pregnancy**: **`Sertraline`** (`avoid Paroxetine!`) |
| **Refractory Schizophrenia or High Suicide Risk** (`NP2.18`, `NP2.22`, `NP2.23`) | Failure of **`≥2` adequate antipsychotic trials** OR persistent suicidal behavior | **`Clozapine`** (**ONLY antipsychotic reducing suicide!**) — monitor **`REMS ANC` (agranulocytosis), myocarditis, seizures**, avoid `fluvoxamine` CYP1A2 spike |
| **Severe `PTSD` nightmares + hyperarousal** (`NP2.27`) | Symptoms **`>1 month`** following Criterion A trauma | **`Sertraline / Paroxetine / Venlafaxine`** + **Trauma-focused `CBT` (`PE / EMDR`)** + **`Prazosin` (`α₁` blocker for trauma nightmares!)** — avoid chronic benzos |
| **Schizoid vs. Avoidant vs. Schizotypal** (`NP1.10`) | **Schizoid**: **voluntary detachment, indifferent to relationships** · **Avoidant**: **craves closeness**, paralyzed by rejection · **Schizotypal**: eccentric/magical beliefs | Respect **Schizoid** boundaries; use **CBT + SSRI** for **Avoidant**; **`DBT` + strict boundaries** for **Borderline (`splitting`)** |

## Related Lectures & Notes

- [[Neuro-Psych/Lecture/NP1.10 Personality Disorders, Defense Mechanisms, Mood Disorders, and Antidepressants-Anxiolytics - Detailed Notes|NP1.10 Mood & Personality]] · [[Neuro-Psych/Lecture/NP2.18 Suicide Risk Assessment and Prevention - Detailed Notes|NP2.18 Suicide]] · [[Neuro-Psych/Lecture/NP2.22 Antipsychotic Medications - Detailed Notes|NP2.22 Antipsychotics]] · [[Neuro-Psych/Lecture/NP2.23 Schizophrenia and Psychotic Disorders - Detailed Notes|NP2.23 Schizophrenia]] · [[Neuro-Psych/Lecture/NP2.27 Trauma, Stressor-Related Disorders, and PTSD - Detailed Notes|NP2.27 PTSD]] · [[Neuro-Psych/Study Material/Drugs/Antipsychotics, EPS, NMS, and Movement Disorder Pharmacology|Antipsychotic Pharmacology]]
