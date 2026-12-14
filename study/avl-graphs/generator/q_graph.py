from draw import *

# 10-vertex graph from the lecture (layout copied from the slides)
P10 = {0: (101, 97), 8: (191, 127), 2: (52, 180), 9: (250, 174), 1: (173, 210), 7: (239, 240), 3: (124, 252), 6: (311, 275), 4: (65, 295), 5: (173, 312)}
def scale(P, sx, sy, ox, oy):
    return {k: (round(ox + (x - min(p[0] for p in P.values())) * sx, 1), round(oy + (y - min(p[1] for p in P.values())) * sy, 1)) for k, (x, y) in P.items()}
G10 = scale(P10, 1.0, 0.8, 40, 34)
E10 = [(0, 8), (1, 2), (1, 3), (1, 7), (1, 9), (2, 4), (2, 8), (3, 4), (3, 5), (5, 6), (6, 7), (8, 9)]
ADJ10 = {v: [] for v in range(10)}
for a, b in E10: ADJ10[a].append(b); ADJ10[b].append(a)
for v in ADJ10: ADJ10[v].sort()

# graph from slide 4
P6 = {'a': (180, 40), 'b': (100, 85), 'c': (260, 85), 'd': (180, 110), 'e': (100, 160), 'f': (260, 160)}
E6 = [('a', 'b'), ('a', 'c'), ('b', 'd'), ('c', 'd'), ('b', 'e'), ('c', 'f'), ('e', 'f')]

fig_def = Fig(360, 180, "G = (V, E) from slide 4")
fig_def.add(0, draw_graph(P6, E6, state={v: 'u' for v in P6}))
fig_def.add(1, draw_graph(P6, [], state={v: 'b' for v in P6}), text(30, 60, "V: 6 dots", 11, BLUE, "start", 700))
fig_def.cap(1, "V, the vertices: a, b, c, d, e, f. So n = |V| = 6.")
fig_def.add(2, draw_graph(P6, E6, state={v: 'b' for v in P6}, ecol={e: RED for e in E6}), text(30, 140, "E: 7 lines", 11, RED2, "start", 700))
fig_def.cap(2, "E, the edges: each one is a pair of vertices, like {a, b}. There are 7, so m = |E| = 7.")
fig_def = fig_def.render()

fig_terms = Fig(360, 180, "Graph words, on the same graph")
fig_terms.add(0, draw_graph(P6, E6))
fig_terms.add(1, draw_graph(P6, E6, state={'a': 'q', 'b': 'q'}, ecol={('a', 'b'): OK}))
fig_terms.cap(1, "a and b are **adjacent** (neighbours): an edge joins them. The edge {a,b} is **incident** on a and on b.")
fig_terms.add(2, draw_graph(P6, E6, state={'b': 'c'}, ecol={('a', 'b'): "#c08a00", ('b', 'd'): "#c08a00", ('b', 'e'): "#c08a00"}), text(60, 88, "deg 3", 10.5, "#c08a00", "middle", 700))
fig_terms.cap(2, "The **degree** of b is 3: three edges touch it.")
fig_terms.add(3, draw_graph(P6, E6, state={'a': 'b', 'b': 'b', 'd': 'b', 'c': 'b'}, ecol={('a', 'b'): BLUE, ('b', 'd'): BLUE, ('d', 'c'): BLUE, ('c', 'a'): BLUE}))
fig_terms.cap(3, "a, b, d is a **path**. a, b, d, c, a returns to its start: a **cycle**.")
fig_terms = fig_terms.render().replace("**", "")

