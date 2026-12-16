---
title: From Thrombosis Mechanism to Antithrombotic and Reversal Selection
type: integration
system: Heme-Onc
exam_unit: Unit 2 - Hemostasis, Thrombosis and Transfusion
exam_priority: high
status: complete
cssclasses:
  - study-guide
---

# From Thrombosis Mechanism to Antithrombotic and Reversal Selection

[[Heme-Onc/Heme-Onc Hub|Heme-Onc Hub]] · [[Heme-Onc/Study Material/Conditions/Comparator/Hemostasis, Coagulopathies, and Thrombophilia|Hemostasis & Thrombophilia Comparator]] · [[Heme-Onc/Study Material/Drugs/Heme-Onc - Drug Comparator|Heme-Onc Drug Comparator]] · [[Cardiovascular/Study Material/Integration/Antithrombotic Therapy - Clot Biology to Drug Target and Reversal|Cardio Antithrombotic Integration]]

> [!summary] Core reasoning chain (`H7`, `H10`, `H12` ↔ Cardio Bridge)
> Match thrombus composition (**high-shear arterial `"white thrombus"`** rich in platelets vs. **low-shear venous `"red thrombus"`** rich in fibrin + RBCs) and **Virchow's triad + provoked/unprovoked etiology** to drug class (**antiplatelet vs. parenteral/oral anticoagulant vs. fibrinolytic**), anticipate catastrophic traps (**`HIT`**, **warfarin skin necrosis**, **`AT-III` heparin resistance**, **pregnancy teratogenicity**), and match each life-threatening bleed to its exact antidote.

## 1. End-to-end thrombosis biology to therapy & reversal flow

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 24
    padding: 6
---
flowchart LR
    A["Thrombus / Clinical Event<br/>Assess Virchow's Triad + Renal Function + Pregnancy"] --> B{"Vascular Bed & Acuity?"}
    B -->|"Arterial / Plaque Rupture<br/>(ACS, PCI, Stroke, ET/PV) = White Thrombus"| B1["Antiplatelets<br/>ASA (COX-1 TXA2) ± P2Y12 (Clopidogrel/Ticagrelor)<br/>Acute PCI bridge: Abciximab/Eptifibatide (GPIIb/IIIa)"]
    B -->|"Venous / Low-Shear Stasis<br/>(DVT, PE, AFib) = Red Thrombus"| B2["Anticoagulants<br/>Acute/Pregnant: LMWH / UFH (AT-III dependent)<br/>Outpatient: Apixaban/Rivaroxaban/Dabigatran<br/>Mech Valve or Triple+ APS: Warfarin (INR 2–3.5)"]
    B -->|"Massive PE / Acute Stroke <4.5 h / STEMI no PCI"| B3["Fibrinolytics<br/>Alteplase / Tenecteplase (Plasminogen → Plasmin)<br/>Reversal if ICH: Cryoprecipitate + TXA / Aminocaproic acid"]
    B2 -->|"Platelets drop ≥50% days 5–10 + New Clot!"| HIT["HIT (IgG vs PF4-Heparin)<br/>STOP ALL Heparin → Argatroban / Bivalirudin!<br/>NO platelets · NO warfarin until Plt >150k!"]
    classDef act fill:#fde8e8,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:1.5px
    class HIT act
    class A,B dec
    class B1,B2,B3 out
