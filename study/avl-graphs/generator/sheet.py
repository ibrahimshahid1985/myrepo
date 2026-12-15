import html, sys
from draw import *
from q_graph import G10, E10, ADJ10, BFS10, DFS10, PAF, EAF, BFSAF, DFSAF, PDg, EDg, indeg, outdeg, PDAG, EDAG, ADJDAG, PDJ, EDJ, DJ, PC, EC, PT, ET, P6, E6
from q_graph import kahn as _k
e = html.escape
def T(spec): t = build(spec); fix_heights(t); return t

def strip_stages(svg):  # show every stage at once
    return svg.replace(" data-s=", " data-x=")

def seq_grid(states, cols=2, w=170, h=128, dy=26, r=9, size=9):
    """states: list of (tree, highlight_key, caption, red_key)"""
    rows = (len(states) + cols - 1) // cols
    out = ""
    for i, (t, k, cap, bad) in enumerate(states):
        x0, y0 = (i % cols) * (w + 10), (i // cols) * h
        out += rect(x0 + 2, y0 + 2, w - 4, h - 6, "#ffffff", GREY2, 8, 1)
        out += text(x0 + 10, y0 + 18, cap, 10.5, RED2 if bad else NAVY, "start", 700)
        hl = {k: 'green'} if k is not None else {}
        out += draw_tree(t, x0 + 8, y0 + 36, w - 16, dy, r=r, size=size, hl=hl)
    return static(cols * (w + 10), rows * h, out)

def avl_states(keys, t=None):
    res, _ = avl_run(keys, t)
    st = []
    for k, log, tt in res:
        cap = f"+{k}: " + (f"{log[0][0]} at {log[0][1]}" if log else "no rotation")
        st.append((tt, k, cap, bool(log)))
    return st

S = []  # html chunks
K = []  # kinds
class _S(list):
    pass

def H2(t, src=""): K.append((len(S),"h2")); S.append(f"<h2>{t}{f' <span class=src>{src}</span>' if src else ''}</h2>")
def H3(t): S.append(f"<h3>{t}</h3>")
def P(t): S.append(f"<p>{t}</p>")
def UL(items): S.append("<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>")
def KEY(t): S.append(f"<div class=key>{t}</div>")
def TRAP(t): S.append(f"<div class=trap><b>Trap:</b> {t}</div>")
def FIG(svg, cap=""): K.append((len(S),"fig")); S.append(f"<figure>{strip_stages(svg)}{f'<figcaption>{cap}</figcaption>' if cap else ''}</figure>")
def CODE(t): S.append(f"<pre>{e(t)}</pre>")
def TABLE(head, rows, cls=""):
    S.append(f"<div class=tw><table class='{cls}'><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table></div>")
def SOLVED(title, problem, steps, answer):
    s = f"<div class=solved><div class=stag>SOLVED</div><h4>{title}</h4><p class=prob>{problem}</p><ol>" + "".join(f"<li>{x}</li>" for x in steps) + f"</ol><p class=ans><b>Answer:</b> {answer}</p></div>"
    K.append((len(S),"solved")); S.append(s)

# ======================= PART 1: AVL
K.append((len(S),"h1")); S.append("<h1 id=avl>Part 1 · AVL Trees <span class=src>Lecture 11</span></h1>")
H2("1. Definition", "slide 2")
UL(["An <b>AVL tree</b> is a <b>binary search tree</b> (smaller keys left, bigger keys right) in which, <b>for every node</b>, the heights of the left and right subtrees differ by <b>at most 1</b>.",
    "<b>Height</b> = number of edges on the longest path down to a leaf. <b>Height of one node: 0. Height of an empty subtree: −1.</b>",
    "height(node) = 1 + max(height(left), height(right))."])
H2("2. Balance factor", "slide 24")
UL(["Balance factor = height(left) − height(right).",
    "<b>LH</b> = left higher (+1), <b>EH</b> = equal height (0), <b>RH</b> = right higher (−1). <b>±2 = AVL property violated.</b>"])
bad = T((7, (2, 1, (4, 3, 5)), 8)); good = T((5, (2, 1, (4, 3, None)), (8, 7, None)))
FIG(static(360, 150, text(90, 18, "AVL tree", 11, OK, "middle", 700), text(270, 18, "violated at 7", 11, RED2, "middle", 700),
           draw_tree(good, 8, 38, 170, 34, r=10, labels=heights_bf(good, 'bf')), draw_tree(bad, 188, 38, 166, 34, r=10, hl={7: 'red'}, labels=heights_bf(bad, 'bf'))),
    "Slide 2. Small numbers are balance factors. Right tree: at 7, left height 2, right height 0, difference 2.")
SOLVED("Find the broken node (slide 2, right tree)", "Root 7; left child 2 (children 1 and 4; 4 has children 3 and 5); right child 8.",
       ["Leaves 1, 3, 5, 8: height 0.", "Node 4: height 1, balance 0.", "Node 2: height 1 + max(0, 1) = 2, balance 0 − 1 = −1 (OK).", "Node 7: balance = height(2) − height(8) = 2 − 0 = <b>+2</b>."],
       "Node <b>7</b> violates the AVL property.")

H2("3. Fewest nodes in an AVL tree of height h", "slide 3")
P("<b>N<sub>h</sub> = N<sub>h−1</sub> + N<sub>h−2</sub> + 1</b>, with N<sub>0</sub> = 1, N<sub>1</sub> = 2. (Root + skinniest tree of height h−1 + skinniest tree of height h−2.)")
TABLE(["h", "0", "1", "2", "3", "4", "5", "6"], [["N<sub>h</sub>", "1", "2", "4", "7", "12", "20", "33"]])
KEY("N<sub>h</sub> grows exponentially (like Fibonacci), so an AVL tree with N nodes has height <b>O(log N)</b> (at most about 1.44 log<sub>2</sub> N). Search and insert are O(log N).")
SOLVED("Maximum height of an AVL tree with 20 nodes? With 10?", "Use the N<sub>h</sub> table.",
       ["20 nodes: N<sub>5</sub> = 20 ≤ 20 but N<sub>6</sub> = 33 > 20.", "10 nodes: N<sub>3</sub> = 7 ≤ 10 but N<sub>4</sub> = 12 > 10."],
       "20 nodes: height ≤ <b>5</b>. 10 nodes: height ≤ <b>3</b>.")

H2("4. Insertion", "slides 4, 5, 9")
S.append("<ol class=steps><li>Insert the key as a new leaf, exactly as in a BST.</li><li>Only nodes on the <b>path from the new leaf to the root</b> can change balance (only their subtrees changed).</li><li>Walk up that path and check each node's balance factor.</li><li>At the <b>deepest</b> node with ±2 (call it <b>α</b>), do a rotation. One rotation fixes the whole tree; insertion stops.</li></ol>")
KEY("Insertion time: <b>O(log N)</b>. A rotation itself is O(1).")
ins6 = T((5, (2, 1, (4, 3, None)), (8, (7, 6, None), None))); fixed = T((5, (2, 1, (4, 3, None)), (7, 6, 8)))
FIG(static(360, 150, text(90, 18, "insert 6: node 8 is +2", 11, RED2, "middle", 700), text(270, 18, "after rotation at 8", 11, OK, "middle", 700),
           draw_tree(ins6, 8, 38, 170, 30, r=10, hl={6: 'green', 8: 'red'}), draw_tree(fixed, 188, 38, 166, 34, r=10, hl={6: 'green', 7: 'green', 8: 'green'})),
    "Slides 4-5. Nodes 7, 8, 5 are on the path; 8 is the deepest broken node. (Slide 5's 'rebalance node 7' means 7 ends up on top.)")
SOLVED("Insert 6 (slides 4-5)", "Tree 5[2[1, 4[3]], 8[7]]. Insert 6.",
       ["BST insert: 6 &gt; 5 go right, 6 &lt; 8 go left, 6 &lt; 7 go left: 6 becomes the left child of 7.",
        "Walk up the path 6 → 7 → 8 → 5.",
        "Node 7: left height 0, right −1, balance <b>+1</b> (OK).",
        "Node 8: left height 1, right −1, balance <b>+2</b>: broken. Deepest broken node is 8.",
        "Node 5: left height 2 (2-4-3), right height 2, balance 0.",
        "6 is in the <b>left</b> subtree of 8's <b>left</b> child: case <b>LL</b>, single right rotation at 8: 7 moves up with children 6 and 8."],
       "5[2[1, 4[3]], 7[6, 8]]: every balance is now −1, 0 or +1.")

H2("5. The four cases", "slides 6-8")
P("Name the case by the <b>first two steps</b> on the path from α down to the new key.")
TABLE(["Case", "New key went into…", "Fix", "Slide-8 example"],
      [["1 · <b>LL</b>", "left subtree of α's left child", "single <b>right</b> rotation", "30, 20, 10 → 20 is root"],
       ["2 · <b>LR</b>", "right subtree of α's left child", "<b>double</b> rotation", "30, 10, 20 → 20 is root"],
       ["3 · <b>RL</b>", "left subtree of α's right child", "<b>double</b> rotation", "10, 30, 20 → 20 is root"],
       ["4 · <b>RR</b>", "right subtree of α's right child", "single <b>left</b> rotation", "10, 20, 30 → 20 is root"]])
KEY("Straight line (LL, RR) → <b>single</b> rotation. Zig-zag (LR, RL) → <b>double</b> rotation. LL/RR are mirrors, as are LR/RL.")

H2("6. Single rotation (case LL)", "slide 10, Figure 4.31")
f = Fig(360, 168)
f.add(0, node(110, 30, 13, "k2", PINK, RED), node(60, 70, 13, "k1"), line(100, 39, 70, 61, NAVY, 1.6), line(120, 39, 150, 80, NAVY, 1.6),
      line(52, 80, 30, 90, NAVY, 1.6), line(68, 80, 90, 102, NAVY, 1.6), tri(30, 90, 40, 52, "X", PINK, RED), tri(90, 102, 40, 36, "Y"), tri(150, 80, 40, 36, "Z"),
      arrow(180, 80, 205, 80, RED, 2.2),
      node(270, 30, 13, "k1", OK2, OK), node(320, 70, 13, "k2"), line(258, 39, 235, 65, NAVY, 1.6), line(280, 39, 310, 61, NAVY, 1.6),
      line(312, 80, 290, 102, NAVY, 1.6), line(328, 80, 345, 102, NAVY, 1.6), tri(235, 65, 40, 52, "X"), tri(290, 102, 36, 36, "Y", "#fff1b8", "#c08a00"), tri(345, 102, 30, 36, "Z"),
      text(90, 162, "before: k2 broken", 10.5, RED2, "middle", 700), text(290, 162, "after: k1 on top", 10.5, OK, "middle", 700))
FIG(f.render(), "k1 goes up, k2 becomes its right child, <b>Y moves from k1's right to k2's left</b>. Order X &lt; k1 &lt; Y &lt; k2 &lt; Z is kept. RR is the mirror image.")
CODE("""Position SingleRotateWithLeft( Position K2 )   // LL: right rotation
{  Position K1 = K2->Left;
   K2->Left  = K1->Right;     // Y moves across
   K1->Right = K2;
   K2->Height = Max( Height(K2->Left), Height(K2->Right) ) + 1;
   K1->Height = Max( Height(K1->Left), K2->Height ) + 1;
   return K1;  /* New root */  }""")
TRAP("Weiss's name 'RotateWithLeft' means rotate with the left child, which is a <b>right</b> rotation.")

H2("7. Double rotation (cases LR, RL)", "slides 14-16, 32-33")
P("A single rotation fails on a zig-zag: the extra height is in the <b>middle</b> subtree, and a single rotation leaves it at the same depth (slide 14).")
f = Fig(360, 186)
f.add(0, node(100, 26, 13, "k3", PINK, RED), node(55, 62, 13, "k1"), node(85, 98, 13, "k2", "#fff1b8", "#c08a00"),
      line(91, 35, 64, 53, NAVY, 1.6), line(110, 35, 140, 75, NAVY, 1.6), line(47, 72, 30, 88, NAVY, 1.6), line(63, 72, 79, 89, NAVY, 1.6),
      line(77, 108, 65, 126, NAVY, 1.6), line(93, 108, 105, 126, NAVY, 1.6),
      tri(30, 88, 34, 40, "A"), tri(65, 126, 30, 34, "B"), tri(105, 126, 30, 34, "C"), tri(140, 75, 36, 40, "D"), arrow(170, 85, 195, 85, RED, 2.2),
      node(280, 30, 13, "k2", OK2, OK), node(235, 72, 13, "k1"), node(325, 72, 13, "k3"),
      line(270, 39, 244, 63, NAVY, 1.6), line(290, 39, 316, 63, NAVY, 1.6),
      line(228, 82, 215, 98, NAVY, 1.6), line(242, 82, 255, 98, NAVY, 1.6), line(318, 82, 305, 98, NAVY, 1.6), line(332, 82, 345, 98, NAVY, 1.6),
      tri(215, 98, 26, 34, "A"), tri(255, 98, 26, 34, "B"), tri(305, 98, 26, 34, "C"), tri(345, 98, 26, 34, "D"),
      text(90, 180, "before: LR at k3", 10.5, RED2, "middle", 700), text(280, 180, "after: grandchild k2 on top", 10.5, OK, "middle", 700))
FIG(f.render(), "LR = left rotation at k1, then right rotation at k3. <b>The grandchild k2 goes to the top</b>; B goes to k1, C goes to k3. RL is the mirror.")
CODE("""Position DoubleRotateWithLeft( Position K3 )      // LR
{  K3->Left = SingleRotateWithRight( K3->Left );   // rotate at k1
   return SingleRotateWithLeft( K3 );              // rotate at k3
}""")

H3("Mirror images (slides 31, 33)")
CODE("""Position SingleRotateWithRight( Position K1 )   // RR: left rotation
{  Position K2 = K1->Right;
   K1->Right = K2->Left;
   K2->Left  = K1;
   K1->Height = Max( Height(K1->Left), Height(K1->Right) ) + 1;
   K2->Height = Max( Height(K2->Right), K1->Height ) + 1;
   return K2;  /* New root */  }

Position DoubleRotateWithRight( Position K1 )   // RL
{  K1->Right = SingleRotateWithLeft( K1->Right );   // rotate at k3 (right child)
   return SingleRotateWithRight( K1 );              // rotate at k1
}""")
H2("Node structure", "slides 24-26")
CODE("""struct AvlNode
{
    int      Element;
    AvlTree  Left;
    AvlTree  Right;
    int      Height;      // stored in every node
};""")
P("After an insert, if a node's height does not change, nothing above it changes either: done. Otherwise check for an imbalance and choose a single or double rotation (slide 24).")
H2("8. Insert code", "slides 26-29")
CODE("""int Height( Position P ) { return P == NULL ? -1 : P->Height; }

AvlTree Insert( int X, AvlTree T )
{ if ( T == NULL ) { T = new AvlNode; T->Element = X; T->Height = 0;
                     T->Left = T->Right = NULL; }
  else if ( X < T->Element ) {
      T->Left = Insert( X, T->Left );
      if ( Height( T->Left ) - Height( T->Right ) == 2 )
          if ( X < T->Left->Element ) T = SingleRotateWithLeft( T );   // LL
          else                        T = DoubleRotateWithLeft( T );   // LR
  }
  else if ( X > T->Element ) {
      T->Right = Insert( X, T->Right );
      if ( Height( T->Right ) - Height( T->Left ) == 2 )
          if ( X > T->Right->Element ) T = SingleRotateWithRight( T ); // RR
          else                         T = DoubleRotateWithRight( T ); // RL
  }
  T->Height = Max( Height( T->Left ), Height( T->Right ) ) + 1;
  return T;
}""")
UL(["Checks run <b>after</b> the recursive call returns, so the first difference of 2 found is the deepest broken node.", "<code>X &lt; T-&gt;Left-&gt;Element</code> tells LL from LR."])

H2("9. Solved examples", "slides 8, 10-13, 17-23, 37")
SOLVED("Identify the case (slide 8)", "Insert each sequence into an empty AVL tree.",
       ["30, 20, 10: path L, L → <b>LL</b>, single right rotation.", "10, 20, 30: path R, R → <b>RR</b>, single left rotation.",
        "30, 10, 20: path L, R → <b>LR</b>, double rotation.", "10, 30, 20: path R, L → <b>RL</b>, double rotation."],
       "In all four, <b>20 becomes the root</b> with children 10 and 30.")
plain = bst_run([3, 2, 1, 4, 5, 6, 7])
SOLVED("Insert 3, 2, 1, 4, 5, 6, 7 (slides 10-13)", "Without balancing, the BST has height 4 (slide 10). Build the AVL tree.",
       ["+1: node 3 is +2, <b>LL at 3</b> → 2[1, 3].", "+4: no rotation.", "+5: node 3 is −2, <b>RR at 3</b> → 2[1, 4[3, 5]].",
        "+6: root 2 is −2, <b>RR at 2</b> → 4[2[1, 3], 5[ , 6]] (3 moves to 2's right).", "+7: node 5 is −2, <b>RR at 5</b> → 6[5, 7]."],
       "4[2[1, 3], 6[5, 7]]: a perfect tree of height 2.")
FIG(seq_grid(avl_states([3, 2, 1, 4, 5, 6, 7]), cols=3, w=170, h=120, dy=26), "Tree after each insert. Red heading = a rotation happened. Green = the new key.")
SOLVED("Continue with 16, 15, 14, 13, 12, 11, 10, 8, 9 (slides 17-23)", "Start from 4[2[1, 3], 6[5, 7]].",
       ["+16: no rotation.", "+15: <b>RL at 7</b> (R to 16, L to 15) → 15[7, 16].", "+14: <b>RL at 6</b> → 7[6[5], 15[14, 16]].",
        "+13: <b>RR at 4</b> (root) → 7 becomes the root (slide 20).", "+12: <b>LL at 14</b> → 13[12, 14].", "+11: <b>LL at 15</b> → 13 rises.",
        "+10: <b>LL at 12</b> → 11[10, 12].", "+8: no rotation.", "+9: <b>LR at 10</b> (L to 8, R to 9) → 9[8, 10]."],
       "7[4[2[1, 3], 6[5]], 13[11[9[8, 10], 12], 15[14, 16]]], height 4.")
_st = avl_states([16, 15, 14, 13, 12, 11, 10, 8, 9], build((4, (2, 1, 3), (6, 5, 7))))
for _i in range(0, len(_st), 4):
    FIG(seq_grid(_st[_i:_i + 4], cols=2, w=340, h=178, dy=30, r=9, size=9))
SOLVED("Practice from slide 37: 10, 20, 30, 40, 50, 25", "Build the AVL tree.",
       ["+30: <b>RR at 10</b> → 20[10, 30].", "+40: no rotation.", "+50: <b>RR at 30</b> → 20[10, 40[30, 50]].",
        "+25: goes left of 30. Root 20 is −2; path R (40), L (30) → <b>RL at 20</b>: 30 goes to the top, 25 moves under 20."],
       "30[20[10, 25], 40[ , 50]].")
FIG(seq_grid(avl_states([10, 20, 30, 40, 50, 25]), cols=3, w=170, h=120, dy=26))

# ======================= PART 2: GRAPHS
K.append((len(S),"h1")); S.append("<h1 id=graphs>Part 2 · Graphs <span class=src>Lecture 12</span></h1>")
H2("0. Where graphs appear", "slides 2-3")
TABLE(["Application", "Vertices", "Edges", "Typical question"],
      [["Maps / GPS", "junctions", "roads (weighted by distance)", "shortest route from Topi to Peshawar?"],
       ["Social networks", "people", "friendships", "who might you know through a friend?"],
       ["The Internet", "routers", "links", "how does a packet reach a server?"],
       ["Course prerequisites", "courses", "arcs 'must finish first'", "in which order can you take courses?"],
       ["Air flights (slide 3)", "cities", "direct flights (weighted)", "direct flight? path exists? cheapest trip?"],
       ["Wireless stations (slide 3)", "stations", "complete graph, weight = distance", "connect all stations with least transmit power"]])
H2("1. Definition and terms", "slides 4-6")
UL(["<b>G = (V, E)</b>: V = set of vertices, E = set of edges; each edge is a pair (v, w). n = |V|, m = |E|.",
    "<b>Undirected</b>: unordered pairs {v, w}. <b>Directed</b> (digraph): ordered pairs (v, w), an arrow. <b>Weighted</b>: each edge has a cost.",
    "<b>Adjacent</b>: joined by an edge. <b>Incident</b>: an edge is incident on its two ends. <b>Degree</b> deg(v): edges at v.",
    "<b>Path</b>: vertices joined by consecutive edges. <b>Cycle</b>: a path back to its start. <b>Connected</b>: a path between every pair."])
KEY("<b>Handshake rule:</b> Σ deg(v) = 2m (each edge counted at both ends). <b>Max edges:</b> n(n−1)/2. Few edges = <b>sparse</b>; close to the max = <b>dense</b>.")
FIG(static(360, 185, draw_graph(P6, E6)), "Slide 4: V = {a, b, c, d, e, f}, E = {{a,b}, {a,c}, {b,d}, {c,d}, {b,e}, {c,f}, {e,f}}, n = 6, m = 7. Degrees sum to 2+3+3+2+2+2 = 14 = 2m.")

H2("2. Storing a graph", "slides 7-11")
TABLE(["", "Adjacency matrix", "Adjacency list"],
      [["What", "A[n][n], A[i][j] = 1 if i, j joined", "array of n lists; A[i] = neighbours of i"],
       ["Space", "<b>Θ(n²)</b> always", "<b>Θ(n + m)</b>"], ["Edge test (u, v)", "<b>O(1)</b>", "O(deg(u))"],
       ["List neighbours of v", "O(n)", "O(deg(v))"], ["Best for", "dense graphs, many edge tests", "sparse graphs"]])
P("Undirected: the matrix is symmetric and every edge appears <b>twice</b> (2m ones, 2m list entries).")
SOLVED("Count them (slide 10)", "10-vertex lecture graph (below). Count the 1s in the matrix and the entries in all lists.",
       ["Degrees: 0:1, 1:4, 2:3, 3:3, 4:2, 5:2, 6:2, 7:2, 8:3, 9:2. Sum = 24.", "Each edge is stored twice, so 2m = 24."],
       "<b>24</b> ones, <b>24</b> list entries, <b>m = 12</b>.")
SOLVED("Matrix or list? (slide 11)", "Choose for each.",
       ["Road map of Pakistan, 100,000 junctions, 3-5 roads each → very sparse → <b>list</b>.", "100 sensors, almost every pair linked → dense, n² is only 10,000 → <b>matrix</b>.",
        "Millions of 'is u adjacent to v?' queries on a small graph → <b>matrix</b> (O(1) test)."], "List, matrix, matrix.")

H2("3. BFS: breadth-first search", "slides 12-24")
UL(["Visits vertices <b>by distance</b> from s: 1 step, then 2, then 3. Uses a <b>queue</b> (FIFO).", "<b>visited[ ]</b> is needed because graphs have cycles; mark a vertex when it is <b>enqueued</b>.",
    "Records <b>pred[w]</b> (who found w) and <b>dist[w] = dist[v] + 1</b>. The pred edges form the <b>BFS tree</b>; its paths are <b>shortest</b> (fewest edges)."])
SOLVED("Distance from the source (slide 13)", "Source s = 2 in the lecture graph. Distance = number of edges on a shortest path.",
       ["Distance 1: <b>1, 4, 8</b> (neighbours of 2).", "Distance 2: <b>0, 3, 7, 9</b> (new neighbours of 1, 4, 8).", "Distance 3: <b>5, 6</b>."],
       "BFS visits exactly in this order of distance.")
P("<b>Why a queue?</b> FIFO: first discovered, first expanded, so BFS moves outward level by level. <b>Why visited[ ]?</b> Each vertex is enqueued at most once, so cycles cannot cause an infinite loop (slide 14).")
CODE("""BFS(s):
  for each vertex v: visited[v] = false
  Q = empty queue;  visited[s] = true;  enqueue(Q, s)
  while Q is not empty:
      v = dequeue(Q)
      for each w adjacent to v:
          if visited[w] == false:
              visited[w] = true;  pred[w] = v;  enqueue(Q, w)""")
FIG(static(360, 250, draw_graph(G10, E10, ring=2)), "The lecture graph. Adjacency lists: 0:[8] 1:[2,3,7,9] 2:[1,4,8] 3:[1,4,5] 4:[2,3] 5:[3,6] 6:[5,7] 7:[1,6] 8:[0,2,9] 9:[1,8]")
o, d, p = BFS10
_, _, _, fr = bfs(ADJ10, 2)
rows = [["start", "-", "[2]"]] + [[f"dequeue {v}", ", ".join(map(str, new)) or "nothing new", "[" + ", ".join(map(str, q)) + "]"] for v, q, _, _, new in fr[1:]]
SOLVED("BFS from 2 (slides 15-22)", "Neighbours in increasing order.", [
    "Trace:" + "".join([]) + "<div class=tw><table><tr><th>Step</th><th>Newly visited</th><th>Queue after</th></tr>" + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows) + "</table></div>",
    "<div class=tw><table><tr><th>v</th>" + "".join(f"<th>{v}</th>" for v in range(10)) + "</tr><tr><td>pred</td>" + "".join(f"<td>{'-' if p[v] is None else p[v]}</td>" for v in range(10)) + "</tr><tr><td>dist</td>" + "".join(f"<td>{d[v]}</td>" for v in range(10)) + "</tr></table></div>",
    "Path 2 → 6: follow pred back 6 ← 7 ← 1 ← 2, read forwards."],
    "Order 2, 1, 4, 8, 3, 7, 9, 0, 5, 6. Path to 6: <b>2, 1, 7, 6</b> (3 edges).")
