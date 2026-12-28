---
title: IM23 - Transplantation Immunology - Detailed Notes
lecture_id: IM23
module: Immunology
system: Immunology
exam_unit: Exam 1 Unit 3 - Immunodeficiency, Hypersensitivity, Autoimmunity, Transplant, and EBM
exam_priority: high
lecturer: Jan Geliebter, PhD
type: detailed-lecture-note
status: complete
source_manifest: Immunology/Other/Production/IM23 - Transplantation Immunology/lecture-manifest.json
cssclasses: [study-guide]
---

# IM23 — Transplantation Immunology

> [!summary] Lecture in one minute
> - **Rejection kinetics:** hyperacute (minutes–hours; preformed anti-ABO, anti-HLA, or anti-α-gal antibodies → thrombosis on the OR table), acute (weeks; direct allorecognition by donor passenger DCs activating recipient CD8⁺ CTLs), and chronic (years; indirect allorecognition driving anti-HLA alloantibodies and transplant atherosclerosis).
> - **Alloreactive repertoire & minor antigens:** ~5% of recipient T cells cross-react with allo-MHC presenting unfamiliar self-peptides; even HLA-identical grafts reject across minor histocompatibility antigens (e.g., male H-Y antigens in female recipients).
> - **Organ-specific HLA matching:** kidneys match HLA-A, -B, and -DR (6 antigens; 0 mismatches raises half-life from 8.7 to 13.4 years), livers match ABO only, heart/lung prioritize ischemic time, and corneas need neither matching nor systemic drugs (~90% survival via immune privilege).
> - **Lifelong maintenance pharmacology:** corticosteroids, mycophenolate mofetil (IMPDH), calcineurin inhibitors (cyclosporine A, tacrolimus), and biologics (belatacept Signal 2, basiliximab Signal 3, alemtuzumab depletion) prevent rejection at the cost of opportunistic infection and malignancy.
> - **HSCT/BMT & GVHD:** donor marrow must share at least one HLA Class I and one Class II allele because donor thymocytes positively select on recipient thymic epithelium yet recognize pathogens on donor-derived APCs; mature donor T cells cause GVHD in skin, gut, and liver.

> [!important] Exam & board cues
> - **Hyperacute rejection has NO treatment:** prevent it via ABO typing and pre-transplant crossmatch (recipient serum vs donor WBCs by flow cytometry).
> - **Direct vs. indirect allorecognition:** **direct** (donor DCs directly stimulate ~5% of recipient T cells) drives acute rejection, whereas **indirect** (recipient APCs/B cells process shed donor MHC) drives chronic rejection (> 50% of kidney and heart graft loss by 10 years).
> - **Never stop corticosteroids abruptly:** chronic HPA-axis suppression risks fatal adrenal crisis, and missing even a few days of maintenance immunosuppression risks acute rejection.
> - **Signal 3 selectivity (basiliximab):** anti-CD25 (IL-2Rα) targets activated alloreactive T cells expressing high-affinity αβγ receptors while sparing resting naive βγ T cells.
> - **SCID BMT conditioning paradox:** myeloablative radiation/chemotherapy is required even in SCID patients lacking T cells to "clean out the marrow apartment" so donor HSCs can engraft.

> [!note] Source coverage
> Covers *ID&HD 35: Transplantation Immunology* (Jan Geliebter, PhD), encompassing graft classification and xenotransplantation, hyperacute/acute/chronic rejection pathways, ABO/HLA typing and organ rules, immunosuppressive pharmacology across induction/maintenance/rescue, and HSCT/GVHD immunology.

## Graft Types and Xenotransplantation Barriers

Transplants classify by genetic disparity: **autografts** (self-to-self) and **isografts / syngeneic grafts** (identical twins) elicit no rejection or immunosuppression; **allografts** (non-identical members of the same species) require lifelong immunosuppression **except corneal allografts**, which achieve **~90% survival without matching or systemic drugs** due to avascularity and local **TGF-β / IL-4** privilege.

**Xenografts** (e.g., porcine organs to humans) overcome human organ shortages only if three barriers are solved:
1. **Preformed xenoreactive antibodies:** Humans naturally carry IgM/IgG against non-primate **α-1,3-galactose (α-gal)** sugar moieties on pig endothelium, causing immediate hyperacute thrombosis.
2. **Complement regulatory incompatibility:** Pig complement inhibitors (DAF, MCP, CD59) fail to halt human complement cascade activation on porcine endothelium.
3. **Zoonotic transmission:** Porcine endogenous retroviruses pose cross-species infection risks.

