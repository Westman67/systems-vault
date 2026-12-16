---
title: RAAS Blockade — Integrated Drug Comparison
type: integration
tags:
  - integration
  - pharmacology
  - raas
modules:
  - Blood Pressure Control
  - Cardiovascular Pharmacology
  - Cardiovascular Pathology
status: active
system: Cardiovascular
cssclasses:
  - study-guide
---
# RAAS Blockade — Integrated Drug Comparison

> [!summary]
> RAAS drugs differ by **where they interrupt the cascade**, but they converge on reduced aldosterone
> signaling and therefore share **hyperkalemia and fetal-toxicity risk**. The most discriminating features
> are what happens to renin/Ang I/Ang II, whether bradykinin breakdown is blocked, and whether the
> mineralocorticoid receptor is inhibited directly.

## Mental model

$$\text{Angiotensinogen} \xrightarrow{\text{renin}} \text{Ang I}
\xrightarrow{\text{ACE}} \text{Ang II} \xrightarrow{AT_1} \text{aldosterone}
\xrightarrow{MR} \uparrow ENaC \rightarrow \uparrow Na^+/H_2O,\ \uparrow K^+\text{ secretion}$$

![[c19-raas-drug-targets.webp]]
*Each class interrupts a different point in the same pressure–volume–potassium pathway.*

## Master comparison

| Class | Primary target | Renin activity / protein | Ang I | Ang II action | Bradykinin | Aldosterone effect | Distinguishing adverse effects / limits |
|---|---|---|---|---|---|---|---|
| **[[Renin Inhibitors\|Aliskiren]]** | Renin enzymatic activity | **Activity ↓** despite reactive ↑renin protein | ↓ | Formation ↓ | No ACE blockade | ↓ | Hyperkalemia; fetal toxicity; avoid ACEI/ARB combination, especially contraindicated in diabetes; very low oral bioavailability |
| **[[ACE Inhibitors]]** (`-pril`) | ACE: Ang I → Ang II and bradykinin degradation | Reactive ↑ from loss of Ang II feedback | May ↑ | Formation ↓ initially; “ACE escape” may restore levels | **↑** | ↓ | **Dry cough, angioedema**, hyperkalemia, fetal toxicity; proteinuria/renoprotection indication |
| **[[Angiotensin Receptor Blockers\|ARBs]]** (`-sartan`) | AT₁ receptor | Reactive ↑ | ↔/↑ | Ang II remains present but AT₁ action blocked; AT₂ spared | Much less effect than ACEI | ↓ | Hyperkalemia, fetal toxicity; less cough/angioedema than ACEI; lecture treats prior ACEI angioedema as a contraindication |
| **[[Aldosterone Receptor Antagonists\|MR antagonists]]** | Intracellular mineralocorticoid receptor | Upstream RAAS can remain active | ↔ | Upstream Ang II persists | No direct ACE effect | **Blocked at receptor** | Hyperkalemia; spironolactone gynecomastia/off-target steroid receptors; eplerenone more selective and often costlier |

**Legend:** `↔` = not directly reduced at that step; upstream feedback may alter the measured level.

## Why all four classes can cause hyperkalemia

Aldosterone normally activates the mineralocorticoid receptor in collecting-duct principal cells and
upregulates **ENaC**. Sodium entry leaves the lumen relatively negative, promoting potassium secretion.
Blocking RAAS at any level reduces this aldosterone–MR–ENaC drive:

**↓aldosterone formation/action → ↓ENaC-mediated Na⁺ reabsorption → less lumen-negative potential → ↓K⁺ secretion → hyperkalemia**.

![[c19-raas-hyperkalemia-pathway.webp]]
*The shared collecting-duct mechanism, including upstream renin modifiers and direct ENaC blockers.*

## Class-specific reasoning

### Why ACE inhibitors cough but ARBs usually do not

ACE also degrades **bradykinin**. ACE inhibition therefore increases bradykinin, contributing to dry cough
and angioedema. ARBs block AT₁ without directly blocking ACE, so bradykinin accumulation is much smaller.

### Why aliskiren uniquely lowers renin activity, Ang I, and Ang II together

ACE inhibitors and ARBs remove Ang II negative feedback and therefore permit reactive renin release.
Aliskiren also permits a rise in renin **protein**, but inhibits that renin's enzymatic activity at the
first step, so plasma renin activity and both downstream angiotensins fall.