FIG(strip_stages(static(360, 250, draw_graph(G10, E10, {v: 'f' for v in range(10)}, ring=2, ecol={(p[v], v): OK for v in range(10) if p[v] is not None}))), "BFS tree (green), slide 22. Distances: 1, 4, 8 at 1; 0, 3, 7, 9 at 2; 5, 6 at 3.")
KEY("<b>BFS time:</b> adjacency list <b>O(n + m)</b> (Σ(deg(v) + 1) = 2m + n); adjacency matrix <b>O(n²)</b> (scan a full row per vertex).")
SOLVED("Running time (slide 23)", "n = 1,000 vertices, m = 2,000 edges. List or matrix, and by how much?",
       ["List: O(n + m), a few thousand steps (exactly n + 2m = 5,000 list scans; slide 23 says about 3,000).", "Matrix: n² = 1,000,000 steps."],
       "The <b>list</b> is a few hundred times faster.")
o2, d2, p2, fr2 = BFSAF
SOLVED("Your turn: BFS from A (slide 24)", "Edges A–B, A–C, B–D, C–D, C–E, D–F, E–F; neighbours alphabetical." + f"<figure>{static(360, 170, draw_graph(PAF, EAF, ring='A'))}</figure>",
       ["Queue: [A] → [B,C] → [C,D] → [D,E] → [E,F] → [F] → [ ]", "dist: A0 B1 C1 D2 E2 F3", "pred: B←A, C←A, D←B, E←C, F←D"],
       "Order <b>A, B, C, D, E, F</b>.")

