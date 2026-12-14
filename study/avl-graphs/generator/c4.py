from c3 import *

code_kahn = """compute indegree[v] for all v
Q = all vertices with indegree 0
while Q is not empty:
    v = dequeue(Q);  output v
    for each arc (v, w):
        indegree[w]--
        if indegree[w] == 0: enqueue(Q, w)

if output has fewer than n vertices:
    the graph has a cycle"""

code_dj = """Dijkstra(s):
  d[v] = INF for all v;  d[s] = 0
  repeat until all vertices are done:
    u = unfinished vertex with smallest d
    mark u finished
    for each edge (u, w, cost):
      if d[u] + cost < d[w]:
        d[w] = d[u] + cost;  pred[w] = u"""

PQ6 = {'A': (40, 40), 'B': (40, 130), 'C': (140, 85), 'D': (140, 165), 'E': (240, 120), 'F': (320, 120)}
EQ6 = [('A', 'C'), ('B', 'C'), ('B', 'D'), ('C', 'E'), ('D', 'E'), ('E', 'F')]
fig_q9 = static(360, 190, draw_graph(PQ6, EQ6, directed=True))

q9 = {
 "id": "q9", "title": "Which course comes first?", "world": "2-5", "minutes": 13, "source": "GR:44-47",
 "question": "Six courses, eight 'must finish first' rules. In what order can you take them, and how would you know if the rules were impossible?",
 "previously": "Quest 8 explored undirected graphs and found components. Now edges get a direction, and order starts to matter.",
 "needs": ["graph_kinds", "adj_list", "graph_terms"],
 "outcomes": ["Compute indegree and outdegree", "Explain what a DAG is and why schedules need one", "Run Kahn's topological sort and detect a cycle with it"],
 "next_hook": "Directed or not, every edge so far cost the same. Real roads have lengths. Next: the cheapest path when edges have weights.",
 "steps": [
  {"type": "predict", "prompt": "PF, OOP, DSA, DB, ALG, AI with arrows PF→OOP, PF→DSA, OOP→DSA, OOP→DB, DSA→DB, DSA→ALG, DB→AI, ALG→AI. Which course can you take first, and how do you spot it?",
   "answer": "**PF**: no arrow points into it, so nothing must come before it. 'Nothing points in' has a name, indegree 0, and it drives the whole algorithm."},
  {"type": "idea", "title": "Indegree and outdegree", "teaches": ["in_out_degree"], "needs": ["graph_kinds", "adj_list"], "viz": fig_dir, "source": "GR:44",
   "lines": ["In a directed graph an arc (u, v) goes from u to v.",
             "Each arc adds 1 to **outdeg(u)** (arrows leaving u) and 1 to **indeg(v)** (arrows arriving at v).",
             "So $\\sum \\text{indeg} = \\sum \\text{outdeg} = m$: each arc has one tail and one head.",
             "Here Adj[0] = {1, 2}, Adj[1] = {3}, Adj[2] = {1, 3}, Adj[3] = {4}, Adj[4] = { }. A directed list stores each arc once."]},
  {"type": "worked", "title": "Worked: fill the degree table (slide 44)", "needs": ["in_out_degree"], "source": "GR:44",
   "problem": "For the directed graph on the previous screen (Adj[0] = {1, 2}, Adj[1] = {3}, Adj[2] = {1, 3}, Adj[3] = {4}, Adj[4] = { }), find indeg and outdeg of every vertex.",
   "steps": [
     {"label": "outdeg", "work": "Length of each list: 0:2, 1:1, 2:2, 3:1, 4:0", "why": "Outdegree = number of arcs leaving, which is the list length."},
     {"label": "indeg", "work": "Count how often each vertex appears inside lists: 0:0, 1:2, 2:1, 3:2, 4:1", "why": "Vertex 1 appears in Adj[0] and Adj[2]."},
     {"label": "Check", "work": "2+1+2+1+0 = 6 = 0+2+1+2+1 = m", "why": "Both sums equal the number of arcs."}],
   "answer": "indeg 0,2,1,2,1 and outdeg 2,1,2,1,0. Scanning all lists once: $O(n + m)$."},
  {"type": "idea", "title": "DAGs: graphs you can schedule", "teaches": ["dag"], "needs": ["in_out_degree", "graph_terms"], "source": "GR:45",
   "viz": static(360, 205, draw_graph(PDAG, EDAG, directed=True, r=17, size=9.5)),
   "lines": ["An arc (i, j) means: task j cannot start until task i finishes.",
             "If the arrows ever form a **directed cycle** (A before B before C before A), no order works.",
             "So a schedule needs a **DAG**: a **d**irected **a**cyclic **g**raph.",
             "A **topological order** lists the vertices so that every arc points forward."]},
  {"type": "quiz", "ids": ["i1"]},
  {"type": "code", "title": "Kahn's algorithm (slide 46)", "teaches": ["topo_sort"], "needs": ["dag", "in_out_degree", "bfs"], "source": "GR:46", "code": code_kahn,
   "lines": ["A vertex with indegree 0 can start now. Output it, delete its arcs (lower its neighbours' indegrees), repeat.",
             "It is BFS-shaped: a queue of 'ready' vertices.",
             "Each vertex and arc is handled once: $O(n + m)$.",
             "Bonus: if some vertices never reach indegree 0, they sit on a cycle."]},
  {"type": "figure", "title": "Trace: the course graph", "needs": ["topo_sort"], "svg": fig_topo, "source": "GR:47",
   "caption": "Press to step. Green = in the queue (ready), orange = being output, grey = done.",
   "lines": ["Output: PF, OOP, DSA, DB, ALG, AI. All 6 vertices are output, so there is no cycle."]},
  {"type": "solve", "title": "Your turn: sort this DAG", "needs": ["topo_sort", "in_out_degree", "dag"],
   "problem": "Arcs A→C, B→C, B→D, C→E, D→E, E→F. Run Kahn's algorithm (when several are ready, take them in the queue's order; start the queue alphabetically). Give the output." + fig_q9,
   "hints": ["Indegrees: A 0, B 0, C 2, D 1, E 2, F 1. Start queue [A, B].", "Dequeue A: C drops to 1. Dequeue B: C to 0, D to 0.", "Then C, D, E, F in turn."],
   "steps": [{"label": "Start", "work": "Q = [A, B]"}, {"label": "A", "work": "C: 2 → 1. Q = [B]"}, {"label": "B", "work": "C → 0, D → 0. Q = [C, D]"},
             {"label": "C, D", "work": "C: E → 1. D: E → 0. Q = [E]"}, {"label": "E, F", "work": "E: F → 0. Then F."}],
   "answer": "**A, B, C, D, E, F**: all 6 output, no cycle."},
  {"type": "quiz", "ids": ["i2", "i3"]},
  {"type": "cards"}],
 "quiz": [
  Q("i1", "Why can a set of prerequisites containing a directed cycle never be scheduled?", "Every course on the cycle waits for another course on the cycle", ["Because the graph is not connected", "Because some course would have outdegree 0", "Because topological sort needs weights"], "On a cycle nobody can go first: each one needs its predecessor to finish. Outdegree 0 is normal (the last course).", ["dag"], "GR:45"),
  Q("i2", "Kahn's algorithm on a 7-vertex graph outputs only 4 vertices. What does that tell you?", "The graph has a directed cycle", ["The graph is disconnected", "The 3 missing vertices have indegree 0", "The algorithm made an error"], "Vertices on (or after) a cycle never reach indegree 0, so they never enter the queue (slide 46). Disconnected DAGs are sorted completely.", ["topo_sort", "dag"], "GR:46"),
  Q("i3", "In the course graph, why does DB not enter the queue right after OOP is output?", "Its indegree drops from 2 to 1; DSA still points to it", ["DB has outdegree 1", "DB was already visited", "OOP has no arc to DB"], "OOP→DB lowers DB to 1, but DSA→DB remains. DB becomes ready only after DSA (slide 47, step 3).", ["topo_sort", "in_out_degree"], "GR:47")],
 "cards": [
  {"front": "What does an arc add to indegree and outdegree?", "back": "+1 to outdeg of its tail, +1 to indeg of its head. Σ indeg = Σ outdeg = m.", "concepts": ["in_out_degree"]},
  {"front": "Kahn's algorithm in one line? Time?", "back": "Repeatedly output an indegree-0 vertex and delete its arcs. O(n + m); fewer than n output = cycle.", "concepts": ["topo_sort", "dag"]}],
 "recap": {"lines": ["Directed: indeg and outdeg; both sums equal m.", "Schedules need a DAG: no directed cycle.", "Kahn: queue of indegree-0 vertices, O(n + m).", "Fewer than n output → a cycle exists."], "teach": "Order your own morning routine as a DAG and run Kahn on it."}
}