### Why spironolactone and eplerenone differ

Both block the mineralocorticoid receptor. Spironolactone also antagonizes androgen and other steroid
receptors, producing gynecomastia/breast symptoms; eplerenone is more selective. The C19 deck reports MR
IC₅₀ values of **0.002 µM** for spironolactone and **0.081 µM** for eplerenone: selectivity, not greater MR
potency, is eplerenone's advantage.

## Combination logic

| Combination | Rationale | Important limit |
|---|---|---|
| **ARB + thiazide diuretic** | Diuretic volume loss activates renin; AT₁ blockade prevents that counter-regulatory RAAS response and gives additive BP lowering | Continue monitoring potassium and renal function |
| **ARB/ACEI + amlodipine** | Additive BP lowering; RAAS blocker attenuates CCB-associated ankle edema | Effects come from complementary mechanisms, not duplicate RAAS blockade |
| **ACEI/ARB + MR antagonist** | Blocks residual aldosterone action and addresses “ACE escape”; RALES/EPHESUS support MR blockade in selected HF settings | Additive **hyperkalemia** risk |
| **Aliskiren + ACEI/ARB** | Intuitively offers dual blockade | **Not recommended**; specifically contraindicated in diabetes in the supplied lecture |

## Evidence anchors

- **RALES:** adding spironolactone to then-standard therapy in NYHA III–IV HF produced about a **30%
  relative mortality-risk reduction** and the trial stopped early.
- **EPHESUS:** eplerenone did not increase gynecomastia versus placebo in the supplied comparison.
- **Proteinuria:** ACE inhibitors repeatedly decreased or did not change proteinuria, supporting use for
  renoprotection even without hypertension in appropriate patients.

## Source discrepancies to retain

> [!warning]
> The C19 slide and transcript disagree on two numbers: Ang II bolus **0.05 vs 0.5 µg/kg**, and
> omapatrilat angioedema incidence **~0.7% vs ~7% overall**. See
> C19-1 - RAAS Pharmacology; do not memorize a merged value until the lecturer/source is clarified.
> #needs-review · tracked in the central register.

## Common confusions

- **Renin concentration is not renin activity.** Aliskiren can raise the protein while lowering activity.
- **ACE inhibition is not receptor blockade.** ACEI reduces formation and raises bradykinin; ARB leaves
  formation intact but blocks AT₁.
- **Eplerenone is more selective, not more potent at MR**, in the supplied table.
- **Hyperkalemia is the common mechanistic thread**, even though only MR antagonists act at the terminal receptor.
- The lecture treats **prior ACE-inhibitor angioedema as excluding both ACEIs and ARBs**; follow the supplied
  course framing for this vault.

## Cardio Pictures supplement

> [!info]
> Supplemental visuals from `Other/Cardio Pictures`; professor lecture content remains authoritative.

![[Renin-angiotensin-aldosterone system flowchart.webp|900]]
*Course-aligned supplemental visual — Renin-angiotensin-aldosterone system flowchart.*


## Retrieval prompts

1. Which class lowers renin activity, Ang I, and Ang II simultaneously, and why can renin protein rise?
2. Reconstruct hyperkalemia from MR/ENaC physiology without memorizing a drug list.
3. Why does switching from an ACE inhibitor to an ARB usually resolve cough?
4. Why is a thiazide–ARB combination mechanistically complementary?
5. Which property of eplerenone reduces gynecomastia despite weaker MR affinity?

## Sources

- C19-1 - RAAS Pharmacology — drug classes, trials, combinations, adverse effects, and supplied discrepancies
- C9-3 - Blood Pressure Control - Vasovagal Syncope, Cerebral Circulation, and Long-Term Regulation — RAAS physiology and long-term BP/volume regulation
- [[Renin-Angiotensin-Aldosterone System]] · [[ACE Inhibitors]] · [[Angiotensin Receptor Blockers]] · [[Aldosterone Receptor Antagonists]] · [[Renin Inhibitors]]

## Related integration

- [[Exercise - Integrated Cardiovascular Response]] — contrasts RAAS's slow volume regulation with rapid neural/local cardiovascular control
- [[Heart Failure - From Hemodynamics to Drug Targets]] — maps RAAS blockade and other HF therapies onto preload, afterload, rate, contractility, and remodeling