H2("4. DFS: depth-first search", "slides 25-40")
UL(["Go <b>as deep as possible</b>, then <b>backtrack</b> at a dead end (like a maze).", "Uses <b>recursion</b> (the call stack). pred[w] = v as in BFS.", "Used for cycles, connected components, topological order."])
CODE("""DFS(s):  for each v: visited[v] = false;  pred[s] = -1;  RDFS(s)
RDFS(v):
  visited[v] = true
  for each w adjacent to v:
    if visited[w] == false:
      pred[w] = v;  RDFS(w)""")
od, pd, frd = DFS10
SOLVED("DFS from 2 (slides 27-37)", "Same graph, neighbours in increasing order.",
       ["2 → 1 → 3 → 4 (dead end, back to 3) → 5 → 6 → 7 (dead end; return 7, 6, 5, 3 to 1) → 9 → 8 → 0, then everything returns.",
        "Deepest call stack: 2, 1, 3, 5, 6, 7.",
        "<div class=tw><table><tr><th>v</th>" + "".join(f"<th>{v}</th>" for v in range(10)) + "</tr><tr><td>pred</td>" + "".join(f"<td>{'-' if pd[v] is None else pd[v]}</td>" for v in range(10)) + "</tr></table></div>"],
       "Order <b>2, 1, 3, 4, 5, 6, 7, 9, 8, 0</b>.")
