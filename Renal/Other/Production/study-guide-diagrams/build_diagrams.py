import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exlib import D

OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/renal_build/svgout"
os.makedirs(OUT, exist_ok=True)
BLUE=("#eaf2ff","#6366f1"); GREEN=("#e8fbf3","#16a34a"); YEL=("#fff3c4","#d4a017"); RED=("#fee2e2","#dc2626"); GREY=("#f3f4f6","#6b7280")

def save(d, name):
    open(f"{OUT}/{name}.excalidraw.svg", "w").write(d.svg())
    open(f"{OUT}/{name}.excalidraw.md", "w").write(d.excal_md())

# ======================= E1: body-water compartments =======================
def e1():
    d = D(900, 420, 11)
    d.rect(10, 10, 880, 262, "#f8fafc", "#9ca3af", 2, 14)
    d.text(30, 22, "Total body water ≈ 42 L  (course 70 kg reference adult)", 18, "start", bold=True)
    d.rect(30, 62, 540, 190, *BLUE, 3, 12)
    d.text(300, 82, "Intracellular fluid (ICF)", 18, bold=True)
    d.text(300, 108, "28 L", 30, bold=True)
    d.text(300, 160, "Na⁺ 15   ·   Cl⁻ 10   ·   K⁺ 140  mEq/L", 17)
    d.rect(650, 62, 230, 190, *GREEN, 3, 12)
    d.text(765, 82, "Extracellular fluid (ECF)", 18, bold=True)
    d.text(765, 108, "14 L", 30, bold=True)
    d.text(765, 160, "Na⁺ 140   ·   Cl⁻ 100\nK⁺ 4  mEq/L", 17)
    d.arrow([(574, 157), (646, 157)], sw=3, both=True)
    d.text(610, 128, "H₂O", 15, bold=True)
    d.box(10, 292, 430, 112, "Both spaces equilibrate near\n290 mOsm/kg water\n\nTBW, ECF volume, and EABV answer\ndifferent questions", *YEL, size=16)
    d.box(460, 292, 430, 112, "Isotonic infusion: expands ECF, no net shift\nHypertonic infusion: cells shrink\nHypotonic infusion: cells swell", *GREY, size=16)
    save(d, "Renal - Body Water Compartments")

