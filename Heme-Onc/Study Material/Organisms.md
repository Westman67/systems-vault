---
title: Organism Review
type: organism-index
system: Heme-Onc
status: complete
cssclasses:
  - study-guide
aliases:
  - "Heme-Onc - Organisms Mentioned"
  - "Heme-Onc - Organism Review"
---

# Organism Review

[[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]] · [[Heme-Onc/Study Material/Conditions/Comparator/Condition Comparators|Condition Comparators]] · [[Heme-Onc/Study Material/Drugs/Drug Comparator|Drug Comparator]]

> [!summary] How to use this note
> This is an **organism-centered synthesis of H1–H26**, not a lecture log. Start with the rapid review, then use the maps for hemolysis, marrow failure, oncogenesis, and transfusion. Each fact links to the note that supports it. "Comparator only" means the detail appears in a condition comparator sheet but not in a canonical lecture note.

## Exam-priority rapid review

| Organism/group | Heme-Onc association | Best discriminator | Source |
|---|---|---|---|
| Parvovirus B19 | Aplastic crisis in hemolytic disease; pure red cell aplasia | Hemolysis or anemia with an **inappropriately low reticulocyte count** | [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes\|H6]], [[Heme-Onc/Lecture/H15 Benign Hematology TBL and Hematopathology Lab - Detailed Notes\|H15]] |
| *Mycoplasma pneumoniae* | Cold AIHA | IgM, **DAT C3+ and IgG−**; warm blood products to 37 °C | [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes\|H4]], [[Heme-Onc/Lecture/H15 Benign Hematology TBL and Hematopathology Lab - Detailed Notes\|H15]] |
| EBV | Cold AIHA, mononucleosis, Burkitt, DLBCL, Hodgkin lymphoma | Downey cells and Monospot when benign; starry sky in endemic Burkitt | [[Heme-Onc/Lecture/H15 Benign Hematology TBL and Hematopathology Lab - Detailed Notes\|H15]], [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes\|H20]] |
| Shiga toxin–producing *E. coli* (O157:H7) | Typical HUS | Bloody colitis, then MAHA, low platelets, and AKI with **normal PT/aPTT** | [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes\|H4]], [[Heme-Onc/Lecture/H9 Secondary Hemostasis Disorders - Detailed Notes\|H9]] |
| *S. pneumoniae*, *N. meningitidis*, *H. influenzae* type b | Sepsis in functional asplenia | Sickle cell with fever ≥101 °F needs urgent IV ceftriaxone | [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes\|H4]] |
| *Salmonella* | Osteomyelitis in sickle cell disease | Bone infection plus SCD | [[Heme-Onc/Lecture/H5 Anemia III - Macrocytic and Megaloblastic Anemias - Detailed Notes\|H5]] |
| *Plasmodium vivax/ovale* | Infectious hemolysis | Blood smear; *Anopheles* vector; artemisinin | [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes\|H4]] |
| *Babesia* | Infectious hemolysis; transfusion-transmitted | Blood smear; donor testing in endemic states only | [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes\|H4]], [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes\|H23]] |
| *Helicobacter pylori* | Gastric MALT lymphoma; impaired iron and B12 uptake | Early lymphoma often regresses with eradication; `t(11;18)` predicts resistance | [[Heme-Onc/Lecture/H3 Anemia I - Microcytic Anemias and Iron Metabolism - Detailed Notes\|H3]], [[Heme-Onc/Lecture/H5 Anemia III - Macrocytic and Megaloblastic Anemias - Detailed Notes\|H5]], [[Heme-Onc/Lecture/H14 Pathology of Malignant Hematology - Detailed Notes\|H14]], [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes\|H20]] |
| HTLV-1 | Adult T-cell leukemia/lymphoma | T-cell neoplasm with **hypercalcemia** | [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes\|H20]] |
| HHV-8 | Primary effusion lymphoma | Named virus–lymphoma pair | [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes\|H20]] |
| HPV | Cervical, penile, and oral cancers | **E6 degrades p53; E7 inactivates RB** | [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes\|H16]], [[Heme-Onc/Lecture/H17 Principles of Neoplasia II - Detailed Notes\|H17]] |
| HBV / HCV | Hepatocellular carcinoma | HBV integrates; HCV does not and acts through cirrhosis | [[Heme-Onc/Lecture/H17 Principles of Neoplasia II - Detailed Notes\|H17]] |

