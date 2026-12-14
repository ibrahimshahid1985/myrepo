import sys, math
sys.path.insert(0, "/root/.claude/plugins/synced/d49873cb-3d2b-4e66-92a9-6820c75c9133_dd89f7b5-c3b6-4c1d-9eb3-da3becfe00d1/gamify/skills/gamify/scripts")
from svgkit import *
from svgkit import wrap, defs
from algo import *

def svg_open(w, h):
    return f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' style='max-width:100%;height:auto;display:block;margin:0 auto' font-family=\"{FONT}\">" + defs()

def capbox(x, y, w, s, num=None, n=48, size=12.2):
    ls = wrap(s, n); hh = 12 + len(ls) * size * 1.22
    out = rect(x, y, w, hh, CREAM, "#e0c98a", 8, 1)
    tx = x + 10
    if num is not None:
        out += badge(x + 15, y + hh / 2, num); tx = x + 30
    out += text(tx, y + 16, "\n".join(ls), size, INK, "start", 400, lh=1.22)
    return out, hh

def frames_svg(w, h, frames, title=None):
    """frames: list of (shapes, caption). Frame 0 visible at once, frame i appears on press i, painted over
    the previous one (white background), so a trace plays like an animation. Captions are numbered."""
    out = [svg_open(w, h)]
    for i, (shapes, cap) in enumerate(frames):
        g = rect(0, 0, w, h, "#ffffff", None, 0, 0)
        if title: g += text(w / 2, 16, title, 12.5, NAVY, "middle", 700)
        g += shapes
        if cap:
            c, hh = capbox(8, h - 8 - (len(wrap(cap, 50)) * 12.2 * 1.22 + 12), w - 16, cap, i if len(frames) > 1 else None, 50)
            g += c
        out.append(g if i == 0 else f"<g data-s='{i}'>{g}</g>")
    out.append("</svg>")
    return "".join(out)

# ---------------- trees
def layout(t, x0, y0, w, dy=38):
    pos = {}; order = []
    def ino(n, d):
        if n is None: return
        ino(n.l, d + 1); order.append((n, d)); ino(n.r, d + 1)
    ino(t, 0)
    k = len(order); step = w / max(k, 1)
    for i, (n, d) in enumerate(order): pos[n.k] = (x0 + step * (i + 0.5), y0 + d * dy)
    return pos

def draw_tree(t, x0, y0, w, dy=38, r=11, hl=None, labels=None, ring=None, newk=None, size=11):
    """hl: {key: 'red'|'green'|'gold'|'blue'|'grey'}; labels: {key: small text under/right}"""
    hl = hl or {}; labels = labels or {}
    pos = layout(t, x0, y0, w, dy); out = ""
    def edges(n):
        nonlocal out
        if n is None: return
        for c in (n.l, n.r):
            if c is not None:
                (x1, y1), (x2, y2) = pos[n.k], pos[c.k]
                col = RED if (hl.get(n.k) == 'red' and hl.get(c.k) == 'red') else NAVY
                out += line(x1, y1, x2, y2, col, 1.6)
            edges(c)
    edges(t)
    fills = {'red': (PINK, RED), 'green': (OK2, OK), 'gold': ("#fff1b8", "#c08a00"), 'blue': (BLUE2, BLUE), 'grey': (GREY2, GREY)}
    def nodes(n):
        nonlocal out
        if n is None: return
        x, y = pos[n.k]; f, s = fills.get(hl.get(n.k), ("#ffffff", NAVY))
        out += node(x, y, r, str(n.k), f, s, INK, size)
        if ring == n.k: out += circle(x, y, r + 4, "none", RED, 2)
        if n.k in labels: out += text(x + r + 3, y - r + 2, labels[n.k], 9.5, RED2 if hl.get(n.k) == 'red' else MUT, "start", 700)
        nodes(n.l); nodes(n.r)
    nodes(t)
    return out

def heights_bf(t, mode="h"):
    lab = {}
    def go(n):
        if n is None: return
        if mode == "h": lab[n.k] = f"h{n.h}"
        else:
            bf = H(n.l) - H(n.r); lab[n.k] = ("+" if bf > 0 else "") + str(bf)
        go(n.l); go(n.r)
    go(t); return lab

