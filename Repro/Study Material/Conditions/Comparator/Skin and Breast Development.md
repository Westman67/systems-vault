---
title: Skin and Breast Development
type: condition-comparator
system: Repro
topic: Skin and breast development
status: active
cssclasses:
  - study-guide
---

# Skin and Breast Development

[[Repro/Repro Hub|Repro Hub]] · [[Repro/Study Material/Conditions/Comparator/Condition Comparators|Condition Comparators]] · [[Repro/Study Material/Conditions/Conditions Study Review|Conditions Study Review]]

> [!info] How to use this note
> Compare the pigment, keratin, hair, and mammary conditions taught in the R8 integumentary chapter by the embryologic cell or structure involved
> - Start with the matrix, then read the flowchart for the group you are comparing
> - **Solid arrows were taught in the lectures** and a dashed arrow or a *not taught* label is textbook backfill
> - Each section cites its lecture source and the Conditions Study Review keeps the exact entries
> - These are source-backed course comparisons, not clinical guidance

**Bold** marks high-yield points carried over from the detailed notes

R8 is a guide-only build from the Integumentary textbook chapter, so its cites are textbook pages and not lecturer emphasis, whereas the benign breast lesion rows come from the R18 lecture
- The skin, hair, nails, sweat glands, and mammary glands come from surface ectoderm, with a mesenchymal dermis and neural crest melanocytes

## 1. Matrix of the conditions compared

| Condition | Defining feature as taught | Embryologic basis | Lecture |
|---|---|---|---|
| **Piebaldism** | Patchy absence of hair and skin pigment | Melanocyte development | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **Waardenburg syndrome** | White forelock, heterochromia irides, white skin patches, deafness | Faulty neural crest migration or proliferation, PAX3 in some types | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **Albinism** | Globally reduced or absent pigment in skin, hair, and eyes | Abnormal melanin synthesis or processing | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **Vitiligo** | Patchy pigment loss in skin, hair, and oral mucosa | Autoimmune loss of melanocytes | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **Ichthyosis** | Excessive keratinization | Hereditary, mostly autosomal recessive | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **Hypertrichosis** | Excess hair | Unusual abundance of follicles | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **Atrichia** | Congenital absence of hair | Usually with other ectodermal derivative defects | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **Polythelia** | Accessory nipples | Persistence of fragments of the mammary line | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **Polymastia** | A complete extra breast | A remnant of the mammary line develops into a breast | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **Inverted nipple** | Ducts still open into the pit | The epithelial pit fails to evert | [[Repro/Lecture/R8 GU Gyn Breast Anatomy and Embryology Review - Detailed Notes\|R8]] |
| **Fibrocystic changes** | Cysts, fibrosis, and adenosis in women aged 20 to 45 | Hormonal stimulation, nonproliferative with no cancer risk | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Fat necrosis** | Painless mass or calcifications after trauma or surgery | Necrotic adipocytes with hemosiderin-laden macrophages, mimics cancer | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Duct ectasia** | Painless subareolar mass with thick white discharge around age 50 | Dilated ducts with luminal macrophages, mimics cancer | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Sclerosing adenosis and radial scar** | Slit-like glands or a stellate scar | Proliferative lesions without atypia that mimic invasive carcinoma | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Atypical ductal hyperplasia** | Monomorphic cells with punched-out lumens | Proliferative with atypia, 4 to 5 times cancer risk | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Fibroadenoma** | Mobile well circumscribed mass in a woman in her 20s or 30s | Biphasic tumor of intralobular stroma | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |
| **Phyllodes tumor** | Leaf-like stromal nodules around age 50 | Stromal overgrowth that recurs locally and rarely metastasizes | [[Repro/Lecture/R18 Pathology of Breast Diseases - Detailed Notes\|R18]] |

*Sources R8 Integumentary reading pp. 375–380*

## Clue to condition maps

Each map starts from the finding and ends at the condition it points to, and dashed gray boxes are conditions on another comparator page. The embryology diagram of the mammary line stays below.

