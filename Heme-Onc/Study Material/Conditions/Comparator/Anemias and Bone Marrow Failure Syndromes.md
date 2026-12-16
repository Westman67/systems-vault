---
title: Anemias and Bone Marrow Failure Syndromes
type: condition-comparator
system: Heme-Onc
topic: anemias and bone marrow failure
status: active
cssclasses:
  - study-guide
---

# Anemias and Bone Marrow Failure Syndromes

[[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Study Material/Conditions/Comparator/Heme-Onc - Condition Comparators|Condition Comparators]] · [[Heme-Onc/Study Material/Conditions/Heme-Onc - Conditions Quick HY Review|Conditions Quick HY Review]] · [[Heme-Onc/Study Material/Integration/From MCV and Reticulocytes to Anemia Mechanism and Therapy|Anemia Integration]]

> [!info] How to use this note
> - Organizes anemia first by **MCV** (`<80`, `80–100`, `>100 fL`) and **corrected reticulocyte / RI response** (`RI >2%` adequate hemolysis/bleed vs. `<2%` hypoproliferative), then separates microcytic, hemolytic, megaloblastic, and marrow-failure syndromes (`H2`–`H6`, `H11`, `H15`)
> - Notes explicitly flag **NBME reference disagreements** taught in `H3` (`Hb <13.5 M`, `ferritin <20 M / <10 F` vs. modern `<30`)

## 1. Master MCV & reticulocyte triage

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 26
    padding: 6
