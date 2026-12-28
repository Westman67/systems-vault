---
title: Hypertensive Disorders of Pregnancy
type: condition-comparator
system: Repro
topic: hypertensive-disorders-of-pregnancy
status: active
cssclasses:
  - study-guide
---

# Hypertensive Disorders of Pregnancy

[[Repro/Repro Hub|Repro Hub]] · [[Repro/Study Material/Conditions/Comparator/Condition Comparators|Condition Comparators]] · [[Repro/Study Material/Conditions/Conditions Study Review|Conditions Study Review]]

> [!info] How to use this note
> Compare the four hypertension types, the severity of preeclampsia, and the drugs that treat them as taught in R21
> - Start with the matrix, then read the flowchart for the classification
> - **Solid arrows were taught in the lectures** and a dashed arrow or a *not taught* label is textbook backfill
> - Every table cites its lecture source and the detailed note keeps the exact teaching
> - These are source-backed course comparisons, not clinical guidance

**Bold** marks high-yield points carried over from the detailed notes

R21 supplied the RLS and practice questions only, with no transcript, so the cites are slide pages and not lecturer emphasis

## 1. Matrix of the conditions compared

| Condition | Defining feature as taught | Treatment or key action | Lecture |
|---|---|---|---|
| **Gestational hypertension** | BP 140/90 or more after 20 weeks, no proteinuria or systemic signs | Close monitoring, may progress to preeclampsia | [[Repro/Lecture/R21 Clinical Obstetrics Hypertension in Pregnancy - Detailed Notes\|R21]] |
| **Preeclampsia without severe features** | 140/90 or more after 20 weeks with proteinuria or organ findings, no severe criteria | Conservative outpatient monitoring, delivery at 37 weeks | [[Repro/Lecture/R21 Clinical Obstetrics Hypertension in Pregnancy - Detailed Notes\|R21]] |
| **Preeclampsia with severe features** | BP 160/110 or more, platelets under 100,000, liver or renal injury, pulmonary edema, or headache and visual change | Delivery, magnesium sulfate, and IV antihypertensives | [[Repro/Lecture/R21 Clinical Obstetrics Hypertension in Pregnancy - Detailed Notes\|R21]] |
| **Eclampsia** | New-onset grand mal seizure in preeclampsia | Magnesium sulfate first, then delivery after stabilization | [[Repro/Lecture/R21 Clinical Obstetrics Hypertension in Pregnancy - Detailed Notes\|R21]] |
| **HELLP syndrome** | Hemolysis, LDH 600 or more, AST and ALT over twice normal, platelets under 100,000 | Managed as severe preeclampsia | [[Repro/Lecture/R21 Clinical Obstetrics Hypertension in Pregnancy - Detailed Notes\|R21]] |
| **Chronic hypertension** | Hypertension before pregnancy or before 20 weeks, or not resolving postpartum | Oral labetalol, extended-release nifedipine, or methyldopa | [[Repro/Lecture/R21 Clinical Obstetrics Hypertension in Pregnancy - Detailed Notes\|R21]] |
| **Chronic hypertension with superimposed preeclampsia** | New preeclampsia features on chronic hypertension | Managed by the preeclampsia severity | [[Repro/Lecture/R21 Clinical Obstetrics Hypertension in Pregnancy - Detailed Notes\|R21]] |

*Sources R21 RLS pp. 22–25, 45–55, 76–78 and practice questions pp. 3–9*

## Clue to condition maps

Each map starts from what the patient or examiner finds and ends at the condition it points to.