## High-yield comparison maps

### From blood finding to organism

> [!note] Purpose
> This organizes associations taught in the block. It is a retrieval aid, not a diagnostic or treatment algorithm.

```mermaid
flowchart TD
    A["Anemia or cytopenia with an infectious clue"] --> B{"Dominant finding"}
    B -->|"Low reticulocytes"| P["Parvovirus B19"]
    B -->|"DAT C3 positive, IgG negative"| C["Mycoplasma pneumoniae or EBV"]
    B -->|"Schistocytes, low platelets, AKI, normal PT and aPTT"| H["Shiga toxin E. coli or Shigella"]
    B -->|"Organism seen on blood smear"| S["Plasmodium or Babesia"]
    B -->|"Pancytopenia, hypocellular marrow"| M["Viral trigger: EBV, CMV, HIV, parvovirus, others"]
    B -->|"Schistocytes with prolonged PT and aPTT"| D["DIC: sepsis, meningococcemia, invasive fungi, malaria"]

    classDef start fill:#dbeafe,stroke:#2563eb,color:#111827;
    classDef decision fill:#fef3c7,stroke:#d97706,color:#111827;
    classDef organism fill:#dcfce7,stroke:#16a34a,color:#111827;
    class A start;
    class B decision;
    class P,C,H,S,M,D organism;
```

### Infection-linked hemolysis and marrow failure

| Pattern | Organisms named | Mechanism | Key test | Action taught | Source |
|---|---|---|---|---|---|
| Cold AIHA | *M. pneumoniae*, EBV | IgM binds below 37 °C and fixes C3 | DAT C3+, IgG− | Avoid cold, treat the infection, warm products to 37 °C | [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes\|H4]], [[Heme-Onc/Lecture/H15 Benign Hematology TBL and Hematopathology Lab - Detailed Notes\|H15]] |
| Typical HUS | STEC O157:H7, *Shigella dysenteriae* type 1; also *S. pneumoniae* and HIV as acquired causes | Shiga-like toxin injures endothelium | Coombs-negative; normal PT, aPTT, fibrinogen | Dialysis and supportive care | [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes\|H4]], [[Heme-Onc/Lecture/H9 Secondary Hemostasis Disorders - Detailed Notes\|H9]] |
| Infectious hemolysis | *P. vivax/ovale*, *Babesia* | Organisms identified on smear | Light microscopy | Artemisinin for malaria; RBC exchange for babesiosis or severe malaria | [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes\|H4]], [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes\|H23]] |
| Aplastic crisis / red cell aplasia | Parvovirus B19 | Tropism for RBC precursors | Low reticulocytes; parvovirus PCR | IVIG for persistent infection | [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes\|H6]], [[Heme-Onc/Lecture/H15 Benign Hematology TBL and Hematopathology Lab - Detailed Notes\|H15]] |
| Acquired aplastic anemia | EBV, CMV, HIV, HHV-6, VZV, measles, adenovirus, mycobacteria, parvovirus B19 | Direct marrow injury or a trigger for autoreactive T cells | Biopsy cellularity <25% in severe disease | Exclude viral suppression during workup | [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes\|H6]] |
| DIC | Meningococcemia, malaria, invasive fungi, sepsis | Tissue factor release or diffuse endothelial damage | Prolonged PT/aPTT, low fibrinogen, high D-dimer | Treat the cause; support with platelets, FFP, cryoprecipitate | [[Heme-Onc/Lecture/H9 Secondary Hemostasis Disorders - Detailed Notes\|H9]] |