def mini_kinds():
    p = {0: (0, 0), 1: (60, 0), 2: (30, 50)}
    def off(p, dx, dy): return {k: (x + dx, y + dy) for k, (x, y) in p.items()}
    out = draw_graph(off(p, 25, 45), [(0, 1), (1, 2), (0, 2)])
    out += draw_graph(off(p, 145, 45), [(0, 1), (1, 2), (2, 0)], directed=True)
    out += draw_graph(off(p, 265, 45), [(0, 1, 4), (1, 2, 2), (0, 2, 7)], weights=True)
    out += text(55, 125, "undirected", 11, NAVY, "middle", 700) + text(175, 125, "directed", 11, NAVY, "middle", 700) + text(295, 125, "weighted", 11, NAVY, "middle", 700)
    out += text(55, 140, "{u,v} = {v,u}", 10, MUT) + text(175, 140, "(u,v) ≠ (v,u)", 10, MUT) + text(295, 140, "edge has a cost", 10, MUT)
    return static(360, 150, out)
fig_kinds = mini_kinds()

deg6 = {'a': 2, 'b': 3, 'c': 3, 'd': 2, 'e': 2, 'f': 2}
fig_hand = Fig(360, 180, "Handshake rule: count the edge ends")
fig_hand.add(0, draw_graph(P6, E6))
fig_hand.add(1, draw_graph(P6, E6, state={v: 'c' for v in P6}), *[text(P6[v][0] + (22 if P6[v][0] > 180 else -22), P6[v][1] + 4, str(deg6[v]), 12, RED2, "middle", 700) for v in P6])
fig_hand.cap(1, "Write each degree: 2 + 3 + 3 + 2 + 2 + 2 = 14.")
fig_hand.add(2, text(330, 175, "14 = 2 × 7", 13, RED2, "end", 700))
fig_hand.cap(2, "There are 7 edges and 14 = 2 × 7. Each edge has two ends, so every edge is counted exactly twice.")
fig_hand = fig_hand.render()

# ---------- storage
V6 = list(P6)
A6 = [[1 if (a, b) in E6 or (b, a) in E6 else 0 for b in V6] for a in V6]
def matrix_fig():
    f = Fig(360, 200, "Adjacency matrix of the slide-4 graph")
    f.add(0, draw_graph({k: (x * 0.55 - 30, y * 0.75 + 10) for k, (x, y) in P6.items()}, E6, r=10, size=10))
    x0, y0, c = 175, 28, 24
    f.add(0, *[text(x0 + c * (j + 1) + c / 2, y0 + 15, V6[j], 11, NAVY, "middle", 700) for j in range(6)],
          *[text(x0 + c / 2, y0 + c * (i + 1) + 16, V6[i], 11, NAVY, "middle", 700) for i in range(6)])
    for i in range(6):
        st = 1 if i == 0 else (2 if i == 1 else 3)
        f.add(st, cells(x0 + c, y0 + c * (i + 1), 6, c, c, [str(v) for v in A6[i]], [OK2 if v else None for v in A6[i]]))
    f.cap(1, "Row a: put 1 in the columns of a's neighbours, b and c. Everything else is 0.")
    f.cap(2, "Row b: neighbours a, d, e. Note A[a][b] = A[b][a] = 1.")
    f.cap(3, "All rows. Undirected graph, so the matrix is a mirror image across its diagonal (symmetric). 14 ones = 2 × 7 edges.")
    return f.render()
fig_matrix = matrix_fig()

def adjlist_fig():
    f = Fig(360, 170, "Adjacency list of the same graph")
    f.add(0, draw_graph({k: (x * 0.55 - 30, y * 0.75 + 10) for k, (x, y) in P6.items()}, E6, r=10, size=10))
    nb = {v: sorted([b for a, b in E6 if a == v] + [a for a, b in E6 if b == v]) for v in V6}
    for i, v in enumerate(V6):
        y = 22 + i * 24
        st = 1 if i < 2 else 2
        f.add(st, cells(180, y, 1, 24, 20, [v], [SKY]), *[arrow(205 + j * 34, y + 10, 214 + j * 34, y + 10, NAVY, 1.4) + cells(216 + j * 34, y, 1, 22, 20, [w], [OK2]) for j, w in enumerate(nb[v])])
    f.cap(1, "Slot a holds the list b, c. Slot b holds a, d, e. Only real neighbours are stored.")
    f.cap(2, "All 6 lists: 14 entries in total, again 2 × 7. Space is n slots + 2m entries, written Θ(n + m).")
    return f.render()
