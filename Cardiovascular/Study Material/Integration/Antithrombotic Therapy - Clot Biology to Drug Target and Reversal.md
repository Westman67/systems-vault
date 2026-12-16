---
title: Antithrombotic Therapy — Clot Biology, Drug Target, and Reversal
type: integration
tags:
  - integration
  - thrombosis
  - anticoagulants
  - antiplatelet-drugs
  - thrombolytics
modules:
  - Cardiovascular Pathology
  - Clinical Cardiology
  - Cardiovascular Pharmacology
status: active
system: Cardiovascular
cssclasses:
  - study-guide
---
# Antithrombotic Therapy — Clot Biology, Drug Target, and Reversal

> [!summary]
> Start by asking **what is holding the clot together and whether it already exists**. Platelet-rich
> arterial thrombosis calls for antiplatelet therapy; fibrin-rich venous thrombosis calls for
> anticoagulation; acute coronary thrombosis contains **both** platelet and coagulation components;
> and only thrombolytics are presented as dissolving an established fibrin clot. The same target
> predicts the monitoring test, reversal strategy, and major failure mode.

## Mental model

**Vessel injury/plaque rupture → platelet adhesion and activation → GPIIb/IIIa aggregation**

in parallel with

**Tissue factor + VII → thrombin → fibrinogen becomes fibrin**.

Platelets accelerate thrombin generation; thrombin reinforces platelets through PAR-1 and stabilizes
the plug with fibrin. This is why acute coronary syndrome is not treated as a purely platelet or
purely coagulation problem.

![[clincard-c17-antiplatelet-anticoagulant-targets.webp|1400]]
*C17 places antiplatelet and anticoagulant targets on the same acute-coronary-thrombus pathway.*

## Choose the intervention from the clot problem

| Problem | Dominant lecture biology | Main intervention logic | Prevent propagation or remove clot? |
|---|---|---|---|
| Ruptured coronary plaque / ACS | Platelet activation **plus** thrombin and fibrin | Aspirin + a second antiplatelet **and** an anticoagulant; restore flow with PCI when indicated | Drugs limit propagation; PCI mechanically restores flow |
| Platelet-rich arterial thrombosis | Platelet adhesion, activation, and fibrinogen cross-linking | COX-1, P2Y12, or GPIIb/IIIa inhibition | Prevents platelet activation/aggregation |
| Fibrin/RBC-rich venous thrombosis or cardioembolic risk | Coagulation cascade, factor Xa, and thrombin | Warfarin, a direct thrombin/Xa inhibitor, or a heparin-class strategy | Prevents extension and new clot formation |
| Existing acute fibrin occlusion selected for lysis | Cross-linked fibrin scaffold | Alteplase, reteplase, or tenecteplase activates plasmin at the clot | **Dissolves existing fibrin** |
| Bleeding driven by excess fibrinolysis | Plasmin-mediated fibrin breakdown | Tranexamic acid, ε-aminocaproic acid, or aprotinin | Preserves clot by opposing fibrinolysis |

![[c23-professor-slide-04.webp|1400]]
*C23's arterial “white” versus venous “red” clot distinction identifies the dominant target without
pretending the two systems are isolated.*

## Master target–monitor–reverse matrix

| Drug family | Molecular target or dependency | Monitoring anchor in C23 | Reversal or rescue anchor | Main danger/boundary |
|---|---|---|---|---|
| **Warfarin** | VKOR → reduced maturation of II, VII, IX, X and proteins C/S | **PT/INR** | Stop drug; phytonadione for mild cases; blood products or factor concentrate for severe cases | Hemorrhage; pregnancy toxicity; early C/S loss and skin necrosis |
| **Dabigatran** | Direct thrombin active-site inhibition | No INR titration | **Idarucizumab** | Hemorrhage; renal function and P-glycoprotein interactions matter |
| **Rivaroxaban/apixaban/edoxaban** | Direct factor Xa inhibition | No INR/aPTT titration | **Andexanet** for rivaroxaban/apixaban in the slide; 4F-PCC as second choice | Hemorrhage; renal/hepatic function matters |
| **UFH** | ATIII; long chains inhibit thrombin and Xa | **aPTT** | **Protamine** | Hemorrhage, osteoporosis, highest HIT risk |
| **LMWH** | ATIII; Xa-predominant | aPTT unreliable; anti-Xa if needed | Protamine only partially reverses | Renal clearance; lower HIT risk |
| **Fondaparinux** | ATIII; Xa-predominant pentasaccharide | aPTT unreliable; anti-Xa if needed | Protamine ineffective | Renal clearance; lowest HIT risk in the lecture hierarchy |
| **Aspirin** | Irreversible platelet COX-1 → ↓TXA₂ | Clinical bleeding assessment in the supplied lecture | No specific reversal strategy supplied | Bleeding; primary-prevention benefit is context-dependent in C17 |
| **P2Y12 inhibitors** | ADP signaling to platelet activation | Clinical bleeding assessment in the supplied lectures | No specific reversal strategy supplied | Bleeding; irreversible clopidogrel/prasugrel versus reversible ticagrelor/IV agent |
| **GPIIb/IIIa antagonists** | Final fibrinogen-mediated platelet cross-linking | Short IV procedural use | Effects of eptifibatide/tirofiban reverse after stopping the infusion | Hemorrhage; abciximab-associated thrombocytopenia |
| **tPA drugs** | Plasminogen → plasmin on fibrin | Time window and contraindication screen | Stop/avoid when bleeding risk dominates; no specific antidote supplied | Major hemorrhage, especially suspected head trauma |
| **Antifibrinolytics** | Prevent plasminogen activation or inhibit plasmin | Clinical bleeding context | Not presented as anticoagulant reversal drugs | Used when fibrinolysis contributes to bleeding |

