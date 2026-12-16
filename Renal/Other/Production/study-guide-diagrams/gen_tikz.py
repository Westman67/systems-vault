import math, os
out = '/tmp/renal_build/tikz'
def w(name, body): open(f'{out}/{name}.tex','w').write(body)

# ---------- T1: filterability vs size and charge ----------
w('t1_filterability', r'''\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth, x=1cm, y=1cm]
\draw[->, thick] (0,0) -- (7.4,0) node[below left] {Molecular size (effective radius)};
\draw[->, thick] (0,0) -- (0,4.4) node[above, align=center] {Relative filterability};
\node[left] at (0,3.6) {1};
\node[left] at (0,0) {0};
\draw[dashed, gray] (0,3.6) -- (7,3.6);
\draw[very thick, blue!70!black]  (0.2,3.55) .. controls (4.2,3.5) and (5.6,2.6) .. (7.0,0.9);
\draw[very thick, black!70]       (0.2,3.5)  .. controls (3.4,3.4) and (4.6,1.9) .. (6.2,0.25);
\draw[very thick, red!70!black]    (0.2,3.4)  .. controls (2.2,3.1) and (3.2,1.5) .. (4.6,0.2);
\node[blue!70!black, anchor=west] at (7.0,0.9) {Cationic};
\node[black!70, anchor=west, yshift=-2pt] at (6.2,0.4) {Neutral};
\node[red!70!black, anchor=east] at (3.0,1.2) {Anionic};
\end{tikzpicture}
\end{document}
''')

# ---------- T2: net filtration pressure ----------
s=0.05
w('t2_netpressure', r'''\usetikzlibrary{arrows.meta,calc}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth]
% scale 0.05 cm per mmHg
\def\s{0.05}
% outward column
\filldraw[fill=blue!15, draw=blue!70!black, thick] (0,0) rectangle (1.6,{60*\s});
\node[blue!70!black, align=center] at (0.8,{30*\s}) {$P_{gc}$\\60};
% opposing column
\filldraw[fill=orange!20, draw=orange!80!black, thick] (3.0,0) rectangle (4.6,{18*\s});
\filldraw[fill=red!15, draw=red!70!black, thick] (3.0,{18*\s}) rectangle (4.6,{50*\s});
\node[orange!60!black] at (3.8,{9*\s}) {$P_{T}$ 18};
\node[red!70!black] at (3.8,{34*\s}) {$\pi_{gc}$ 32};
% net column
\filldraw[fill=green!20, draw=green!50!black, thick] (6.0,0) rectangle (7.6,{10*\s});
\node[green!40!black, right] at (7.7,{5*\s}) {Net 10 mmHg};
\draw[dashed, gray] (1.6,{60*\s}) -- (6.0,{60*\s});
\draw[dashed, gray] (4.6,{50*\s}) -- (6.0,{50*\s});
\draw[<->, thick] (5.3,{50*\s}) -- (5.3,{60*\s});
\node[above=2pt, align=center] at (0.8,{60*\s}) {Outward};
\node[below=3pt] at (0.8,0) {Filtration};
\node[below=3pt, align=center] at (3.8,0) {Opposition\\(18 + 32 = 50)};
\node[below=3pt] at (6.8,0) {Net outward};
\draw[thick] (-0.3,0) -- (8,0);
\end{tikzpicture}
\end{document}
''')

# ---------- T3: autoregulation ----------
w('t3_autoregulation', r'''\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth]
% x: 1 cm = 40 mmHg ; plateau 80-180 mmHg
\draw[->, thick] (0,0) -- (7.4,0);
\node[below, yshift=-0.45cm] at (3.7,0) {Mean arterial pressure (mmHg)};
\draw[->, thick] (0,0) -- (0,4.2) node[above, align=center] {RPF and GFR};
\fill[blue!8] (2,0) rectangle (4.5,4.0);
\draw[dashed, gray] (2,0) -- (2,4.0);
\draw[dashed, gray] (4.5,0) -- (4.5,4.0);
\draw[very thick, blue!70!black] (0,0) -- (2,2.2) -- (4.5,2.7) -- (6.6,3.9);
\node[below] at (2,0) {80};
\node[below] at (4.5,0) {180};
\node[align=center, blue!50!black] at (3.25,3.5) {approximate plateau\\(not perfectly flat)};
\node[align=left, anchor=west, font=\footnotesize] at (0.15,3.0) {relaxation\\buffers\\lower pressure};
\node[align=right, anchor=east, font=\footnotesize] at (7.3,1.3) {myogenic\\contraction buffers\\higher pressure};
\end{tikzpicture}
\end{document}
''')