> [!warning] HUS trap
> HUS and DIC both produce schistocytes and low platelets. Normal PT, aPTT, and fibrinogen favor HUS or TTP. The warning to avoid antibiotics in STEC-HUS is comparator only: [[Heme-Onc/Study Material/Conditions/Comparator/Hemostasis, Coagulopathies, and Thrombophilia|Hemostasis comparator]].

### Oncogenic organisms

| Organism | Genome/type | Neoplasm named | Mechanism or clue | Source |
|---|---|---|---|---|
| HPV | DNA virus | Cervix, penis, oral | E6 → p53 loss; E7 → RB loss; loss of G1/S arrest | [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes\|H16]], [[Heme-Onc/Lecture/H17 Principles of Neoplasia II - Detailed Notes\|H17]] |
| HBV | DNA virus | HCC | Early integration disrupts host DNA | [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes\|H16]], [[Heme-Onc/Lecture/H17 Principles of Neoplasia II - Detailed Notes\|H17]] |
| HCV | RNA virus | HCC; splenic marginal zone lymphoma; DLBCL | No integration; chronic inflammation → cirrhosis → HCC | [[Heme-Onc/Lecture/H17 Principles of Neoplasia II - Detailed Notes\|H17]], [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes\|H20]] |
| EBV | DNA virus | Burkitt, DLBCL, Hodgkin, nasopharyngeal carcinoma | Endemic African Burkitt involves the jaw | [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes\|H16]], [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes\|H20]] |
| HHV-8 | Listed among oncogenic viruses | Primary effusion lymphoma | Association only | [[Heme-Onc/Lecture/H17 Principles of Neoplasia II - Detailed Notes\|H17]], [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes\|H20]] |
| HTLV-1 | RNA retrovirus | Adult T-cell leukemia/lymphoma | Hypercalcemia | [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes\|H16]], [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes\|H20]] |
| HIV | Listed among oncogenic viruses | Burkitt and other lymphomas in immunodeficiency | Impaired immune surveillance, not a direct oncogene | [[Heme-Onc/Lecture/H14 Pathology of Malignant Hematology - Detailed Notes\|H14]], [[Heme-Onc/Lecture/H17 Principles of Neoplasia II - Detailed Notes\|H17]], [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes\|H20]] |
| *H. pylori* | Bacterium | Gastric MALT lymphoma | Chronic antigenic stimulation | [[Heme-Onc/Lecture/H14 Pathology of Malignant Hematology - Detailed Notes\|H14]], [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes\|H20]] |

### Transfusion-transmitted infection

Units cannot ship until every mandatory infectious test is negative. [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23]]

| Organism | Donor testing rule | Per-unit risk taught |
|---|---|---|
| Bacteria (no species named) | Not on the mandatory list in the note | **Most common:** 1 in 100,000 platelets; 1 in 250,000 RBCs |
| HIV-1/2, HBV, HCV | Mandatory | About 1 in 2 million |
| HTLV-I/II | Mandatory | ≤1 in 3 million |
| West Nile virus | Mandatory | ≤1 in 3 million |
| *Trypanosoma cruzi* (Chagas) | **Initial donation only** | ≤1 in 3 million |
| *Babesia* | **Endemic states only** | Variable |
| *Treponema pallidum* (syphilis) | Mandatory | Not given |
| CMV | Not on the mandatory list; CMV-seronegative units are a special modification | ≤1 in 3 million |
| Malaria | Not on the mandatory list | ≤1 in 3 million |

Platelets carry the highest bacterial risk because they are stored at **room temperature for 5–7 days**. Bacterial contamination caused 13% of FDA-reported transfusion deaths in 2017–2021, ranking fourth. [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23]]

## Bacteria

### Encapsulated organisms and asplenia

> [!summary] Rapid recall
> Autosplenectomy in sickle cell disease removes protection against ***S. pneumoniae*, *N. meningitidis*, and *H. influenzae* type b**. Sepsis is one of the lecture's "five killers."