FIG(static(360, 250, draw_graph(G10, E10, {v: 'f' for v in range(10)}, ring=2, ecol={(pd[v], v): "#c08a00" for v in range(10) if pd[v] is not None})), "DFS tree (slide 38): long and deep. Its tree paths are not shortest (2 to 7 takes 5 tree edges; 2, 1, 7 takes 2).")
SOLVED("Your turn: DFS from A (slide 40)", "Same graph as slide 24, neighbours alphabetical.",
       ["A → B → D (B's only new neighbour) → C (D's first unvisited) → E → F.", "pred: B←A, D←B, C←D, E←C, F←E", "Deepest stack: A, B, D, C, E, F (6 frames)."],
       "Order <b>A, B, D, C, E, F</b>. (BFS reached F in 3 edges; DFS used 5.)")
TABLE(["", "BFS", "DFS"], [["Order", "by distance from s", "as deep as possible"], ["Uses", "queue", "recursion / stack"], ["Time (list)", "O(n + m)", "O(n + m)"],
      ["Shortest path (unweighted)", "<b>yes</b>", "no"], ["Typical use", "fewest hops, levels", "cycles, components, topological order"]])
P("Slide 39: <i>fewest flights between two cities</i> → <b>BFS</b>. <i>Does a prerequisite graph contain a cycle?</i> → <b>DFS</b>.")

