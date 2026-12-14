from c2 import *
from q_graph import *
from draw import static, draw_graph

code_bfs = """BFS(s):
 1  for each vertex v: visited[v] = false
 2  Q = empty queue
 3  visited[s] = true
 4  enqueue(Q, s)
 5  while Q is not empty:
 6      v = dequeue(Q)
 7      for each w adjacent to v:
 8          if visited[w] == false:
 9              visited[w] = true
10              enqueue(Q, w)"""

code_dfs = """DFS(s):
  for each vertex v: visited[v] = false
  pred[s] = -1
  RDFS(s)

RDFS(v):
  visited[v] = true
  for each w adjacent to v:
    if visited[w] == false:
      pred[w] = v
      RDFS(w)"""

q5 = {
 "id": "q5", "title": "What is a graph?", "world": "2-1", "minutes": 13, "source": "GR:2-6",
 "question": "Roads, friendships, routers, course prerequisites: why can one idea describe all of them?",
 "previously": "Quests 1 to 4 kept data in trees, where every node has one parent. Graphs drop that limit: anything may connect to anything, and you can go round in circles.",
 "needs": ["tree_terms"],
 "outcomes": ["Write a graph as G = (V, E) and find n and m", "Use adjacent, incident, degree, path, cycle, connected correctly", "Tell undirected, directed and weighted graphs apart", "Use the handshake rule and the n(n-1)/2 bound"],
 "next_hook": "You can draw a graph on paper. A computer cannot see a drawing. Next: two ways to store a graph in memory, and why the choice can cost you a factor of a million.",
 "steps": [
  {"type": "predict", "prompt": "Five friends. Is it possible that each of them is friends with exactly 3 of the others?",
   "answer": "**No.** Add up the friend counts: 5 × 3 = 15. But every friendship is counted twice (once by each friend), so the total must be even. 15 is odd. By the end of this quest that is a one-line proof."},
  {"type": "idea", "title": "Dots and lines everywhere", "source": "GR:2-3",
   "lines": ["**Maps:** junctions are dots, roads are lines with a distance. 'Shortest route from Topi to Peshawar?'",
             "**Social networks:** people and friendships. 'Friend of a friend?'",
             "**The Internet:** routers and links. **Courses:** 'must finish A before B', an arrow with a direction.",
             "**Flights** (slide 3): cities and direct flights with prices. Is there a direct flight? Can I get from A to B? What is the cheapest trip?"],
   "keep": "Whenever things are linked in pairs, you have a graph. The questions (exists? reachable? cheapest?) are the algorithms of the next quests."},
  {"type": "idea", "title": "G = (V, E)", "teaches": ["graph_def"], "viz": fig_def, "source": "GR:4",
   "lines": ["A **graph** G = (V, E) is a set **V** of **vertices** (the dots) and a set **E** of **edges** (the lines).",
             "Each edge is a pair of vertices, written {v, w}.",
             "We write n = |V| for the number of vertices and m = |E| for the number of edges. The bars |...| mean 'how many'.",
             "Slide 4: V = {a, b, c, d, e, f}, E = {{a,b}, {a,c}, {b,d}, {c,d}, {b,e}, {c,f}, {e,f}}, so n = 6, m = 7."]},
  {"type": "idea", "title": "Six words you will use all the time", "teaches": ["graph_terms"], "needs": ["graph_def"], "viz": fig_terms, "source": "GR:5",
   "lines": ["**Adjacent:** joined by an edge (a and b are; b and c are not). **Incident:** an edge is incident on its two ends.",
             "**Degree** deg(v): how many edges touch v.",
             "**Path:** vertices joined one after another by edges. **Cycle:** a path that returns to its start.",
             "**Connected:** there is a path between every pair of vertices."],
   "trap": "A tree is a graph with **no cycle**. That is why tree algorithms never needed a 'visited' mark, and graph algorithms will (Quest 7)."},
  {"type": "quiz", "ids": ["e1"]},
  {"type": "idea", "title": "Three kinds of graph", "teaches": ["graph_kinds"], "needs": ["graph_def"], "viz": fig_kinds, "source": "GR:6",
   "lines": ["**Undirected:** {u, v} is the same edge as {v, u}. Friendship.",
             "**Directed** (digraph): an edge is an arrow (u, v), from u to v, and (u, v) ≠ (v, u). Following someone, prerequisites.",
             "**Weighted:** each edge carries a number (a cost): distance, price, time."],
   "keep": "Curly braces {u, v} = no direction. Round brackets (u, v) = an arrow from u to v."},
  {"type": "idea", "title": "Handshake rule", "teaches": ["handshake"], "needs": ["graph_terms"], "viz": fig_hand, "source": "GR:6",
   "lines": ["Add up the degrees of all vertices. Each edge has two ends, so it is counted exactly twice:",
             "$$\\sum_{v \\in V} \\deg(v) = 2m$$",
             "Read: 'the sum, over every vertex v, of the degree of v, equals twice the number of edges'.",
             "So the sum of degrees is always **even**. That kills the five-friends puzzle: 15 is odd."]},
  {"type": "idea", "title": "How many edges can there be?", "teaches": ["sparse_dense"], "needs": ["graph_def", "graph_kinds"], "source": "GR:3, GR:6",
   "lines": ["Every pair of distinct vertices can have at most one edge. There are $\\frac{n(n-1)}{2}$ pairs, so $m \\le \\frac{n(n-1)}{2}$.",
             "A graph with all those edges is **complete**: slide 3's 5 wireless stations, $\\frac{5 \\cdot 4}{2} = 10$ edges.",
             "Few edges (m close to n) is **sparse**. Close to the maximum is **dense**.",
             "Road maps are sparse: a junction has 3 to 5 roads, not 100,000."],
   "keep": "m ≤ n(n-1)/2, which is about n²/2. Sparse vs dense decides how to store the graph (next quest)."},
  {"type": "worked", "title": "Worked: the 10-vertex lecture graph", "needs": ["handshake", "graph_terms", "sparse_dense"], "viz": static(360, 250, draw_graph(G10, E10)), "source": "GR:8-10",
   "problem": "This graph is used for BFS and DFS later. Find every degree, then m, then decide whether it is sparse or dense.",
   "steps": [
     {"label": "Degrees", "work": "0:1, 1:4, 2:3, 3:3, 4:2, 5:2, 6:2, 7:2, 8:3, 9:2", "why": "Count the lines touching each dot."},
     {"label": "Sum", "work": "1+4+3+3+2+2+2+2+3+2 = 24", "why": "Handshake rule: this must be even, and it is."},
     {"label": "Edges", "work": "2m = 24, so m = 12", "why": "Each edge was counted twice."},
     {"label": "Sparse or dense?", "work": "Maximum $\\frac{10 \\cdot 9}{2} = 45$ edges; we have 12.", "why": "Compare m with n(n-1)/2."}],
   "answer": "m = **12** of a possible 45: a **sparse** graph."},
  {"type": "solve", "title": "Your turn", "needs": ["handshake", "sparse_dense"],
   "problem": "(a) A graph has 8 vertices with degrees 3, 3, 2, 2, 2, 2, 1, 1. How many edges? (b) Could a graph have degrees 3, 3, 3? (c) What is the most edges 20 vertices can have?",
   "hints": ["Handshake: sum of degrees = 2m.", "Is 3 + 3 + 3 even?", "Use n(n-1)/2 with n = 20."],
   "steps": [{"label": "(a)", "work": "Sum = 16 = 2m, so m = 8."}, {"label": "(b)", "work": "Sum = 9 is odd: impossible."}, {"label": "(c)", "work": "$\\frac{20 \\cdot 19}{2} = 190$"}],
   "answer": "(a) **8** edges. (b) **No**, odd sum. (c) **190**."},
  {"type": "quiz", "ids": ["e2", "e3"]},
  {"type": "cards"}],
 "quiz": [
  Q("e1", "In the slide-4 graph, what is deg(c)?", "3", ["2", "4", "6"], "c touches a, d and f: three edges. 2 is what you get if you forget the edge to f.", ["graph_terms", "graph_def"], "GR:5"),
  Q("e2", "A graph has 6 vertices, each of degree 4. How many edges?", "12", ["24", "6", "15"], "Sum of degrees = 24 = 2m, so m = 12. 24 forgets that each edge is counted twice.", ["handshake"], "GR:6"),
  Q("e3", "A follower network where A follows B does not mean B follows A. What kind of graph?", "Directed", ["Undirected", "Weighted", "Complete"], "The relation has a direction, so edges are ordered pairs (A, B). Undirected would make every follow mutual.", ["graph_kinds"], "GR:6")],
 "cards": [
  {"front": "What do n and m stand for?", "back": "n = |V| number of vertices, m = |E| number of edges.", "concepts": ["graph_def"]},
  {"front": "Handshake rule?", "back": "Sum of all degrees = 2m (each edge counted at both ends).", "concepts": ["handshake"]},
  {"front": "Most edges with n vertices? Sparse vs dense?", "back": "n(n-1)/2. Sparse: m near n. Dense: m near n(n-1)/2.", "concepts": ["sparse_dense"]}],
 "recap": {"lines": ["G = (V, E), n vertices, m edges.", "Degree, path, cycle, connected.", "Undirected {u,v}, directed (u,v), weighted.", "Σ deg = 2m; m ≤ n(n-1)/2."], "teach": "Prove to a friend that 5 people cannot each have exactly 3 friends among them."}
}