- **Prevention:** newborn screening, penicillin prophylaxis, and immunization. [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4]]
- **Fever ≥101 °F:** blood cultures and urgent IV ceftriaxone. [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4]]
- **Splenectomy:** the same logic applies in hereditary spherocytosis, with vaccination plus penicillin prophylaxis. [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4]]
- **Complement blockade:** C5 inhibitors for PNH or atypical HUS require meningococcal vaccination and prophylaxis. [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4]], [[Heme-Onc/Lecture/H15 Benign Hematology TBL and Hematopathology Lab - Detailed Notes|H15]]
- ***N. meningitidis* second role:** meningococcemia is a named DIC trigger. [[Heme-Onc/Lecture/H9 Secondary Hemostasis Disorders - Detailed Notes|H9]]
- ***S. pneumoniae* second role:** listed as an acquired cause of HUS. [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4]]

### *Salmonella*

- Suspect it when a patient with sickle cell disease develops osteomyelitis. [[Heme-Onc/Lecture/H5 Anemia III - Macrocytic and Megaloblastic Anemias - Detailed Notes|H5]]
- **Unrelated laboratory use:** the Ames test plates histidine-auxotrophic *Salmonella* on histidine-free media and counts revertant colonies to measure mutagenic power. [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes|H16]]

### Shiga toxin–producing *E. coli* and *Shigella*

> [!summary] Rapid recall
> Bloody colitis followed by **MAHA, thrombocytopenia, and AKI**. Coagulation studies stay normal.

- *E. coli* O157:H7 makes a Shiga-like toxin that injures endothelium. [[Heme-Onc/Lecture/H9 Secondary Hemostasis Disorders - Detailed Notes|H9]]
- *Shigella dysenteriae* type 1 is the species named as an alternative. [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4]]
- A post-diarrheal history separates HUS from TTP, whose marker is ADAMTS13 <10%. [[Heme-Onc/Lecture/H9 Secondary Hemostasis Disorders - Detailed Notes|H9]], [[Heme-Onc/Lecture/H26 Hematology and Oncology NBME Review and Neoplasia TBL - Detailed Notes|H26]]
- Atypical HUS is complement-mediated and responds to eculizumab. [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4]], [[Heme-Onc/Lecture/H9 Secondary Hemostasis Disorders - Detailed Notes|H9]]

### *Mycoplasma pneumoniae*

- Triggers cold agglutinin disease, which is often self-limited. [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4]]
- The DAT pattern is C3+ and IgG−. Warm AIHA is IgG+. [[Heme-Onc/Lecture/H15 Benign Hematology TBL and Hematopathology Lab - Detailed Notes|H15]]

### *Helicobacter pylori*

- **Lymphoma:** chronic antigenic drive produces gastric MALT lymphoma, CD20+, CD5−, CD10−. [[Heme-Onc/Lecture/H14 Pathology of Malignant Hematology - Detailed Notes|H14]]
- **Treatment logic:** eradication yields 60–80% regression. `t(11;18)`, present in about 25%, predicts antibiotic resistance and shifts treatment to RT or rituximab. [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes|H20]]
- **Anemia:** *H. pylori*/atrophic gastritis impairs iron absorption and is a listed cause of B12 deficiency. [[Heme-Onc/Lecture/H3 Anemia I - Microcytic Anemias and Iron Metabolism - Detailed Notes|H3]], [[Heme-Onc/Lecture/H5 Anemia III - Macrocytic and Megaloblastic Anemias - Detailed Notes|H5]]

### Febrile neutropenia: no species named

- ANC <500 carries high sepsis risk. The acute leukemia case (ANC 30) is managed with blood cultures and empiric **cefepime**, described as antipseudomonal coverage. [[Heme-Onc/Lecture/H2 Approach to the Hematology Patient and Labs - Detailed Notes|H2]]
- *Pseudomonas* is implied by that drug choice. It is not taught as an organism in this block.

