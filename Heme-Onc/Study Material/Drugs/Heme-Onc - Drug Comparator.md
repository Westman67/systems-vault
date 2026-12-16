---
title: Heme-Onc - Drug Comparator
type: drug-comparator
system: Heme-Onc
status: active
cssclasses:
  - study-guide
---

# Heme-Onc Drug Comparator

[[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Study Material/Drugs/Heme-Onc Drug Index|Heme-Onc Drug Index]] · [[Heme-Onc/Study Material/Conditions/Comparator/Heme-Onc - Condition Comparators|Condition Comparators]] · [[Heme-Onc/Study Material/Conditions/Heme-Onc - Conditions Quick HY Review|Conditions Quick HY Review]] · [[Cardiovascular/Study Material/Drugs/Cardiovascular - Drug Comparator|Cardio Antithrombotic Comparator]]

> [!info] How to use this comparator
> - Unifies all **Heme-Onc pharmacotherapy (`H6`, `H8`–`H10`, `H12`, `H20`–`H23`, `H25`)**: cytotoxic cell-cycle targets, **"Chemo Man" organ toxicities**, targeted `-ibs` / `-mabs`, checkpoint inhibitors, growth factors, transfusion adjuncts, and **antithrombotic / thrombolytic reversal**
> - Links directly to all **5 class-level drug cards** under `Heme-Onc/Study Material/Drugs/` and the sibling **Cardiovascular** anticoagulant/antiplatelet library

## 1. Signature chemotherapy toxicities & rescues ("Chemo Man" + High-Yield Antidotes)

![[Heme-Onc/Other/Media/Chemo-Man-Side-Effects.webp|760]]

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    T{"Classic Chemotherapy Toxicity Clue?"}
    T -->|"Hemorrhagic cystitis (acrolein)"| C1["Cyclophosphamide / Ifosfamide<br/>Rescue: Mesna + Hydration"]
    T -->|"Dilated cardiomyopathy (free radicals)"| C2["Doxorubicin / Daunorubicin<br/>Rescue: Dexrazoxane (Fe chelator)"]
    T -->|"Pulmonary fibrosis (O2-worsened / non-myelosupp.)"| C3["Bleomycin (also Busulfan lung / MTX)<br/>Monitor: PFTs & ↓FiO2"]
    T -->|"Peripheral neuropathy + ileus (spares marrow)"| C4["Vincristine (Taxanes sensory; Cisplatin PN)<br/>Never intrathecal!"]
    T -->|"Nephrotoxicity + Ototoxicity + Severe Emesis"| C5["Cisplatin<br/>Rescue: NS Hydration + Amifostine"]
    T -->|"Mucositis + Myelosuppression + Hepatotoxicity"| C6["Methotrexate (DHFR) / 5-FU<br/>Rescue MTX: Leucovorin (folinic acid)"]
    T -->|"TLS (↑K, ↑PO4, ↑Uric Acid, ↓Ca)"| C7["Burkitt / ALL / Venetoclax<br/>Allopurinol ppx · Rasburicase acute (NO G6PD!)"]
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    class T dec
    class C1,C2,C3,C4,C5,C6,C7 out