q6 = {
 "id": "q6", "title": "How do you store a graph?", "world": "2-2", "minutes": 12, "source": "GR:7-11",
 "question": "A road map of Pakistan has 100,000 junctions. One way of storing it needs 10 billion cells, the other about half a million. Which is which?",
 "previously": "Quest 5 defined graphs and showed that most real graphs are sparse. Now we put them in memory.",
 "needs": ["graph_def", "sparse_dense", "handshake"],
 "outcomes": ["Build the adjacency matrix and adjacency list of a graph", "Give the space and edge-test cost of each", "Choose the right one for a given graph"],
 "next_hook": "The graph is in memory. Now walk it: which vertices can you reach from a start, and in how few steps? Next: breadth-first search.",
 "steps": [
  {"type": "predict", "prompt": "You store a graph with n = 100,000 vertices in an n × n table of 0s and 1s. How many cells is that?",
   "answer": "$100{,}000^2 = 10^{10}$: **10 billion cells**, even though a road map has only a few hundred thousand roads. Almost every cell is a wasted 0."},
  {"type": "idea", "title": "Adjacency matrix", "teaches": ["adj_matrix"], "needs": ["graph_def"], "viz": fig_matrix, "source": "GR:7-8",
   "lines": ["A 2D array A[n][n]. **A[i][j] = 1** if i and j are joined by an edge, otherwise 0.",
             "Row i lists the neighbours of i. For an undirected graph the matrix is symmetric: A[i][j] = A[j][i].",
             "Edge test 'are i and j adjacent?' is one lookup: $O(1)$.",
             "Space is always $\\Theta(n^2)$, however few edges there are."],
   "keep": "Matrix: instant edge test, but n² space."},
  {"type": "idea", "title": "Adjacency list", "teaches": ["adj_list"], "needs": ["graph_def", "handshake"], "viz": fig_adjlist, "source": "GR:9",
   "lines": ["An array of n lists. List A[i] holds the neighbours of i, and only those.",
             "Every undirected edge {u, v} appears twice: v in u's list and u in v's list. Total list length = 2m.",
             "Space: n slots + 2m entries = $\\Theta(n + m)$.",
             "Edge test: scan u's list, $O(\\deg(u))$."],
   "keep": "List: space proportional to the graph's real size."},
  {"type": "quiz", "ids": ["f1"]},
  {"type": "worked", "title": "Worked: count them (slide 10)", "needs": ["adj_matrix", "adj_list", "handshake"], "source": "GR:10",
   "problem": "For the 10-vertex lecture graph (m = 12): how many 1s in the matrix, how many entries in all lists, and how many cells in the matrix overall?",
   "steps": [
     {"label": "1s", "work": "Each edge gives A[u][v] = 1 and A[v][u] = 1: 2 × 12 = 24.", "why": "Symmetric matrix: every edge appears twice."},
     {"label": "List entries", "work": "Each edge puts one entry in each end's list: 24.", "why": "Same handshake count, 2m."},
     {"label": "Matrix cells", "work": "10 × 10 = 100, of which 76 are 0.", "why": "The matrix pays for every possible pair."}],
   "answer": "**24** ones, **24** list entries, **100** matrix cells. On sparse graphs the list wins on space."},
  {"type": "compare", "title": "Matrix or list?", "teaches": ["rep_choice"], "needs": ["adj_matrix", "adj_list", "sparse_dense"], "source": "GR:11",
   "headers": ["Adjacency matrix", "Adjacency list"],
   "rows": [["Space", "Always $\\Theta(n^2)$", "$\\Theta(n + m)$"],
            ["Edge test (u, v)", "$O(1)$", "$O(\\deg(u))$"],
            ["List the neighbours of v", "$O(n)$: scan a whole row", "$O(\\deg(v))$"],
            ["Best for", "Dense graphs, many edge tests", "Sparse graphs, traversals"],
            ["Road map, 100,000 junctions, 3 to 5 roads each", "10 billion cells", "**List**: a few hundred thousand entries"],
            ["100 sensors, almost all pairs linked", "**Matrix**: only 10,000 cells", "About as big, slower tests"]],
   "keep": "Sparse → list. Dense or 'millions of is-u-adjacent-to-v queries on a small graph' → matrix."},
  {"type": "lab", "title": "Lab: what does each one cost?", "needs": ["rep_choice"],
   "intro": "Set the number of vertices and the average degree. Watch the space of each representation.",
   "controls": [{"id": "n", "label": "n: vertices", "min": 10, "max": 100000, "step": 10, "value": 1000, "fmt": "0"},
                {"id": "d", "label": "average degree", "min": 1, "max": 50, "step": 1, "value": 4, "fmt": "0"}],
   "outputs": [{"label": "Edges m = n·d/2", "expr": "n*d/2", "fmt": "0"},
               {"label": "Matrix cells n²", "expr": "n*n", "fmt": "0"},
               {"label": "List size n + 2m", "expr": "n + n*d", "fmt": "0"},
               {"label": "Matrix is this many times bigger", "expr": "n*n/(n+n*d)", "fmt": "1"}],
   "tries": ["n = 100,000, degree 4 (a road map): the matrix is about 20,000 times bigger.", "n = 100, degree 50 (almost complete): the two are close.", "Double n with the degree fixed: the matrix grows 4 times, the list 2 times."],
   "keep": "n² grows much faster than n + m on sparse graphs."},
  {"type": "solve", "title": "Your turn: store this graph", "needs": ["adj_matrix", "adj_list"],
   "problem": "Vertices 0, 1, 2, 3. Edges {0,1}, {0,2}, {1,2}, {2,3}. Write the adjacency matrix and the adjacency lists. How many 1s, how many list entries?",
   "hints": ["Row 0 has 1s in the columns of 0's neighbours.", "Each edge goes into two lists.", "Both counts are 2m."],
   "steps": [{"label": "Matrix rows", "work": "0: 0 1 1 0 · 1: 1 0 1 0 · 2: 1 1 0 1 · 3: 0 0 1 0"},
             {"label": "Lists", "work": "0: 1, 2 · 1: 0, 2 · 2: 0, 1, 3 · 3: 2"},
             {"label": "Counts", "work": "m = 4, so 8 ones and 8 list entries."}],
   "answer": "8 ones, 8 entries (2m with m = 4). The matrix is symmetric."},
  {"type": "quiz", "ids": ["f2", "f3"]},
  {"type": "cards"}],
 "quiz": [
  Q("f1", "Space of the adjacency list for a graph with n vertices and m edges?", "$\\Theta(n + m)$", ["$\\Theta(n^2)$", "$\\Theta(m)$", "$\\Theta(n \\cdot m)$"], "n slots for the array plus 2m list entries. Θ(m) alone forgets the array of n slots (isolated vertices still need a slot).", ["adj_list"], "GR:9"),
  Q("f2", "A small graph (n = 200) gets millions of 'is u adjacent to v?' queries. Which storage?", "Adjacency matrix", ["Adjacency list", "Either: both are O(1)", "Neither: use a tree"], "The matrix answers in O(1) and 200² = 40,000 cells is tiny. The list needs O(deg(u)) per query (slide 11).", ["rep_choice", "adj_matrix"], "GR:11"),
  Q("f3", "The adjacency matrix of an undirected graph has 30 ones. How many edges?", "15", ["30", "60", "Cannot tell"], "Each edge sets two cells, A[u][v] and A[v][u]. Same reason as the handshake rule.", ["adj_matrix", "handshake"], "GR:10")],
 "cards": [
  {"front": "Matrix vs list: space and edge test?", "back": "Matrix Θ(n²), O(1). List Θ(n + m), O(deg(u)).", "concepts": ["adj_matrix", "adj_list"]},
  {"front": "When pick the list, when the matrix?", "back": "List for sparse graphs (most real ones). Matrix for dense graphs or many edge tests on small graphs.", "concepts": ["rep_choice"]}],
 "recap": {"lines": ["Matrix: A[i][j] = 1 for an edge; n² space; O(1) test.", "List: neighbours only; n + m space.", "Undirected: every edge stored twice.", "Sparse → list; dense → matrix."], "teach": "Explain why a road map should never be stored as a matrix."}
}