# ---------- T4: glucose titration ----------
def bez(p0,p1,p2,p3,n=24):
    pts=[]
    for i in range(n+1):
        t=i/n
        x=(1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t**2*p2[0]+t**3*p3[0]
        y=(1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t**2*p2[1]+t**3*p3[1]
        pts.append((x,y))
    return pts
k=0.893
xs=2.2
reab=bez((xs,k*xs),(3.0,k*3.0),(4.3,3.75),(5.4,3.75))
reab += [(6.2,3.75)]
def filt(x): return k*x
# excretion = filtered - reabsorbed on same x grid
def reab_at(x):
    if x<=xs: return filt(x)
    # find on polyline
    for (x0,y0),(x1,y1) in zip(reab,reab[1:]):
        if x0<=x<=x1:
            return y0+(y1-y0)*(x-x0)/(x1-x0) if x1>x0 else y0
    return 3.75
exc=[(x/20, max(0,filt(x/20)-reab_at(x/20))) for x in range(int(xs*20),int(6.2*20)+1,2)]
fmt=lambda pts:' '.join(f'({x:.2f},{y:.2f})' for x,y in pts)
w('t4_glucose', r'''\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth]
\draw[->, thick] (0,0) -- (7.0,0) node[below left] {Plasma glucose};
\draw[->, thick] (0,0) -- (0,5.3) node[above] {Rate (mg/min)};
\fill[orange!15] (2.52,0) rectangle (2.8,5.0);
\node[font=\footnotesize, align=center, orange!60!black, above] at (2.66,5.0) {threshold\\180--200 mg/dL};
\draw[dashed, gray] (0,3.75) -- (6.4,3.75);
\node[anchor=east] at (0,3.75) {$T_m$ 375};
\draw[thick, black!60] (0,0) -- (6.1,5.45);
\draw[very thick, blue!70!black] plot[smooth] coordinates {(0,0) ''' + fmt([(xs,k*xs)]) + ' ' + fmt(reab[1:]) + r'''};
\draw[very thick, red!70!black] plot[smooth] coordinates {''' + fmt(exc) + r'''};
\node[black!60, anchor=west, font=\footnotesize] at (6.1,5.45) {Filtered load};
\node[blue!70!black, anchor=west, font=\footnotesize] at (6.25,3.75) {};
\node[blue!70!black, anchor=south west, font=\footnotesize] at (4.1,3.8) {Reabsorption};
\node[red!70!black, anchor=west, font=\footnotesize] at (6.1,1.8) {Excretion};
\draw[->, thin] (4.5,2.75) -- (3.95,3.3);
\node[anchor=west, font=\footnotesize] at (4.45,2.55) {splay};
\end{tikzpicture}
\end{document}
''')

# ---------- T5: TF/P inulin ----------
w('t5_tfp', r'''\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth]
\draw[->, thick] (0,0.4) -- (6.4,0.4) node[below left] {Proximal tubule: early $\rightarrow$ late};
\draw[->, thick] (0,0.4) -- (0,5.6) node[above] {TF/P};
\foreach \y/\l in {1/1,2/2,3/3,4/4,5/5} { \draw (0.08,{0.4+\y}) -- (-0.08,{0.4+\y}); \node[left] at (0,{0.4+\y}) {\l}; }
\draw[dashed, gray] (0,1.4) -- (5.8,1.4);
\draw[very thick, black!70] (0,1.4) .. controls (2.5,1.9) and (4.3,2.7) .. (5.8,3.4);
\draw[very thick, blue!70!black] (0,1.4) .. controls (2.5,1.55) and (4.3,1.9) .. (5.8,2.4);
\draw[very thick, red!70!black] (0,1.4) .. controls (2.5,2.6) and (4.3,4.2) .. (5.8,5.4);
\node[anchor=west, black!70] at (5.85,3.4) {Inulin (1$\rightarrow$3)};
\node[anchor=west, blue!70!black] at (5.85,2.4) {X reabsorbed (1$\rightarrow$2)};
\node[anchor=west, red!70!black] at (5.85,5.2) {X secreted (1$\rightarrow$5)};
\end{tikzpicture}
\end{document}
''')

# ---------- T6: anion gap ----------
sc=0.03
w('t6_aniongap', r'''\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth]
\def\s{0.03}
\filldraw[fill=blue!15, draw=blue!70!black, thick] (0,0) rectangle (2.2,{141*\s});
\node at (1.1,{70*\s}) {Na$^{+}$ 141};
\filldraw[fill=green!20, draw=green!50!black, thick] (4,0) rectangle (6.2,{102*\s});
\filldraw[fill=yellow!30, draw=orange!80!black, thick] (4,{102*\s}) rectangle (6.2,{116*\s});
\filldraw[fill=white, draw=red!70!black, thick, dashed] (4,{116*\s}) rectangle (6.2,{141*\s});
\node at (5.1,{51*\s}) {Cl$^{-}$ 102};
\node[font=\footnotesize] at (5.1,{109*\s}) {HCO$_3^{-}$ 14};
\node[red!70!black] at (5.1,{128.5*\s}) {AG 25};
\node[above=2pt] at (1.1,{141*\s}) {Cations};
\node[above=2pt] at (5.1,{141*\s}) {Anions};
\node[below=3pt, align=center, font=\footnotesize] at (3.1,0) {mEq/L, worked case};
\end{tikzpicture}
\end{document}
''')

# ---------- T7: bladder volume landmarks ----------
w('t7_bladder', r'''\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth, x=0.0085cm]
% x scale: 0.0085 cm per mL  -> 1000 mL = 8.5 cm
\draw[->, thick] (0,0) -- (1060,0);
\node[below, yshift=-0.4cm] at (530,0) {Bladder volume (mL)};
\foreach \v in {0,200,400,600,800,1000} { \draw (\v,0.08) -- (\v,-0.08); \node[below, font=\footnotesize] at (\v,-0.08) {\v}; }
\fill[green!25] (150,0.35) rectangle (200,0.85);
\node[anchor=west, font=\footnotesize] at (215,0.6) {first sensation 150--200};
\draw[thick, green!50!black] (175,0.85) -- (175,0.85);
\fill[orange!30] (400,1.05) rectangle (600,1.55);
\node[anchor=west, font=\footnotesize] at (615,1.3) {strong urge 400--600};
\fill[red!25] (800,1.75) rectangle (1000,2.25);
\node[anchor=east, font=\footnotesize, align=right] at (785,2.0) {extreme fullness:\\sphincter override 800--1000};
\draw[->, thick, blue!70!black] (200,2.75) -- (200,0.9);
\node[anchor=west, font=\footnotesize, blue!70!black] at (215,2.8) {$\approx$200: brief reflex detrusor contraction};
\end{tikzpicture}
\end{document}
''')

# ---------- T8: urine volume vs osmolality ----------
pts=[(u,800/u) for u in range(80,1201,20)]
sx=6.4/1300; sy=4.4/11
cs=' '.join(f'({u*sx:.3f},{v*sy:.3f})' for u,v in pts)
w('t8_urinevolume', r'''\usetikzlibrary{arrows.meta}
\begin{document}
\begin{tikzpicture}[font=\small, >=Stealth]
\draw[->, thick] (0,0) -- (7.0,0);
\node[below, yshift=-0.4cm] at (3.5,0) {Urine osmolality (mOsm/kg)};
\draw[->, thick] (0,0) -- (0,4.9) node[above] {Urine volume (L/day)};
\draw[very thick, blue!70!black] plot[smooth] coordinates {''' + cs + r'''};
\foreach \u/\v in {80/10, 400/2, 1200/0.67} {
  \fill[red!70!black] ({\u*''' + f'{sx:.5f}' + r'''},{\v*''' + f'{sy:.5f}' + r'''}) circle (2.5pt);
}
\node[anchor=west] at (0.55,4.0) {80 mOsm/kg $\rightarrow$ 10 L};
\node[anchor=west] at (2.3,1.2) {400 $\rightarrow$ 2 L};
\node[anchor=south] at (5.9,0.55) {1200 $\rightarrow$ 0.67 L};
\foreach \u in {0,400,800,1200} { \draw ({\u*''' + f'{sx:.5f}' + r'''},0.07) -- ({\u*''' + f'{sx:.5f}' + r'''},-0.07); \node[below, font=\footnotesize] at ({\u*''' + f'{sx:.5f}' + r'''},-0.07) {\u}; }
\end{tikzpicture}
\end{document}
''')
print(os.listdir(out))