### Bacteria in diagnostic or treatment context

- ***Treponema pallidum*:** mandatory donor screening target. [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23]]
- **Mycobacteria / TB:** a listed marrow-failure infection, and TB testing (PPD/QuantiFERON) appears in the hematology workup. [[Heme-Onc/Lecture/H2 Approach to the Hematology Patient and Labs - Detailed Notes|H2]], [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes|H6]]
- **BCG:** intravesical immunotherapy for bladder cancer. [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes|H16]]
- **Bacterial overgrowth:** in the historical Schilling test, correction after antibiotics points to overgrowth as the cause of B12 malabsorption. [[Heme-Onc/Lecture/H11 Hematology Review and Anemia Case Study - Detailed Notes|H11]]

## Viruses

### Parvovirus B19

> [!important] Association
> Low reticulocytes in a patient who should be compensating for hemolysis. Marrow output has stopped.

- Tropism for red cell precursors causes pure red cell aplasia. Persistent infection responds to IVIG. [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes|H6]]
- In a child with macrocytic anemia and 0 reticulocytes, send **parvovirus PCR and erythrocyte ADA**. Elevated ADA supports Diamond-Blackfan anemia; normal ADA fits transient erythroblastopenia of childhood. [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes|H6]]
- Exclude infection before giving steroids, which can worsen occult persistent parvovirus. [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes|H6]]
- Hereditary spherocytosis is a comparator-only setting for the aplastic crisis: [[Heme-Onc/Study Material/Conditions/Comparator/Anemias and Bone Marrow Failure Syndromes|Anemia comparator]].

### Epstein-Barr virus

| Setting | Clue | Source |
|---|---|---|
| Infectious mononucleosis | Teen with fever, sore throat, tender cervical nodes; **Downey cells**; Monospot, VCA IgM/IgG, EBNA | [[Heme-Onc/Lecture/H15 Benign Hematology TBL and Hematopathology Lab - Detailed Notes\|H15]] |
| Cold AIHA | DAT C3+ | [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes\|H4]], [[Heme-Onc/Lecture/H15 Benign Hematology TBL and Hematopathology Lab - Detailed Notes\|H15]] |
| Burkitt lymphoma | Endemic African form in the jaw; `t(8;14)` *MYC* | [[Heme-Onc/Lecture/H14 Pathology of Malignant Hematology - Detailed Notes\|H14]], [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes\|H20]] |
| Other neoplasms | DLBCL, Hodgkin lymphoma, nasopharyngeal carcinoma | [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes\|H16]], [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes\|H20]] |
| Marrow failure | Listed infectious trigger | [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes\|H6]] |

**Trap:** atypical lymphocytes in mononucleosis are polymorphic and polyclonal. Leukemic blasts are uniform. [[Heme-Onc/Lecture/H15 Benign Hematology TBL and Hematopathology Lab - Detailed Notes|H15]]

### HTLV-1

- RNA retrovirus that causes adult T-cell leukemia/lymphoma, with hypercalcemia. [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes|H16]], [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes|H20]]
- Donors are screened for HTLV-I/II. [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23]]
- Cloverleaf nuclei and punched-out lytic bone lesions are comparator only: [[Heme-Onc/Study Material/Conditions/Comparator/Lymphomas and Plasma Cell Dyscrasias|Lymphoma comparator]].
- External mnemonic already in the vault: Three Ts for Tokyo, Togo, and Trinidad. *(GuruPrep p.335; see [[Heme-Onc/Study Material/Mnemonics|Mnemonics]])*

### Human papillomavirus

- E6 degrades p53 and E7 inactivates RB, so cells pass G1/S unchecked. [[Heme-Onc/Lecture/H17 Principles of Neoplasia II - Detailed Notes|H17]]
- More than 150 subtypes exist. Vaccination is **primary** prevention; Pap testing is secondary. [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes|H16]]