q7 = {
 "id": "q7", "title": "Ripples in a pond: BFS", "world": "2-3", "minutes": 16, "source": "GR:12-24",
 "question": "From vertex 2, how do you find every reachable vertex and the fewest edges to each, without ever going round a cycle forever?",
 "previously": "Quest 6 stored graphs as adjacency lists. Now an algorithm walks them, list by list.",
 "needs": ["adj_list", "graph_terms"],
 "outcomes": ["Explain why graph traversal needs visited[ ]", "Run BFS by hand with a queue, recording dist[ ] and pred[ ]", "Rebuild a shortest path from pred[ ]", "Give BFS's running time for a list and a matrix"],
 "next_hook": "BFS spreads wide. What if you dive as deep as you can instead, like walking a maze? Next: depth-first search.",
 "steps": [
  {"type": "predict", "prompt": "In the 10-vertex graph, start at 2. Which vertices are exactly 1 edge away? Which are 2 edges away?",
   "answer": "Distance 1: **1, 4, 8** (2's neighbours). Distance 2: **0, 3, 7, 9**. Distance 3: **5, 6** (slide 13). BFS finds exactly these rings, in this order."},
  {"type": "idea", "title": "Traversal and the visited[ ] array", "teaches": ["visited"], "needs": ["graph_terms"], "source": "GR:12",
   "lines": ["**Traversal:** given a source s, visit every vertex reachable from s.",
             "Graphs can have cycles (1 → 7 → 6 → 5 → 3 → 1). Walking blindly you would go round forever.",
             "So keep **visited[v]**: true once v has been found. Never process a visited vertex again.",
             "Two strategies: **BFS** (wide first, uses a queue) and **DFS** (deep first, uses recursion)."],
   "keep": "Trees never needed visited[ ]: no cycles. Graphs always do."},
  {"type": "idea", "title": "BFS: ripples outward", "teaches": ["bfs"], "needs": ["visited", "adj_list"], "viz": fig_levels, "source": "GR:12-13",
   "lines": ["**Breadth-first search** visits everything 1 step away, then 2 steps, then 3, like ripples in a pond.",
             "It uses a **queue**: first in, first out (FIFO). Vertices are expanded in the order they were discovered.",
             "That order is exactly 'by distance from s'."]},
  {"type": "code", "title": "BFS pseudocode (slide 14)", "needs": ["bfs", "visited"], "source": "GR:14", "code": code_bfs,
   "lines": ["Lines 3 and 9 mark a vertex visited **when it is enqueued**, not when it is dequeued, so nothing enters the queue twice.",
             "Line 6 takes the oldest vertex: that is what makes BFS go level by level.",
             "Line 7 walks v's adjacency list."],
   "trap": "Marking when dequeued instead of when enqueued lets the same vertex sit in the queue several times."},
  {"type": "quiz", "ids": ["g1"]},
  {"type": "figure", "title": "BFS trace from 2", "needs": ["bfs"], "svg": fig_bfs + legend_bfs, "source": "GR:15-21",
   "caption": "Press to step. Neighbours are taken in increasing order, as in the adjacency lists. Green edges are pred links.",
   "lines": ["Queue grows at the right, shrinks at the left.", "Notice 4, 9, 0, 5, 6 leave the queue without finding anything new: all their neighbours are already visited."]},
  {"type": "idea", "title": "dist[ ], pred[ ] and the BFS tree", "teaches": ["bfs_tree"], "needs": ["bfs"], "viz": fig_bfstree, "source": "GR:22",
   "lines": ["When w is discovered from v, store **pred[w] = v** (who found it) and **dist[w] = dist[v] + 1**.",
             "Result from 2: pred = [8, 2, -, 1, 2, 3, 7, 1, 2, 1], dist = [2, 1, 0, 2, 1, 3, 3, 2, 1, 2] for vertices 0 to 9.",
             "The pred edges form the **BFS tree**. Its paths are **shortest paths** (fewest edges).",
             "printPath(s, v): if v is s print s; else printPath(s, pred[v]), then print v. It follows pred backwards, prints forwards."]},
  {"type": "quiz", "ids": ["g2"]},
  {"type": "worked", "title": "Worked: how long does BFS take?", "teaches": ["bfs_time"], "needs": ["bfs", "adj_list", "adj_matrix", "handshake"], "source": "GR:23",
   "problem": "Find BFS's running time with an adjacency list and with a matrix. Then: n = 1,000 and m = 2,000, which is faster and by how much?",
   "steps": [
     {"label": "Vertices", "work": "Each vertex is enqueued and dequeued once: $O(n)$.", "why": "visited[ ] stops repeats."},
     {"label": "List scans", "work": "Scanning v's list costs $\\deg(v) + 1$. Total $\\sum (\\deg(v) + 1) = 2m + n$.", "why": "Handshake rule from Quest 5."},
     {"label": "With a list", "work": "$O(n + m)$", "why": "Both parts are linear."},
     {"label": "With a matrix", "work": "Finding v's neighbours scans a whole row, n cells, for all n vertices: $O(n^2)$.", "why": "The matrix has no shortcut to 'only the neighbours'."},
     {"label": "Numbers", "work": "List: 1,000 + 2·2,000 = 5,000 steps (slide 23 rounds to n + m ≈ 3,000). Matrix: 1,000² = 1,000,000.", "why": "Plug in n and m."}],
   "answer": "List $O(n + m)$, matrix $O(n^2)$. Here the list is a few hundred times faster."},
  {"type": "solve", "title": "Your turn: BFS from A (slide 24)", "needs": ["bfs", "bfs_tree", "visited"], "source": "GR:24",
   "problem": "Edges: A–B, A–C, B–D, C–D, C–E, D–F, E–F. Run BFS from A, taking neighbours alphabetically. Write the visit order, dist[ ], pred[ ] and the queue after each dequeue." + static(360, 170, draw_graph(PAF, EAF, ring='A')),
   "hints": ["Start: queue [A]. Dequeue A; its neighbours are B, C.", "Dequeue B: only D is new. Dequeue C: D is already visited, E is new.", "Dequeue D: F is new, pred[F] = D."],
   "steps": [{"label": "Order", "work": "A, B, C, D, E, F"}, {"label": "dist", "work": "A0 B1 C1 D2 E2 F3"},
             {"label": "pred", "work": "B←A, C←A, D←B, E←C, F←D"},
             {"label": "Queue", "work": "[A] → [B,C] → [C,D] → [D,E] → [E,F] → [F] → [ ]"}],
   "answer": "Order **A, B, C, D, E, F**; F is 3 edges away via A, B, D, F."},
  {"type": "quiz", "ids": ["g3", "g4"]},
  {"type": "cards"}],
 "quiz": [
  Q("g1", "Why does BFS use a queue rather than a stack?", "FIFO expands vertices in the order found, so level by level", ["A queue uses less memory", "A stack cannot hold vertex numbers", "A queue avoids the need for visited[ ]"], "First discovered, first expanded: that keeps the distance-1 ring ahead of the distance-2 ring. visited[ ] is still needed, whatever container you use.", ["bfs", "visited"], "GR:14"),
  Q("g2", "From the BFS from 2: pred[5] = 3, pred[3] = 1, pred[1] = 2. What is the path from 2 to 5?", "2, 1, 3, 5", ["5, 3, 1, 2", "2, 3, 5", "2, 4, 3, 5"], "Follow pred backwards (5 ← 3 ← 1 ← 2), then print forwards. '5, 3, 1, 2' is the backward walk, not the path. 2, 4, 3, 5 is also 3 edges long, but it is not the path stored in pred.", ["bfs_tree"], "GR:22"),
  Q("g3", "BFS on a graph with n = 10,000 and m = 30,000 stored as a matrix. Roughly how many steps?", "About 100 million ($n^2$)", ["About 40,000 ($n + m$)", "About 300 million ($n \\cdot m$)", "About 10,000 ($n$)"], "With a matrix every vertex scans a full row of n cells: n² = 10⁸. n + m is the list's cost.", ["bfs_time", "adj_matrix"], "GR:23"),
  Q("g4", "Which statement about BFS from s is true?", "dist[v] is the fewest edges on any path from s to v", ["dist[v] is the cheapest total weight to v", "BFS visits vertices in alphabetical order", "BFS only works on trees"], "BFS counts edges, level by level. With weights it can fail; that is Quest 10's problem.", ["bfs_tree", "bfs"])],
 "cards": [
  {"front": "Why visited[ ] in graph traversal?", "back": "Cycles: without it you loop forever. Each vertex is enqueued at most once.", "concepts": ["visited"]},
  {"front": "BFS: data structure, what it finds, time?", "back": "Queue; fewest-edge distances and a BFS tree; O(n + m) with lists, O(n²) with a matrix.", "concepts": ["bfs", "bfs_time"]},
  {"front": "How do you get the path to v after BFS?", "back": "Follow pred[v], pred[pred[v]], ... back to s, then print in reverse.", "concepts": ["bfs_tree"]}],
 "recap": {"lines": ["visited[ ] stops cycles.", "BFS: queue, level by level, marks when enqueued.", "pred and dist give the BFS tree and shortest paths.", "O(n + m) with lists."], "teach": "Run BFS on any small graph aloud, saying the queue after each step."}
}