---
flowchart TD
    AN{"↓ Hemoglobin / Hematocrit<br/>Check MCV + Corrected Retic Index"}
    AN -->|"MCV <80 fL (Microcytic)"| MIC{"Iron studies & smear"}
    MIC -->|"↓Ferritin, ↑TIBC, ↑RDW"| IDA["Iron Deficiency Anemia<br/>Find bleeding source (colonoscopy/rectal!)"]
    MIC -->|"↑Ferritin, ↓TIBC (↑Hepcidin)"| ACD["Anemia of Chronic Disease<br/>(early normocytic → microcytic)"]
    MIC -->|"Normal/↑Fe & Ferritin, target cells"| TH["Thalassemia (Mentzer <13)"]
    MIC -->|"↑Fe, ringed sideroblasts (Prussian blue)"| SID["Sideroblastic (ALAS2 / Lead / B6 / EtOH)"]
    AN -->|"MCV 80–100 fL (Normocytic)"| NOR{"Reticulocyte Index (RI)?"}
    NOR -->|"RI ≥2% (↑LDH, ↑unconj bili, ↓haptoglobin)"| HEM["Hemolytic Anemia<br/>DAT+ vs DAT- · Intra vs Extravascular"]
    NOR -->|"RI <2% (Hypoproliferative)"| HYP["Early IDA/ACD, CKD (↓EPO),<br/>Aplastic Anemia / Marrow Failure"]
    AN -->|"MCV >100 fL (Macrocytic)"| MAC{"Hypersegmented PMNs ≥5–6 lobes?"}
    MAC -->|"Yes (Megaloblastic)"| MEG["B12 (↑MMA + ↑HCY, SACD)<br/>vs Folate (Nml MMA + ↑HCY) vs MTX/HU"]
    MAC -->|"No (Non-megaloblastic)"| NMG["EtOH, Liver disease (target cells),<br/>Hypothyroidism, ↑↑Retics"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class AN,MIC,NOR,MAC dec
    class IDA,ACD,TH,SID,HEM,HYP,MEG,NMG out
```

## 2. Microcytic anemias compared (`MCV <80 fL`, `H3`, `H11`)

| Condition | Mechanism | Fe / Ferritin / TIBC | Peripheral smear & special test | Management & trap |
|---|---|---|---|---|
| **Iron Deficiency Anemia (IDA)** | Chronic blood loss (**adult GI/colon malignancy → ALWAYS do rectal exam + FOBT/colonoscopy!**, menses), malabsorption (celiac/duodenum), ↑demand (pregnancy/toddlers on cow's milk) | **↓Fe, ↓Ferritin (`NBME <20 M / <10 F`, clinical `<30`), ↑TIBC, ↑RDW** | Hypochromic microcytic RBCs, pencil cells, **reactive thrombocytosis**, ↑FEP (free erythrocyte protoporphyrin) | Oral/IV iron (**↑hepcidin blocks gut absorption — alternate-day dosing!**) + find bleeding source; **Plummer–Vinson** triad (`esophageal web + IDA + dysphagia`) |
| **Anemia of Chronic Disease (ACD)** | Cytokines (**IL-6**) → **↑Hepcidin** degrades **ferroportin** → iron trapped in macrophages (`↑ferritin, ↓release to erythroid precursors`) | **↓Fe, ↑Ferritin, ↓TIBC, ↓% transferrin sat** | Normocytic early → microcytic later | **Treat underlying inflammatory/infectious/neoplastic disease** (EPO/iron selectively in CKD) |
| **α- & β-Thalassemias** | **α**: gene deletions on chr 16 (`1 silent`, `2 trait`, **`3 HbH [β4]`**, **`4 Hb Bart [γ4] hydrops fetalis`**) · **β**: chromosome 11 splice/promoter point mutations (`β-minor` mild vs. `β-major` Cooley severe after HbF falls!) | **Normal/↑Fe & Ferritin, Normal/↑RBC count (`Mentzer MCV/RBC <13`!)** | Target cells, basophilic stippling, **"crew-cut" skull**, extramedullary hematopoiesis (`β-major`); **`HbA2 >3.5%` & `↑HbF`** on electrophoresis (`β-trait`) | Genetic counseling; `β-major` chronic transfusion + **iron chelation (`deferasirox/deferoxamine`)** for secondary hemochromatosis |
| **Sideroblastic Anemia** | Impaired **heme synthesis** inside mitochondria (`X-linked ALAS2`, **Vitamin B6/isoniazid**, **lead poisoning** inhibiting ALA dehydratase & ferrochelatase, EtOH, MDS `SF3B1`) | **↑Fe, ↑Ferritin, ↓TIBC (iron-overloaded marrow!)** | **Basophilic stippling** (lead!), dimorphic smear, **Ringed sideroblasts (`Prussian blue` iron-laden mitochondria)** | Remove toxin (`succimer/EDTA` lead), high-dose **pyridoxine (Vit B6)** |

## 3. Hemolytic anemias (`Extravascular` vs. `Intravascular`, `H4`, `H15`)

![[Heme-Onc/Other/Media/Sickle-Complications.webp|760]]

- **Universal hemolysis signature:** **↑Reticulocytes**, **↑unconjugated/indirect bilirubin** (gallstones!), **↑LDH**, and **↓haptoglobin** (`Intravascular` adds **↓↓haptoglobin, hemoglobinemia, hemoglobinuria, hemosiderinuria**, NO splenomegaly · `Extravascular` adds **splenomegaly**, rare hemoglobinuria).

| Disorder | Defect & inheritance | Hemolysis site & DAT | Smear / confirmatory test | Key management & clinical trap |
|---|---|---|---|---|
| **Hereditary Spherocytosis (HS)** | AD mutation in **spectrin, ankyrin, band 3, or protein 4.2** → membrane blebbing → rigid **spherocytes** trapped in splenic cords | **Extravascular** (`DAT−`) | Spherocytes (loss of central pallor), **↑MCHC (`>36`)**, **EMA binding flow cytometry** (`osmotic fragility` historical) | Folate + **splenectomy** (curative for anemia; wait >5 yr, pre-vaccinate **SHiN encapsulated bacteria**: *S. pneumo, Hib, N. meningitidis*); **parvovirus B19 aplastic crisis!** |
| **G6PD Deficiency** | **X-linked recessive** ↓G6PD → ↓NADPH → cannot regenerate **reduced glutathione** under oxidative stress (**sulfa, primaquine, dapsone, fava beans, infection**) | **Intravascular** (`DAT−`) + splenic bite removal | **Heinz bodies** (denatured Hb precipitates on supravital stain) → **Bite cells**; test G6PD level **AFTER acute episode** (retics have high G6PD!) | Avoid oxidative triggers & maintain hydration |
| **Sickle Cell Disease (`HbS`)** | AR **Glu6Val (`β-globin`)** → deoxy-HbS polymerization → sickling in hypoxia, acidosis, dehydration | **Intra + Extravascular** | **Sickle cells**, target cells, **Howell–Jolly bodies** (**functional asplenia** by childhood → encapsulated sepsis risk!); **`HbS` + `HbF`** on electrophoresis | Penicillin prophylaxis (`<5 yr`) + vaccinations, folate, **[[Heme-Onc/Study Material/Drugs/Hematopoietic Growth Factors and Transfusion Adjuncts\|Hydroxyurea]] (`↑HbF`)**, pain hydration, **exchange transfusion** for ACS/stroke; **Dactylitis**, priapism, papillary necrosis, **osteomyelitis (`Salmonella`!)** |
| **PNH (`Paroxysmal Nocturnal Hemoglobinuria`)** | Acquired somatic **`PIGA` mutation** → failure to synthesize **GPI anchor** → loss of complement regulators **CD55 (DAF)** & **CD59 (MIRL)** | **Intravascular** (nocturnal mild respiratory acidosis ↑complement) | **Flow cytometry lacking CD55/CD59** (replaces Ham/sucrose test); **pancytopenia** + **venous thrombosis (`Budd–Chiari hepatic vein` #1 cause of death!)** | **Eculizumab / ravulizumab** (anti-C5 mAb — check meningococcal vaccine!) |
| **Autoimmune Hemolytic Anemia (`AIHA`)** | **Warm (`IgG`, 37 °C)**: SLE, CLL, penicillins/methyldopa · **Cold (`IgM`, <30 °C)**: *Mycoplasma*, EBV, Waldenström | **Warm**: Extravascular (`DAT+ IgG`) · **Cold**: Intravascular/complement (`DAT+ C3`) | Spherocytes (warm) vs. **RBC agglutination clumps** (cold); **Direct Antiglobulin / Coombs test (`DAT+`)** | Warm: **steroids → rituximab / splenectomy** · Cold: **keep warm, rituximab** (splenectomy ineffective — liver clears C3b!) |
| **Pyruvate Kinase (PK) Deficiency** | AR ↓PK → ↓ATP → rigid burr-like **echinocytes** | **Extravascular** (`DAT−`) | Echinocytes, **↑2,3-BPG** (right-shifted O₂ curve helps tissue delivery); enzyme assay | Supportive / folate / splenectomy in severe cases |

![[Heme-Onc/Other/Media/Sickle-Complications.webp|800]]

## 4. Macrocytic (`>100 fL`) & bone marrow failure syndromes (`H5`, `H6`)

| Condition | Mechanism & etiology | Key lab & smear discriminators | Neurologic / congenital clues & treatment |
|---|---|---|---|
| **Vitamin B12 (Cobalamin) Deficiency** | Pernicious anemia (**anti-IF / parietal cell Abs**), strict vegan (`years to deplete`), **ileal resection / Crohn**, ***Diphyllobothrium latum***, chronic PPI/metformin | **`↓B12`, `↑Homocysteine`, `↑Methylmalonic acid (MMA)`**; oval macrocytes, **hypersegmented neutrophils (`≥5–6 lobes`)**, pancytopenia/intramedullary hemolysis (`↑LDH/bili`) | **Subacute combined degeneration (`SACD`)**: dorsal columns + lateral corticospinal tracts (`↓vibration/proprioception + ataxia/UMN`)! Treat **parenteral B12** (**NEVER give folate alone — hematology corrects while neuro worsens!**) |
| **Folate Deficiency** | Poor nutrition (**alcohol use** — depletes in **weeks–months**!), **pregnancy** (`neural tube defects`), hemolysis ↑demand, phenytoin, **MTX / TMP-SMX** | **`↓Folate`, `↑Homocysteine`, `NORMAL MMA`**; identical megaloblastic smear | **NO neurologic degeneration**; replenish **oral folic acid** (check B12 first!) |
| **Acquired Aplastic Anemia** | Autoimmune T-cell destruction of marrow stem cells (idiopathic `#1`, benzene, **chloramphenicol**, radiation, **parvovirus/EBV/hepatitis**, Fanconi late) | **Pancytopenia + ↓retics** + **hypocellular fat-filled marrow biopsy** (`no fibrosis, no blasts, no splenomegaly!`) | Young (`<40`): **Matched sibling allo-HSCT first-line**; Older/no donor: **Horse ATG + cyclosporine + eltrombopag** (`H6`) |
| **Myelodysplastic Syndromes (MDS)** | Clonal HSC disorder (prior alkylators/radiation, older adults) → **ineffective hematopoiesis** | Cytopenias + **hypercellular dysplastic marrow (`Pelger–Huët` bilobed PMNs, ringed sideroblasts)**, blasts `<20%` | Risk of transformation to **AML**; supportive transfusions, hypomethylating agents (`azacitidine/decitabine`), **lenalidomide (`del(5q)`)** |
| **Congenital Marrow Failures (`H6`)** | **Fanconi Anemia** (AR DNA crosslink repair defect → chromosomal breakage w/ DEB/MMC) · **Diamond–Blackfan (`DBA`)** (`ribosomopathy` pure red cell aplasia) · **Dyskeratosis Congenita** (telomerase) | **Fanconi**: pancytopenia + **absent/thumb anomalies, café-au-lait, short stature, horseshoe kidney**, ↑AML/MDS/SCC risk · **DBA**: ↑MCV, ↓retics, **triphalangeal thumbs, ↑ADA** | Fanconi: **HSCT** · DBA: **corticosteroids (`prednisone`)** / transfusions |

## 5. Related

[[Heme-Onc/Lecture/H3 Anemia I - Microcytic Anemias and Iron Metabolism - Detailed Notes|H3 Microcytic Anemias]] · [[Heme-Onc/Lecture/H4 Anemia II - Normocytic and Hemolytic Anemias - Detailed Notes|H4 Hemolytic Anemias]] · [[Heme-Onc/Lecture/H5 Anemia III - Macrocytic and Megaloblastic Anemias - Detailed Notes|H5 Macrocytic Anemias]] · [[Heme-Onc/Lecture/H6 Bone Marrow Failure Syndromes - Detailed Notes|H6 Bone Marrow Failure]] · [[Heme-Onc/Study Material/Drugs/Hematopoietic Growth Factors and Transfusion Adjuncts|Growth Factors & Hydroxyurea]]