![[c23-professor-slide-09.webp|1400]]
*Fibrinolysis is a separate control point: anticoagulants prevent further fibrin generation, whereas
tPA drugs accelerate breakdown of fibrin that is already present.*

![[Anticoagulation reversal.webp]]
*The reversal matrix restated as a lookup table — heparin/protamine, warfarin/PCC-FFP-vitamin K,
and direct thrombin inhibitors/idarucizumab, matching the master matrix above.*

## Why ACS uses more than one drug axis

The C12 pathology sequence is **vulnerable plaque disruption → tissue-factor exposure → platelet
activation + thrombin/fibrin → coronary thrombus**. C17 therefore treats NSTEMI/STEMI with an
antiplatelet backbone (aspirin plus a second agent) and an anticoagulant while triaging the patient
toward reperfusion. Each lever answers a different question:

1. **Are platelets continuing to recruit?** Block COX-1, P2Y12, or—in selected PCI settings—the
   GPIIb/IIIa final common pathway.
2. **Is thrombin continuing to generate fibrin?** Inhibit thrombin/Xa directly or through ATIII.
3. **Is the artery still occluded?** Prefer timely PCI in the C17 pathway; use lysis when the
   lecture's timing and contraindication conditions support it.
4. **Will the stent become a new thrombogenic surface?** Continue the lecture-specified dual
   antiplatelet strategy after PCI.

![[clincard-pathogenesis-acs.webp|1400]]
*Plaque inflammation and disruption explain why anti-ischemic symptom control alone cannot treat
the thrombotic substrate.*

## The reperfusion boundary: opening a vessel versus dissolving fibrin

| Strategy | What it does | C17/C23 timing logic | Important limit |
|---|---|---|---|
| Primary PCI | Mechanically crosses, dilates, and stents the occlusion | Preferred when achievable within 90 minutes; transfer framework extends to 120 minutes | Requires a capable center; procedural bleeding and vessel injury remain possible |
| Thrombolysis | Generates plasmin to digest fibrin | C17: door-to-needle 30 minutes when PCI is not timely; C23: acute MI <6 hours, best within 1–2 hours | Recent or suspected head trauma makes intracranial bleeding the dominant concern |
| Antiplatelet/anticoagulant therapy | Limits further platelet/fibrin accumulation | Given alongside the acute ACS pathway | Does **not** by itself equal mechanical or enzymatic removal of the existing obstruction |

The C23 worked STEMI case makes the tradeoff concrete: a patient three hours from PCI but with a
forehead laceration and confusion was **not** given thrombolysis because the head-trauma signal
shifted the dominant risk toward intracranial hemorrhage.

## HIT reverses the usual intuition

Falling platelets after heparin do not mean the patient is protected from clotting. C23 presents HIT
as an immune heparin–PF4 reaction that **activates** platelets, so thrombocytopenia and thrombosis
occur together.

**Heparin exposure → PF4 immune complexes → platelet activation → thrombosis + platelet consumption**

The resulting action sequence is:

1. stop heparin;
2. continue necessary anticoagulation with fondaparinux, argatroban, or bivalirudin in the lecture;
3. avoid warfarin during active HIT because early protein C/S reduction increases skin-necrosis risk.

![[c23-professor-slide-21.webp|1400]]
*The platelet count falls because platelets are being activated and consumed in a hypercoagulable
state—not because thrombosis has stopped.*

## Source discrepancies that must remain visible

> [!question] C17 and C23 do not print the same P2Y12 details
> C23 repeatedly spells the IV P2Y12 drug **“Canagrelor”** and prints a clopidogrel loading range of
> **300–150 mg**. C17 uses **“Cangrelor”** and **300–600 mg**. C23 also prints low-dose aspirin as
> **83 mg**, whereas C17 lists **81 or 325 mg daily** in its post-ACS regimen. These are preserved as
> source differences rather than silently harmonized.

## Retrieval prompts

1. Why does ACS receive both antiplatelet and anticoagulant therapy?
2. Which drug classes prevent clot propagation, and which one is presented as dissolving existing fibrin?
3. Derive the monitoring and reversal anchors for warfarin, UFH, dabigatran, and factor Xa inhibitors.
4. Why can HIT produce simultaneous thrombocytopenia and thrombosis?
5. A STEMI patient cannot reach PCI promptly but may have head trauma. Which competing risks determine the lysis decision?
6. Why is an antifibrinolytic conceptually different from an anticoagulant reversal agent?

## Sources

- C12-2 - Cardiovascular Pathology - Atherosclerosis and Ischemic Syndromes — plaque disruption, tissue factor, primary/secondary hemostasis, and the acute thrombotic substrate
- C17-1 - Clinical Cardiology - Ischemia and Coronary Artery Disease — ACS drug combination, PCI/lysis pathway, timing, stents, and P2Y12 comparison
- C23-1 - Anticoagulants Thrombolytics and Antiplatelet Drugs — clot biology, drug targets, monitoring, reversal, HIT, fibrinolysis, and worked cases
- [[Ischemic Heart Disease - Supply Demand to Reperfusion]] — companion integration of reserve, plaque phenotype, myocardial injury, and flow restoration