def unbalanced(t):
    bad = []
    def go(n):
        if n is None: return
        if abs(H(n.l) - H(n.r)) > 1: bad.append(n.k)
        go(n.l); go(n.r)
    go(t); return bad

def tri(x, y, w, h, label, fill=SKY, stroke=NAVY):
    return path(f"M{x} {y} L{x-w/2} {y+h} L{x+w/2} {y+h} Z", stroke, fill, 1.6) + text(x, y + h - 6, label, 11, INK, "middle", 700)

# ---------------- graphs
NODEF = {'u': ("#ffffff", NAVY), 'q': (OK2, OK), 'c': ("#fff1b8", "#c08a00"), 'f': (GREY2, GREY), 'r': (PINK, RED), 'b': (BLUE2, BLUE)}
def draw_graph(pos, edges, state=None, ring=None, directed=False, weights=None, ecol=None, r=12, size=11, wpos=None):
    state = state or {}; ecol = ecol or {}; out = ""
    for i, e in enumerate(edges):
        a, b = e[0], e[1]
        (x1, y1), (x2, y2) = pos[a], pos[b]
        col = ecol.get((a, b)) or ecol.get((b, a)) or GREY
        wdt = 3 if (ecol.get((a, b)) or ecol.get((b, a))) else 1.8
        if directed:
            dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
            out += arrow(round(x1 + ux * r, 1), round(y1 + uy * r, 1), round(x2 - ux * (r + 2), 1), round(y2 - uy * (r + 2), 1), col if col != GREY else NAVY, wdt)
        else:
            out += line(x1, y1, x2, y2, col, wdt)
        if weights is not None:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            if wpos and (a, b) in wpos: mx, my = wpos[(a, b)]
            out += rect(mx - 9, my - 8, 18, 15, "#ffffff", None, 4, 0) + text(mx, my + 4, str(e[2]), 11, RED2, "middle", 700)
    for v, (x, y) in pos.items():
        f, s = NODEF[state.get(v, 'u')]
        out += node(x, y, r, str(v), f, s, INK, size)
        if ring == v: out += circle(x, y, r + 4, "none", INK, 2.4)
    return out

def table(x, y, cols, rows, cw=None, rh=17, size=10.5, hl_cols=None, head_w=None):
    """rows: list of (header, [cells]); cols: list of column headers"""
    hw = head_w or 48; cw = cw or 28; out = ""; hl_cols = hl_cols or set()
    out += rect(x, y, hw, rh, NAVY, None, 2, 0) + text(x + hw / 2, y + rh - 5, "vertex", size - 1, "#fff", "middle", 700)
    for j, c in enumerate(cols):
        out += rect(x + hw + j * cw, y, cw, rh, NAVY, "#ffffff", 0, 0.6) + text(x + hw + j * cw + cw / 2, y + rh - 5, str(c), size, "#fff", "middle", 700)
    for i, (h, cells_) in enumerate(rows):
        yy = y + (i + 1) * rh
        out += rect(x, yy, hw, rh, SKY, GREY2, 0, 0.8) + text(x + hw / 2, yy + rh - 5, h, size - 1, NAVY, "middle", 700)
        for j, c in enumerate(cells_):
            f = "#fff1b8" if j in hl_cols else "#ffffff"
            out += rect(x + hw + j * cw, yy, cw, rh, f, GREY2, 0, 0.8) + text(x + hw + j * cw + cw / 2, yy + rh - 5, str(c), size, INK, "middle", 600)
    return out

def queue_row(x, y, items, label, w=24, fill=OK2, stroke=OK):
    out = text(x, y - 5, label, 10.5, NAVY, "start", 700)
    if not items: return out + text(x, y + 14, "{ empty }", 11, MUT, "start", 600)
    for i, it in enumerate(items):
        out += rect(x + i * (w + 3), y, w, 20, fill, stroke, 4, 1.4) + text(x + i * (w + 3) + w / 2, y + 14, str(it), 11, INK, "middle", 700)
    return out

def legend(x, y, items):
    out = ""; cx = x
    for st, lab in items:
        f, s = NODEF[st]
        out += circle(cx + 6, y, 6, f, s, 1.4) + text(cx + 15, y + 3.5, lab, 9.5, MUT, "start", 600)
        cx += 15 + len(lab) * 5.6 + 12
    return out