fig_adjlist = adjlist_fig()

# ---------- BFS
COL10 = 'u'
def bfs_frames():
    order, dist, pred, frames = bfs(ADJ10, 2)
    shown = [0, 1, 2, 3, 4, 5, 6]  # indices into frames: start, deq2, deq1, deq4, deq8, deq3, deq7
    out = []
    done = set()
    seen_frames = frames
    for idx in range(len(frames)):
        cur, q, vis, pr, new = frames[idx]
        if cur is not None: done.add(cur)
        if idx not in shown and idx != len(frames) - 1: continue
        st = {}
        for v in range(10):
            if v in done: st[v] = 'f'
            elif v in q: st[v] = 'q'
        if cur is not None and idx != len(frames) - 1: st[cur] = 'c'
        ec = {(pr[v], v): OK for v in range(10) if pr[v] is not None}
        g = draw_graph(G10, E10, st, ring=2, ecol=ec)
        g += queue_row(30, 266, q, "Queue (front on the left)")
        g += table(30, 300, list(range(10)), [("visited", ["T" if vis[v] else "F" for v in range(10)]), ("pred", ["-" if pr[v] is None else pr[v] for v in range(10)])], cw=28, head_w=50)
        if cur is None: cap = "Start: mark the source 2 visited and put it in the queue."
        elif idx == len(frames) - 1: cap = "Dequeue 9, 0, 5, 6: no new neighbours. The queue is empty, so BFS is finished. Every vertex was found exactly once."
        elif new: cap = f"Dequeue {cur}. Its neighbours are {ADJ10[cur]}. Unvisited: {', '.join(map(str, new))}. Mark them, set pred = {cur}, enqueue."
        else: cap = f"Dequeue {cur}. Neighbours {ADJ10[cur]} are all visited already. Nothing new."
        out.append((g, cap))
    return out
fig_bfs = frames_svg(360, 420, bfs_frames(), "BFS from 2 (slides 15-21)")
fig_bfs = fig_bfs.replace("<svg ", "<svg ", 1)
legend_bfs = static(360, 22, legend(10, 11, [('u', 'unvisited'), ('q', 'in queue'), ('c', 'current'), ('f', 'finished')]))

o, d, p, _ = bfs(ADJ10, 2)
fig_levels = Fig(360, 250, "BFS spreads out in rings from 2")
fig_levels.add(0, draw_graph(G10, E10, {2: 'c'}, ring=2))
lv = {}
for v in range(10): lv.setdefault(d[v], []).append(v)
cols = {1: 'q', 2: 'b', 3: 'r'}
st = {2: 'c'}
for k in (1, 2, 3):
    for v in lv[k]: st[v] = cols[k]
    fig_levels.add(k, draw_graph(G10, E10, dict(st), ring=2))
    fig_levels.cap(k, f"Distance {k}: {', '.join(map(str, sorted(lv[k])))}" + (" (the neighbours of 2)." if k == 1 else (" (neighbours of the distance-1 ring, not seen before)." if k == 2 else ". Nothing is further away.")))
fig_levels = fig_levels.render()
BFS10 = (o, d, p)

