from draw import *

def T(spec): t = build(spec); fix_heights(t); return t

# ---------- Q1 figures
tree7 = T((8, (4, (2, None, None), (6, 5, 7)), (12, 10, 14)))
fig_terms = Fig(360, 205, "One tree, five words")
fig_terms.add(0, draw_tree(tree7, 20, 40, 320, 42))
fig_terms.add(1, tag(268, 40, "root", RED), arrow(252, 40, 232, 40, RED, 1.6))
fig_terms.cap(1, "The **root** is the single node at the top. Every search starts here.")
fig_terms.add(2, tag(30, 82, "parent", BLUE), tag(38, 146, "child", BLUE))
fig_terms.cap(2, "4 is the parent of 2 and 6. They are its children (at most two each: left and right).")
fig_terms.add(3, rect(4, 66, 196, 122, "none", OK, 10, 2, dash=True), text(102, 201, "left subtree of 8", 10, OK, "middle", 700))
fig_terms.cap(3, "A subtree is a node with everything below it. 4, 2, 6, 5, 7 is the left subtree of 8.")
fig_terms.add(4, tag(300, 175, "leaves", "#c08a00"))
fig_terms.cap(4, "Leaves have no children: 2, 5, 7, 10, 14.")
fig_terms = fig_terms.render().replace("**", "")

tree_h = T((5, (2, 1, (4, 3, None)), (8, 7, None)))
fig_height = Fig(360, 165, "Height: count edges down to the deepest leaf")
fig_height.add(0, draw_tree(tree_h, 30, 34, 300, 38))
labs = heights_bf(tree_h)
fig_height.add(1, draw_tree(tree_h, 30, 34, 300, 38, hl={1: 'green', 3: 'green', 7: 'green'}, labels={1: "h0", 3: "h0", 7: "h0"}))
fig_height.cap(1, "Leaves have height 0: there are no edges below them.")
fig_height.add(2, draw_tree(tree_h, 30, 34, 300, 38, hl={4: 'gold', 8: 'gold'}, labels={1: "h0", 3: "h0", 7: "h0", 4: "h1", 8: "h1"}))
fig_height.cap(2, "One step up: height = 1 + the taller child. 4 and 8 have height 1.")
fig_height.add(3, draw_tree(tree_h, 30, 34, 300, 38, hl={2: 'blue', 5: 'red'}, labels=labs))
fig_height.cap(3, "2 has height 2 (via 4 then 3). The root 5 has height 3. An empty subtree counts as -1, so the formula still works for a leaf: 1 + max(-1, -1) = 0.")
fig_height = fig_height.render()

bst = T((5, (3, 1, 4), (8, 7, 9)))
fig_bst = Fig(360, 130, "Searching for 7 in a BST")
fig_bst.add(0, draw_tree(bst, 30, 34, 300, 42))
fig_bst.add(1, draw_tree(bst, 30, 34, 300, 42, hl={5: 'gold'}), text(330, 40, "7 > 5: go right", 10, RED2, "end", 700))
fig_bst.cap(1, "Compare 7 with the root 5. 7 is bigger, so it can only be in the right subtree. The whole left half is skipped.")
fig_bst.add(2, draw_tree(bst, 30, 34, 300, 42, hl={5: 'grey', 8: 'gold'}), rect(220, 30, 115, 16, "#fff", None, 0, 0), text(330, 40, "7 < 8: go left", 10, RED2, "end", 700))
fig_bst.cap(2, "Compare with 8. 7 is smaller, go left.")
fig_bst.add(3, draw_tree(bst, 30, 34, 300, 42, hl={5: 'grey', 8: 'grey', 7: 'green'}), rect(220, 30, 115, 16, "#fff", None, 0, 0), text(330, 40, "found in 3 steps", 10, OK, "end", 700))
fig_bst.cap(3, "Found. Each comparison drops one level, so a search costs at most height + 1 comparisons.")
fig_bst = fig_bst.render()

seq = [3, 2, 1, 4, 5, 6, 7]
fr = []
t = None
for i, k in enumerate(seq):
    t = bst_insert(t, k)
    fr.append((draw_tree(copy(t), 20, 40, 320, 30, hl={k: 'green'}), f"Insert {k}: " + ("it becomes the root." if i == 0 else f"walk down comparing, attach {k} as a new leaf where you fall off.")))
fig_bstins = frames_svg(360, 300, fr, "BST insert 3, 2, 1, 4, 5, 6, 7 (no balancing)")