```

![[Heme-Onc/Other/Media/Platelet-Mechanisms.webp|740]]

## 2. Thrombophilia & antithrombotic selection + reversal matrix (`H10`, `H12`)

| Scenario / underlying lesion | Mechanism & key diagnostic pearl | Drug of choice & critical contraindication | Specific reversal in major hemorrhage |
|---|---|---|---|
| **Unprovoked DVT/PE or family history** (`H10`) | Screen Virchow drivers (`cancer, immobilization, estrogen`) first; inherited #1 = **Factor V Leiden** (`APC-resistant R506Q`), #2 = **Prothrombin `G20210A`** | **`DOAC` (`apixaban/rivaroxaban`)** or **heparin bridge → warfarin** (`LMWH`/`DOAC` in cancer `Trousseau`!) | **Apixaban/Rivaroxaban → `Andexanet alfa`** · **Dabigatran → `Idarucizumab`** |
| **`Antithrombin III` deficiency** (`H10`) | ↓Endogenous inhibition of **`IIa` & `Xa`**; classic **heparin resistance** (high-dose UFH fails to prolong `aPTT`!) | **Direct thrombin inhibitor** (`argatroban/bivalirudin` acutely) or **AT-III concentrate**; chronic warfarin | **4F-PCC + Vitamin K** (if on warfarin) |
| **`Protein C / S` deficiency & Warfarin initiation** (`H10`, `H12`) | **Protein C `t½` (`~6–8 h`)** falls *days before* Factors **II, IX, X (`~48–72 h`)** → transient paradoxical hypercoagulable window | **ALWAYS overlap warfarin with UFH/LMWH ≥5 days** and until INR therapeutic ×24 h (**prevents warfarin-induced skin necrosis!**) | **Immediate: `4F-PCC` + IV `Vitamin K`** (FFP if PCC unavailable) |
| **`APS` & Mechanical Heart Valves** (`H10`, `H12`) | Autoantibodies (`lupus anticoagulant, anticardiolipin, anti-β2GP1`) → prolonged **`aPTT` that does NOT correct on 50:50 mix**, false `+VDRL`, ≥3 losses | **Warfarin** (**DOACs are contraindicated / inferior** in mechanical valves and high-risk triple+ APS!) | **`4F-PCC` + `Vitamin K`** |
| **Pregnancy / Severe Renal Failure (`CrCl <30`)** (`H12`) | Warfarin crosses placenta → **fetal bone/CNS teratogen**; LMWH/DOACs accumulate in renal failure | **Pregnancy**: **LMWH** or **UFH** (large polyanions do NOT cross placenta) · **Renal failure**: **UFH** (`reticuloendothelial clearance`) | **Protamine sulfate** (`~100%` neutralizes UFH; partial `~60%` for LMWH) |
| **`HIT` (`5–10 days` post-UFH > LMWH)** (`H10`, `H12`) | `IgG` against **`PF4–heparin`** cross-links Fc receptors → arterial/venous thrombosis + `≥50%` platelet drop | **STOP ALL heparin/flushes** → start **`argatroban / bivalirudin` (`DTI`)** or **`fondaparinux`**; delay warfarin until `Plt >150k` | Discontinue agent; avoid platelet transfusions (`fuels thrombosis`) |

![[Heme-Onc/Other/Media/Coag-Cascade.webp|740]]

## 3. High-yield diagnostic & management pitfalls (`H10`, `H12`)

1. **White vs. Red thrombus rationale (`H12`):** High-velocity **arteries** tear plaques and activate **platelets (`white thrombus` → aspirin / P2Y12 / GPIIb/IIIa)**; sluggish **veins** (`DVT`) and dilated fibrillating atria trigger stasis coagulation (**`red thrombus` fibrin mesh → UFH / LMWH / DOAC / warfarin**).
2. **Wait to test thrombophilias (`H10`):** Acute thrombosis and active heparin/warfarin transiently consume **AT-III, Protein C, and Protein S** — do not draw functional thrombophilia panels during an acute clot or active anticoagulation (`DNA PCR` for Factor V Leiden & Prothrombin G20210A remain valid anytime).
3. **Renal adjustment & UFH safety:** Unlike enoxaparin (`anti-Xa`), fondaparinux, and dabigatran (`~80%` renal), **unfractionated heparin (`UFH`)** and **apixaban** (least renal among DOACs) remain staples when GFR falls; **protamine sulfate** fully reverses UFH (`check for fish/protamine allergy anaphylaxis risk`).

## Related Lectures & Notes

- [[Heme-Onc/Lecture/H7 Coagulation Cascades - Detailed Notes|H7 Coagulation Cascades]] · [[Heme-Onc/Lecture/H10 Thrombosis and Thrombophilia - Detailed Notes|H10 Thrombophilia]] · [[Heme-Onc/Lecture/H12 Anticoagulants, Thrombolytics and Antiplatelet Drugs - Detailed Notes|H12 Anticoagulants & Antiplatelets]]
- [[Cardiovascular/Study Material/Drugs/Cardiovascular - Drug Comparator|Cardio Drug Comparator]] · [[Cardiovascular/Study Material/Drugs/Antiplatelet Drugs|Antiplatelet Drugs]] · [[Cardiovascular/Study Material/Drugs/Heparins and Heparin-Induced Thrombocytopenia|Heparins & HIT]] · [[Cardiovascular/Study Material/Drugs/Warfarin|Warfarin]] · [[Cardiovascular/Study Material/Drugs/Direct Oral Anticoagulants|Direct Oral Anticoagulants]] · [[Cardiovascular/Study Material/Drugs/Fibrinolysis and Thrombolytic Drugs|Fibrinolytics]]
