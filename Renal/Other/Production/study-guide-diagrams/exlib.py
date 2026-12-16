"""Tiny diagram DSL -> (a) Excalidraw JSON (.excalidraw.md) and (b) matching SVG."""
import json, random, math, html

FONT = "Helvetica, Arial, sans-serif"
INK = "#111827"; ARW = "#374151"

class D:
    def __init__(s, W, H, seed=1):
        s.W, s.H = W, H; s.el = []; s.n = 0; random.seed(seed)
    def _id(s):
        s.n += 1; return f"e{s.n:03d}"
    # ---- primitives ----
    def rect(s, x, y, w, h, fill="#ffffff", stroke="#374151", sw=2, r=10, dash=False, group=None):
        s.el.append(dict(k="rect", x=x, y=y, w=w, h=h, fill=fill, stroke=stroke, sw=sw, r=r, dash=dash, g=group))
    def ellipse(s, cx, cy, rx, ry, fill="#ffffff", stroke="#374151", sw=2, group=None):
        s.el.append(dict(k="ell", cx=cx, cy=cy, rx=rx, ry=ry, fill=fill, stroke=stroke, sw=sw, g=group))
    def text(s, x, y, t, size=16, anchor="middle", color=INK, bold=False, group=None):
        """(x,y) = anchor x, TOP of first line."""
        s.el.append(dict(k="txt", x=x, y=y, t=t, size=size, anchor=anchor, color=color, bold=bold, g=group))
    def line(s, pts, color=ARW, sw=3, dash=False, head=False, tail=False):
        s.el.append(dict(k="line", pts=pts, color=color, sw=sw, dash=dash, head=head, tail=tail))
    def arrow(s, pts, color=ARW, sw=3, dash=False, both=False):
        s.line(pts, color, sw, dash, head=True, tail=both)
    def box(s, x, y, w, h, label, fill="#eaf2ff", stroke="#6366f1", size=15, bold=False, r=10, sw=2, color=INK, dash=False):
        g = s._id()
        s.rect(x, y, w, h, fill, stroke, sw, r, dash, group=g)
        n = len(label.split("\n")); th = n * size * 1.25
        s.text(x + w / 2, y + (h - th) / 2, label, size, "middle", color, bold, group=g)
    def callout(s, x, y, w, title, lines, fill="#ffffff", stroke="#6b7280", size=12.5, tcolor=INK, pad=9, dash=False, tsize=None):
        tsize = tsize or size + 1.5
        h = pad * 2 + tsize * 1.25 + len(lines) * size * 1.3 + 3
        g = s._id()
        s.rect(x, y, w, h, fill, stroke, 2, 8, dash, group=g)
        s.text(x + pad, y + pad, title, tsize, "start", tcolor, True, group=g)
        s.text(x + pad, y + pad + tsize * 1.25 + 3, "\n".join(lines), size, "start", INK, False, group=g)
        return h
    # ---- SVG ----
    def _head(s, p0, p1, color, sw):
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); L = 5 + 2.2 * sw; a = 0.45
        pa = (p1[0] - L * math.cos(ang - a), p1[1] - L * math.sin(ang - a))
        pb = (p1[0] - L * math.cos(ang + a), p1[1] - L * math.sin(ang + a))
        return [pa, p1, pb]
    def svg(s):
        o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.W} {s.H}" width="{s.W}" height="{s.H}" font-family="{FONT}">',
             f'<rect width="{s.W}" height="{s.H}" fill="#ffffff"/>']
        for e in s.el:
            k = e["k"]
            if k == "rect":
                d = ' stroke-dasharray="7 5"' if e["dash"] else ""
                o.append(f'<rect x="{e["x"]}" y="{e["y"]}" width="{e["w"]}" height="{e["h"]}" rx="{e["r"]}" fill="{e["fill"]}" stroke="{e["stroke"]}" stroke-width="{e["sw"]}"{d}/>')
            elif k == "ell":
                o.append(f'<ellipse cx="{e["cx"]}" cy="{e["cy"]}" rx="{e["rx"]}" ry="{e["ry"]}" fill="{e["fill"]}" stroke="{e["stroke"]}" stroke-width="{e["sw"]}"/>')
            elif k == "txt":
                lines = e["t"].split("\n"); sz = e["size"]; fw = ' font-weight="700"' if e["bold"] else ""
                anc = {"middle": "middle", "start": "start", "end": "end"}[e["anchor"]]
                o.append(f'<text x="{e["x"]}" y="{e["y"]}" font-size="{sz}" fill="{e["color"]}" text-anchor="{anc}"{fw}>')
                for i, ln in enumerate(lines):
                    dy = sz * 1.0 if i == 0 else sz * 1.25
                    o.append(f'<tspan x="{e["x"]}" dy="{dy}">{html.escape(ln) if ln else "&#160;"}</tspan>')
                o.append('</text>')
            elif k == "line":
                pts = e["pts"]; d = ' stroke-dasharray="8 6"' if e["dash"] else ""
                pl = " ".join(f"{x},{y}" for x, y in pts)
                o.append(f'<polyline points="{pl}" fill="none" stroke="{e["color"]}" stroke-width="{e["sw"]}" stroke-linejoin="round" stroke-linecap="round"{d}/>')
                if e["head"]:
                    h = s._head(pts[-2], pts[-1], e["color"], e["sw"])
                    o.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in h)}" fill="{e["color"]}" stroke="{e["color"]}" stroke-width="1" stroke-linejoin="round"/>')
                if e["tail"]:
                    h = s._head(pts[1], pts[0], e["color"], e["sw"])
                    o.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in h)}" fill="{e["color"]}" stroke="{e["color"]}" stroke-width="1" stroke-linejoin="round"/>')
        o.append('</svg>')
        return "\n".join(o)
    # ---- Excalidraw ----
    def excal(s):
        out = []; gid_map = {}
        def base(t, x, y, w, h, g, stroke, bg, sw, dash=False, rough=0, rd=None):
            return dict(id=f"x{len(out)+1:04d}", type=t, x=x, y=y, width=w, height=h, angle=0, strokeColor=stroke,
                backgroundColor=bg, fillStyle="solid", strokeWidth=max(1, round(sw/1.5)), strokeStyle="dashed" if dash else "solid",
                roughness=0, opacity=100, groupIds=[g] if g else [], frameId=None, roundness=rd, seed=random.randint(1, 2**31-1),
                version=1, versionNonce=random.randint(1, 2**31-1), isDeleted=False, boundElements=None, updated=1, link=None, locked=False)
        for e in s.el:
            k = e["k"]
            if k == "rect":
                b = base("rectangle", e["x"], e["y"], e["w"], e["h"], e["g"], e["stroke"], e["fill"], e["sw"], e["dash"], rd={"type": 3} if e["r"] > 0 else None)
                out.append(b)
            elif k == "ell":
                out.append(base("ellipse", e["cx"] - e["rx"], e["cy"] - e["ry"], 2 * e["rx"], 2 * e["ry"], e["g"], e["stroke"], e["fill"], e["sw"], rd={"type": 2}))
            elif k == "txt":
                lines = e["t"].split("\n"); sz = e["size"]
                w = max(len(l) for l in lines) * sz * (0.58 if e["bold"] else 0.54); h = len(lines) * sz * 1.25
                x0 = e["x"] - (w / 2 if e["anchor"] == "middle" else (w if e["anchor"] == "end" else 0))
                b = base("text", x0, e["y"], w, h, e["g"], e["color"], "transparent", 1)
                b.update(text=e["t"], fontSize=sz, fontFamily=2, textAlign={"middle": "center", "start": "left", "end": "right"}[e["anchor"]],
                         verticalAlign="top", containerId=None, originalText=e["t"], autoResize=True, lineHeight=1.25, roundness=None)
                out.append(b)
            elif k == "line":
                pts = e["pts"]; x0, y0 = pts[0]
                rel = [[px - x0, py - y0] for px, py in pts]
                xs = [p[0] for p in rel]; ys = [p[1] for p in rel]
                b = base("arrow" if (e["head"] or e["tail"]) else "line", x0, y0, max(xs) - min(xs), max(ys) - min(ys), None, e["color"], "transparent", e["sw"], e["dash"], rd={"type": 2} if False else None)
                b.update(points=rel, lastCommittedPoint=None, startBinding=None, endBinding=None,
                         startArrowhead="arrow" if e["tail"] else None, endArrowhead="arrow" if e["head"] else None, elbowed=False)
                out.append(b)
        return dict(type="excalidraw", version=2, source="https://excalidraw.com", elements=out,
                    appState=dict(gridSize=None, viewBackgroundColor="#ffffff"), files={})
    def excal_md(s):
        data = s.excal()
        texts = [e["text"] for e in data["elements"] if e["type"] == "text"]
        tx = "\n".join(f"{t.replace(chr(10), ' ')} ^{e['id']}" for t, e in zip(texts, [e for e in data["elements"] if e["type"] == "text"]))
        return ("---\nexcalidraw-plugin: parsed\ntags: [excalidraw]\n---\n"
                "==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== "
                "You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. "
                "For more info check in plugin settings under 'Saving'\n\n\n# Excalidraw Data\n\n## Text Elements\n"
                f"{tx}\n\n%%\n## Drawing\n```json\n{json.dumps(data, ensure_ascii=False)}\n```\n%%")