H3("C++ implementation (slide 41)")
CODE("""void bfs(int s, vector<vector<int>>& adj) {
  int n = adj.size();
  vector<bool> vis(n, false);
  vector<int> pred(n, -1), d(n, -1);
  queue<int> q;
  vis[s] = true; d[s] = 0; q.push(s);
  while (!q.empty()) {
    int v = q.front(); q.pop();
    for (int w : adj[v])
      if (!vis[w]) { vis[w] = true; pred[w] = v; d[w] = d[v] + 1; q.push(w); }
  }
}
void rdfs(int v, vector<vector<int>>& adj, vector<bool>& vis, vector<int>& pred) {
  vis[v] = true;
  for (int w : adj[v])
    if (!vis[w]) { pred[w] = v; rdfs(w, adj, vis, pred); }
}""")
P("adj[v] is the adjacency list of v. Both run in O(n + m). Very deep graphs may overflow the recursion stack: use an explicit stack.")
H2("5. Connected components and trees", "slides 42-43")
CODE("""count = 0
for each vertex v:
  if not visited[v]:
    DFS(v)        // finds 1 component
    count++""")
FIG(static(360, 160, draw_graph(PC, EC)), "Slide 42: <b>3 components</b>: {0,1,2,3}, {4,5,6}, {7,8}. Time O(n + m).")
SOLVED("Count the components (slide 42)", "Vertices 0-8, edges 0-1, 0-2, 1-2, 2-3, 4-5, 5-6, 7-8. Use the loop: for each unvisited v, count++ and DFS(v).",
       ["v = 0 unvisited: count = 1, DFS(0) visits 0, 1, 2, 3.", "v = 1, 2, 3 already visited: skip.",
        "v = 4 unvisited: count = 2, DFS(4) visits 4, 5, 6.", "v = 5, 6 visited: skip.",
        "v = 7 unvisited: count = 3, DFS(7) visits 7, 8.", "v = 8 visited: skip. Every vertex and edge was handled once: O(n + m)."],
       "<b>3 components</b>: {0, 1, 2, 3}, {4, 5, 6}, {7, 8}.")
