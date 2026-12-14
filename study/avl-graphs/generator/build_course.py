import json, sys
from c4 import QUESTS
CONCEPTS = [("tree_terms", "Tree words (root, child, leaf, subtree)"), ("height", "Height of a node"), ("bst", "BST rule"), ("bst_insert", "BST insert"), ("degenerate", "Degenerate (lopsided) tree"),
 ("avl_property", "AVL property"), ("balance_factor", "Balance factor"), ("min_nodes", "Fewest nodes N_h"), ("log_height", "AVL height is O(log N)"),
 ("avl_insert", "AVL insertion"), ("four_cases", "Cases LL, LR, RL, RR"), ("single_rotation", "Single rotation"), ("double_rotation", "Double rotation"), ("avl_code", "AVL C++ code"),
 ("graph_def", "G = (V, E)"), ("graph_terms", "Graph words"), ("graph_kinds", "Undirected / directed / weighted"), ("handshake", "Handshake rule"), ("sparse_dense", "Sparse vs dense"),
 ("adj_matrix", "Adjacency matrix"), ("adj_list", "Adjacency list"), ("rep_choice", "Matrix or list?"),
 ("visited", "visited[ ] and traversal"), ("bfs", "BFS"), ("bfs_tree", "dist, pred, BFS tree"), ("bfs_time", "BFS running time"),
 ("dfs", "DFS"), ("bfs_vs_dfs", "BFS vs DFS"), ("components", "Connected components"), ("graph_tree", "Trees as graphs"),
 ("in_out_degree", "Indegree / outdegree"), ("dag", "DAG"), ("topo_sort", "Topological sort (Kahn)"), ("weighted_path", "Why BFS fails with weights"), ("dijkstra", "Dijkstra")]
G = [("Node", "One item in a tree, holding a key and links to its children.", "Quest 1"), ("Root", "The top node of a tree.", "Quest 1"), ("Leaf", "A node with no children.", "Quest 1"),
 ("Subtree", "A node together with everything below it.", "Quest 1"), ("Height", "Edges on the longest path from a node down to a leaf. Leaf 0, empty -1.", "Quest 1"),
 ("BST (binary search tree)", "Binary tree where every left subtree holds smaller keys and every right subtree bigger keys.", "Quest 1"),
 ("Degenerate tree", "A tree that has become a single chain, like a linked list; search O(N).", "Quest 1"),
 ("O( ) (big-O)", "How the work grows with the input size, ignoring constants. O(log N) grows very slowly, O(N) in step with N.", "Quest 1"),
 ("AVL tree", "BST where at every node the subtree heights differ by at most 1 (Adelson-Velsky and Landis).", "Quest 2"),
 ("Balance factor", "height(left) - height(right). Allowed: -1, 0, +1.", "Quest 2"), ("LH / EH / RH", "Left higher (+1), equal height (0), right higher (-1), from slide 24.", "Quest 2"),
 ("N_h", "Fewest nodes in an AVL tree of height h. N_h = N_{h-1} + N_{h-2} + 1.", "Quest 2"),
 ("α (alpha)", "The deepest node whose balance becomes ±2 after an insert: the node we repair.", "Quest 3"),
 ("LL, LR, RL, RR", "The first two turns on the path from α to the new key. Straight (LL, RR): single rotation. Zig-zag (LR, RL): double.", "Quest 3"),
 ("Rotation", "A local relinking of 3 nodes that lowers one side and keeps the BST order. O(1).", "Quest 3"),
 ("k1, k2, k3", "Names Weiss's figures and code give to the nodes taking part in a rotation.", "Quest 3"),
 ("Graph G = (V, E)", "A set of vertices V and a set of edges E, each edge a pair of vertices.", "Quest 5"), ("n, m", "n = number of vertices, m = number of edges.", "Quest 5"),
 ("Degree", "Number of edges at a vertex.", "Quest 5"), ("Path / cycle", "Vertices joined by consecutive edges / a path that returns to its start.", "Quest 5"),
 ("Connected", "A path exists between every pair of vertices.", "Quest 5"), ("Sparse / dense", "Few edges (m near n) / close to the maximum n(n-1)/2.", "Quest 5"),
 ("Θ( ) (big-Theta)", "Grows exactly like, up to constants: both an upper and a lower bound.", "Quest 6"),
 ("Adjacency matrix", "n × n table, A[i][j] = 1 if i and j are joined.", "Quest 6"), ("Adjacency list", "Array of n lists; list i holds the neighbours of i.", "Quest 6"),
 ("Queue (FIFO)", "First in, first out: items leave in the order they arrived.", "Quest 7"), ("BFS", "Breadth-first search: visit by distance from s using a queue.", "Quest 7"),
 ("pred[ ]", "pred[w] = the vertex that discovered w. Following it backwards gives the path.", "Quest 7"),
 ("DFS", "Depth-first search: go deep with recursion, backtrack at dead ends.", "Quest 8"), ("Call stack", "The chain of recursive calls still running; DFS's hidden stack.", "Quest 8"),
 ("Connected component", "A maximal connected piece of a graph.", "Quest 8"), ("Spanning tree", "A tree using edges of the graph that reaches every vertex of a component.", "Quest 8"),
 ("Indegree / outdegree", "Arcs arriving at / leaving a vertex in a directed graph.", "Quest 9"), ("DAG", "Directed acyclic graph: arrows, no directed cycle.", "Quest 9"),
 ("Topological order", "A list of vertices where every arc points forward.", "Quest 9"),
 ("Relax (an edge)", "Check if going through u gives w a cheaper d; if so, update d[w] and pred[w].", "Quest 10"),
 ("Priority queue", "A container that always hands out the smallest item next (usually a heap); O(log n) per operation.", "Quest 10")]
course = {
 "title": "AVL Trees & Graphs", "slug": "cs221-avl-graphs", "theme": "modern", "style": "slides", "focus_minutes": 15, "linear": True,
 "subtitle": "CS 221, Lectures 11 and 12, from zero: balanced trees, then graphs and the algorithms that walk them.",
 "about": "Built from your CS 221 decks '11. AVL tree' and '12. Graphs' (Dr. Muhammad Salman Saeed). Slide numbers are the .pptx slide numbers (no hidden slides). Quest 1 (trees and BSTs) is a bridge that is not in the slides. Diagrams are redrawn from the slides; every example was recomputed. Notes: AVL slide 5's 'Rebalance node 7' means 7 becomes the top of the repaired part (the broken node is 8); AVL slide 18 is blank; Graphs slide 50's C++ code is an image, so it is described, not copied.",
 "sources": [{"id": "AVL", "label": "Lecture 11", "title": "AVL Trees", "unit": "slide"}, {"id": "GR", "label": "Lecture 12", "title": "Graphs", "unit": "slide"}],
 "concepts": [{"id": a, "name": b} for a, b in CONCEPTS],
 "glossary": [{"term": a, "meaning": b, "where": c} for a, b, c in G],
 "quests": QUESTS}
def fixsrc(o):
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k == "source" and isinstance(v, str) and ", " in v: o[k] = v.split(", ")
            else: fixsrc(v)
    elif isinstance(o, list):
        for x in o: fixsrc(x)
fixsrc(course)
json.dump(course, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print("written")