Gene-edited **α-gal-knockout pig kidneys** progressed from a 3-day brain-dead human study at NYU (2021) to living recipient **Towana Looney** (December 2024), whose xenograft functioned for **130 days** before immune rejection necessitated explantation.

## Rejection Timeframes and Allorecognition Mechanisms

| Rejection Type | Timeframe | Primary Mechanism & Target | Pathology & Outcome | Prevention / Treatment |
| :--- | :--- | :--- | :--- | :--- |
| **Hyperacute** | Minutes–hours | Preformed antibodies (anti-ABO from gut flora/food; anti-HLA from prior transfusions [WBCs/platelets] or pregnancy; anti-α-gal) bind graft endothelium | Complement + coagulation cascade → thrombosis, engorged purple ischemic organ on the OR table | Irreversible (NO Rx); prevent via ABO typing and serum-vs-donor WBC flow crossmatch |
| **Acute** | Weeks | Direct allorecognition: donor passenger DCs migrate to recipient spleen/LNs and directly activate recipient CD8⁺ CTLs (+ CD4⁺ Th1) | ~5% of recipient T cells respond; parenchymal apoptosis and endotheliitis | Reversible with high-dose corticosteroids, CNI adjustment, anti-T/IL-2 mAbs |
| **Chronic** | Years (> 50% kidney/heart loss by 10 y) | Donor DCs die off; indirect allorecognition (recipient APCs/B cells present shed donor MHC → anti-HLA Class I alloantibodies) | Antibody/monocyte endothelial injury + smooth-muscle proliferation → concentric intimal thickening ("transplant atherosclerosis") → ischemia | Limited reversal (steroids + rituximab); prevent via tight HLA match & adherence |

### Why 5% of T Cells Are Alloreactive and Minor Histocompatibility Antigens

During thymic positive selection, developing T cells are selected for weak affinity to self-MHC presenting self-peptides. An allogeneic MHC molecule folds differently and displays thousands of unfamiliar peptides inside its groove, causing ~5% of mature recipient T cells to cross-react robustly as if encountering altered self + foreign pathogen.

Even when donor and recipient are HLA-identical siblings, polymorphisms outside the MHC (**minor histocompatibility antigens**) provoke slower rejection unless immunosuppressed. Classic examples are Y-chromosome-encoded H-Y antigens (SMCY, UTY, UTX, DBY, RPS4Y1) recognized when a female recipient receives a male graft; greater numbers of polymorphic differences escalate rejection strength.

## ABO Typing, HLA Matching, and Organ-Specific Rules

### ABO Glycosyltransferases

The H/O antigen is a ceramide-linked core oligosaccharide on RBCs and vascular endothelium. Blood group A expresses a glycosyltransferase adding *N*-acetylgalactosamine (GalNAc); blood group B adds galactose (Gal); AB expresses both; and O lacks functional transferase (unmodified core). Naturally occurring anti-A and anti-B IgM induced by cross-reactive gut microbiota make O the universal RBC donor and AB the universal recipient.

### Clinical HLA Matching Protocols

Historic 5-day mixed lymphocyte reactions (MLRs)—measuring recipient T-cell proliferation against irradiated donor leukocytes—have been replaced by rapid PCR HLA genotyping and flow cytometric crossmatching:

- **Kidney:** Match HLA-A, HLA-B, and HLA-DR (6 antigens total); zero mismatches extends mean graft half-life from 8.7 years to 13.4 years.
- **Liver:** Matches ABO compatibility only; hepatic regenerative capacity and tolerogenic milieu absorb HLA mismatches.
- **Heart and Lung:** Short cold-ischemia windows restrict extensive prospective HLA matching.
- **Cornea:** Neither HLA matching nor systemic immunosuppression is needed.

## Immunosuppressive Pharmacology and Regimen Phases

Transplant immunosuppression operates across three phases: (1) Induction (perioperative intensive blockade using up to 4 drug classes), (2) Maintenance (3-class lifelong regimen; missing even a few days risks rejection), and (3) Acute Rescue (high-dose IV steroids, CNI optimization, and anti-T/IL-2R biologics). Broad T-cell suppression increases opportunistic infections and weakens tumor immunosurveillance, raising rates of melanoma, non-Hodgkin lymphoma, Kaposi sarcoma, and genitourinary cancers.