PX = {'A': (40, 95), 'B': (175, 35), 'C': (175, 155), 'D': (300, 60), 'E': (300, 160)}
EX = [('A', 'B', 4), ('A', 'C', 1), ('C', 'B', 2), ('B', 'D', 1), ('C', 'D', 5), ('D', 'E', 3)]
fig_q10 = static(360, 190, draw_graph(PX, EX, weights=True, ring='A', wpos={('C', 'D'): (225, 120)}))

q10 = {
 "id": "q10", "title": "Cheapest route: Dijkstra", "world": "2-6", "minutes": 14, "source": "GR:48-51",
 "question": "s–u is one edge costing 10. s–x–u is two edges costing 5 + 2 = 7. BFS picks the first. How do you find the second?",
 "previously": "Quest 7's BFS finds the fewest edges. With weighted edges (Quest 5), fewest is not cheapest.",
 "needs": ["bfs", "bfs_tree", "graph_kinds"],
 "outcomes": ["Explain why BFS fails on weighted graphs", "Run Dijkstra's algorithm by hand, keeping d[ ] and pred[ ]", "State its running time and its rule that weights must be ≥ 0", "Pick the right tool among BFS, DFS, components, topological sort, Dijkstra"],
 "next_hook": "That is every tool in both lectures. The capstone mixes them all, without the worked examples beside you.",
 "steps": [
  {"type": "predict", "prompt": "In this graph, what is the cheapest cost from s to v?" + fig_djgraph,
   "answer": "**8**, via s → x → u → v (5 + 2 + 1). The direct-looking routes s → u → v (11) and s → x → v (14) cost more. Fewest edges is not cheapest."},
  {"type": "idea", "title": "Why BFS fails with weights", "teaches": ["weighted_path"], "needs": ["bfs_tree", "graph_kinds"], "source": "GR:48",
   "lines": ["BFS counts **edges**. With weights we want the smallest **sum of weights** along the path.",
             "Edge s–u is 1 hop but costs 10, while s–x–u costs 5 + 2 = 7.",
             "So we need a vertex order by **cost so far**, not by number of hops.",
             "We also need every weight to be ≥ 0 (slide 51), which is true for distances, prices and times."]},
  {"type": "code", "title": "Dijkstra's algorithm (slide 48)", "teaches": ["dijkstra"], "needs": ["weighted_path", "bfs_tree"], "source": "GR:48, GR:50", "code": code_dj,
   "lines": ["d[v] = cheapest cost found **so far** from s to v. ∞ means not reached yet.",
             "Each round, finish the unfinished vertex with the smallest d. Its d can never improve later, because every other route is already at least as expensive and weights are ≥ 0.",
             "Then **relax** its edges: if going through u is cheaper, update d[w] and pred[w].",
             "Slide 50 shows a C++ version on an adjacency matrix: `minimumDist` picks u, `Tset` marks finished vertices."]},
  {"type": "decode", "title": "Decode the relax step", "needs": ["dijkstra"],
   "tex": "\\text{if } \\cA{d[u]} + \\cB{c(u,w)} < \\cC{d[w]} \\text{ then } \\cC{d[w]} \\leftarrow \\cA{d[u]} + \\cB{c(u,w)}",
   "read": "If the cost to u plus the edge cost from u to w is less than the best known cost to w, replace it.",
   "parts": [
     {"sym": "$\\cA{d[u]}$", "name": "COST TO u", "plain": "Cheapest known cost from s to u. u was just finished, so this is final.", "effect": "Smaller d[u] makes every route through u more attractive."},
     {"sym": "$\\cB{c(u,w)}$", "name": "EDGE COST", "plain": "The weight of the edge from u to w: distance, price or time. Must be ≥ 0.", "effect": "A bigger weight makes the detour through u less likely to win."},
     {"sym": "$\\cC{d[w]}$", "name": "BEST SO FAR AT w", "plain": "The cheapest cost to w found so far; ∞ if w has not been reached.", "effect": "It only ever goes down. Each time it drops, pred[w] = u records the new route."}],
   "note": "Slide 49, step 2: finishing x (d = 5) relaxes x–u: 5 + 2 = 7 < 10, so d[u] becomes 7 and pred[u] = x."},
  {"type": "figure", "title": "Trace from s (slide 49)", "needs": ["dijkstra"], "svg": fig_dj, "source": "GR:49",
   "caption": "Press to step. Orange = the vertex being finished, grey = finished. The table is d[ ] after the step.",
   "lines": ["Result: s→x 5, s→x→u 7, s→x→y 7, s→x→u→v 8."]},
  {"type": "quiz", "ids": ["j1"]},
  {"type": "idea", "title": "Cost, and how it relates to BFS", "needs": ["dijkstra", "bfs_time"], "source": "GR:49, GR:51",
   "lines": ["With a **priority queue** (a heap) to find the smallest d: $O((n + m) \\log n)$.",
             "With a plain scan of all vertices each round (like slide 50's matrix code): $O(n^2)$.",
             "**BFS is Dijkstra with every weight = 1**: then 'smallest d' is just 'first in the queue'.",
             "Negative weights break it: a finished vertex could later get cheaper."],
   "trap": "Dijkstra needs weights ≥ 0. A single negative edge can make its answer wrong."},
  {"type": "solve", "title": "Your turn: Dijkstra from A", "needs": ["dijkstra", "weighted_path"],
   "problem": "Undirected edges: A–B 4, A–C 1, C–B 2, B–D 1, C–D 5, D–E 3. Run Dijkstra from A. Give the order vertices are finished, the final d[ ], and the cheapest path to E." + fig_q10,
   "hints": ["Finish A first: B gets 4, C gets 1.", "Finish C (1): B improves to 1 + 2 = 3, D gets 1 + 5 = 6.", "Finish B (3): D improves to 4. Then D, then E."],
   "steps": [{"label": "A", "work": "d: B 4, C 1"}, {"label": "C", "work": "B 3 (via C), D 6"}, {"label": "B", "work": "D 4 (via B)"},
             {"label": "D", "work": "E 7"}, {"label": "E", "work": "done"}, {"label": "Path", "work": "pred: E←D←B←C←A"}],
   "answer": "Finished A, C, B, D, E. d = A 0, B 3, C 1, D 4, E 7. Cheapest path to E: **A, C, B, D, E** (cost 7)."},
  {"type": "compare", "title": "Your toolbox (slide 51)", "needs": ["bfs", "dfs", "components", "topo_sort", "dijkstra"], "source": "GR:51",
   "headers": ["Uses", "Time"],
   "rows": [["BFS: fewest-edge paths, levels", "Queue", "$O(n + m)$"],
            ["DFS: cycles, components, structure", "Recursion / stack", "$O(n + m)$"],
            ["Components: how many pieces", "DFS or BFS in a loop", "$O(n + m)$"],
            ["Topological sort: order of dependent tasks", "Queue + indegree", "$O(n + m)$"],
            ["Dijkstra: cheapest paths, weights ≥ 0", "Priority queue", "$O((n + m) \\log n)$"]]},
  {"type": "quiz", "ids": ["j2", "j3"]},
  {"type": "cards"}],
 "quiz": [
  Q("j1", "In the trace from s, why does u end with d = 7 and not 10?", "Finishing x relaxed edge x–u: 5 + 2 = 7 < 10", ["u is finished first, at 10", "BFS reached u in one hop", "The weight of s–u is 7"], "When x (d = 5) is finished, d[x] + 2 = 7 beats the earlier 10, so d[u] and pred[u] = x are updated.", ["dijkstra"], "GR:49"),
  Q("j2", "Every edge in a graph has weight 1. Which algorithm gives the same distances as Dijkstra, faster?", "BFS", ["DFS", "Topological sort", "Counting components"], "With equal weights, cheapest = fewest edges, which is BFS's answer in O(n + m) (slide 49).", ["dijkstra", "bfs", "weighted_path"], "GR:49"),
  Q("j3", "Running time of Dijkstra with a priority queue?", "$O((n + m) \\log n)$", ["$O(n + m)$", "$O(n^2 \\log n)$", "$O(m \\log m \\cdot n)$"], "Each vertex is removed from the heap once and each edge may update it once, each heap operation O(log n). O(n + m) is BFS.", ["dijkstra"], "GR:51")],
 "cards": [
  {"front": "Dijkstra: main loop?", "back": "Finish the unfinished vertex with the smallest d; relax its edges: if d[u] + c < d[w], update d[w], pred[w].", "concepts": ["dijkstra"]},
  {"front": "When does BFS give wrong 'shortest' paths?", "back": "When edges have different weights: BFS minimises hops, not total cost.", "concepts": ["weighted_path"]}],
 "recap": {"lines": ["BFS counts hops; weights need Dijkstra.", "Finish the smallest d, relax its edges.", "Weights must be ≥ 0.", "O((n + m) log n) with a heap."], "teach": "Explain to a friend why Dijkstra can finish a vertex for good, and why that breaks with a negative edge."}
}