```

| Toxicity / Interaction | Culprit Drug(s) | Prevention / Antidote / Trap |
|---|---|---|
| **Hemorrhagic cystitis** | **Cyclophosphamide / Ifosfamide** (`acrolein` urotoxicity; **prodrugs** per `H25`!) | **Aggressive IV fluids + `Mesna`** (binds acrolein in bladder) |
| **Dilated cardiomyopathy** | **Doxorubicin / Daunorubicin** (`free radicals`); **Trastuzumab** (reversible `HER2` stunning) | **`Dexrazoxane`** (iron chelator prevents anthracycline free radicals); avoid overlapping trastuzumab + anthracycline |
| **Pulmonary fibrosis** | **Bleomycin (`G2`!)**, **Busulfan**, Methotrexate, Amiodarone | Limit cumulative dose; avoid excessive **high `FiO₂`** during surgery after bleomycin |
| **Neuropathy vs. Myelosuppression** | **Vincristine** (`peripheral/autonomic`, spares marrow) vs. **Vinblastine** (`blasts bone marrow`); Cisplatin/Paclitaxel (`stocking-glove`); **Bortezomib** (`give SubQ + VZV prophylaxis!`) | **NEVER give vincristine intrathecally** (fatal); **`Ara-C`** high-dose → **cerebellar ataxia** |
| **Nephrotoxicity + Ototoxicity** | **Cisplatin** (vs. **Carboplatin** thrombocytopenia) | **Vigorous NS hydration + `Amifostine`**; `5-HT3 + NK1 + dex` antiemetics |
| **Mucositis / Folate blockade** | **Methotrexate (`DHFR`)**, **5-FU (`TS`)** | **`Leucovorin` (`folinic acid`) rescues normal cells post-MTX** (**potentiates** `5-FU`!); alkalinize urine for high-dose MTX |
| **Xanthine Oxidase Drug Trap** | **`6-MP` / `Azathioprine` + `Allopurinol / Febuxostat`** | Inactivation of 6-MP requires XO → **cut `6-MP` dose ~75% or severe myelosuppression**; test **`TPMT`**! |
| **Tumor Lysis Syndrome (`TLS`)** | Burkitt/ALL/AML/CLL (`venetoclax`) rapid cell kill | Fluids + **`Allopurinol`** (`prevents new UA`) or **`Rasburicase`** (`clears existing UA` — **CI in G6PD!**) |

![[Heme-Onc/Other/Media/Cell-Cycle-Inhibitor-Locations.webp|740]]

## 2. Cell-cycle, targeted `-ibs`/`-mabs` & hematology drug class cards

| Class card | Core agents covered | High-yield clinical link |
|---|---|---|
| **[[Heme-Onc/Study Material/Drugs/Antimetabolites and Cell-Cycle S-Phase Chemotherapy\|Antimetabolites & S-Phase Agents]]** | Methotrexate, 5-FU/capecitabine, cytarabine (`Ara-C`), `6-MP`/`6-TG`, cladribine/fludarabine, **hydroxyurea (`RNR`)** | **S phase specific**; `cladribine` cures hairy cell leukemia; **hydroxyurea raises `HbF` & `MCV`** |
| **[[Heme-Onc/Study Material/Drugs/Alkylating Agents and Platinum Compounds\|Alkylating Agents & Platinums]]** | **Cyclophosphamide**, ifosfamide, busulfan, nitrosoureas (`BBB!`), **cisplatin/carboplatin**, temozolomide, procarbazine | Cell-cycle nonspecific **N7-guanine cross-linking**; watch **prodrug activation** (`cyclophosphamide`), secondary `AML` |
| **[[Heme-Onc/Study Material/Drugs/Microtubule, Topoisomerase, and Antitumor Antibiotic Agents\|Microtubule, Topoisomerase & Antibiotics]]** | **Vincristine/vinblastine**, **paclitaxel/docetaxel**, **doxorubicin/daunorubicin**, **bleomycin**, dactinomycin, etoposide, irinotecan | `M` phase (`Vinca` stop polymerization vs. `Taxanes` stop breakdown); **irinotecan** → early cholinergic diarrhea (**atropine**) & `UGT1A1` |
| **[[Heme-Onc/Study Material/Drugs/Targeted Small-Molecule and Monoclonal Antibody Therapies\|Targeted `-ibs`, `-mabs` & Checkpoints]]** | **Imatinib/dasatinib**, **ruxolitinib**, **ibrutinib**, **venetoclax**, **bortezomib/lenalidomide**, **rituximab**, **trastuzumab**, **bevacizumab**, **pembrolizumab/ipilimumab**, **CAR-T** | **Rituximab** → screen **Hep B** + watch PML; **Bortezomib** → **VZV ppx**; **Checkpoint irAEs** → steroids; **CAR-T CRS** → **tocilizumab** |
| **[[Heme-Onc/Study Material/Drugs/Hematopoietic Growth Factors and Transfusion Adjuncts\|Growth Factors, Iron & Transfusion Adjuncts]]** | `EPO` (`ESAs`), **filgrastim (`G-CSF`)**, **eltrombopag/romiplostim**, **hydroxyurea**, **deferasirox/deferoxamine**, **allopurinol/rasburicase**, **eculizumab**, **RhIG (`RhoGAM`)** | **Eltrombopag** in ITP + severe aplastic anemia; **eculizumab** (`PNH` anti-C5 → vaccinate **meningococcus**); **RhIG** within **72 h** |

## 3. Antithrombotic & thrombolytic quick comparator (`H10`, `H12` ↔ Cardio Bridge)

![[Heme-Onc/Other/Media/Platelet-Mechanisms.webp|740]]

- **Full Cardio–Heme antithrombotic integration:** **[[Cardiovascular/Study Material/Drugs/Cardiovascular - Drug Comparator|Cardiovascular Drug Comparator]]** & **[[Cardiovascular/Study Material/Integration/Antithrombotic Therapy - Clot Biology to Drug Target and Reversal|Antithrombotic Integration]]**.

| Agent | Mechanism & lab monitor | Key clinical use & HIT/pregnancy rule | Specific reversal |
|---|---|---|---|
| **[[Cardiovascular/Study Material/Drugs/Antiplatelet Drugs\|ASA, P2Y12, GPIIb/IIIa]]** | ASA (**irrev. `COX-1` `TXA2`**) · Clopidogrel/Prasugrel/Ticagrelor (**`P2Y12` ADP**) · Abciximab/Eptifibatide/Tirofiban (**`GPIIb/IIIa`**) | ACS/PCI/stroke/ET/PV; prasugrel **CI in prior TIA/stroke** | Platelet transfusion (`wait 4 h` post-ticagrelor? — reversible) |
| **[[Cardiovascular/Study Material/Drugs/Heparins and Heparin-Induced Thrombocytopenia\|UFH, LMWH, Fondaparinux]]** | Activate **`AT-III`**: **UFH (`IIa = Xa`, monitor `aPTT`, safe renal & pregnancy)** · **Enoxaparin (`Xa > IIa`, renal)** · **Fondaparinux (`Xa`, minimal/no HIT)** | Acute VTE, ACS, pregnancy; **AT-III def → heparin resistance (`H10`)**; **HIT (`5–10 d`) → stop ALL heparin → `argatroban/bivalirudin`!** | **Protamine sulfate** (`100%` UFH; ~60% LMWH; not fondaparinux) |
| **[[Cardiovascular/Study Material/Drugs/Warfarin\|Warfarin]]** | Inhibits **`VKORC1`** (`↓II, VII, IX, X, Protein C & S`; monitor **`PT/INR`**) | **Mechanical valves** (`NO DOACs!`), **high-risk APS**, VTE/AF; **teratogenic**; **bridge w/ heparin** (short `Protein C t½` skin necrosis risk!) | **Vitamin K** + **`4F-PCC` (`immediate`)** / FFP |
| **[[Cardiovascular/Study Material/Drugs/Direct Oral Anticoagulants\|Apixaban / Rivaroxaban / Dabigatran]]** | Direct **Factor `Xa`** (`-xaban`) or **Thrombin `IIa`** (`dabigatran`) | VTE, non-valvular AF (`no routine lab` / rapid onset) | **Dabigatran → `Idarucizumab`** · **`Xa` DOACs → `Andexanet alfa`** |
| **[[Cardiovascular/Study Material/Drugs/Fibrinolysis and Thrombolytic Drugs\|Alteplase / Tenecteplase]]** | Activate fibrin-bound **plasminogen → plasmin** (elevates **D-dimer**) | Acute ischemic stroke (`<4.5 h`), massive PE, STEMI if timely PCI unavailable | **Cryoprecipitate + Antifibrinolytics (`TXA / aminocaproic acid`)** |

## 4. Related

[[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Study Material/Drugs/Heme-Onc Drug Index|Heme-Onc Drug Index]] · [[Heme-Onc/Lecture/H12 Anticoagulants, Thrombolytics and Antiplatelet Drugs - Detailed Notes|H12 Antithrombotics]] · [[Heme-Onc/Lecture/H25 Cancer Chemotherapy and Pharmacology of Malignancy - Detailed Notes|H25 Cancer Chemotherapy]] · [[Heme-Onc/Study Material/Integration/From Hallmarks of Cancer and Oncogenes to Targeted and Cytotoxic Regimens|Neoplasia Therapy Integration]]