stick = T((1, None, (2, None, (3, None, (4, None, (5, None, (6, None, 7)))))))
bushy = T((4, (2, 1, 3), (6, 5, 7)))
fig_degen = Fig(360, 250, "Same 7 keys, two shapes")
fig_degen.add(0, text(90, 36, "insert 1,2,3,...,7", 10.5, RED2, "middle", 700), text(270, 36, "insert 4,2,6,1,3,5,7", 10.5, OK, "middle", 700))
fig_degen.add(1, draw_tree(stick, 10, 52, 170, 28, r=10, hl={7: 'red'}), text(90, 245, "height 6: a linked list", 10.5, RED2, "middle", 700))
fig_degen.cap(1, "Sorted input: every key is bigger than the last, so it always goes right. Finding 7 takes 7 comparisons.")
fig_degen.add(2, draw_tree(bushy, 190, 70, 160, 45, r=11, hl={7: 'green'}), text(270, 245, "height 2: bushy", 10.5, OK, "middle", 700))
fig_degen.cap(2, "Same keys, better order: height 2, finding any key takes at most 3 comparisons.")
fig_degen = fig_degen.render()

# ---------- Q2 figures
good = T((5, (2, 1, (4, 3, None)), (8, 7, None)))
bad = T((7, (2, 1, (4, 3, 5)), 8))
fig_avl = Fig(360, 175, "AVL or not? Check every node")
fig_avl.add(0, text(90, 36, "tree A", 11, NAVY, "middle", 700), text(270, 36, "tree B", 11, NAVY, "middle", 700),
            draw_tree(good, 8, 56, 170, 36, r=10), draw_tree(bad, 188, 56, 166, 36, r=10))
fig_avl.add(1, draw_tree(good, 8, 56, 170, 36, r=10, hl={5: 'green', 2: 'green', 8: 'green', 4: 'green'}, labels=heights_bf(good, 'bf')))
fig_avl.cap(1, "Tree A: at every node, left height minus right height is -1, 0 or +1. It is an AVL tree.")
fig_avl.add(2, draw_tree(bad, 188, 56, 166, 36, r=10, hl={7: 'red'}, labels=heights_bf(bad, 'bf')))
fig_avl.cap(2, "Tree B: at 7 the left subtree has height 2 and the right subtree (just 8) height 0. The difference is 2, so B is not AVL (slide 2).")
fig_avl = fig_avl.render()

fr = []
mins = [T(0), T((0, 1, None)), T((0, (1, 2, None), 3)), T((0, (1, (2, 3, None), 4), (5, 6, None)))]
# relabel for display: plain circles
def blank_tree(t, x0, y0, w, dy, r=9, col=None):
    pos = layout(t, x0, y0, w, dy); out = ""
    def go(n):
        nonlocal out
        if n is None: return
        for c in (n.l, n.r):
            if c: out += line(*pos[n.k], *pos[c.k], NAVY, 1.6)
        go(n.l); go(n.r)
    go(t)
    for k, (x, y) in pos.items(): out += circle(x, y, r, col or "#ffffff", NAVY, 1.6, True)
    return out
fig_min = Fig(360, 170, "The skinniest AVL tree of each height")
xs = [(10, 40), (55, 60), (125, 90), (225, 125)]
names = ["N0 = 1", "N1 = 2", "N2 = 4", "N3 = 7"]
fig_min.add(0, blank_tree(mins[0], 10, 50, 40, 32))
fig_min.add(0, text(30, 160, names[0], 11, INK, "middle", 700))
fig_min.cap(0 + 1, "Height 0: one node. Height 1: a root and one child, 2 nodes.")
fig_min.add(1, blank_tree(mins[1], 55, 50, 60, 32), text(85, 160, names[1], 11, INK, "middle", 700))
fig_min.add(2, blank_tree(mins[2], 125, 50, 90, 32), text(170, 160, names[2], 11, INK, "middle", 700))
fig_min.cap(2, "Height 2: a root, the skinniest height-1 tree on one side, the skinniest height-0 tree on the other: 2 + 1 + 1 = 4.")
fig_min.add(3, blank_tree(mins[3], 225, 50, 130, 32), text(290, 160, names[3], 11, INK, "middle", 700))
fig_min.cap(3, "Height 3: root + N2 + N1 = 1 + 4 + 2 = 7 (slide 3). The pattern: one subtree is one shorter than the other.")
fig_min = fig_min.render()