# BFS tree + path
fig_bfstree = Fig(360, 250, "pred[ ] draws the BFS tree")
ec = {(p[v], v): OK for v in range(10) if p[v] is not None}
fig_bfstree.add(0, draw_graph(G10, E10, {v: 'f' for v in range(10)}, ring=2))
fig_bfstree.add(1, draw_graph(G10, E10, {v: 'f' for v in range(10)}, ring=2, ecol=ec))
fig_bfstree.cap(1, "Draw an edge from pred[v] to v for every v: the green edges form the BFS tree. 9 edges for 10 vertices.")
fig_bfstree.add(2, draw_graph(G10, E10, {v: ('r' if v in (6, 7, 1, 2) else 'f') for v in range(10)}, ring=2, ecol={**ec, (7, 6): RED, (1, 7): RED, (2, 1): RED}))
fig_bfstree.cap(2, "Path to 6: follow pred backwards 6 ← 7 ← 1 ← 2, then read it forwards: 2, 1, 7, 6. Three edges, the fewest possible.")
fig_bfstree = fig_bfstree.render()

PAF = {'A': (40, 85), 'B': (115, 40), 'D': (215, 40), 'C': (115, 130), 'E': (215, 130), 'F': (290, 85)}
EAF = [('A', 'B'), ('A', 'C'), ('B', 'D'), ('C', 'D'), ('C', 'E'), ('D', 'F'), ('E', 'F')]
ADJAF = {v: sorted([b for a, b in EAF if a == v] + [a for a, b in EAF if b == v]) for v in PAF}
fig_af = static(360, 170, draw_graph(PAF, EAF, ring='A'))
BFSAF = bfs(ADJAF, 'A'); DFSAF = dfs(ADJAF, 'A')

# ---------- DFS
def dfs_frames():
    order, pred, frames = dfs(ADJ10, 2)
    out = []; fin = set(); prev_stack = []
    for i, (v, stack, vis, pr) in enumerate(frames):
        popped = [x for x in prev_stack if x not in stack]
        fin |= set(popped)
        st = {}
        for u in range(10):
            if u in fin: st[u] = 'f'
            elif u in stack: st[u] = 'q'
        st[v] = 'c'
        ec = {(pr[u], u): OK for u in range(10) if pr[u] is not None}
        g = draw_graph(G10, E10, st, ring=2, ecol=ec)
        g += queue_row(30, 266, stack, "Call stack (bottom on the left)", fill="#fff1b8", stroke="#c08a00")
        g += table(30, 300, list(range(10)), [("visited", ["T" if vis[u] else "F" for u in range(10)]), ("pred", ["-" if pr[u] is None else pr[u] for u in range(10)])], cw=28, head_w=50)
        back = f"Returned from {', '.join(map(str, reversed(popped)))}; back at {pr[v]}. " if popped else ""
        cap = "Call RDFS(2): mark 2 visited, first frame on the stack." if i == 0 else back + f"First unvisited neighbour of {pr[v]} is {v}: pred[{v}] = {pr[v]}, call RDFS({v})."
        out.append((g, cap)); prev_stack = stack
    g = draw_graph(G10, E10, {u: 'f' for u in range(10)}, ring=2, ecol={(pred[u], u): OK for u in range(10) if pred[u] is not None})
    g += queue_row(30, 266, [], "Call stack (bottom on the left)")
    g += table(30, 300, list(range(10)), [("visited", ["T"] * 10), ("pred", ["-" if pred[u] is None else pred[u] for u in range(10)])], cw=28, head_w=50)
    out.append((g, "Every call returns (0, 8, 9, 1, 2). The stack is empty: DFS is finished."))
    return out
fig_dfs = frames_svg(360, 420, dfs_frames(), "DFS from 2 (slides 27-37)")
DFS10 = dfs(ADJ10, 2)