# ---------- capstone
PC2 = {1: (40, 90), 2: (110, 35), 3: (110, 145), 4: (190, 90), 5: (270, 35), 6: (230, 160), 7: (320, 150)}
EC2 = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5), (5, 6), (3, 6), (6, 7)]
fig_c2 = static(360, 185, draw_graph(PC2, EC2, ring=1))
PCY = {'P': (40, 60), 'Q': (130, 60), 'R': (220, 60), 'S': (175, 150), 'T': (310, 60)}
ECY = [('P', 'Q'), ('Q', 'R'), ('R', 'S'), ('S', 'Q'), ('T', 'R')]
fig_cy = static(360, 180, draw_graph(PCY, ECY, directed=True))
PW = {'S': (35, 95), 'A': (130, 35), 'B': (130, 155), 'C': (240, 95), 'T': (330, 95)}
EW = [('S', 'A', 2), ('S', 'B', 6), ('A', 'B', 3), ('A', 'C', 7), ('B', 'C', 1), ('C', 'T', 2), ('B', 'T', 8)]
fig_w = static(360, 190, draw_graph(PW, EW, weights=True, ring='S', wpos={('B', 'T'): (250, 160), ('A', 'B'): (118, 95)}))

q11 = {
 "id": "q11", "title": "Capstone: solve it all", "world": "3-1", "minutes": 20, "source": ["AVL:37", "GR:51"],
 "question": "Can you do every kind of exam question from both lectures without the worked examples next to you?",
 "previously": "Quests 1 to 4 built AVL trees; Quests 5 to 10 built the graph toolbox. Nothing new now: only solving.",
 "needs": ["double_rotation", "single_rotation", "min_nodes", "bfs", "dfs", "topo_sort", "dijkstra", "rep_choice"],
 "outcomes": ["Trace an AVL insertion sequence with all four cases", "Bound AVL height", "Run BFS, DFS, components, Kahn and Dijkstra by hand", "Choose the right representation and algorithm"],
 "next_hook": "You finished both lectures. Come back for the daily review and a boss raid in a day or two: spaced practice is what makes this stick.",
 "steps": [
  {"type": "predict", "prompt": "Quick estimate before you start: an AVL tree holds 1,000,000 keys. Is its height closer to 20, 200 or 20,000?",
   "answer": "**About 20 to 28.** log2 of a million is about 20, and AVL's worst case is about 1.44 times that. A plain BST of sorted keys would be 999,999."},
  {"type": "solve", "title": "Problem 1: all four cases", "needs": ["single_rotation", "double_rotation", "four_cases", "avl_insert"],
   "problem": "Insert 50, 40, 30, 45, 47, 60, 55 into an empty AVL tree. For each insert, say which rotation (if any) and at which node. Give the final tree.",
   "hints": ["After 30: 50 is +2, path L, L.", "After 47: the deepest broken node is 50 (path from 50: Left to 45, Right to 47).", "After 60 the root is broken (RR). After 55, 50 is broken: path Right (60), Left (55)."],
   "steps": [{"label": "30", "work": "LL at 50 → 40[30, 50]"}, {"label": "45", "work": "left of 50; fine"},
             {"label": "47", "work": "LR at 50 → 47 rises: 40[30, 47[45, 50]]"}, {"label": "60", "work": "root 40 is -2, RR → 47[40[30, 45], 50[, 60]]"},
             {"label": "55", "work": "50 is -2, RL → 55 rises: 47[40[30, 45], 55[50, 60]]"}],
   "answer": "LL at 50, LR at 50, RR at 40, RL at 50. Final **47[40[30, 45], 55[50, 60]]**, height 2."},
  {"type": "solve", "title": "Problem 2: one LR at the root", "needs": ["double_rotation", "balance_factor"],
   "problem": "Insert 20, 10, 30, 5, 15, 12. Which node breaks, which case, and what is the final tree?",
   "hints": ["After 15 the tree is 20[10[5, 15], 30]. Where does 12 go?", "12: 20 → 10 → 15 → left of 15. Check balance factors from 15 upward.", "At 20: left height 2, right height 0. Path Left (10), Right (15)."],
   "steps": [{"label": "Insert 12", "work": "left child of 15"}, {"label": "Balances", "work": "15: +1, 10: -1, 20: +2"}, {"label": "Case", "work": "LR at 20: grandchild 15 to the top"},
             {"label": "Result", "work": "15[10[5, 12], 20[, 30]]"}],
   "answer": "**LR at 20**; final **15[10[5, 12], 20[, 30]]**. B = 12 moves under 10; C (empty) under 20."},
  {"type": "solve", "title": "Problem 3: height bound", "needs": ["min_nodes", "log_height"],
   "problem": "What is the maximum possible height of an AVL tree with 20 nodes? With 19 nodes?",
   "hints": ["List N_h: 1, 2, 4, 7, 12, 20, 33.", "Height h is possible only if N_h ≤ number of nodes.", "20 ≥ N_5 = 20, but 19 < 20."],
   "steps": [{"label": "20 nodes", "work": "$N_5 = 20 \\le 20$, $N_6 = 33 > 20$ → height 5 possible, 6 not."},
             {"label": "19 nodes", "work": "$N_5 = 20 > 19$, $N_4 = 12 \\le 19$ → at most 4."}],
   "answer": "20 nodes: at most **5**. 19 nodes: at most **4**."},
  {"type": "quiz", "ids": ["k1"]},
  {"type": "solve", "title": "Problem 4: BFS and DFS", "needs": ["bfs", "bfs_tree", "dfs", "bfs_vs_dfs"],
   "problem": "Edges 1–2, 1–3, 2–4, 3–4, 4–5, 5–6, 3–6, 6–7. Neighbours in increasing order. (a) BFS from 1: order, dist, pred. (b) DFS from 1: order and pred. (c) Which tree gives the shortest path to 7?" + fig_c2,
   "hints": ["BFS: queue [1] → [2, 3] → [3, 4] → [4, 6] → ...", "DFS: 1 → 2 → 4 → 3 (4's first unvisited neighbour) → 6 → 5, back, → 7.", "Compare the depth of 7 in both trees."],
   "steps": [{"label": "BFS order", "work": "1, 2, 3, 4, 6, 5, 7"}, {"label": "BFS dist", "work": "1:0, 2:1, 3:1, 4:2, 5:3, 6:2, 7:3"},
             {"label": "BFS pred", "work": "2←1, 3←1, 4←2, 5←4, 6←3, 7←6"},
             {"label": "DFS order", "work": "1, 2, 4, 3, 6, 5, 7"}, {"label": "DFS pred", "work": "2←1, 4←2, 3←4, 6←3, 5←6, 7←6"},
             {"label": "Path to 7", "work": "BFS: 1, 3, 6, 7 (3 edges). DFS: 1, 2, 4, 3, 6, 7 (5 edges)."}],
   "answer": "BFS 1, 2, 3, 4, 6, 5, 7; DFS 1, 2, 4, 3, 6, 5, 7. **BFS** gives the shortest path 1, 3, 6, 7."},
  {"type": "solve", "title": "Problem 5: is there a schedule?", "needs": ["topo_sort", "dag", "in_out_degree"],
   "problem": "Arcs P→Q, Q→R, R→S, S→Q, T→R. Run Kahn's algorithm (start queue alphabetically). What is output, and what does it tell you?" + fig_cy,
   "hints": ["Indegrees: P 0, Q 2, R 2, S 1, T 0.", "Output P: Q drops to 1. Output T: R drops to 1.", "Is anything at indegree 0 now?"],
   "steps": [{"label": "Start", "work": "Q = [P, T]"}, {"label": "P", "work": "Q (vertex) → 1"}, {"label": "T", "work": "R → 1. Queue empty."},
             {"label": "Stop", "work": "Output P, T: 2 of 5 vertices."}],
   "answer": "Only **P, T** are output: fewer than n, so there is a **cycle** (Q → R → S → Q). No schedule exists."},
  {"type": "solve", "title": "Problem 6: cheapest route", "needs": ["dijkstra", "weighted_path"],
   "problem": "Undirected: S–A 2, S–B 6, A–B 3, A–C 7, B–C 1, C–T 2, B–T 8. Dijkstra from S: finishing order, final d, cheapest path to T." + fig_w,
   "hints": ["Finish S: A 2, B 6.", "Finish A: B improves to 5, C gets 9.", "Finish B: C → 6, T → 13. Finish C: T → 8."],
   "steps": [{"label": "S", "work": "A 2, B 6"}, {"label": "A", "work": "B 5, C 9"}, {"label": "B", "work": "C 6, T 13"}, {"label": "C", "work": "T 8"},
             {"label": "T", "work": "done; pred T←C←B←A←S"}],
   "answer": "Order S, A, B, C, T. d = S 0, A 2, B 5, C 6, T 8. Path **S, A, B, C, T** (cost 8); the 1-hop-shorter S, B, T costs 14."},
  {"type": "solve", "title": "Problem 7: choose the tool", "needs": ["rep_choice", "bfs_vs_dfs", "components", "graph_tree", "handshake"],
   "problem": "For each, name the representation or algorithm: (a) a city map with 50,000 junctions; (b) 'how many separate islands of friends are there?'; (c) a connected network of 40 routers with 39 links, any cycles?; (d) a graph whose degrees sum to 46: how many edges?",
   "hints": ["(a) Sparse or dense?", "(b) Components.", "(c) Connected + n - 1 edges means ...", "(d) Handshake."],
   "steps": [{"label": "(a)", "work": "Sparse: adjacency list."}, {"label": "(b)", "work": "Loop + DFS (or BFS), count the starts."},
             {"label": "(c)", "work": "Connected with n - 1 = 39 edges: a tree, so no cycle."}, {"label": "(d)", "work": "2m = 46 → m = 23."}],
   "answer": "(a) list, (b) connected components, (c) it is a tree: **no cycles**, (d) **23** edges."},
  {"type": "quiz", "ids": ["k2", "k3", "k4"]}],
 "quiz": [
  Q("k1", "Insert 10, 30, 20 vs 30, 20, 10 into an AVL tree. Which is true?", "Both end with 20 at the root, via a double and a single rotation", ["Both need a double rotation", "Only the second needs a rotation", "They end with different roots"], "10, 30, 20 is RL (double), 30, 20, 10 is LL (single). Both lift the middle key 20 (slide 8).", ["four_cases", "double_rotation", "single_rotation"], "AVL:8"),
  Q("k2", "Which is NOT $O(n + m)$ with adjacency lists?", "Dijkstra with a priority queue", ["BFS", "Counting connected components", "Kahn's topological sort"], "Dijkstra pays log n per heap operation: O((n + m) log n). The other three touch each vertex and edge a constant number of times.", ["dijkstra", "bfs_time", "components", "topo_sort"], "GR:51"),
  Q("k3", "A tree (graph sense) with 15 vertices: how many edges, and what is its sum of degrees?", "14 edges, degree sum 28", ["15 edges, degree sum 30", "14 edges, degree sum 14", "7 edges, degree sum 14"], "A tree has n - 1 edges; by the handshake rule the degrees sum to 2 × 14 = 28.", ["graph_tree", "handshake"], "GR:43"),
  Q("k4", "An AVL insert walks down 20 levels and does one double rotation. Roughly what does it cost?", "About 20 steps plus a constant: O(log N)", ["About 40 steps: O(N)", "20 × 20 steps: O(log² N)", "Only the rotation counts: O(1)"], "Down and back up the path is O(height) = O(log N); a double rotation is two O(1) single rotations.", ["avl_insert", "double_rotation", "log_height"], "AVL:9")],
 "cards": [
  {"front": "In the C++ AVL Insert, why are balance checks done after the recursive call returns?", "back": "So they run bottom-up along the insertion path: the first difference of 2 found is the deepest broken node.", "concepts": ["avl_code", "avl_insert"]},
  {"front": "Which tool: fewest hops / cheapest cost / valid task order / number of pieces?", "back": "BFS / Dijkstra / topological sort (Kahn) / components (loop + DFS).", "concepts": ["bfs_vs_dfs", "dijkstra", "topo_sort", "components"]}],
 "recap": {"lines": ["AVL: insert, find the deepest ±2, LL/RR single, LR/RL double.", "Height ≤ the largest h with N_h ≤ N.", "BFS shortest hops, DFS depth, components, Kahn, Dijkstra.", "Lists for sparse graphs."], "teach": "Pick one problem you rated 'not yet' and explain its solution aloud, step by step."}
}

QUESTS = [q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11]