# ======================= E2: proximal tubule cell =======================
def e2():
    d = D(980, 650, 22)
    d.rect(10, 40, 230, 470, "#f0f9ff", "#f0f9ff", 1, 0)
    d.rect(690, 40, 280, 470, "#f5f3ff", "#f5f3ff", 1, 0)
    d.rect(250, 40, 430, 470, "#fefce8", "#a16207", 3, 14)
    d.text(125, 50, "TUBULAR LUMEN\n(filtrate)", 14, bold=True, color="#0369a1")
    d.text(465, 50, "PROXIMAL TUBULE CELL", 15, bold=True, color="#92400e")
    d.text(830, 50, "INTERSTITIUM /\nPERITUBULAR BLOOD", 14, bold=True, color="#6d28d9")
    def tr(x, y, label, w=70, h=40):
        d.box(x - w/2, y - h/2, w, h, label, "#ffffff", "#6366f1", size=12.5, bold=True, r=8, sw=3)
    # row 1: glucose
    tr(250, 150, "SGLT1/2"); tr(680, 150, "GLUT1/2")
    d.arrow([(80, 150), (213, 150)]); d.text(146, 122, "Na⁺ + glucose", 13, bold=True)
    d.arrow([(287, 150), (643, 150)]); d.arrow([(717, 150), (850, 150)]); d.text(785, 122, "glucose", 13, bold=True)
    # row 2: NHE3 and Na/K-ATPase
    tr(250, 245, "NHE3")
    d.arrow([(80, 233), (213, 233)]); d.text(146, 206, "Na⁺", 13, bold=True)
    d.arrow([(213, 258), (80, 258)]); d.text(146, 264, "H⁺", 13, bold=True)
    d.arrow([(287, 233), (400, 233)]); d.arrow([(400, 258), (287, 258)])
    tr(680, 245, "Na⁺/K⁺-\nATPase", w=84, h=52)
    d.arrow([(500, 233), (638, 233)]); d.arrow([(722, 233), (850, 233)]); d.text(786, 206, "3 Na⁺", 13, bold=True)
    d.arrow([(850, 262), (722, 262)]); d.arrow([(638, 262), (500, 262)]); d.text(786, 268, "2 K⁺", 13, bold=True)
    # row 3: bicarbonate reclamation
    d.box(28, 330, 192, 62, "Luminal CA 4/14\nH⁺ + HCO₃⁻ → CO₂ + H₂O", "#ffffff", "#6b7280", size=12.5, r=8)
    d.arrow([(220, 361), (352, 361)]); d.text(290, 336, "CO₂", 13, bold=True)
    d.box(354, 330, 192, 62, "Cytosolic CA 2\nCO₂ + H₂O → H⁺ + HCO₃⁻", "#ffffff", "#6b7280", size=12.5, r=8)
    d.line([(400, 330), (372, 276)], color="#6b7280", sw=2, dash=True, head=True)
    tr(680, 361, "NBC\nNa⁺/3HCO₃⁻", w=96, h=52)
    d.arrow([(546, 361), (631, 361)]); d.text(588, 336, "HCO₃⁻", 13, bold=True)
    d.arrow([(729, 361), (850, 361)]); d.text(790, 334, "Na⁺ + 3HCO₃⁻", 12.5, bold=True)
    # row 4: aquaporin
    tr(250, 440, "AQP1"); tr(680, 440, "AQP1")
    d.arrow([(80, 440), (213, 440)]); d.text(146, 412, "H₂O", 13, bold=True)
    d.arrow([(287, 440), (643, 440)]); d.arrow([(717, 440), (850, 440)]); d.text(785, 412, "H₂O", 13, bold=True)
    d.text(465, 472, "Basolateral Na⁺/K⁺-ATPase keeps cell Na⁺ low\nand drives much apical secondary transport", 12.5, color="#92400e")
    # paracellular
    d.rect(10, 530, 960, 106, "#f8fafc", "#9ca3af", 2, 10, dash=True)
    d.text(30, 540, "Paracellular route (past the tight junctions)", 14.5, "start", bold=True)
    d.arrow([(40, 590), (940, 590)], color="#6b7280", sw=3, dash=True)
    d.text(30, 604, "Water follows Na⁺ (~25% paracellular)   ·   ~80% of Cl⁻ uptake, mainly later (the other ~20% is formate/oxalate-linked transcellular)   ·   ~65% of filtered K⁺ by solvent drag", 12.5, "start")
    save(d, "Renal - Proximal Tubule Cell Transport")

# ======================= nephron geometry (E3 / E4) =======================
SEG = dict(gl="#fde68a", pct="#bfdbfe", dl="#ddd6fe", tal="#a7f3d0", dct="#fde68a", cd="#fecaca")
def nephron_base(d):
    d.rect(10, 10, 1080, 325, "#f0f9ff", "#f0f9ff", 1, 0)
    d.rect(10, 335, 1080, 295, "#f5f3ff", "#f5f3ff", 1, 0)
    d.text(1080, 14, "CORTEX", 14, "end", "#0369a1", True)
    d.text(20, 342, "MEDULLA", 14, "start", "#6d28d9", True)
    st = "#374151"
    d.ellipse(300, 95, 45, 45, SEG["gl"], st, 2)
    d.text(300, 87, "Glom", 13, bold=True)
    d.rect(270, 140, 60, 195, SEG["pct"], st, 2, 22)
    d.text(300, 228, "PCT", 15, bold=True)
    d.rect(290, 335, 20, 175, SEG["dl"], st, 2, 6)
    d.rect(290, 490, 200, 30, SEG["dl"], st, 2, 12)
    d.rect(470, 200, 20, 320, SEG["tal"], st, 2, 6)
    d.rect(470, 160, 215, 40, SEG["dct"], st, 2, 18)
    d.text(578, 170, "DCT", 15, bold=True)
    d.rect(675, 160, 40, 440, SEG["cd"], st, 2, 14)
    d.text(695, 380, "C\nD", 15, bold=True)
    for pts in ([(300,262),(300,300)], [(300,380),(300,430)], [(480,440),(480,380)], [(500,180),(540,180)], [(695,470),(695,520)]):
        d.arrow(pts, color="#374151", sw=2)