| Drug / Class | Molecular Target & Intracellular Mechanism | Key Clinical Notes & Toxicities |
| :--- | :--- | :--- |
| **Corticosteroids** (prednisone → prednisolone, methylprednisolone) | Bind cytoplasmic glucocorticoid receptor (releasing Hsp90) → upregulate IκBα (trapping NF-κB) and lipocortin-1 (↓PLA2/PG/LT), repress COX-2/NOS/adhesion molecules/cytokines, trigger lymphocyte & eosinophil endonuclease apoptosis | Modulate ~1% of host genes (Cushingoid weight, hyperglycemia, osteoporosis, psychosis, ulcers); MUST TAPER to prevent fatal adrenal crisis |
| **Azathioprine, Cyclophosphamide, Methotrexate** | Antimetabolites / DNA cross-linking alkylator (cyclophosphamide) | Non-selective cytotoxicity hitting all rapidly dividing cells (bone marrow, GI mucosa, hair follicles) |
| **Mycophenolate Mofetil (MMF / CellCept)** | Inhibits IMPDH in the de novo guanine synthesis pathway | Selectively starves proliferating T and B lymphocytes (which lack salvage pathways), cutting acute rejection rates in half; GI upset, leukopenia |
| **Cyclosporine A (CsA)** | Binds cyclophilin → sterically inhibits calcineurin Ser/Thr phosphatase | Blocks NFAT dephosphorylation/nuclear translocation with AP-1 → arrests IL-2 transcription; nephrotoxic, affects B cells/granulocytes |
| **Tacrolimus (FK506)** | Binds FKBP12 → inhibits calcineurin via distinct immunophilin | Potent NFAT/IL-2 blockade; nephrotoxic, neurotoxic, diabetogenic |
| **Sirolimus (Rapamycin)** | Binds FKBP12 → inhibits mTOR downstream of IL-2R (Signal 3) | Blocks cytokine-driven lymphocyte cell-cycle progression without calcineurin nephrotoxicity |
| **Alemtuzumab / rATG** | Anti-CD52 pan-leukocyte mAb / polyclonal antithymocyte globulin | Profound lymphocyte depletion for induction or rescue |
| **Anti-CD3 mAb** | Blocks TCR–CD3 complex (Signal 1) | Induces T-cell anergy/depletion; first-dose cytokine release |
| **Belatacept** | CTLA4–Ig Fc fusion protein binding B7 (CD80/CD86) 20× tighter than CD28 | Deprives T cells of Signal 2 → anergy/apoptosis without CNI nephrotoxicity |
| **Basiliximab / Daclizumab** | Anti-CD25 (IL-2Rα) mAb blocking Signal 3 | Targets activated alloreactive αβγ T cells while sparing resting naive βγ T cells |

## Hematopoietic Stem Cell Transplantation (HSCT) and GVHD

Used for severe primary immunodeficiencies (SCID, WAS, IPEX), hemoglobinopathies, and leukemias/lymphomas, bone marrow transplantation (HSCT) imposes a ~12-month recovery ordeal. **Myeloablative conditioning** (total-body irradiation plus cytotoxic chemotherapy) both eliminates host immune cells capable of rejecting the graft and empties physical stem-cell niches ("cleaning out an apartment")—explaining why conditioning is required even in SCID patients lacking functional T cells.

### Graft-Versus-Host Disease (GVHD) and the BMT HLA-Sharing Rule

Contaminating mature donor T cells in the marrow inoculum enter host secondary lymphoid organs, recognize recipient allo-MHC, and unleash a cytokine storm damaging three hallmark targets: **skin** (maculopapular/bullous rash), **GI tract** (secretory diarrhea/bleeding), and **liver** (cholestatic jaundice), treated with high-dose corticosteroids.

Unlike solid organs, BMT requires sharing **at least one HLA Class I and one HLA Class II allele** because of thymic education:
- **Recipient thymic selection:** Developing donor thymocytes undergo positive selection on RECIPIENT thymic cortical epithelial cells (plus potential extrathymic AIRE/FOXN1 backup in skin), restricting them to recipient-type HLA.
- **Donor APC restriction:** Once exported, mature donor T cells must recognize microbial peptides presented on DONOR-derived tissue macrophages and dendritic cells; without ≥ 1 shared Class I and Class II allele, donor CTLs and helper T cells would be functionally blind, leaving the patient profoundly immunodeficient.

> [!tip]- Clinical pattern supplement (External: FA Cases)
> Added from external study material (First Aid Cases), not part of the lecture. Trust the lecture where they differ.
>
> - **Rejection biopsy histology cues:** hyperacute rejection shows **fibrinoid necrosis of small vessels** with thromboses. Acute rejection can emerge as early as 1 week (or recur whenever immunosuppression lapses) with T-cell and macrophage infiltration. Chronic rejection shows **fibrosis of graft blood vessels** (intimal proliferation/narrowing) leading to a small, scarred organ. *(FA Cases Immuno p.33-34)*

## Lecture Slide Visuals