KEY("A <b>tree</b> is connected and acyclic. For n vertices, equivalent: G is a tree ⇔ connected with exactly <b>n − 1</b> edges ⇔ acyclic with exactly n − 1 edges. BFS/DFS trees are spanning trees.")
FIG(static(360, 150, draw_graph(PT, ET)), "Slide 43.")
SOLVED("Is it a tree? (slide 43)", "The graph above has 7 vertices and 6 edges and is connected.", ["n − 1 = 6 edges.", "Connected."], "<b>Yes</b>, it is a tree.")

H2("6. Directed graphs, DAGs, topological sort", "slides 44-47")
UL(["Arc (u, v) goes from u to v: +1 to <b>outdeg(u)</b>, +1 to <b>indeg(v)</b>. Σ indeg = Σ outdeg = m.",
    "A schedule ('j cannot start until i finishes') needs a <b>DAG</b>: directed acyclic graph. The first task has <b>indegree 0</b>."])
SOLVED("Degree table (slide 44)", "Adj[0]={1,2}, Adj[1]={3}, Adj[2]={1,3}, Adj[3]={4}, Adj[4]={ }." + f"<figure>{static(360, 160, draw_graph(PDg, EDg, directed=True))}</figure>",
       ["outdeg = list lengths.", "indeg = how often each vertex appears inside lists.",
        "<div class=tw><table><tr><th>v</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th></tr><tr><td>indeg</td>" + "".join(f"<td>{indeg[v]}</td>" for v in range(5)) + "</tr><tr><td>outdeg</td>" + "".join(f"<td>{outdeg[v]}</td>" for v in range(5)) + "</tr></table></div>"],
       "Σ indeg = Σ outdeg = m = 6.")