### Hepatitis B and C

- **HBV:** DNA virus with early integration. Vaccination prevents cancer. [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes|H16]], [[Heme-Onc/Lecture/H17 Principles of Neoplasia II - Detailed Notes|H17]]
- **HCV:** RNA virus that does not integrate. It is also linked to splenic marginal zone lymphoma and DLBCL. [[Heme-Onc/Lecture/H17 Principles of Neoplasia II - Detailed Notes|H17]], [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes|H20]]
- Hepatitis testing belongs in the lymphoma staging workup. [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes|H20]]
- Hepatitis B/C can cause a **polyclonal** gammopathy, unlike the monoclonal spike of myeloma. [[Heme-Onc/Lecture/H21 Plasma Cell Dyscrasias - Detailed Notes|H21]]
- Adult ITP linked to HCV or HIV is comparator only: [[Heme-Onc/Study Material/Conditions/Comparator/Hemostasis, Coagulopathies, and Thrombophilia|Hemostasis comparator]].

### HIV

- **Lymphoma:** reduced immune surveillance; associated with Burkitt lymphoma. [[Heme-Onc/Lecture/H14 Pathology of Malignant Hematology - Detailed Notes|H14]], [[Heme-Onc/Lecture/H17 Principles of Neoplasia II - Detailed Notes|H17]], [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes|H20]]
- **Platelets:** listed as a cause of impaired platelet production. [[Heme-Onc/Lecture/H8 Primary Hemostasis Disorders - Detailed Notes|H8]]
- **Marrow and hemolysis:** listed with aplastic anemia triggers and acquired HUS causes. [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4]], [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes|H6]]
- **Drug effect:** zidovudine can raise the MCV to 140–150 fL. [[Heme-Onc/Lecture/H5 Anemia III - Macrocytic and Megaloblastic Anemias - Detailed Notes|H5]]
- **Protein studies:** a cause of polyclonal gammopathy. [[Heme-Onc/Lecture/H21 Plasma Cell Dyscrasias - Detailed Notes|H21]]
- **Transfusion:** a later HIV-positive donor test triggers lookback of prior recipients. [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23]]
- CD4 on helper T cells is the HIV receptor. [[Heme-Onc/Lecture/H14 Pathology of Malignant Hematology - Detailed Notes|H14]]

### CMV and HHV-8

- **CMV:** marrow-failure trigger, cause of polyclonal gammopathy, and transfusion risk. CMV-seronegative products are available. [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes|H6]], [[Heme-Onc/Lecture/H21 Plasma Cell Dyscrasias - Detailed Notes|H21]], [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23]]
- **HHV-8:** primary effusion lymphoma. Kaposi sarcoma does not appear in the surveyed Heme-Onc notes. [[Heme-Onc/Lecture/H20 Leukemias and Lymphomas - Detailed Notes|H20]]

### Other named viruses

| Virus | Role in this block | Source |
|---|---|---|
| HHV-6, VZV, adenovirus | Listed aplastic anemia infections | [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes\|H6]] |
| Measles | Aplastic anemia trigger; impaired platelet production | [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes\|H6]], [[Heme-Onc/Lecture/H8 Primary Hemostasis Disorders - Detailed Notes\|H8]] |
| West Nile virus | Mandatory donor screening | [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes\|H23]] |
| BK virus, adenovirus | Named in the PCR/serology workup | [[Heme-Onc/Lecture/H2 Approach to the Hematology Patient and Labs - Detailed Notes\|H2]] |
| Rhinovirus/enterovirus | Positive test in the acute leukemia case | [[Heme-Onc/Lecture/H2 Approach to the Hematology Patient and Labs - Detailed Notes\|H2]] |
| Rous sarcoma virus | Historical proof of viral oncogenesis (Peyton Rous, 1909) | [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes\|H16]] |

