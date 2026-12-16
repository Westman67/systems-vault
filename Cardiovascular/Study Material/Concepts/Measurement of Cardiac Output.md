---
title: Measurement of Cardiac Output
aliases:
  - Cardiac Output Measurement
  - Indicator Dilution
  - Thermodilution
  - Swan-Ganz Catheter
  - VTI
type: concept
tags:
  - concept
  - cardiac-output
  - measurement
modules:
  - Cardiac Output and Venous Return
system: Cardiovascular
status: active
cssclasses:
  - study-guide
---
# Measurement of Cardiac Output

Four methods appear in the C4 materials.

| Method | Principle | Practical note |
|---|---|---|
| **Doppler echocardiography** | Doppler shift of sound returning from blood crossing the aortic valve gives velocity (cm/s); integrated over one cycle → **VTI** (velocity-time integral, cm, also called *stroke distance*); × **aortic cross-sectional area** (cm²) → **SV** (cm³); × HR → CO | The common method. Transcutaneous, trans-oesophageal, or — most often — **2-D echocardiography** |
| **Indicator dilution** | Bolus of **indocyanine green** into the RA; a probe in the aorta records concentration over time. $A = CO \times \int_{t_1}^{t_2} C\,dt$ | The **C(t) curve must be extrapolated** to exclude dye **recirculating** past the probe a second time |
| **Thermodilution** | Same mathematics, **cold saline** instead of dye | Basis of CO measurement with a **Swan-Ganz** (pulmonary artery) catheter |
| **[[Fick Principle\|Fick principle]]** | Conservation of mass for oxygen | Traditionally the **"gold standard"** |

## In Cardiac Output and Venous Return

### Why VTI works

VTI has units of **length** — it is the distance a column of blood travels during one ejection. Multiply by
the **area** of the orifice it travelled through and you have a **volume**: the
[[Stroke Volume|stroke volume]]. Multiply by rate and you have flow.

### Why the dilution curve must be extrapolated

Injected indicator does not simply pass the probe once and vanish — some of it completes a circuit and
returns, adding a second hump to the concentration trace. Integrating the raw curve would count that blood
twice and **underestimate** CO. The downslope of the first pass is therefore extrapolated exponentially and
the recirculation discarded.

### Fick is the one to be able to calculate

The other three are recognition-level in this lecture; **only Fick appears as a calculation** in both the
study guide and the practice questions. See [[Fick Principle]] for the worked examples and the
right-atrial-sample trap.

**First Aid:** no direct Cardiovascular entry for any of these methods — follow the lecture.

![[Cardiac Output.webp]]
*Determinants of cardiac output — the quantities every measurement method must capture.*

## In Clinical Cardiology (C15)

The clinical home of thermodilution CO is the **Swan-Ganz (pulmonary artery) catheter**, placed via
right heart catheterization — a known volume/temperature bolus is injected proximally, mixes with
right-heart blood, and a distal PA thermistor records the temperature-time curve, converted to CO
by the **Stewart–Hamilton relationship**. Practical pearls: consistent injectate volume and brisk
technique; **≥ 3 reproducible measurements**; respiratory variation widens scatter; **severe
tricuspid regurgitation** falsely lowers the result (distorted indicator transit); intracardiac
shunts invalidate the assumptions.

Newer **pulse-contour methods** (FloTrac/Vigileo-style) estimate SV and CO continuously from the
arterial pressure waveform alone, without external calibration in standard use — but accuracy
suffers with poor waveforms, major vascular-tone changes, or extreme hemodynamics.

> [!important] Routine use is not evidence-supported outside of shock
> The **ESCAPE trial** (2005) found routine pulmonary artery catheter use in general hospitalized
> HF **did not improve survival or rehospitalization** despite improving measured hemodynamic
> targets, with **more complications**. By contrast, the **Cardiogenic Shock Working Group**
> found a complete PA-catheter assessment carried the **lowest mortality** across SCAI shock
> stages — i.e. the benefit is concentrated in overt [[Cardiogenic Shock|cardiogenic shock]], not
> routine HF hemodynamic monitoring.

See [[Right Heart Catheterization]] for the full clinical write-up, including normal pressure
ranges and worked bedside cases.

## Appears in

- C15-1 - Clinical Cardiology - Introduction and Pathophysiology of Heart Failure
- C4-1 - Cardiac Output and Venous Return - Basic Concepts and Measurements

*Obsidian's Backlinks panel (bottom of this note) collects every note that links here.
Extend this note as later lectures reference the same idea.*