def two_trees():
    o, d, p = BFS10; _, pd, _ = DFS10
    sm = {k: (x * 0.5 - 5, y * 0.6 + 32) for k, (x, y) in G10.items()}
    sm2 = {k: (x + 180, y) for k, (x, y) in sm.items()}
    f = Fig(360, 205, "Same graph, two spanning trees")
    f.add(0, text(90, 36, "BFS tree from 2", 11, OK, "middle", 700), text(270, 36, "DFS tree from 2", 11, "#c08a00", "middle", 700))
    f.add(1, draw_graph(sm, E10, {v: 'f' for v in range(10)}, ring=2, ecol={(p[v], v): OK for v in range(10) if p[v] is not None}, r=9, size=9))
    f.cap(1, "BFS: short and wide. Height 3, and every tree path is a shortest path.")
    f.add(2, draw_graph(sm2, E10, {v: 'f' for v in range(10)}, ring=2, ecol={(pd[v], v): "#c08a00" for v in range(10) if pd[v] is not None}, r=9, size=9))
    f.cap(2, "DFS: long and deep. Its tree path 2, 1, 3, 5, 6, 7 reaches 7 in 5 edges, although 2, 1, 7 takes 2.")
    return f.render()
fig_twotrees = two_trees()

PC = {0: (30, 50), 1: (95, 40), 2: (60, 105), 3: (125, 135), 4: (180, 45), 5: (230, 85), 6: (190, 130), 7: (290, 45), 8: (305, 125)}
EC = [(0, 1), (0, 2), (1, 2), (2, 3), (4, 5), (5, 6), (7, 8)]
fig_comp = Fig(360, 160, "How many pieces? (slide 42)")
fig_comp.add(0, draw_graph(PC, EC))
fig_comp.add(1, draw_graph(PC, EC, {0: 'q', 1: 'q', 2: 'q', 3: 'q'}))
fig_comp.cap(1, "Loop over vertices. 0 is unvisited: DFS(0) reaches 0, 1, 2, 3. count = 1.")
fig_comp.add(2, draw_graph(PC, EC, {0: 'q', 1: 'q', 2: 'q', 3: 'q', 4: 'b', 5: 'b', 6: 'b'}))
fig_comp.cap(2, "1, 2, 3 are already visited, skip. 4 is new: DFS(4) reaches 4, 5, 6. count = 2.")
fig_comp.add(3, draw_graph(PC, EC, {0: 'q', 1: 'q', 2: 'q', 3: 'q', 4: 'b', 5: 'b', 6: 'b', 7: 'c', 8: 'c'}))
fig_comp.cap(3, "7 is new: DFS(7) reaches 7, 8. count = 3. Three connected components.")
fig_comp = fig_comp.render()

PT = {0: (180, 30), 1: (110, 80), 2: (250, 80), 3: (70, 130), 4: (150, 130), 5: (210, 130), 6: (290, 130)}
ET = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]
fig_tree = Fig(360, 150, "A tree is a graph too (slide 43)")
fig_tree.add(0, draw_graph(PT, ET))
fig_tree.add(1, draw_graph(PT, ET + [(4, 5)], ecol={(4, 5): RED}), text(180, 148, "one extra edge = a cycle 0,1,4,5,2,0", 10.5, RED2, "middle", 700))
fig_tree.cap(1, "7 vertices, 6 edges, connected, no cycle: a tree. Add any 7th edge and a cycle appears; remove any edge and it falls into two pieces.")
fig_tree = fig_tree.render()

# ---------- directed
PDg = {0: (40, 80), 1: (140, 30), 2: (140, 130), 3: (240, 80), 4: (320, 80)}
EDg = [(0, 1), (0, 2), (1, 3), (2, 1), (2, 3), (3, 4)]
fig_dir = static(360, 160, draw_graph(PDg, EDg, directed=True))
indeg = {v: sum(1 for a, b in EDg if b == v) for v in PDg}; outdeg = {v: sum(1 for a, b in EDg if a == v) for v in PDg}

