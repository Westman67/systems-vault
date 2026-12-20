---
title: Antiviral and Antiretroviral Pharmacology
type: drug-class-note
system: Microbiology
scope: MB28, MB31, MB35, MB36, MB37
status: active
cssclasses:
  - study-guide
---

# Antiviral and Antiretroviral Pharmacology

[[Microbiology/Microbiology Hub|Microbiology Hub]] · [[Microbiology/Study Material/Drugs/Microbiology - Drug Comparator|Drug Comparator]] · [[Microbiology/Study Material/Drugs/Microbiology Drug Index|Drug Index]] · [[Microbiology/Study Material/Conditions/Comparator/RNA Viruses, Hepatitis, HIV-AIDS, and Viral Zoonoses|RNA Viruses, Hepatitis & HIV]]

## Non-HIV Antiviral Classes (`Herpes, Influenza, RSV, HCV`, `MB28`, `MB31`, `MB35`, `MB37`)

| Drug(s) | Mechanism & Activation Step | Primary Clinical Spectrum | Resistance Mechanism & Landmark Toxicity |
|---|---|---|---|
| **Acyclovir / Valacyclovir / Famciclovir** | Guanosine analogs: **1st phosphorylation REQUIRES viral `thymidine kinase (TK)`** (`selectively concentrates in infected cells!`) → cellular kinases → **inhibits viral DNA polymerase & chain termination** | **HSV-1/2** (`oral`, genital, **IV emergency for encephalitis/neonatal HSV**), **VZV** (`shingles/varicella`); **`valacyclovir`** = superior PO bioavailability | Resistance: **mutated/absent viral `TK`** (`HSV/VZV`); **crystalline obstructive nephropathy** if dehydrated (**IV hydration mandatory!**), neurotoxicity |
| **Ganciclovir / Valganciclovir** | **1st phosphorylation by CMV viral kinase `UL97`** (or HSV TK) → triphosphate inhibits viral DNA polymerase | **#1 for `CMV` prophylaxis & disease (`retinitis, colitis, pneumonitis`)** | Resistance: **`UL97` kinase** or `UL54` polymerase mutations; **dose-limiting `myelosuppression` (`neutropenia/thrombocytopenia`)** (avoid + AZT) |
| **Foscarnet & Cidofovir** | Direct **pyrophosphate (`PPi`) analog (`foscarnet`)** or nucleotide monophosphate (`cidofovir`) — **BYPASSES viral `TK / UL97` activation!** | **`Acyclovir-resistant TK⁻ HSV/VZV`** & **`Ganciclovir-resistant UL97⁻ CMV`** (`+ cidofovir for severe adenovirus/poxvirus`) | **Foscarnet**: **nephrotoxicity** + **chelates `Ca²⁺` / `Mg²⁺` → hypocalcemic tetany/seizures**. **Cidofovir**: **nephrotoxicity** (`co-give probenecid + NS`) |
| **Oseltamivir / Zanamivir & Baloxavir** | **Neuraminidase (`NA`) inhibitors** (`prevent sialic acid cleavage → block progeny influenza virion release`); **`baloxavir` inhibits viral `endonuclease` (`cap-snatching`)** | **Influenza A & B** (`best within 48 h` of symptom onset; hospitalized/high-risk any time) | **`Zanamivir` inhaled** can trigger **bronchospasm (`avoid in asthma/COPD`)**; single-dose **`baloxavir`** (`MB31`, `MB37`) |
| **Nirsevimab / Palivizumab** & **Ribavirin** | Anti-**RSV Fusion (`F`) protein** mAbs (`nirsevimab` single dose infant protection); **`ribavirin`** inhibits `IMPDH` (`↓ GTP`) & lethal viral mutagenesis | **RSV infant prophylaxis** (`nirsevimab / preterm palivizumab`); **`ribavirin`**: chronic Lassa/severe paramyxo (`adjunct`) | **Ribavirin**: **TERATOGENIC (`REMS — both sexes contraception!`) + hemolytic anemia** |
| **HCV DAAs (`Sofosbuvir + Velpatasvir / Glecaprevir + Pibrentasvir`)** | **`Sofosbuvir` (`-buvir` `NS5B` RNA polymerase)**: **`Velpatasvir` (`-asvir` `NS5A` replication complex)**: **`Glecaprevir` (`-previr` `NS3/4A` protease)** | **>95% `SVR` cure of chronic Hepatitis C (`all genotypes`)** in 8–12 wk | **Screen `HBV` (`HBsAg/anti-HBc`) BEFORE starting HCV DAA (`risk fatal HBV reactivation`)** (`MB35`, `MB37`) |

## HIV Antiretrovirals (`ART`: Standard = `1 INSTI + 2 NRTIs`, `MB36`, `MB37`)

![[Microbiology/Other/Media/Sketchy-HIV-Life-Cycle.webp|720]]

| ART Class & Key Drugs | Mechanism & Target | Signature Side Effects & Clinical Traps |
|---|---|---|
| **Integrase Strand Transfer Inhibitors (`INSTIs`: `Bictegravir, Dolutegravir, Cabotegravir, Raltegravir`)** | Block viral **`integrase`** preventing insertion of proviral dsDNA into host chromosome (`"-tegravir"`) | **First-line anchor (`BIC/TAF/FTC` or `DTG + 2 NRTIs`)**; **`cabotegravir` long-acting `IM PrEP/ART`**; weight gain, mild insomnia, **chelated by `Al/Mg/Ca/Fe` antacids** |
| **NRTIs (`Tenofovir TDF/TAF, Emtricitabine FTC, Lamivudine 3TC, Abacavir ABC, Zidovudine ZDV`)** | Nucleoside/nucleotide analogs lacking **`3'-OH`** → **competitive RT inhibition & DNA chain termination** | **Class:** lactic acidosis / hepatic steatosis (`mitochondrial Pol-γ`). **Abacavir: screen `HLA-B*57:01` (`fatal hypersensitivity`)**. **TDF vs. TAF:** **`TDF` causes renal Fanconi & ↓ BMD**, whereas **`TAF`** spares kidney/bone (`both also treat HBV!`; **`TDF/FTC` for PrEP**). **Zidovudine:** **bone marrow suppression (`macrocytosis`)** |
| **NNRTIs (`Efavirenz, Rilpivirine, Doravirine`)** | Non-competitive **allosteric binding** to HIV **RT** (**no phosphorylation needed**) | **Efavirenz**: vivid **CNS dreams/neuropsychiatric** effects + teratogen (`sparing modern 1st-line`); rapid `K103N` resistance |
| **Protease Inhibitors (`Darunavir, Atazanavir, Ritonavir`)** (`"-navir"`) | Block HIV **`protease`**, preventing cleavage of **`gag-pol` polyproteins** into mature infectious virions | **`Ritonavir` / `Cobicistat`** = **potent `CYP3A4` pharmacokinetic boosters** (raise companion PI levels + major drug interactions!); hyperglycemia, hyperlipidemia, lipodystrophy, nephrolithiasis (`atazanavir`) |
| **Entry & Capsid Inhibitors (`Maraviroc, Enfuvirtide, Fostemsavir, Lenacapavir`)** | **Maraviroc**: **CCR5** antagonist (`needs tropism assay — fails vs CXCR4!`). **Enfuvirtide**: **gp41** fusion inhibitor (`SC`). **Lenacapavir**: **HIV capsid** inhibitor (`q6 mo`) | `Maraviroc` fails if dual/CXCR4-tropic; `enfuvirtide` injection-site nodules; `lenacapavir` ultra-long PrEP/MDR rescue (`MB36`, `MB37`) |