q8 = {
 "id": "q8", "title": "Into the maze: DFS", "world": "2-4", "minutes": 16, "source": "GR:25-43",
 "question": "In a maze, at a dead end you walk back to the last junction and try another corridor. How does that become an algorithm, and what can it find that BFS cannot?",
 "previously": "Quest 7 explored the graph in rings with a queue. Now we explore it by diving deep, with recursion.",
 "needs": ["visited", "bfs", "bfs_tree"],
 "outcomes": ["Run DFS by hand, tracking the call stack and pred[ ]", "Compare BFS and DFS trees and choose the right search", "Count connected components", "Recognise a tree as a connected graph with n - 1 edges"],
 "next_hook": "So far edges had no direction. Course prerequisites do: 'PF before OOP'. Next: directed graphs, and how to put tasks in a valid order.",
 "steps": [
  {"type": "predict", "prompt": "DFS from 2 on the 10-vertex graph takes neighbours in increasing order. 2's first neighbour is 1, and 1's first unvisited neighbour is 3. Guess: is vertex 7 reached directly from 1 (like BFS), or after a long detour?",
   "answer": "After a long detour: **2, 1, 3, 4, 5, 6, 7**. DFS keeps going deeper (1 → 3 → 4, back, → 5 → 6 → 7) before it ever returns to 1. Its tree is long and thin."},
  {"type": "idea", "title": "DFS: go deep, then backtrack", "teaches": ["dfs"], "needs": ["visited", "adj_list"], "source": "GR:25-26",
   "lines": ["Visit a vertex, then immediately visit its first unvisited neighbour, and so on, going deeper.",
             "When a vertex has no unvisited neighbours left, **return** (backtrack) to the vertex that called it and try its next neighbour.",
             "The 'stack' is the recursion **call stack**: one frame per vertex we are inside.",
             "pred[w] = v records who discovered w, exactly as in BFS."],
   "code": code_dfs, "analogy": "A maze: follow a corridor to the end; at a dead end, step back to the last junction and try the next corridor."},
  {"type": "figure", "title": "DFS trace from 2", "needs": ["dfs"], "svg": fig_dfs, "source": "GR:27-37",
   "caption": "Press to step. Yellow = on the call stack, orange = current frame, grey = finished (returned).",
   "lines": ["Watch the stack grow to 2, 1, 3, 5, 6, 7 and then unwind all the way back to 1 before 9 is tried."]},
  {"type": "quiz", "ids": ["h1"]},
  {"type": "figure", "title": "BFS tree vs DFS tree (slide 38)", "needs": ["bfs_tree", "dfs"], "svg": fig_twotrees, "source": "GR:38",
   "caption": "Both are spanning trees of the same graph, built from pred[ ]. Press to show each.",
   "lines": ["DFS visit order: 2, 1, 3, 4, 5, 6, 7, 9, 8, 0."]},
  {"type": "compare", "title": "BFS or DFS?", "teaches": ["bfs_vs_dfs"], "needs": ["bfs", "dfs", "bfs_tree"], "source": "GR:39",
   "headers": ["BFS", "DFS"],
   "rows": [["Order", "By distance from s", "As deep as possible first"],
            ["Data structure", "Queue", "Recursion / stack"],
            ["Time (lists)", "$O(n + m)$", "$O(n + m)$"],
            ["Shortest path (unweighted)", "Yes", "No"],
            ["Tree shape", "Short and wide", "Long and deep"],
            ["Typical uses", "Fewest hops, levels", "Cycles, components, topological order"]],
   "keep": "'Fewest flights between two cities' → BFS. 'Does this prerequisite graph have a cycle?' → DFS."},
  {"type": "solve", "title": "Your turn: DFS from A (slide 40)", "needs": ["dfs", "bfs_vs_dfs"], "source": "GR:40",
   "problem": "Same graph as Quest 7's exercise (A–B, A–C, B–D, C–D, C–E, D–F, E–F). Run DFS from A, neighbours alphabetically. Write the visit order, pred[ ] and the deepest call stack." + static(360, 170, draw_graph(PAF, EAF, ring='A')),
   "hints": ["A → B (first neighbour). From B, the only unvisited neighbour is D.", "From D: B is visited, so C. From C: A, D visited, so E.", "From E: F. Then everything returns."],
   "steps": [{"label": "Order", "work": "A, B, D, C, E, F"}, {"label": "pred", "work": "B←A, D←B, C←D, E←C, F←E"},
             {"label": "Stack", "work": "A, B, D, C, E, F: 6 frames at the deepest point."}],
   "answer": "Order **A, B, D, C, E, F**. DFS reaches F with 5 tree edges; BFS needed 3."},
  {"type": "idea", "title": "Connected components", "teaches": ["components"], "needs": ["dfs", "graph_terms"], "viz": fig_comp, "source": "GR:42",
   "lines": ["A **connected component** is a maximal connected piece: you can reach everything inside it, nothing outside.",
             "Loop over all vertices; each time you meet an unvisited one, run DFS (or BFS) from it and add 1 to the count.",
             "Each vertex and edge is touched once overall: $O(n + m)$."],
   "code": "count = 0\nfor each vertex v:\n  if not visited[v]:\n    DFS(v)      // marks one whole component\n    count++"},
  {"type": "idea", "title": "Trees, seen as graphs", "teaches": ["graph_tree"], "needs": ["components", "tree_terms", "graph_terms"], "viz": fig_tree, "source": "GR:43",
   "lines": ["In graph language a **tree** is a graph that is **connected** and has **no cycle** (acyclic). No root is needed.",
             "For n vertices these say the same thing: G is a tree; G is connected with n - 1 edges; G is acyclic with n - 1 edges.",
             "BFS and DFS trees are **spanning trees**: they reach every vertex of a component using n - 1 of its edges.",
             "This is the link back to Quests 1 to 4: a BST is a tree with a root and an order added."]},
  {"type": "quiz", "ids": ["h2", "h3", "h4"]},
  {"type": "cards"}],
 "quiz": [
  Q("h1", "In the DFS from 2, why is 9 reached from 1 and not from 8 as in BFS?", "DFS finishes the whole branch through 3 before returning to 1's next neighbour 9", ["9 has a smaller number than 8", "8 is not adjacent to 9", "DFS visits vertices in increasing order"], "1's neighbours are 2, 3, 7, 9. After the deep dive through 3 returns, 9 is still unvisited, so 1 calls RDFS(9), and 8 is found later from 9.", ["dfs"], "GR:34"),
  Q("h2", "You need the fewest flight changes between two cities. Which search?", "BFS", ["DFS", "Either, both give shortest paths", "Topological sort"], "BFS tree paths are shortest in edges. DFS tree paths can be long (2 to 7 in 5 edges instead of 2).", ["bfs_vs_dfs", "bfs_tree"], "GR:39"),
  Q("h3", "A graph has 9 vertices and edges 0–1, 1–2, 0–2, 2–3, 4–5, 5–6, 7–8. How many connected components?", "3", ["2", "4", "7"], "{0,1,2,3}, {4,5,6}, {7,8}: three DFS calls start in the loop (slide 42).", ["components"], "GR:42"),
  Q("h4", "A connected graph has 8 vertices and 8 edges. Is it a tree?", "No: a tree with 8 vertices has exactly 7 edges, so there is a cycle", ["Yes, because it is connected", "Yes, because it has n edges", "Cannot tell without a drawing"], "Connected + n - 1 edges is a tree. One extra edge always closes a cycle.", ["graph_tree"], "GR:43")],
 "cards": [
  {"front": "DFS: data structure and idea?", "back": "Recursion (call stack). Go to the first unvisited neighbour; at a dead end, return to the caller.", "concepts": ["dfs"]},
  {"front": "How do you count connected components?", "back": "For each unvisited vertex: run DFS from it, count++. O(n + m).", "concepts": ["components"]},
  {"front": "Three equivalent definitions of a tree with n vertices?", "back": "Connected and acyclic; connected with n - 1 edges; acyclic with n - 1 edges.", "concepts": ["graph_tree"]}],
 "recap": {"lines": ["DFS dives deep, backtracks at dead ends, uses the call stack.", "BFS: shortest paths. DFS: structure, cycles, components.", "Components: loop + DFS, O(n + m).", "Tree = connected + acyclic = n - 1 edges."], "teach": "Trace DFS on a 5-vertex graph aloud, naming each frame pushed and popped."}
}