def e3():
    d = D(1100, 640, 33)
    nephron_base(d)
    d.callout(20, 22, 235, "Glomerulus", ["Filtration: ~20% of delivered plasma", "~180 L/day filtrate (teaching model)"])
    d.line([(255, 95), (260, 95)], sw=2)
    d.callout(20, 148, 240, "Proximal tubule (PCT)", ["~65% of filtered Na⁺ and water", "AQP1 + ~25% paracellular water", "~65% of filtered K⁺ (paracellular)", "~80% of filtered HCO₃⁻ conserved", "Glucose: SGLT1/2 in, GLUT1/2 out"], "#ffffff", "#2563eb")
    d.line([(260, 235), (270, 235)], sw=2)
    d.callout(20, 372, 240, "Descending thin limb", ["Constitutive AQP1: water leaves", "into the increasingly osmotic", "medulla; tubular fluid concentrates"], "#ffffff", "#7c3aed")
    d.line([(260, 420), (290, 420)], sw=2)
    d.callout(500, 232, 168, "Thick ascending limb", ["Water-impermeable", "NKCC: Na⁺/K⁺/2Cl⁻ uptake", "dilutes fluid, adds salt", "to interstitium", "K⁺ recycling → lumen-", "positive: paracellular", "Ca²⁺/Mg²⁺ uptake", "~25% of filtered K⁺"], "#ffffff", "#059669", size=12, tsize=13)
    d.line([(490, 300), (500, 300)], sw=2)
    h = d.callout(410, 18, 268, "Distal convoluted tubule", ["Early (type 1): NCC", "Late (type 2): NCC + ENaC"], "#ffffff", "#ca8a04")
    d.line([(578, 18 + h), (578, 160)], sw=2)
    d.callout(740, 190, 340, "Collecting duct", ["Principal cells: ENaC, BK/ROMK,", "   ADH-responsive apical AQP2", "   (basolateral AQP3/4 constitutive)", "α-Intercalated: secrete H⁺,", "   reclaim K⁺/HCO₃⁻", "β-Intercalated: reverse acid–base", "   polarity", "ADH raises inner-medullary urea", "   transport (≈ half the gradient)"], "#ffffff", "#dc2626")
    d.line([(715, 300), (740, 300)], sw=2)
    d.box(30, 548, 625, 70, "Medullary gradient: NKCC salt uptake + urea → countercurrent multiplication\nU-shaped, slow-flow vasa recta preserve it (exchange); excessive flow washes it out", *YEL, size=13, r=8)
    save(d, "Renal - Nephron Segments and Transport")

def blocker(d, x, y):
    d.ellipse(x, y, 13, 13, "#dc2626", "#7f1d1d", 2)
    d.text(x, y - 11, "×", 22, color="#ffffff", bold=True)