### Type of hypertension

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    Q(["Blood pressure 140/90 or more in<br/>pregnancy"])
    Q --> A(["Present before pregnancy or before<br/>20 weeks?"])
    A -->|"yes"| C["Chronic hypertension<br/>labetalol, extended-release<br/>nifedipine, or methyldopa"]
    A -->|"no, new after 20 weeks"| B(["Proteinuria or new organ findings?"])
    B -->|"no"| G["Gestational hypertension<br/>monitor, may progress to preeclampsia"]
    B -->|"yes"| E["Preeclampsia"]
    C -->|"new proteinuria or organ<br/>findings"| SP["Chronic hypertension with<br/>superimposed preeclampsia"]
    E --> S(["Severe features?"])
    SP --> S
    S -->|"no"| NS["Without severe features<br/>outpatient monitoring, delivery at<br/>37 weeks"]
    S -->|"BP 160/110, platelets<br/>under 100,000, AST ALT<br/>twice normal, creatinine<br/>over 1.1, pulmonary<br/>edema, headache or<br/>visual change"| SV["With severe features<br/>delivery, magnesium, IV<br/>antihypertensives"]
    SV --> X(["Seizure?"])
    X -->|"yes"| EC["Eclampsia<br/>magnesium first, then delivery"]
    SV --> H(["Hemolysis, LDH 600 or more, high<br/>liver enzymes, low platelets?"])
    H -->|"yes"| HE["HELLP syndrome"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class Q,A,B,S,X,H dec
    class G,NS out
    class C,E,SP,SV,EC,HE warn
```

*Clue map of hypertension in pregnancy by timing, proteinuria, severe features, seizure, and HELLP*

### Organ findings

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Headache, visual change,<br/>hyperreflexia?"])
    N1["Cerebral edema and seizure<br/>risk<br/>PRES on imaging"]
    N2(["Seizure occurs?"])
    N3["Eclampsia"]
    N4["Stroke<br/>64 percent of preeclampsia<br/>deaths"]
    N5(["Epigastric or right upper<br/>quadrant pain with high AST<br/>and ALT?"])
    N6["Liver involvement<br/>HELLP or hepatic failure"]
    N7(["Platelets under 100,000 and<br/>hemolysis?"])
    N8["Thrombocytopenia and<br/>microangiopathic hemolytic<br/>anemia"]
    N9(["Dyspnea with crackles or low<br/>oxygen?"])
    N10["Pulmonary edema<br/>capillary leak and low oncotic<br/>pressure"]
    N11(["Rising creatinine and<br/>proteinuria?"])
    N12["Glomerular endotheliosis<br/>oliguria and acute tubular<br/>necrosis"]
    N13(["Abdominal pain with vaginal<br/>bleeding or poor fetal growth?"])
    N14["Placental abruption, growth<br/>restriction, oligohydramnios"]
    N15["Severe features: delivery,<br/>magnesium, IV<br/>antihypertensives"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N5
    N1 --> N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N5
    N3 -.-> N4
    N3 --> N5
    N5 -->|"yes"| N6
    N5 -->|"no"| N7
    N6 --> N7
    N7 -->|"yes"| N8
    N7 -->|"no"| N9
    N8 --> N9
    N9 -->|"yes"| N10
    N9 -->|"no"| N11
    N10 --> N11
    N11 -->|"yes"| N12
    N11 -->|"no"| N13
    N12 --> N13
    N13 -->|"yes"| N14
    N13 -->|"no"| N15
    N14 --> N15
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N1,N3,N6,N8,N10,N12,N14,N15 warn
    class N4 ext
    class N0,N2,N5,N7,N9,N11,N13 dec
```

*Clue map of preeclampsia organ findings to their complication*

### Severe hypertension and seizure

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    Q(["Severe BP 160/110 or more<br/>persisting 15 minutes"])
    Q --> A(["IV access?"])
    A -->|"yes"| L["IV labetalol 20, 40, 80 mg or IV<br/>hydralazine 5 to 10 mg"]
    A -->|"no"| N["Oral nifedipine 10, 20, 40 mg"]
    Q --> M["Magnesium sulfate 4 to 6 g then 1<br/>to 2 g per hour"]
    M --> T(["Reflexes lost, respiratory rate low?"])
    T -->|"yes"| CG["Magnesium toxicity<br/>stop infusion, IV calcium gluconate"]
    Q --> S(["Seizure?"])
    S -->|"yes"| E["Eclampsia algorithm<br/>left lateral, airway, magnesium<br/>load, second 2 g if recurrent"]
    E --> R(["Seizure after the second load?"])
    R -->|"yes"| BZ["Benzodiazepine or phenytoin"]
    E -.-> UT["Pitocin induction after stabilization"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class Q,A,T,S,R dec
    class L,N,M,UT out
    class CG,E,BZ warn
```

*Action map for severe hypertension, magnesium toxicity, and eclampsia*

## 2. Classification flowchart

## 3. Severe features and drugs

| Group | Findings |
|---|---|
| **Symptoms** | Headache, visual change, epigastric or right upper quadrant pain |
| **Examination** | BP 160 or more systolic or 110 or more diastolic, papilledema, pulmonary edema |
| **Laboratory** | Platelets under 100,000, AST and ALT over twice normal, creatinine over 1.1 mg/dL, hemolysis, raised PT and PTT |

| Drug | Where used | Caution |
|---|---|---|
| **Magnesium sulfate** | Seizure prophylaxis and eclampsia, 4 to 6 g load then 1 to 2 g per hour | Lost reflexes, respiratory depression, cardiac arrest, so give calcium gluconate |
| **IV labetalol** | First line for severe hypertension, 20 then 40 then 80 mg | Bronchoconstriction, avoid in asthma |
| **IV hydralazine** | First line for severe hypertension, 5 or 10 mg | Reflex tachycardia, lupus-like syndrome |
| **Oral nifedipine** | Severe hypertension without IV access, 10 mg | Not sublingual |
| **Methyldopa** | Chronic hypertension | Sedation, depression, dizziness |

*Sources R21 RLS pp. 46–55, 59–77*

## 4. Exam discriminators

| If the question says | Think | Why |
|---|---|---|
| BP 148/92 twice at 32 weeks, no protein, normal before | Gestational hypertension | New after 20 weeks without proteinuria |
| BP 146/92 at 10 weeks with no prior history | Chronic hypertension | Present before 20 weeks |
| BP 162/110, headache, platelets 95,000 | Preeclampsia with severe features | Severe BP, symptoms, and thrombocytopenia |
| BP 145/95, 1+ protein, normal labs at 35 weeks | Preeclampsia without severe features | Outpatient monitoring |
| Tonic-clonic seizure in preeclampsia | Eclampsia | Give magnesium sulfate first |
| Lethargy, low reflexes, respiratory rate 10 on magnesium | Magnesium toxicity | Give calcium gluconate |

## Related

- [[Repro/Study Material/Conditions/Comparator/Condition Comparators|Condition Comparators hub]]
- [[Gestational Trophoblastic Disease and Early Pregnancy|Gestational Trophoblastic Disease and Early Pregnancy]] for the placental pathology
- [[Repro/Study Material/Drugs/Drug Comparator|Drug Comparator]]
- [[Repro/Other/Study Material/Topics/Repro - Clinical|Clinical Topic]]