### Skin, hair, and pigment

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Newborn with massive keratin<br/>thickening and fissures?"])
    N1["Harlequin ichthyosis"]
    N2(["White forelock, heterochromia<br/>irides, deafness?"])
    N3["Waardenburg syndrome<br/>neural crest defect"]
    N4(["Patchy absence of hair and<br/>skin pigment?"])
    N5["Piebaldism"]
    N6(["Globally reduced pigment in<br/>skin, hair, and eyes?"])
    N7["Albinism"]
    N8(["Patchy pigment loss with<br/>thyroid disease?"])
    N9["Vitiligo<br/>autoimmune loss of melanocytes"]
    N10["Hypothyroidism<br/>Neonatal and Menopausal<br/>Conditions page"]
    N11(["Excess hair over the lower<br/>lumbar spine?"])
    N12["Hypertrichosis<br/>may cover spina bifida occulta"]
    N13(["No hair with abnormal teeth<br/>and nails?"])
    N14["Atrichia"]
    N15["Normal skin, hair, and pigment"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N2
    N2 -->|"yes"| N3
    N2 -->|"no"| N4
    N4 -->|"yes"| N5
    N4 -->|"no"| N6
    N6 -->|"yes"| N7
    N6 -->|"no"| N8
    N8 -->|"yes"| N9
    N8 -->|"no"| N11
    N9 -.-> N10
    N11 -->|"yes"| N12
    N11 -->|"no"| N13
    N13 -->|"yes"| N14
    N13 -->|"no"| N15
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N15 out
    class N1,N3,N5,N7,N9,N12,N14 warn
    class N10 ext
    class N0,N2,N4,N6,N8,N11,N13 dec
```

*Clue map of pigment, keratin, and hair disorders*

### Breast findings

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 28
    padding: 6
---
flowchart TD
    N0(["Male breast enlargement?"])
    N1["Gynecomastia<br/>puberty, drugs, cirrhosis"]
    N2["Klinefelter syndrome<br/>Disorders of Sex Development<br/>page"]
    N3(["Red tender lactating breast?"])
    N4["Mastitis or abscess<br/>S. aureus, keep emptying the<br/>breast"]
    N5(["Diffusely red, swollen, hot<br/>breast?"])
    N6["Inflammatory carcinoma<br/>mimics cellulitis, Cancer page"]
    N7(["Eczema-like nipple that<br/>resists treatment?"])
    N8["Paget disease of the nipple<br/>Cancer page"]
    N9(["Nipple discharge?"])
    N10(["What kind of discharge?"])
    N11["Intraductal papilloma"]
    N12["Lactation or prolactinoma<br/>headache, amenorrhea,<br/>infertility"]
    N13["Prolactinoma<br/>Menstrual and Endocrine<br/>Disorders page"]
    N14["Duct ectasia"]
    N15(["Mass?"])
    N16(["What does the mass look like?"])
    N17["Fibroadenoma"]
    N18(["Rapid growth?"])
    N19["Giant fibroadenoma or<br/>phyllodes tumor"]
    N20["Typical fibroadenoma<br/>intralobular stroma tumor,<br/>benign"]
    N21["Radial scar<br/>excise to exclude carcinoma"]
    N22["Fat necrosis"]
    N23["Atypical ductal hyperplasia<br/>4 to 5 times risk"]
    N24["Carcinoma in situ and breast<br/>cancer<br/>Cancer page"]
    N25(["Nipple abnormality or extra<br/>breast tissue?"])
    N26(["What is abnormal?"])
    N27["Polythelia"]
    N28["Polymastia<br/>mammary line remnant"]
    N29["Inverted nipple"]
    N30["Fibrocystic change<br/>very common, 30 to 35 percent<br/>of women aged 20 to 45, no<br/>added cancer risk"]
    N0 -->|"yes"| N1
    N0 -->|"no"| N3
    N1 -.-> N2
    N3 -->|"yes"| N4
    N3 -->|"no"| N5
    N5 -.->|"yes"| N6
    N5 -->|"no"| N7
    N7 -.->|"yes"| N8
    N7 -->|"no"| N9
    N9 -->|"yes"| N10
    N9 -->|"no"| N15
    N10 -->|"spontaneous, unilateral,<br/>bloody, one duct"| N11
    N10 -->|"bilateral milky"| N12
    N10 -->|"thick white, painless<br/>subareolar mass near age<br/>50"| N14
    N12 -.-> N13
    N15 -->|"yes"| N16
    N15 -->|"no"| N25
    N16 -->|"mobile round mass under<br/>30, biphasic"| N17
    N16 -->|"stellate with central<br/>sclerosis"| N21
    N16 -->|"hard mass after trauma<br/>or surgery"| N22
    N16 -->|"monomorphic punched-out<br/>lumens"| N23
    N17 --> N18
    N18 -->|"yes"| N19
    N18 -->|"no"| N20
    N23 -.-> N24
    N25 -->|"yes"| N26
    N25 -->|"no"| N30
    N26 -->|"accessory nipple, often<br/>axillary"| N27
    N26 -->|"complete extra breast"| N28
    N26 -->|"nipple pit fails to<br/>evert"| N29
    classDef dec fill:#fff3c4,stroke:#d4a017,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    classDef ext fill:#f3f4f6,stroke:#6b7280,color:#374151,stroke-width:2px,stroke-dasharray:5 5
    class N30 out
    class N1,N4,N11,N12,N14,N17,N19,N20,N21,N22,N23,N27,N28,N29 warn
    class N2,N6,N8,N13,N24 ext
    class N0,N3,N5,N7,N9,N10,N15,N16,N18,N25,N26 dec
```

*Clue map of breast findings from nipple to mass to inflammation*

## 2. Pigment disorders

- Pigmentary disorders are diseases of melanocyte development, function, and survival
- **Melanocytes come from neural crest cells that invade the epidermis and make melanin in melanosomes**
- The four disorders separate by whether the melanocyte never arrives, makes no pigment, or is destroyed

| Feature | Piebaldism | Waardenburg syndrome | Albinism | Vitiligo |
|---|---|---|---|---|
| Pattern | Patchy absence | White patches with deafness | Global reduction | Patchy loss |
| Basis | Not detailed | Neural crest migration or proliferation | Melanin synthesis or processing | Autoimmune loss of melanocytes |
| Distinguishing finding | Absent hair and skin pigment | White forelock and heterochromia irides | Skin, hair, and eyes all affected | Associated with thyroid autoimmunity |

*Sources R8 Integumentary reading p. 376*

## 3. Keratinization and hair

- **Ichthyosis is excessive keratinization in a group of hereditary disorders, and severe cases give a harlequin fetus**
- Hypertrichosis is too much hair from an unusual abundance of follicles, and atrichia is congenital absence of hair

![[Repro/Other/Media/Lecture Slides Photos/R8/Harlequin Ichthyosis - Clinical Photo.webp|520]]

*Textbook clinical photograph, harlequin ichthyosis. Source: R8 Integumentary System textbook PDF, PDF p. 2; crop recorded in the R8 extraction index.*

![[Repro/Other/Media/Lecture Slides Photos/R8/Hypertrichosis - Clinical Photo.webp|520]]

*Textbook clinical photograph, hypertrichosis. Source: R8 Integumentary System textbook PDF, PDF p. 4; crop recorded in the R8 extraction index.*

*Sources R8 Integumentary reading pp. 376–378 and 380*

## 4. Mammary line anomalies

- Mammary glands are modified sweat glands that appear as bilateral thickened epidermal bands called the mammary lines
- **Polythelia is accessory nipples from persistent fragments of the mammary line, and polymastia is a remnant that develops into a complete breast**
- Supernumerary nipples and breasts are relatively common

```mermaid
---
config:
  flowchart:
    nodeSpacing: 18
    rankSpacing: 24
    padding: 6
---
flowchart TD
    M["Mammary line<br/>most of it disappears, a small<br/>thoracic part persists"] --> N["Normal breast<br/>16 to 24 sprouts canalize into<br/>lactiferous ducts"]
    M -->|"fragments persist"| P1["Polythelia<br/>accessory nipples, usually axillary"]
    M -->|"a remnant develops fully"| P2["Polymastia<br/>a complete breast"]
    N -->|"epithelial pit fails to evert"| I["Inverted nipple<br/>ducts still open into the pit"]
    N --> NP["Pit becomes the nipple shortly<br/>after birth<br/>alveoli form at puberty under<br/>estrogen and progesterone"]
    classDef proc fill:#eaf2ff,stroke:#6366f1,color:#111827,stroke-width:2px
    classDef out fill:#e8fbf3,stroke:#16a34a,color:#111827,stroke-width:2px
    classDef warn fill:#fee2e2,stroke:#dc2626,color:#111827,stroke-width:2px
    class M proc
    class N,NP out
    class P1,P2,I warn
```

*Course study map of the mammary line and its anomalies*

| Feature | Polythelia | Polymastia | Inverted nipple |
|---|---|---|---|
| What persists or fails | Fragments of the mammary line | A remnant that becomes a complete breast | The pit fails to evert |
| Location | Anywhere along the line, usually the axilla | Along the line | The normal nipple site |
| Key point | Accessory nipples only | A whole extra breast | Ducts open into the pit |

![[Repro/Other/Media/Lecture Slides Photos/R8/Bilateral Polythelia - Clinical Photo.webp|520]]

*Textbook clinical photograph, bilateral polythelia. Source: R8 Integumentary System textbook PDF, PDF p. 5; crop recorded in the R8 extraction index.*

*Sources R8 Integumentary reading pp. 379–380*

## 5. R18 benign breast lesions and cancer mimics

| Lesion | Look-alike feature | Clue that it is benign |
|---|---|---|
| **Fat necrosis** | Hard irregular spiculated mass with calcifications | History of trauma or surgery, necrotic fat with hemosiderin-laden macrophages |
| **Duct ectasia** | Irregular subareolar mass with microcalcifications | Dilated ducts with luminal macrophages and chronic inflammation |
| **Sclerosing adenosis** | Slit-like glands in single files | Lobular architecture at low power |
| **Radial scar** | Stellate lesion with central sclerosis | Trapped tubules, peripheral cysts, and a benign myoepithelial layer |
| **Fibroadenoma** | Firm round palpable mass | Mobile, well circumscribed, biphasic with slit-like glands |
| **Usual versus atypical hyperplasia** | Duct filled with cells | Usual has streaming cells and irregular spaces, atypical has monomorphic cells with punched-out spaces |

*Sources R18 RLS pp. 15–40 and transcript pp. 4–8*

### R26 nipple discharge and benign breast management

| Presentation | Likely cause | Management as taught |
|---|---|---|
| **Spontaneous unilateral bloody discharge from one duct** | Intraductal papilloma | Excision through a circumareolar incision, no added cancer risk |
| **Bilateral milky discharge** | Lactation or prolactinoma | Prolactinoma gives headache, amenorrhea, and infertility |
| **Round mobile milk-filled cyst months after lactation** | Galactocele | Needle aspiration with thick milky fluid |
| **Round mobile mass in a woman under 30** | Fibroadenoma | Excise only for bother, cosmetics, or rapid growth |
| **Rapidly growing fibroadenoma-like mass** | Giant fibroadenoma or phyllodes tumor | Tissue diagnosis, mastectomy with reconstruction if it fills the breast |
| **Straw-colored non-bloody cyst fluid** | Simple cyst | Reassurance |
| **Red tender lactating breast** | *Staphylococcus aureus* mastitis or abscess | Aspiration, antibiotics, keep emptying the breast |

*Sources R26 RLS pp. 16–25 and transcript pp. 6–9*

## 6. Exam discriminators

| If the question says | Think | Why |
|---|---|---|
| A white forelock, heterochromia irides, and deafness | Waardenburg syndrome | Faulty neural crest migration or proliferation |
| Patchy absence of hair and skin pigment | Piebaldism | A disease of melanocyte development |
| Globally reduced pigment in skin, hair, and eyes | Albinism | Abnormal melanin synthesis or processing |
| Patchy autoimmune pigment loss with thyroid disease | Vitiligo | Autoimmune loss of melanocytes |
| A newborn with massive keratin thickening cracking into fissures | Harlequin ichthyosis | The severe form of ichthyosis |
| Excess hair over the lower lumbar spine | Hypertrichosis | It may cover a spina bifida occulta defect |
| Congenital absence of hair with abnormal teeth and nails | Atrichia | Other ectodermal derivatives are affected |
| Accessory nipples in the axilla | Polythelia | Persistent fragments of the mammary line |
| A complete extra breast | Polymastia | A remnant of the mammary line developed fully |
| A 25-year-old with a mobile firm mass and biphasic histology | Fibroadenoma | Stromal and epithelial components from intralobular stroma |
| A painless subareolar mass with thick white nipple discharge at about age 50 | Duct ectasia | Dilated ducts with luminal macrophages |
| Monomorphic cells with punched-out lumens in a duct | Atypical ductal hyperplasia | A proliferative lesion with 4 to 5 times cancer risk |
| A stellate lesion with central sclerosis | Radial scar | A benign cancer mimic |

## Related

- [[Repro/Study Material/Conditions/Comparator/Condition Comparators|Condition Comparators hub]]
- [[Neonatal and Menopausal Conditions|Neonatal and Menopausal Conditions]] for thyroid autoimmunity
- [[Repro/Study Material/Conditions/Comparator/Reproductive Cancers|Cancer]] for breast carcinoma
- [[Repro/Other/Study Material/Topics/Repro - Clinical|Clinical Topic]]
- [[Repro/Other/Study Material/Topics/Repro - Pathology|Pathology Topic]]