| ![[Immunology/Other/Media/IM23/ID&HD 35 - Transplantation - Slide Figure (p4).webp\|340]] | ![[Immunology/Other/Media/IM23/ID&HD 35 - Transplantation - Slide Figure (p5).webp\|340]] |
|---|---|
| *Lecture Slides, IM23 · ID&HD 35 - Transplantation, p. 4* | *Lecture Slides, IM23 · ID&HD 35 - Transplantation, p. 5* |

| ![[Immunology/Other/Media/IM23/You're plain fucked - Slide Figure (p7).webp\|340]] | ![[Immunology/Other/Media/IM23/ID&HD 35 - Transplantation - Slide Figure (p8).webp\|340]] |
|---|---|
| *Lecture Slides, IM23 · You're plain fucked, p. 7* | *Lecture Slides, IM23 · ID&HD 35 - Transplantation, p. 8* |

| ![[Immunology/Other/Media/IM23/ID&HD 35 - Transplantation - Slide Figure (p10).webp\|340]] | ![[Immunology/Other/Media/IM23/ID&HD 35 - Transplantation - Slide Figure (p12).webp\|340]] |
|---|---|
| *Lecture Slides, IM23 · ID&HD 35 - Transplantation, p. 10* | *Lecture Slides, IM23 · ID&HD 35 - Transplantation, p. 12* |

| ![[Immunology/Other/Media/IM23/Massive response - Slide Figure (p14).webp\|340]] | ![[Immunology/Other/Media/IM23/Over years, blood vessel because more occluded - Slide Figure (p16).webp\|340]] |
|---|---|
| *Lecture Slides, IM23 · Massive response, p. 14* | *Lecture Slides, IM23 · Over years, blood vessel because more occluded, p. 16* |

| ![[Immunology/Other/Media/IM23/Prostaglandins - Slide Figure (p18).webp\|340]] | ![[Immunology/Other/Media/IM23/Death - Slide Figure (p19).webp\|340]] |
|---|---|
| *Lecture Slides, IM23 · Prostaglandins, p. 18* | *Lecture Slides, IM23 · "Death", p. 19* |

| ![[Immunology/Other/Media/IM23/IP3 - Slide Figure (p20).webp\|340]] | ![[Immunology/Other/Media/IM23/Just works against T cells not B cells - Slide Figure (p21).webp\|340]] |
|---|---|
| *Lecture Slides, IM23 · IP3, p. 20* | *Lecture Slides, IM23 · Just works against T cells not B cells, p. 21* |

| ![[Immunology/Other/Media/IM23/Prevents co-stimulatory signal - Slide Figure (p22).webp\|340]] | ![[Immunology/Other/Media/IM23/Don’t have to know - Slide Figure (p24).webp\|340]] |
|---|---|
| *Lecture Slides, IM23 · Prevents co-stimulatory signal, p. 22* | *Lecture Slides, IM23 · Don’t have to know, p. 24* |

| ![[Immunology/Other/Media/IM23/Recipient tissue is being recognized as foreign by donor immune - Slide Figure (p25).webp\|340]] | ![[Immunology/Other/Media/IM23/ID&HD 35 - Transplantation - Slide Figure (p26).webp\|340]] |
|---|---|
| *Lecture Slides, IM23 · Recipient tissue is being recognized as "foreign" by donor immune syst, p. 25* | *Lecture Slides, IM23 · ID&HD 35 - Transplantation, p. 26* |

## Navigation

- [[Immunology/Immunology Hub|Immunology Hub]]
- [[Immunology/Lecture/Lecture Index|Lecture Index]]
- [[Immunology/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]
- [[Immunology/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[Immunology/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]]

## Lecture visuals

> [!example]- Source lecture pages
> ![[Immunology/Other/Media/IM23/ID&HD 35 - Transplantation - p17.webp|720]]
> *ID&HD 35 - Transplantation.pdf, PDF p. 17*
>
> ![[Immunology/Other/Media/IM23/ID&HD 35 - Transplantation - p13.webp|720]]
> *ID&HD 35 - Transplantation.pdf, PDF p. 13*
>
> ![[Immunology/Other/Media/IM23/ID&HD 35 - Transplantation - p6.webp|720]]
> *ID&HD 35 - Transplantation.pdf, PDF p. 6*
>
> ![[Immunology/Other/Media/IM23/ID&HD 35 - Transplantation - p11.webp|720]]
> *ID&HD 35 - Transplantation.pdf, PDF p. 11*
>
> ![[Immunology/Other/Media/IM23/ID&HD 35 - Transplantation - p23.webp|720]]
> *ID&HD 35 - Transplantation.pdf, PDF p. 23*
