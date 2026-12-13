"""Hand-drawn style doodles that draw themselves, then move gently."""
import math, random
SAF, TER, BUR, INK, CRM = "#F2A93B", "#E2603B", "#9E3B2C", "#1E1A17", "#F6EEE3"
SOFT = "#F7C98B"
FILTERS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="crayon" x="-10%" y="-10%" width="120%" height="120%">
<feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="7" result="w"/>
<feDisplacementMap in="SourceGraphic" in2="w" scale="2.2" result="d"/>
<feTurbulence type="fractalNoise" baseFrequency="1.2" numOctaves="1" seed="2" result="g"/>
<feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -0.7 1.25" result="m"/>
<feComposite in="d" in2="m" operator="in"/></filter></defs></svg>'''

def _smooth(pts):
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(1, len(pts) - 1):
        x0, y0 = pts[i]; x1, y1 = pts[i + 1]
        d += f" Q{x0:.1f} {y0:.1f} {(x0+x1)/2:.1f} {(y0+y1)/2:.1f}"
    return d + f" L{pts[-1][0]:.1f} {pts[-1][1]:.1f}"

class D:
    def __init__(self, seed):
        self.r = random.Random(seed); self.out = []; self.i = 0; self.stack = []
    def j(self, a): return self.r.uniform(-a, a)
    def _emit(self, d, col, w, op, extra=""):
        self.out.append(f'<path d="{d}" pathLength="1" style="--i:{self.i}" fill="none" stroke="{col}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"{extra}/>')
        self.i += 1
    def line(self, pts, col=INK, w=4.4, passes=2, jit=1.2, step=5, op=.95):
        dense = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(1, int(math.hypot(x1-x0, y1-y0) / step))
            dense += [(x0 + (x1-x0)*k/n, y0 + (y1-y0)*k/n) for k in range(n)]
        dense.append(pts[-1])
        # pressure: a real hand presses harder in the middle of a stroke
        for p in range(passes):
            q = [(x + self.j(jit), y + self.j(jit)) for x, y in dense]
            self._emit(_smooth(q), col, w * (1 if p == 0 else .55), op if p == 0 else round(op*.5, 2))
    def curve(self, f, t0, t1, n, **k):
        self.line([f(t0 + (t1-t0)*i/n) for i in range(n + 1)], step=99, **k)
    def blob(self, cx, cy, rx, ry, col=INK, w=4.2, turns=1.1, wob=.07, **k):
        a0 = self.r.uniform(0, 6.28); n = int(36 * turns)
        pts = [(cx + rx*(1+self.j(wob))*math.cos(a0 + 2*math.pi*t/36), cy + ry*(1+self.j(wob))*math.sin(a0 + 2*math.pi*t/36)) for t in range(n + 1)]
        self.line(pts, col, w, step=99, **k)
    def fill(self, cx, cy, rx, ry, col, gap=3.2, op=.75, w=3.4):
        """colouring-in: back-and-forth strokes clipped to an ellipse"""
        pts = []; ys = [cy - ry + gap*i for i in range(int(2*ry/gap) + 1)]
        for k, y in enumerate(ys):
            h = max(0.0, 1 - ((y - cy)/ry)**2) ** .5 * rx * .92
            a, b = (cx - h + self.j(1.5), y + self.j(1)), (cx + h + self.j(1.5), y + 1.6 + self.j(1))
            pts += [a, b] if k % 2 == 0 else [b, a]
        self._emit("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts), col, w, op)
    def group(self, cls): self.out.append(f'<g class="{cls}">')
    def end(self): self.out.append('</g>')
    def svg(self, w, h, motion, label):
        return (f'<svg class="doodle {motion}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><g filter="url(#crayon)">'
                + "".join(self.out) + "</g></svg>")

def protein(ink=INK):
    d = D(5)
    d.group("bob")
    # alpha helix: loops with the front half of each loop shaded
    f = lambda t: (16 + t*2.1 + 10*math.cos(t*.62), 62 + 24*math.sin(t*.62))
    for k in range(5):
        a = (k*2*math.pi + math.pi*.5) / .62
        x, y = f(a); d.fill(x - 1, y - 12, 5.5, 11, SOFT, gap=2.6, op=.9, w=2.6)
    d.curve(f, 0, 50, 140, col=TER, w=4.6, jit=.7)
    # loop to a beta strand drawn as a fat hand-made arrow
    d.line([f(50), (130, 70), (140, 92), (128, 104)], ink, 3.6, jit=1)
    d.line([(124, 104), (82, 102), (82, 96), (64, 106), (82, 116), (82, 110), (124, 112), (124, 104)], ink, 3.8, jit=.8, step=4)
    d.fill(103, 107, 19, 3.4, SAF, gap=2, op=.9, w=3)
    d.end()
    for x, y in [(150, 26), (24, 104)]:
        d.line([(x - 5, y), (x + 5, y)], SAF, 3, passes=1); d.line([(x, y - 5), (x, y + 5)], SAF, 3, passes=1)
    return d.svg(170, 124, "float", "hand-drawn protein: a helix and a strand")

def dna(ink=INK):
    d = D(11)
    d.group("twist")
    A = lambda t: (14 + t, 62 + 32*math.sin(t/21))
    B = lambda t: (14 + t, 62 - 32*math.sin(t/21))
    for k, t in enumerate(range(6, 140, 9)):
        (x, ya), (_, yb) = A(t), B(t)
        if abs(ya - yb) < 8: continue
        m = (ya + yb) / 2
        d.line([(x, ya), (x, m)], SAF if k % 2 else TER, 3.6, passes=1, jit=.6)
        d.line([(x, m), (x, yb)], BUR if k % 2 else SOFT, 3.6, passes=1, jit=.6)
    d.curve(A, 0, 142, 60, col=TER, w=5.2, jit=.7)
    d.curve(B, 0, 142, 60, col=ink, w=4.6, jit=.7)
    d.end()
    return d.svg(170, 124, "sway", "hand-drawn DNA double helix")

def laptop(ink=INK):
    d = D(9)
    d.fill(78, 46, 34, 22, "#FBE3C0", gap=3.4, op=.9, w=3)
    d.line([(38, 16), (118, 14), (120, 76), (36, 78), (38, 16)], ink, 4.2)
    d.line([(22, 82), (134, 80), (148, 102), (8, 104), (22, 82)], ink, 4.2)
    for x in range(30, 130, 12): d.line([(x, 92), (x + 4, 92)], ink, 2.6, passes=1, jit=.4)
    d.group("loop")
    d.line([(46, 64), (58, 50), (70, 56), (84, 30), (96, 42), (110, 28)], TER, 4, passes=1, jit=.6)
    d.end()
    # a small istikan of tea, steaming
    d.line([(150, 70), (164, 70), (161, 86), (164, 102), (150, 102), (153, 86), (150, 70)], ink, 3, jit=.6, step=3)
    d.fill(157, 95, 5, 6, BUR, gap=2, op=.9, w=2.6)
    d.group("steam")
    d.line([(154, 64), (151, 56), (156, 48), (153, 40)], SAF, 2.6, passes=1, jit=.5)
    d.line([(161, 64), (158, 56), (163, 48), (160, 40)], SAF, 2.6, passes=1, jit=.5)
    d.end()
    return d.svg(172, 112, "", "hand-drawn laptop with a rising graph and a glass of tea")

def matrix(ink=CRM):
    d = D(3)
    d.line([(30, 10), (14, 10), (14, 114), (30, 114)], ink, 5)
    d.line([(152, 10), (168, 10), (168, 114), (152, 114)], ink, 5)
    heat = [[0, 1, 2, 1], [1, 3, 1, 0], [2, 1, 3, 2], [0, 2, 1, 3]]
    pal = [None, BUR, TER, SAF]
    for r in range(4):
        for c in range(4):
            x, y = 44 + c*28, 24 + r*25
            if heat[r][c]: d.fill(x, y, 10, 8, pal[heat[r][c]], gap=2.6, op=.95, w=3)
            else: d.blob(x, y, 3, 3, ink, 2.4, passes=1, wob=.1, jit=.3)
    d.group("peek")
    d.blob(130, 84, 16, 16, ink, 3.6, jit=.6); d.line([(142, 96), (156, 112)], ink, 5, jit=.6)
    d.end()
    return d.svg(182, 124, "", "hand-drawn heat-map matrix with a magnifying glass")

def cell(ink=CRM):
    d = D(21)
    d.blob(86, 62, 66, 50, ink, 4.4, jit=.8); d.blob(86, 62, 60, 44, ink, 2.2, passes=1, wob=.05, jit=.5, op=.6)
    d.fill(84, 60, 18, 16, BUR, gap=2.6, op=.95); d.blob(84, 60, 20, 18, ink, 3, passes=1)
    d.group("drift")
    for cx, cy, rot in [(44, 44, 20), (128, 84, -25)]:
        d.blob(cx, cy, 13, 7, TER, 3.4, passes=1, wob=.04)
        d.line([(cx - 9, cy), (cx - 5, cy - 4), (cx - 1, cy + 3), (cx + 3, cy - 4), (cx + 8, cy)], SAF, 2.4, passes=1, jit=.4)
    for x, y in [(50, 86), (118, 36), (66, 100), (110, 102), (130, 58)]:
        d.fill(x, y, 3, 3, SAF, gap=1.6, op=1, w=2.4)
    d.end()
    return d.svg(172, 124, "", "hand-drawn cell with a nucleus and mitochondria")

def kidsun(ink=INK):
    d = D(4)
    d.fill(80, 62, 22, 22, SAF, gap=2.8, op=.95); d.blob(80, 62, 24, 24, TER, 4.4)
    d.group("rays")
    for k in range(12):
        a = k*2*math.pi/12 + .15
        r0, r1 = 33, 48 if k % 2 else 44
        mid = (r0 + r1)/2
        d.line([(80 + r0*math.cos(a), 62 + r0*math.sin(a)), (80 + mid*math.cos(a + .06), 62 + mid*math.sin(a + .06)), (80 + r1*math.cos(a), 62 + r1*math.sin(a))], TER, 3.8, passes=1, jit=.8)
    d.end()
    return d.svg(160, 124, "", "hand-drawn sun")

def arrow(ink=INK):
    d = D(8)
    d.line([(8, 40), (34, 14), (72, 8), (114, 26)], ink, 3.4, jit=1.4)
    d.line([(100, 14), (116, 27), (98, 36)], ink, 3.4, jit=.8)
    return d.svg(130, 48, "arrow", "")