CODE("""Kahn's algorithm:
compute indegree[v] for all v
Q = all vertices with indegree 0
while Q is not empty:
    v = dequeue(Q); output v
    for each arc (v, w):
        indegree[w]--
        if indegree[w] == 0: enqueue(Q, w)
if output has fewer than n vertices: the graph has a cycle""")
KEY("Kahn: O(n + m). <b>Fewer than n vertices output ⇒ the graph has a cycle.</b>")
start, topo, rowsk = _k(ADJDAG)
SOLVED("Topological sort of the course graph (slide 47)", "Arcs PF→OOP, PF→DSA, OOP→DSA, OOP→DB, DSA→DB, DSA→ALG, DB→AI, ALG→AI." + f"<figure>{static(360, 205, draw_graph(PDAG, EDAG, directed=True, r=17, size=9.5))}</figure>",
       ["Start indegrees: " + ", ".join(f"{k} {v}" for k, v in start.items()) + ". Queue [PF].",
        "<div class=tw><table><tr><th>Step</th><th>Dequeue</th><th>Indegree changes</th><th>Queue after</th></tr>" + "".join(f"<tr><td>{i+1}</td><td>{v}</td><td>{', '.join(f'{w} {n}' for w, n in ch) or 'none'}</td><td>[{', '.join(q)}]</td></tr>" for i, (v, ch, q) in enumerate(rowsk)) + "</table></div>"],
       "Output <b>PF, OOP, DSA, DB, ALG, AI</b>. All 6 output, so no cycle.")

H2("7. Dijkstra's algorithm (weighted graphs)", "slides 48-50")
P("BFS counts edges, so it fails when edges have costs: s–u is 1 hop but costs 10, while s–x–u costs 5 + 2 = 7.")
CODE("""Dijkstra(s):
  d[v] = INF for all v;  d[s] = 0
  repeat until all vertices are done:
    u = unfinished vertex with smallest d
    mark u finished
    for each edge (u, w, cost):
      if d[u] + cost < d[w]:
        d[w] = d[u] + cost;  pred[w] = u""")
KEY("Weights must be <b>≥ 0</b>. With a priority queue: <b>O((n + m) log n)</b>. BFS is Dijkstra with all weights = 1.")
dd, dp, dr = DJ
INF = float('inf')
FIG(static(360, 195, draw_graph(PDJ, EDJ, ring='s', weights=True, wpos={('x', 'v'): (190, 115), ('x', 'u'): (115, 100)})), "Slide 48 graph.")
SOLVED("Dijkstra from s (slide 49)", "Find the cheapest cost to every vertex.",
       ["<div class=tw><table><tr><th>Step</th><th>Finish</th>" + "".join(f"<th>{v}</th>" for v in "suvxy") + "</tr>" + "".join(f"<tr><td>{i}</td><td>{u or '-'}</td>" + "".join(f"<td>{'∞' if r[v] == INF else int(r[v])}</td>" for v in "suvxy") + "</tr>" for i, (u, r) in enumerate(dr)) + "</table></div>",
        "Step 2 (finish x = 5): u improves 10 → 7, v gets 14, y gets 7.", "Step 3 (finish u = 7): v improves 14 → 8."],
       "s→x <b>5</b>, s→x→u <b>7</b>, s→x→y <b>7</b>, s→x→u→v <b>8</b>.")

P("<b>C++ version (slide 50)</b> works on an adjacency matrix <code>graph[6][6]</code>: <code>dist[]</code> starts at INT_MAX, <code>Tset[]</code> marks finished vertices, <code>minimumDist</code> picks the unfinished vertex with the smallest dist, then every unfinished neighbour i with <code>dist[m] + graph[m][i] &lt; dist[i]</code> is updated. Scanning for the minimum each round makes this version O(n²).")
H2("8. Summary", "slide 51")
TABLE(["Tool", "Solves", "Uses", "Time"],
      [["BFS", "fewest-edge paths, levels", "queue", "O(n + m)"], ["DFS", "cycles, components, structure", "recursion / stack", "O(n + m)"],
       ["Components", "how many separate pieces", "DFS or BFS loop", "O(n + m)"], ["Topological sort", "valid order of dependent tasks", "queue + indegree", "O(n + m)"],
       ["Dijkstra", "cheapest paths, weights ≥ 0", "priority queue", "O((n + m) log n)"]])