PDAG = {'PF': (40, 110), 'OOP': (125, 50), 'DSA': (125, 165), 'DB': (225, 50), 'ALG': (225, 165), 'AI': (310, 110)}
EDAG = [('PF', 'OOP'), ('PF', 'DSA'), ('OOP', 'DSA'), ('OOP', 'DB'), ('DSA', 'DB'), ('DSA', 'ALG'), ('DB', 'AI'), ('ALG', 'AI')]
ADJDAG = {v: [b for a, b in EDAG if a == v] for v in PDAG}
start, topo, rows = kahn(ADJDAG)
def topo_frames():
    deg = dict(start); outd = []; fr = []
    g = draw_graph(PDAG, EDAG, {v: ('q' if deg[v] == 0 else 'u') for v in PDAG}, directed=True, r=17, size=9.5)
    g += "".join(text(PDAG[v][0], PDAG[v][1] + 30, f"in {deg[v]}", 10, RED2, "middle", 700) for v in PDAG)
    fr.append((g, "Indegrees at the start: PF 0, OOP 1, DSA 2, DB 2, ALG 1, AI 2. Only PF has 0, so Q = [PF]."))
    for v, ch, q in rows:
        outd.append(v)
        for w, nd in ch: deg[w] = nd
        st = {u: ('f' if u in outd else ('q' if u in q else 'u')) for u in PDAG}; st[v] = 'c'
        g = draw_graph(PDAG, [e for e in EDAG if e[0] not in outd], st, directed=True, r=17, size=9.5)
        g += "".join(text(PDAG[u][0], PDAG[u][1] + 30, f"in {deg[u]}", 10, RED2 if u not in outd else GREY, "middle", 700) for u in PDAG)
        g += text(20, 222, "output: " + ", ".join(outd), 11.5, NAVY, "start", 700)
        chs = ", ".join(f"{w} → {nd}" for w, nd in ch) or "no arcs leave it"
        fr.append((g, f"Dequeue {v}, output it, delete its arcs: {chs}. Queue now [{', '.join(q)}]."))
    return fr
fig_topo = frames_svg(360, 300, topo_frames(), "Kahn's topological sort (slide 47)")

# ---------- Dijkstra
PDJ = {'s': (35, 100), 'u': (125, 35), 'v': (270, 45), 'x': (125, 165), 'y': (270, 170)}
EDJ = [('s', 'u', 10), ('s', 'x', 5), ('x', 'u', 2), ('u', 'v', 1), ('x', 'v', 9), ('x', 'y', 2), ('y', 'v', 6)]
ADJDJ = {v: [] for v in PDJ}
for a, b, c in EDJ: ADJDJ[a].append((b, c)); ADJDJ[b].append((a, c))
DJ = dijkstra(ADJDJ, 's')
def dj_frames():
    d, pred, rows = DJ; fr = []; done = []
    INF = float('inf')
    for i, (u, dd) in enumerate(rows):
        if u: done.append(u)
        st = {v: ('f' if v in done else 'u') for v in PDJ}
        if u: st[u] = 'c'
        # pred edges so far (recompute): simulate
        g = draw_graph(PDJ, EDJ, st, ring='s', weights=True, wpos={('x', 'v'): (190, 115), ('x', 'u'): (115, 100)})
        g += table(30, 205, list(PDJ), [("d[ ]", ["∞" if dd[v] == INF else int(dd[v]) for v in PDJ])], cw=52, head_w=46)
        if not u: cap = "Start: d[s] = 0, every other d = ∞ (not reached yet)."
        else:
            cap = f"Smallest unfinished d is {u} ({int(dd[u])}). Finish it and relax its edges: " + {
                's': "u gets 0+10 = 10, x gets 0+5 = 5.",
                'x': "u improves 10 → 5+2 = 7, v gets 5+9 = 14, y gets 5+2 = 7.",
                'u': "v improves 14 → 7+1 = 8.",
                'y': "v via y would be 7+6 = 13, not better than 8. No change.",
                'v': "all done. Final d: s 0, x 5, u 7, y 7, v 8."}[u]
        fr.append((g, cap))
    return fr
fig_dj = frames_svg(360, 310, dj_frames(), "Dijkstra from s (slide 49)")
fig_djgraph = static(360, 195, draw_graph(PDJ, EDJ, ring='s', weights=True, wpos={('x', 'v'): (190, 115), ('x', 'u'): (115, 100)}))