def e4():
    d = D(1100, 640, 44)
    nephron_base(d)
    d.callout(20, 148, 240, "Proximal tubule", ["Acetazolamide: carbonic anhydrase", "inhibitor → less H⁺ recycling and", "NHE3-linked HCO₃⁻ recovery →", "bicarbonaturia, alkaline urine,", "hyperchloremic acidosis, K⁺ wasting"], "#ffffff", "#2563eb", size=12)
    d.line([(260, 235), (270, 235)], sw=2)
    d.callout(20, 372, 240, "Osmotic agent", ["IV mannitol: filtered, unreabsorbed;", "holds tubular water; osmotic diuresis", "strongest in water-permeable", "segments; watch volume depletion"], "#ffffff", "#7c3aed", size=12)
    d.line([(260, 420), (290, 420)], sw=2)
    d.callout(500, 232, 175, "Thick ascending limb", ["Loop agents block NKCC2:", "lose K⁺ recycling and", "lumen-positive Ca²⁺/Mg²⁺", "uptake; strong NaCl + Ca²⁺/", "Mg²⁺ loss; impaired dilution", "and concentration", "Ethacrynic acid: non-", "sulfonamide exception"], "#ffffff", "#059669", size=11.5, tsize=13)
    d.line([(490, 330), (500, 330)], sw=2)
    h = d.callout(410, 18, 268, "Distal convoluted tubule", ["Thiazides block NCC: lower urine", "Ca²⁺; impaired dilution, concentrating", "ability retained"], "#ffffff", "#ca8a04", size=12)
    d.line([(578, 18 + h), (578, 160)], sw=2)
    d.callout(740, 150, 340, "Collecting duct", ["Amiloride, triamterene: block apical", "   ENaC directly", "Spironolactone, eplerenone,", "   finerenone: oppose aldosterone", "   (mineralocorticoid-receptor) signaling", "Both spare K⁺/H⁺; hyperkalemia and", "acidosis possible; Liddle logic", "favors direct ENaC blockade"], "#ffffff", "#dc2626", size=12)
    d.line([(715, 300), (740, 300)], sw=2)
    d.box(740, 420, 340, 70, "Distal Na⁺ delivery ↑ after upstream block:\nflow-dependent K⁺ secretion and α-intercalated\nH⁺ secretion favor hypokalemic alkalosis", *YEL, size=12, r=8)
    for (x, y) in [(300, 195), (480, 265), (640, 180), (695, 270)]:
        blocker(d, x, y)
    d.box(30, 548, 625, 70, "Red × marks the primary site of each class\nCombination (loop + thiazide) can overcome resistance while compounding K⁺ loss", *GREY, size=13, r=8)
    save(d, "Renal - Diuretic Sites of Action")

# ======================= E5: bladder neural control =======================
def e5():
    d = D(960, 580, 55)
    BL="#2563eb"; RD="#dc2626"; GR="#16a34a"; PU="#7c3aed"
    d.box(20, 10, 270, 62, "Pons: micturition (voiding) center\nand storage center", "#ede9fe", "#7c3aed", size=14, r=10)
    d.arrow([(105, 72), (105, 124)], both=True, color="#6b7280")
    d.text(112, 90, "brain ↔ sacral cord", 12, "start", "#4b5563")
    d.rect(60, 126, 90, 420, "#f3f4f6", "#6b7280", 2, 16)
    d.text(105, 134, "Spinal cord", 13, bold=True)
    d.rect(62, 170, 86, 80, "#dbeafe", BL, 2, 8); d.text(105, 197, "T10–L2", 16, bold=True)
    d.rect(62, 385, 86, 150, "#fee2e2", RD, 2, 8); d.text(105, 445, "S2–S4", 16, bold=True)
    # bladder
    d.ellipse(730, 345, 140, 130, "#e0f2fe", "#0284c7", 3)
    d.text(730, 322, "Detrusor", 17, bold=True); d.text(730, 346, "storage vs voiding", 12.5, color="#075985")
    d.rect(700, 470, 60, 24, "#bfdbfe", "#2563eb", 2, 6)
    d.text(830, 468, "internal outlet", 12.5, "start")
    d.rect(715, 494, 30, 36, "#f3f4f6", "#6b7280", 2, 4)
    d.rect(693, 528, 74, 26, "#fecaca", "#dc2626", 2, 6)
    d.text(780, 531, "external sphincter", 12.5, "start")
    # hypogastric (storage)
    d.arrow([(148, 210), (470, 210), (470, 290), (605, 290)], color=BL)
    d.text(160, 150, "Hypogastric (sympathetic, T10–L2): storage\nβ₃ relaxes detrusor · α₁ acts at the outlet", 13, "start", BL, True)
    d.arrow([(148, 408), (600, 408)], color=RD)
    d.text(160, 372, "Pelvic parasympathetic S2–S4, M₃:\ndetrusor contraction (voiding)", 13, "start", RD, True)
    d.arrow([(626, 448), (148, 448)], color=GR, dash=True)
    d.text(160, 456, "Pelvic afferents: stretch to sacral cord and brain", 13, "start", GR, True)
    d.arrow([(148, 505), (520, 505), (520, 541), (690, 541)], color=PU)
    d.text(160, 514, "Pudendal somatic S2–S4, N₁: external sphincter\ncontracts (storage); inhibited during voiding", 13, "start", PU, True)
    save(d, "Renal - Bladder Neural Control")

for f in (e1, e2, e3, e4, e5): f()
print("built", os.listdir(OUT))