# ---------- Q3 figures
orig = T((5, (2, 1, (4, 3, None)), (8, 7, None)))
ins6 = T((5, (2, 1, (4, 3, None)), (8, (7, 6, None), None)))
fixed = T((5, (2, 1, (4, 3, None)), (7, 6, 8)))
fr = [
 (draw_tree(orig, 20, 40, 320, 40), "The AVL tree from slide 4. Now insert 6."),
 (draw_tree(ins6, 20, 40, 320, 40, hl={6: 'green'}), "Step 1, plain BST insert: 6 < 8, go left to 7; 6 < 7, so 6 becomes the left child of 7."),
 (draw_tree(ins6, 20, 40, 320, 40, hl={6: 'green', 7: 'gold', 8: 'gold', 5: 'gold'}, labels=heights_bf(ins6, 'bf')), "Step 2: only nodes on the path 6 → 7 → 8 → 5 changed height. Walk back up and check each balance."),
 (draw_tree(ins6, 20, 40, 320, 40, hl={6: 'green', 8: 'red'}, labels={8: "+2"}), "Step 3: the deepest broken node is 8 (left height 1, right height -1). Call it α."),
 (draw_tree(fixed, 20, 40, 320, 40, hl={6: 'green', 7: 'green', 8: 'green'}, labels=heights_bf(fixed, 'bf')), "Step 4: rotate at 8: 7 moves up, 8 becomes its right child. Every node is back in -1..+1. (Slide 5 says 'rebalance node 7': it means 7 is the new top of that part.)"),
]
fig_ins = frames_svg(360, 280, fr, "AVL insert = BST insert + repair")

def mini(spec, x0, label, color):
    t = T(spec); return draw_tree(t, x0, 52, 80, 30, r=10) + text(x0 + 40, 140, label, 10.5, color, "middle", 700)
fig_cases = Fig(360, 150, "The four shapes after an insert (α = 30 or 10)")
fig_cases.add(1, mini((30, (20, 10, None), None), 2, "LL", RED2))
fig_cases.cap(1, "LL: inserted into the Left subtree of the Left child (30, 20, 10).")
fig_cases.add(2, mini((10, None, (20, None, 30)), 92, "RR", RED2))
fig_cases.cap(2, "RR: Right subtree of the Right child (10, 20, 30). LL and RR are mirror images.")
fig_cases.add(3, mini((30, (10, None, 20), None), 182, "LR", BLUE))
fig_cases.cap(3, "LR: Right subtree of the Left child (30, 10, 20). A zig-zag.")
fig_cases.add(4, mini((10, None, (30, 20, None)), 272, "RL", BLUE))
fig_cases.cap(4, "RL: Left subtree of the Right child (10, 30, 20). The other zig-zag. LR and RL are mirrors.")
fig_cases = fig_cases.render()

fig_single = Fig(360, 175, "Single rotation for case LL (Figure 4.31, slide 10)")
fig_single.add(0, node(110, 40, 13, "k2", PINK, RED), node(60, 80, 13, "k1"), line(100, 49, 70, 71, NAVY, 1.6), line(120, 49, 150, 90, NAVY, 1.6),
               line(52, 90, 30, 100, NAVY, 1.6), line(68, 90, 90, 112, NAVY, 1.6),
               tri(30, 100, 40, 60, "X", PINK, RED), tri(90, 112, 40, 40, "Y"), tri(150, 90, 40, 40, "Z"))
fig_single.cap(1, "Before: k2 is broken. The new key landed in X, the left subtree of its left child k1, so X hangs one level too low.")
fig_single.add(1, arrow(180, 90, 205, 90, RED, 2.2))
fig_single.add(2, node(270, 40, 13, "k1", OK2, OK), node(320, 80, 13, "k2"), line(258, 49, 235, 75, NAVY, 1.6), line(280, 49, 310, 71, NAVY, 1.6),
               line(312, 90, 290, 112, NAVY, 1.6), line(328, 90, 345, 112, NAVY, 1.6),
               tri(235, 75, 40, 60, "X"), tri(290, 112, 36, 40, "Y", "#fff1b8", "#c08a00"), tri(345, 112, 30, 40, "Z"))
fig_single.cap(2, "After: lift k1 up, k2 drops to its right. X rises one level, Z sinks one, heights match again.")
fig_single.cap(3, "Y changes parent: it was k1's right subtree, it becomes k2's left subtree. Its keys lie between k1 and k2, so the BST order X < k1 < Y < k2 < Z is kept.")
fig_single.add(3, text(290, 170, "Y moves across", 10, "#c08a00", "middle", 700))
fig_single = fig_single.render()

# worked 3..7
r, _ = avl_run([3, 2, 1, 4, 5, 6, 7])
fr = []
for k, log, tt in r:
    msg = f"Insert {k}: " + (f"{log[0][0]} case at {log[0][1]}, single rotation." if log else "still balanced, nothing to do.")
    lab = {}
    fr.append((draw_tree(tt, 20, 40, 320, 40, hl={k: 'green'}), msg))
