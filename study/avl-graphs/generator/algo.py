# Algorithms used to compute every example (so no number is typed by hand).
from collections import deque
import heapq

class N:
    def __init__(s, k): s.k, s.l, s.r, s.h = k, None, None, 0
def H(t): return -1 if t is None else t.h
def upd(t): t.h = max(H(t.l), H(t.r)) + 1
def rot_right(k2):  # SingleRotateWithLeft (LL)
    k1 = k2.l; k2.l = k1.r; k1.r = k2; upd(k2); upd(k1); return k1
def rot_left(k1):   # SingleRotateWithRight (RR)
    k2 = k1.r; k1.r = k2.l; k2.l = k1; upd(k1); upd(k2); return k2

def avl_insert(t, x, log):
    if t is None: return N(x)
    if x < t.k:
        t.l = avl_insert(t.l, x, log)
        if H(t.l) - H(t.r) == 2:
            if x < t.l.k: log.append(("LL", t.k)); t = rot_right(t)
            else:
                log.append(("LR", t.k)); t.l = rot_left(t.l); t = rot_right(t)
    elif x > t.k:
        t.r = avl_insert(t.r, x, log)
        if H(t.r) - H(t.l) == 2:
            if x > t.r.k: log.append(("RR", t.k)); t = rot_left(t)
            else:
                log.append(("RL", t.k)); t.r = rot_right(t.r); t = rot_left(t)
    upd(t); return t

def bst_insert(t, x):
    if t is None: return N(x)
    if x < t.k: t.l = bst_insert(t.l, x)
    else: t.r = bst_insert(t.r, x)
    upd(t); return t

def copy(t):
    if t is None: return None
    c = N(t.k); c.l, c.r, c.h = copy(t.l), copy(t.r), t.h; return c

def show(t):
    if t is None: return "."
    if t.l is None and t.r is None: return str(t.k)
    return f"{t.k}[{show(t.l)},{show(t.r)}]"

def avl_run(keys, t=None):
    """returns list of (key, log, tree_copy) after each insert"""
    out = []
    for k in keys:
        log = []; t = avl_insert(t, k, log); out.append((k, log, copy(t)))
    return out, t

def bst_run(keys):
    t = None
    for k in keys: t = bst_insert(t, k)
    return t

def build(spec):
    """build tree from nested tuples (k, left, right) or int"""
    if spec is None: return None
    if isinstance(spec, int): n = N(spec); return n
    k, l, r = spec; n = N(k); n.l, n.r = build(l), build(r); upd(n); return n

def fix_heights(t):
    if t is None: return -1
    t.h = max(fix_heights(t.l), fix_heights(t.r)) + 1; return t.h

def min_nodes(h):
    a = {-1: 0, 0: 1}
    for i in range(1, h + 1): a[i] = a[i-1] + a[i-2] + 1
    return a[h]

def bfs(adj, s):
    vis = {v: False for v in adj}; pred = {v: None for v in adj}; dist = {v: None for v in adj}
    q = deque([s]); vis[s] = True; dist[s] = 0; frames = [(None, list(q), dict(vis), dict(pred), [])]
    order = [s]
    while q:
        v = q.popleft(); new = []
        for w in adj[v]:
            if not vis[w]:
                vis[w] = True; pred[w] = v; dist[w] = dist[v] + 1; q.append(w); new.append(w); order.append(w)
        frames.append((v, list(q), dict(vis), dict(pred), new))
    return order, dist, pred, frames

def dfs(adj, s):
    vis = {v: False for v in adj}; pred = {v: None for v in adj}; order = []; frames = []; stack = []
    def r(v):
        vis[v] = True; order.append(v); stack.append(v)
        frames.append((v, list(stack), dict(vis), dict(pred)))
        for w in adj[v]:
            if not vis[w]:
                pred[w] = v; r(w)
        stack.pop()
    r(s); return order, pred, frames

def kahn(adj):
    indeg = {v: 0 for v in adj}
    for v in adj:
        for w in adj[v]: indeg[w] += 1
    start = dict(indeg)
    q = deque([v for v in adj if indeg[v] == 0]); out = []; rows = []
    while q:
        v = q.popleft(); out.append(v); ch = []
        for w in adj[v]:
            indeg[w] -= 1; ch.append((w, indeg[w]))
            if indeg[w] == 0: q.append(w)
        rows.append((v, ch, list(q)))
    return start, out, rows

def dijkstra(adj, s):
    INF = float('inf'); d = {v: INF for v in adj}; pred = {v: None for v in adj}; d[s] = 0; done = set(); rows = [(None, dict(d))]
    while len(done) < len(adj):
        u = min((v for v in adj if v not in done), key=lambda v: (d[v], list(adj).index(v)))
        if d[u] == INF: break
        done.add(u)
        for w, c in adj[u]:
            if w not in done and d[u] + c < d[w]: d[w] = d[u] + c; pred[w] = u
        rows.append((u, dict(d)))
    return d, pred, rows

def undirected(edges, verts, weighted=False):
    adj = {v: [] for v in verts}
    for e in edges:
        a, b = e[0], e[1]
        if weighted: adj[a].append((b, e[2])); adj[b].append((a, e[2]))
        else: adj[a].append(b); adj[b].append(a)
    for v in adj: adj[v].sort(key=lambda x: (x[0] if weighted else x) if not isinstance(x, tuple) else str(x[0]))
    return adj