> [!warning] Abbreviation trap
> In the carcinogenesis lecture, **RSV means Rous sarcoma virus**, not respiratory syncytial virus. [[Heme-Onc/Lecture/H16 Introduction to Clinical Oncology (Grasso Module) - Detailed Notes|H16]]

## Parasites

### *Plasmodium*

- *P. vivax* and *P. ovale* are the species named, transmitted by *Anopheles*. [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4]]
- Diagnose on light microscopy; treat with artemisinin. [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4]], [[Heme-Onc/Lecture/H15 Benign Hematology TBL and Hematopathology Lab - Detailed Notes|H15]]
- Severe malaria is an indication for RBC exchange. [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23]]
- Malaria is also a DIC trigger and a smear inclusion to look for. [[Heme-Onc/Lecture/H3 Anemia I - Microcytic Anemias and Iron Metabolism - Detailed Notes|H3]], [[Heme-Onc/Lecture/H9 Secondary Hemostasis Disorders - Detailed Notes|H9]]

### *Babesia*

- Diagnosed on blood smear, like malaria. [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4]]
- RBC exchange is a listed treatment. Donor testing applies in endemic states only. [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23]]

### *Trypanosoma cruzi*

- Chagas disease is taught here only as a donor-screening target, tested at the initial donation. [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23]]

### *Diphyllobothrium latum* (comparator only)

- Listed as a cause of B12 deficiency in the [[Heme-Onc/Study Material/Conditions/Comparator/Anemias and Bone Marrow Failure Syndromes|Anemia comparator]]. The canonical macrocytic lecture note does not name it.

### Hookworm (external supplement)

- Described as the leading worldwide cause of iron deficiency anemia in the First Aid Cases supplement within [[Heme-Onc/Lecture/H3 Anemia I - Microcytic Anemias and Iron Metabolism - Detailed Notes|H3]], not in the lecture itself. No species is named.

## Fungi

- ***Aspergillus*:** galactomannan is the named marker in the workup of immunosuppressed patients. Fungitell is listed beside it. [[Heme-Onc/Lecture/H2 Approach to the Hematology Patient and Labs - Detailed Notes|H2]]
- **Invasive fungi:** a broad DIC trigger with no species named. [[Heme-Onc/Lecture/H9 Secondary Hemostasis Disorders - Detailed Notes|H9]]
- No other fungal genus receives organism-specific teaching in H1–H26.

## Source-resolution guardrails

- **Seronegative hepatitis** is the classic aplastic anemia trigger, but no virus is identified. Do not convert it to hepatitis A, B, or C. [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes|H6]]
- **"Post-viral" ITP, TEC, and transient lupus anticoagulant** are taught without a named virus. [[Heme-Onc/Lecture/H5 Anemia III - Macrocytic and Megaloblastic Anemias - Detailed Notes|H5]], [[Heme-Onc/Lecture/H8 Primary Hemostasis Disorders - Detailed Notes|H8]], [[Heme-Onc/Lecture/H9 Secondary Hemostasis Disorders - Detailed Notes|H9]]
- ***P. falciparum*, *Bartonella*, and *Clostridium perfringens*** do not appear in the surveyed lecture or comparator notes, so they have no entry here.
- **Bacterial transfusion sepsis** is taught by product and storage temperature, not by species. [[Heme-Onc/Lecture/H23 Introduction to Transfusion Medicine - Detailed Notes|H23]]

## Provenance and maintenance

- Scope: canonical notes H1–H26 and the Heme-Onc condition comparator sheets. No outside source was added.
- Items labeled external were already marked that way in the vault.
- Merge new organism teaching into these profiles and tables rather than appending lecture-by-lecture blocks.
- Related: [[Heme-Onc/Study Material/Conditions/Comparator/Transfusion Medicine and Blood Product Reactions|Transfusion comparator]] · [[Heme-Onc/Study Material/Conditions/Comparator/Principles of Neoplasia and Inherited Cancer Syndromes|Neoplasia comparator]] · [[Heme-Onc/Lecture/Lecture Index|Lecture Index]]