fig_w1 = frames_svg(360, 250, fr, "AVL insert 3, 2, 1, 4, 5, 6, 7 (slides 11-13)")

# ---------- Q4
fr = [
 (draw_tree(T((30, (10, None, 20), None)), 60, 50, 240, 45, hl={30: 'red'}, labels={30: "+2"}), "Insert 30, 10, 20. Node 30 is broken: left height 1, right height -1. The path from 30 goes Left then Right: case LR."),
 (draw_tree(T((10, None, (30, 20, None))), 60, 50, 240, 45, hl={10: 'red'}, labels={10: "-2"}), "Try one single rotation at 30 anyway: 10 rises, 30 drops right, 20 moves across to 30's left. Now 10 is broken the other way (-2)."),
 (draw_tree(T((20, 10, 30)), 60, 50, 240, 45, hl={20: 'green', 10: 'green', 30: 'green'}, labels={20: "0"}), "The middle key 20 was trapped in the middle subtree (Y). Only lifting 20 itself to the top fixes it: that is the double rotation."),
]
fig_fail = frames_svg(360, 230, fr, "Why one rotation fails for a zig-zag (slide 14)")

fig_double = Fig(360, 190, "Double rotation for case LR (Figure 4.35, slide 15)")
fig_double.add(0, node(100, 34, 13, "k3", PINK, RED), node(55, 72, 13, "k1"), node(85, 110, 13, "k2", "#fff1b8", "#c08a00"),
               line(91, 43, 64, 63, NAVY, 1.6), line(110, 43, 140, 85, NAVY, 1.6), line(47, 82, 30, 98, NAVY, 1.6), line(63, 82, 79, 99, NAVY, 1.6),
               line(77, 120, 65, 140, NAVY, 1.6), line(93, 120, 105, 140, NAVY, 1.6),
               tri(30, 98, 34, 44, "A"), tri(65, 140, 30, 40, "B"), tri(105, 140, 30, 40, "C"), tri(140, 85, 36, 44, "D"))
fig_double.cap(1, "Before: k3 is broken. The new key went into k2's subtree (B or C), which is the RIGHT child of k3's LEFT child k1.")
fig_double.add(1, arrow(170, 95, 195, 95, RED, 2.2), text(182, 84, "2 turns", 9.5, RED2, "middle", 700))
fig_double.add(2, node(280, 40, 13, "k2", OK2, OK), node(235, 85, 13, "k1"), node(325, 85, 13, "k3"),
               line(270, 49, 244, 76, NAVY, 1.6), line(290, 49, 316, 76, NAVY, 1.6),
               line(228, 95, 215, 112, NAVY, 1.6), line(242, 95, 255, 112, NAVY, 1.6), line(318, 95, 305, 112, NAVY, 1.6), line(332, 95, 345, 112, NAVY, 1.6),
               tri(215, 112, 26, 40, "A"), tri(255, 112, 26, 40, "B"), tri(305, 112, 26, 40, "C"), tri(345, 112, 26, 40, "D"))
fig_double.cap(2, "After: k2, the grandchild, goes to the top, k1 to its left, k3 to its right. B goes to k1, C goes to k3.")
fig_double.cap(3, "How: first a single rotation at k1 (left), which turns the zig-zag into an LL shape, then a single rotation at k3 (right). The order A < k1 < B < k2 < C < k3 < D is kept.")
fig_double = fig_double.render()

r2, _ = avl_run([16, 15, 14, 13, 12, 11, 10, 8, 9], build((4, (2, 1, 3), (6, 5, 7))))
fr = [(draw_tree(T((4, (2, 1, 3), (6, 5, 7))), 10, 36, 340, 34, r=10, size=10), "Start: the perfect tree from Quest 3's worked example (slide 17).")]
for k, log, tt in r2:
    msg = f"Insert {k}: " + (f"{log[0][0]} case at node {log[0][1]}, " + ("double rotation." if log[0][0] in ("LR", "RL") else "single rotation.") if log else "no node is broken, nothing to do.")
    fr.append((draw_tree(tt, 10, 36, 340, 34, r=10, size=10, hl={k: 'green'}), msg))
fig_w2 = frames_svg(360, 270, fr, "Insert 16, 15, 14, 13, 12, 11, 10, 8, 9")
LOG2 = [(k, log) for k, log, _ in r2]

r3, t3 = avl_run([10, 20, 30, 40, 50, 25])
fig_prac = frames_svg(360, 220, [(draw_tree(tt, 30, 40, 300, 42, hl={k: 'green'}), f"Insert {k}: " + (f"{log[0][0]} at {log[0][1]}." if log else "balanced.")) for k, log, tt in r3], "Practice: 10, 20, 30, 40, 50, 25")