css = """
*{box-sizing:border-box}body{margin:0;background:#f4f5f8;color:#12213f;font:15.5px/1.55 'Segoe UI',Roboto,Helvetica,Arial,sans-serif}
main{max-width:760px;margin:0 auto;padding:18px 14px 60px}
header{background:#2f5bff;color:#fff;border:2px solid #12213f;border-radius:14px;box-shadow:4px 4px 0 #12213f;padding:18px 18px 12px;margin-bottom:18px}
header h1{margin:0 0 6px;font-size:26px;border:0;padding:0;color:#fff}header p{margin:4px 0}header a{color:#fff;font-weight:700}
h1{font-size:23px;margin:34px 0 8px;padding-bottom:6px;border-bottom:3px solid #12213f}
h2{font-size:19px;margin:26px 0 8px}h3{font-size:16px;margin:16px 0 6px}
.src{font-size:12px;font-weight:700;background:#ffc83d;border:1.5px solid #12213f;border-radius:999px;padding:1px 8px;vertical-align:middle;white-space:nowrap}
ul,ol{padding-left:22px;margin:6px 0}li{margin:3px 0}
.key{background:#e6ecff;border-left:5px solid #2f5bff;border-radius:8px;padding:9px 12px;margin:10px 0}
.trap{background:#ffe9ea;border-left:5px solid #e63946;border-radius:8px;padding:9px 12px;margin:10px 0}
figure{margin:12px 0;background:#fff;border:1.5px solid #cfd6e3;border-radius:10px;padding:8px}figure svg{width:100%;height:auto}
figcaption{font-size:13.5px;color:#40527a;margin-top:4px}
pre{background:#12213f;color:#f4f5f8;border-radius:10px;padding:11px 12px;overflow-x:auto;font:12.8px/1.45 Consolas,'Courier New',monospace;margin:10px 0}
code{background:#eef0f4;border-radius:4px;padding:0 4px;font-size:13.5px}
.tw{overflow-x:auto}table{border-collapse:collapse;margin:8px 0;background:#fff;font-size:14px;min-width:100%}
th,td{border:1px solid #cfd6e3;padding:5px 8px;text-align:left;vertical-align:top}th{background:#12213f;color:#fff}
.solved{background:#fff;border:2px solid #12213f;border-radius:12px;box-shadow:4px 4px 0 #1a9a5f;padding:12px 14px;margin:14px 0}
.solved h4{margin:2px 0 6px;font-size:16px}.stag{display:inline-block;background:#1a9a5f;color:#fff;font-size:11px;font-weight:800;letter-spacing:.08em;border-radius:5px;padding:1px 7px}
.prob{color:#40527a;margin:4px 0}.ans{background:#e2f6ea;border-radius:8px;padding:7px 10px;margin:8px 0 0}
.solved figure{border:0;padding:0}
@media print{body{background:#fff}h1,h2,h3{break-after:avoid;page-break-after:avoid}.solved,figure,table,pre{break-inside:avoid}header{box-shadow:none}}
"""
doc = f"""<!DOCTYPE html><html lang=en><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>
<title>AVL Trees &amp; Graphs: quiz sheet</title><style>{css}</style></head><body><main>
<header><h1>AVL Trees &amp; Graphs: quiz sheet</h1><p>CS 221, Lecture 11 (AVL trees) and Lecture 12 (graphs). The important slide content, with every slide example solved.</p>
<p><a href='#avl'>Part 1 · AVL trees</a> &nbsp;·&nbsp; <a href='#graphs'>Part 2 · Graphs</a></p></header>
{''.join(S)}</main></body></html>"""
open(sys.argv[1], "w").write(doc)
if len(sys.argv) > 2:
    kind = dict(K)
    n = len(S)
    def near_solved(i):
        for d in (-1, 1):
            j = i + d
            while 0 <= j < n and kind.get(j) == "fig": j += d
            if 0 <= j < n and kind.get(j) == "solved": return True
        return False
    keep = [i for i in range(n) if kind.get(i) in ("h1", "solved") or (kind.get(i) == "fig" and near_solved(i))]
    # h2 kept only if a solved follows before next h2/h1
    for i in range(n):
        if kind.get(i) == "h2":
            j = i + 1
            while j < n and kind.get(j) not in ("h2", "h1"):
                if kind.get(j) == "solved": keep.append(i); break
                j += 1
    keep.sort()
    num = [0]
    def lab(c):
        if c.startswith("<div class=solved>"):
            num[0] += 1
            return c.replace("<div class=stag>SOLVED</div>", f"<div class=stag>EXAMPLE {num[0]}</div>", 1)
        return c
    body = "".join(lab(S[i]) for i in keep)
    ex = doc.replace("".join(S), body).replace("AVL Trees &amp; Graphs: quiz sheet", "AVL Trees &amp; Graphs: worked examples").replace(
        "The important slide content, with every slide example solved.", f"Every worked example from the slides, solved step by step ({num[0]} examples).")
    open(sys.argv[2], "w").write(ex)
    print("examples", num[0], len(ex)//1024, "KB")
print(len(doc) // 1024, "KB")
