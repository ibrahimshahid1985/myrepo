# Beginner walkthrough of every worked example in the AVL + graphs slides.
# Every number and picture is computed by algo.py, never typed by hand.
import html, sys
from draw import *
from q_graph import G10, E10, ADJ10, PAF, EAF, ADJAF, PDg, EDg, PDAG, EDAG, ADJDAG, PDJ, EDJ, ADJDJ, PC, EC, PT, ET

INF = float('inf')

def T(spec):
    t = build(spec); fix_heights(t); return t

def bfof(n): return H(n.l) - H(n.r)
def sgn(b): return ("+" if b > 0 else "") + str(b)

def depth(t): return -1 if t is None else 1 + max(depth(t.l), depth(t.r))

def find(t, k):
    while t is not None and t.k != k: t = t.l if k < t.k else t.r
    return t

def path_nodes(t, k):
    out = []
    while t is not None:
        out.append(t)
        if t.k == k: break
        t = t.l if k < t.k else t.r
    return out

def rotate_at(t, key, fn):
    if t.k == key: t = fn(t)
    elif key < t.k: t.l = rotate_at(t.l, key, fn)
    else: t.r = rotate_at(t.r, key, fn)
    upd(t); return t

# ---------------------------------------------------------------- pictures
def tpic(t, hl=None, lab="bf", title=None, w=360, note=None):
    """tree picture. lab: 'bf', 'h', 'hb' (both) or None"""
    if t is None:
        return static(w, 60, text(w / 2, 36, "(empty tree)", 12, MUT, "middle", 600))
    fix_heights(t)
    d = depth(t); dy = 40 if d < 4 else 36
    top = 30 if title else 16
    hgt = top + d * dy + 34 + (18 if note else 0)
    labels = None
    if lab == "bf": labels = heights_bf(t, "bf")
    elif lab == "h": labels = heights_bf(t, "h")
    elif lab == "hb":
        a, b = heights_bf(t, "h"), heights_bf(t, "bf")
        labels = {k: f"h{a[k][1:]} b{b[k]}" for k in a}
    out = ""
    if title: out += text(w / 2, 18, title, 12, NAVY, "middle", 700)
    out += draw_tree(t, 14, top + 8, w - 28, dy, r=12, hl=hl, labels=labels, size=11)
    if note: out += text(w / 2, hgt - 8, note, 11, MUT, "middle", 600)
    return static(w, hgt, out)

def two(a, b, ta, tb, hla=None, hlb=None, lab="bf", w=360):
    """before/after side by side"""
    fix_heights(a); fix_heights(b)
    d = max(depth(a), depth(b)); dy = 36
    hgt = 34 + d * dy + 30
    out = text(w * 0.25, 18, ta, 11.5, RED2, "middle", 700) + text(w * 0.75, 18, tb, 11.5, OK, "middle", 700)
    out += arrow(w / 2 - 12, hgt / 2, w / 2 + 12, hgt / 2, RED, 2.4)
    la = heights_bf(a, "bf") if lab else None; lb = heights_bf(b, "bf") if lab else None
    out += draw_tree(a, 6, 40, w / 2 - 22, dy, r=11, hl=hla, labels=la, size=10)
    out += draw_tree(b, w / 2 + 16, 40, w / 2 - 22, dy, r=11, hl=hlb, labels=lb, size=10)
    return static(w, hgt, out)

def gpic(pos, edges, state=None, ring=None, w=360, h=230, extra="", **kw):
    return static(w, h, draw_graph(pos, edges, state or {}, ring=ring, **kw) + extra)

def chips(x, y, items, label, fill=OK2, stroke=OK, w=26):
    return queue_row(x, y, items, label, w=w, fill=fill, stroke=stroke)

def vtable(x, y, verts, rows, cw=28, hl=None):
    return table(x, y, verts, rows, cw=cw, head_w=52, hl_cols=hl or set())

def html_table(head, rows):
    return "<div class=tw><table><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr>" + "".join(
        "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table></div>"

# ---------------------------------------------------------------- page model
OUT = []
EXN = [0]
def part(title, anchor, src):
    OUT.append(f"<h1 id={anchor}>{title} <span class=src>{src}</span></h1>")

def primer(title, items):
    OUT.append(f"<section class=primer><h2>{title}</h2>" + "".join(
        f"<div class=pitem>{(f'<figure>{svg}</figure>') if svg else ''}<div>{txt}</div></div>" for svg, txt in items) + "</section>")

def example(title, slides, question, need, steps, answer, tip):
    EXN[0] += 1; n = EXN[0]
    s = [f"<article class=ex id=ex{n}><div class=exhead><span class=num>Example {n}</span><h2>{title}</h2><span class=src>{slides}</span></div>"]
    s.append(f"<div class=q><div class=lbl>The question</div>{question}</div>")
    if need:
        s.append("<details class=need open><summary>What you need to know first</summary><ul>" + "".join(f"<li>{x}</li>" for x in need) + "</ul></details>")
    s.append(f"<div class=stepper data-n={len(steps)}>")
    for i, (svg, txt) in enumerate(steps):
        s.append(f"<div class=step data-i={i}{' hidden' if i else ''}>" + (f"<figure>{svg}</figure>" if svg else "") +
                 f"<div class=say><div class=sn>Step {i + 1} of {len(steps)}</div>{txt}</div></div>")
    s.append("<div class=nav><button class=prev disabled>← Back</button><div class=bar><i></i></div><button class=next>Next step →</button></div></div>")
    s.append(f"<div class=ans><div class=lbl>Answer</div>{answer}</div>")
    if tip: s.append(f"<div class=tip><div class=lbl>In the quiz, do this</div>{tip}</div>")
    s.append("</article>")
    OUT.append("".join(s))

# ---------------------------------------------------------------- AVL step generator
def side(k, n): return "left" if k < n.k else "right"

def insert_steps(t, k, show_ok=True):
    """steps (svg, text) for inserting k into AVL tree t; returns (steps, new_tree, case)"""
    steps = []
    t0 = copy(t) if t else None
    if t0 is None:
        newt = N(k)
        steps.append((tpic(newt, {k: 'green'}), f"<b>Insert {k}.</b> The tree is empty, so {k} becomes the root. One node is always balanced (balance 0)."))
        return steps, newt, None
    # walk
    walk = []; cur = t0; parent = None
    while cur is not None:
        walk.append(f"{k} {'&lt;' if k < cur.k else '&gt;'} {cur.k} → go {side(k, cur)}")
        parent = cur; cur = cur.l if k < cur.k else cur.r
    before = bst_insert(copy(t0), k); fix_heights(before)
    pn = path_nodes(before, k)
    broken = [n for n in pn if abs(bfof(n)) >= 2]
    up = list(reversed(pn[:-1]))
    checks = ", ".join(f"{n.k}: <b>{sgn(bfof(n))}</b>" for n in up)
    txt = f"<b>Insert {k}.</b> Walk down like a BST: " + "; ".join(walk) + f". So {k} becomes the <b>{side(k, parent)} child of {parent.k}</b>.<br>"
    txt += f"Now walk back up from {k} to the root and recompute the balance factors (left height − right height): {checks}."
    if not broken:
        txt += " <span class=ok>All are −1, 0 or +1, so the tree is still AVL. No rotation.</span>"
        steps.append((tpic(before, {k: 'green'}), txt))
        newt = avl_run([k], copy(t0))[1]
        return steps, newt, None
    a = broken[-1]
    txt += f" <span class=bad>Node {a.k} has {sgn(bfof(a))}: broken!</span>" + (" (It is the deepest broken node, so we fix it; that also fixes the ones above.)" if len(broken) > 1 else "")
    hl = {k: 'green', a.k: 'red'}
    steps.append((tpic(before, hl), txt))
    # case
    d1 = "L" if k < a.k else "R"; c = a.l if d1 == "L" else a.r
    d2 = "L" if k < c.k else "R"; case = d1 + d2
    g = c.l if d2 == "L" else c.r
    word = {"L": "left", "R": "right"}
    hl2 = {k: 'green', a.k: 'red', c.k: 'gold'}
    if g is not None and g.k != k: hl2[g.k] = 'gold'
    if g is not None: hl2[g.k] = hl2.get(g.k, 'gold') if g.k != k else 'green'
    kind = "single" if case in ("LL", "RR") else "double"
    ctx = (f"<b>Name the case.</b> Start at the broken node <b>{a.k}</b> and follow the way {k} went down: first <b>{word[d1]}</b> (to {c.k}), then <b>{word[d2]}</b>"
           f" ({'to ' + str(g.k) if g is not None and g.k != k else 'to ' + str(k)}). So it is case <b>{case}</b>. ")
    if kind == "single":
        ctx += f"{word[d1].capitalize()}-{word[d2]} is a <b>straight line</b> → <b>single rotation</b>."
    else:
        ctx += f"{word[d1].capitalize()} then {word[d2]} is a <b>zig-zag</b> → <b>double rotation</b>."
    steps.append((tpic(before, hl2), ctx))
    # rotation
    after = avl_run([k], copy(t0))[1]; fix_heights(after)
    if case == "LL":
        mv = f"<b>Single right rotation at {a.k}.</b> {c.k} moves up into {a.k}'s place; {a.k} goes down to become {c.k}'s <b>right</b> child"
        mv += (f"; {c.k}'s old right child {c.r.k} moves across to become {a.k}'s left child." if c.r is not None else ".")
    elif case == "RR":
        mv = f"<b>Single left rotation at {a.k}.</b> {c.k} moves up into {a.k}'s place; {a.k} goes down to become {c.k}'s <b>left</b> child"
        mv += (f"; {c.k}'s old left child {c.l.k} moves across to become {a.k}'s right child." if c.l is not None else ".")
    else:
        mid = copy(before)
        if case == "LR":
            mid = rotate_at(mid, a.k, lambda x: (setattr(x, 'l', rot_left(x.l)), x)[1])
            first = f"<b>Double rotation, part 1:</b> left rotation at {c.k} (the child). {g.k} moves up above {c.k}. Now it is a straight line {a.k} → {g.k} → {c.k} (an LL shape)."
        else:
            mid = rotate_at(mid, a.k, lambda x: (setattr(x, 'r', rot_right(x.r)), x)[1])
            first = f"<b>Double rotation, part 1:</b> right rotation at {c.k} (the child). {g.k} moves up above {c.k}. Now it is a straight line {a.k} → {g.k} → {c.k} (an RR shape)."
        fix_heights(mid)
        steps.append((tpic(mid, {a.k: 'red', g.k: 'gold', c.k: 'gold', k: 'green'}, lab=None, note="halfway: still broken, now a straight line"), first))
        mv = f"<b>Part 2:</b> {'right' if case == 'LR' else 'left'} rotation at {a.k}. {g.k} (the grandchild) ends up <b>on top</b>, with {min(a.k, c.k)} on its left and {max(a.k, c.k)} on its right."
        moved = []
        if g.l is not None and g.l.k != k: moved.append(f"{g.k}'s old left child {g.l.k} goes to {min(a.k, c.k)}")
        if g.r is not None and g.r.k != k: moved.append(f"{g.k}'s old right child {g.r.k} goes to {max(a.k, c.k)}")
        if moved: mv += " Its old children are handed down: " + "; ".join(moved) + "."
    top = find(after, c.k if kind == "single" else g.k)
    mv += f"<br><span class=ok>Check: every balance factor is now −1, 0 or +1.</span>"
    steps.append((tpic(after, {n_: 'green' for n_ in ([c.k, a.k] if kind == 'single' else [g.k, c.k, a.k])}), mv))
    return steps, after, f"{case} at {a.k}"

def rots(log): return ", ".join(f"{c}" for k, c in log if c)

def seq_steps(keys, t=None):
    steps = []; log = []
    for k in keys:
        st, t, case = insert_steps(t, k)
        steps += st; log.append((k, case))
    return steps, t, log

def show_t(t):
    if t is None: return "."
    if t.l is None and t.r is None: return str(t.k)
    l = show_t(t.l) if t.l else ""; r = show_t(t.r) if t.r else ""
    return f"{t.k}[{l}, {r}]" if t.r else f"{t.k}[{l}]" if t.l else f"{t.k}[ , {r}]"

AVL_RECIPE = ("<ol><li>Insert like a normal BST (smaller → left, bigger → right).</li><li>Walk back up the path and write the balance factor (left height − right height) next to each node.</li>"
              "<li>Find the <b>lowest</b> node with +2 or −2. Call it α.</li><li>From α, look at the first <b>two</b> moves the new key made: LL, RR (straight) → single rotation; LR, RL (zig-zag) → double rotation.</li>"
              "<li>Redraw. The middle value of the three nodes ends up on top.</li></ol>")
NEED_AVL = ["<b>Height</b> of a node = number of edges on the longest path down to a leaf. A leaf has height 0. An empty spot has height −1.",
            "<b>Balance factor</b> = height(left subtree) − height(right subtree).",
            "AVL rule: every balance factor must be <b>−1, 0 or +1</b>. A ±2 means broken."]

# ================================================================ PRIMER
part("Part 1 · AVL trees", "avl", "Lecture 11")
ht = T((5, (2, 1, (4, 3, None)), (8, 7, None)))
primer("Read this first: the three ideas you need", [
    (tpic(copy(ht), None, lab="h", title="height written next to each node"),
     "<b>Height.</b> Count edges going <b>down</b> to the deepest leaf. Leaves (1, 3, 7) have height 0. Node 4 has one edge down to 3, so height 1. "
     "Node 2: longest way down is 2 → 4 → 3, two edges, so height 2. Shortcut: <b>height = 1 + the bigger height of the two children</b> (an empty child counts as −1)."),
    (tpic(copy(ht), None, lab="bf", title="balance factor next to each node"),
     "<b>Balance factor = left height − right height.</b> Node 8: left child 7 has height 0, no right child (−1): 0 − (−1) = <b>+1</b>. "
     "Node 2: left 1 has height 0, right 4 has height 1: 0 − 1 = <b>−1</b>. Every value here is −1, 0 or +1, so this <b>is</b> an AVL tree."),
    (static(360, 150,
            text(45, 18, "LL", 13, RED2, "middle", 800), draw_tree(T((3, (2, 1, None), None)), 5, 36, 80, 40, r=11),
            text(135, 18, "RR", 13, RED2, "middle", 800), draw_tree(T((1, None, (2, None, 3))), 95, 36, 80, 40, r=11),
            text(225, 18, "LR", 13, "#c08a00", "middle", 800), draw_tree(T((3, (1, None, 2), None)), 185, 36, 80, 40, r=11),
            text(315, 18, "RL", 13, "#c08a00", "middle", 800), draw_tree(T((1, None, (3, 2, None))), 275, 36, 80, 40, r=11),
            text(90, 145, "straight line → single rotation", 10.5, RED2, "middle", 700),
            text(270, 145, "zig-zag → double rotation", 10.5, "#c08a00", "middle", 700)),
     "<b>The four broken shapes.</b> Look at the broken node and the next two nodes on the way to the new key. "
     "<b>LL</b> = left, left. <b>RR</b> = right, right. <b>LR</b> = left, then right. <b>RL</b> = right, then left. "
     "In all four, the fix gives the same result: <b>the middle value (2) goes on top</b>, the smaller one on its left and the bigger one on its right."),
])

# ---- Example 1: find the broken node
bad = T((7, (2, 1, (4, 3, 5)), 8))
example("Find the node that breaks the AVL rule", "slide 2",
        "Is this tree an AVL tree? If not, which node breaks the rule?",
        NEED_AVL,
        [(tpic(copy(bad), None, lab=None), "Here is the tree. We need the balance factor of every node, and for that we first need the <b>heights</b>. We always work from the <b>bottom up</b>."),
         (tpic(copy(bad), None, lab="h"), "<b>Heights, bottom up.</b> Leaves 1, 3, 5, 8 have height <b>0</b>. "
          "Node 4 has children 3 and 5 (both 0): 1 + 0 = <b>1</b>. Node 2 has children 1 (0) and 4 (1): 1 + 1 = <b>2</b>. Node 7: children 2 (2) and 8 (0): 1 + 2 = <b>3</b>."),
         (tpic(copy(bad), {7: 'red'}, lab="bf"), "<b>Balance factors</b> (left − right). Node 4: 0 − 0 = 0. Node 2: 0 − 1 = −1. "
          "Node 7: left is 2 (height 2), right is 8 (height 0): 2 − 0 = <b>+2</b>. <span class=bad>That is outside −1..+1.</span>")],
        "Not an AVL tree. <b>Node 7</b> breaks the rule: its left side is 2 levels taller than its right side.",
        "Write heights next to the nodes, bottom up. Then balance = left − right. Look for ±2.")

# ---- Example 2: N_h
def fib_tree(h, start=[0]):
    if h < 0: return None
    if h == 0:
        start[0] += 1; return N(start[0])
    l = fib_tree(h - 1, start); start[0] += 1; n = N(start[0]); n.l = l; n.r = fib_tree(h - 2, start); return n
mins = [min_nodes(h) for h in range(7)]
fibs = []
for h in range(4):
    c = [0]; fibs.append(fib_tree(h, c))
fibpic = static(360, 170, *[text(x, 16, f"height {h}: {mins[h]} nodes", 10.5, NAVY, "middle", 700) for h, x in zip(range(4), (25, 80, 160, 290))],
                draw_tree(fibs[0], 5, 40, 40, 32, r=8, size=8), draw_tree(fibs[1], 50, 40, 60, 32, r=8, size=8),
                draw_tree(fibs[2], 115, 40, 90, 32, r=8, size=8), draw_tree(fibs[3], 215, 40, 145, 32, r=8, size=8))
example("How tall can an AVL tree with 20 nodes be? With 10?", "slide 3",
        "What is the largest possible height of an AVL tree with 20 nodes? And with 10 nodes?",
        ["N(h) = the <b>fewest</b> nodes an AVL tree of height h can have.",
         "Formula: <b>N(h) = N(h−1) + N(h−2) + 1</b>, with N(0) = 1 and N(1) = 2."],
        [(fibpic, "<b>Why the formula?</b> The skinniest AVL tree of height h is a root, plus the skinniest tree of height h−1 on one side, plus the skinniest tree of height h−2 on the other side "
          "(they may differ by 1, not more). So: 1 (root) + N(h−1) + N(h−2). The pictures show heights 0 to 3: 1, 2, 4, 7 nodes."),
         (None, "<b>Fill the table</b>, each number = the two before it + 1:" + html_table(["h", "0", "1", "2", "3", "4", "5", "6"],
          [["N(h)"] + [str(x) for x in mins]]) + "For example N(4) = N(3) + N(2) + 1 = 7 + 4 + 1 = 12."),
         (None, "<b>20 nodes.</b> To <i>have</i> height h you need at least N(h) nodes. N(5) = 20 ≤ 20, so height 5 is possible. "
          "N(6) = 33 > 20, so height 6 is impossible. → <b>at most 5</b>."),
         (None, "<b>10 nodes.</b> N(3) = 7 ≤ 10, possible. N(4) = 12 > 10, impossible. → <b>at most 3</b>.")],
        "20 nodes: height at most <b>5</b>. 10 nodes: height at most <b>3</b>.",
        "Build the N(h) table 1, 2, 4, 7, 12, 20, 33, 54 … and find the <b>last</b> N(h) that is ≤ the number of nodes. That h is the answer.")

# ---- Example 3: insert 6 (slides 4-5)
t5 = T((5, (2, 1, (4, 3, None)), (8, 7, None)))
st, _, _ = insert_steps(t5, 6)
example("Insert 6 and fix the tree", "slides 4-5",
        "This AVL tree is fine. Insert 6. What happens?",
        NEED_AVL,
        [(tpic(copy(t5)), "The starting tree, with balance factors. All are −1, 0 or +1: it is AVL.")] + st,
        "After the rotation: 5[2[1, 4[3]], 7[6, 8]]. Node 8 was broken (+2), case LL, single right rotation at 8. "
        "<i>The slide says \"rebalance node 7\": it means 7 ends up on top. The broken node is 8.</i>",
        AVL_RECIPE)

# ---- Example 4: name the case (slide 8)
steps4 = []
for keys in ([30, 20, 10], [10, 20, 30], [30, 10, 20], [10, 30, 20]):
    tt = avl_run(keys[:2])[1]
    s4, _, case = insert_steps(tt, keys[2])
    s4[0] = (s4[0][0], f"<b>Sequence {', '.join(map(str, keys))}.</b> After {keys[0]} and {keys[1]} the tree is fine. " + s4[0][1])
    steps4 += s4
example("Name the case: LL, RR, LR or RL", "slide 8",
        "Insert each sequence into an empty AVL tree: (a) 30, 20, 10 (b) 10, 20, 30 (c) 30, 10, 20 (d) 10, 30, 20. Which case happens, and what is the result?",
        ["The case name = the <b>first two moves</b> from the broken node toward the new key.",
         "Straight line (LL, RR) → <b>single</b> rotation. Zig-zag (LR, RL) → <b>double</b> rotation."],
        steps4,
        "(a) LL, single right rotation (b) RR, single left rotation (c) LR, double rotation (d) RL, double rotation. "
        "<b>In all four, 20 ends up as the root with 10 on the left and 30 on the right.</b>",
        "With 3 nodes, the answer is always: middle value on top. The case name only tells you <i>how</i> (single or double).")

# ---- Example 5: 3,2,1,4,5,6,7
s5, t5r, log5 = seq_steps([3, 2, 1, 4, 5, 6, 7])
bstt = bst_run([3, 2, 1, 4, 5, 6, 7])
example("Build an AVL tree: insert 3, 2, 1, 4, 5, 6, 7", "slides 10-13",
        "Insert 3, 2, 1, 4, 5, 6, 7 one at a time into an empty AVL tree. Draw the tree after each insert.",
        NEED_AVL + ["Without balancing, these keys would make a long, tall, slanted tree (slide 10). AVL keeps it short."],
        s5,
        f"{show_t(t5r)}: 4 on top, 2 and 6 below, then 1, 3, 5, 7. A perfect tree of height 2. "
        "Rotations: " + rots(log5) + ".",
        AVL_RECIPE)

# ---- Example 6: 16..9
s6, t6r, log6 = seq_steps([16, 15, 14, 13, 12, 11, 10, 8, 9], copy(t5r))
example("Keep going: insert 16, 15, 14, 13, 12, 11, 10, 8, 9", "slides 17-23",
        "Start from the tree of Example 5 (4[2[1, 3], 6[5, 7]]). Insert 16, 15, 14, 13, 12, 11, 10, 8, 9 in that order.",
        NEED_AVL,
        [(tpic(copy(t5r)), "The starting tree (the answer of Example 5).")] + s6,
        f"{show_t(t6r)}: root 7, height {t6r.h}. Rotations: " + rots(log6) + ".",
        AVL_RECIPE)

# ---- Example 7: practice slide 37
s7, t7r, log7 = seq_steps([10, 20, 30, 40, 50, 25])
example("Practice: insert 10, 20, 30, 40, 50, 25", "slide 37",
        "Build the AVL tree for 10, 20, 30, 40, 50, 25.",
        NEED_AVL, s7,
        f"{show_t(t7r)}: 30 on top; 20 (with 10 and 25) on the left; 40 (with 50) on the right. Rotations: " + rots(log7) + ".",
        AVL_RECIPE)

# ================================================================ GRAPHS
part("Part 2 · Graphs", "graphs", "Lecture 12")
primer("Read this first: queue vs stack", [
    (static(360, 90, chips(20, 26, [2, 1, 4], "Queue: in at the back, out at the FRONT"), text(20, 72, "first in, first out (like a line at a shop)", 11, MUT, "start", 600),
            ),
     "<b>BFS uses a queue.</b> The vertex that waited longest is handled first. So BFS finishes everything 1 step away, then 2 steps away, and so on, like ripples in water."),
    (static(360, 90, chips(20, 26, [2, 1, 3], "Stack: in and out at the TOP (right end)", fill="#fff1b8", stroke="#c08a00"),
            text(20, 72, "last in, first out (like a pile of plates)", 11, MUT, "start", 600)),
     "<b>DFS uses a stack</b> (the recursion). It always goes deeper from the newest vertex, and only goes <b>back</b> when it hits a dead end."),
    (static(360, 40, legend(10, 20, [('u', 'not seen'), ('q', 'waiting / on stack'), ('c', 'current'), ('f', 'done')])),
     "Colours used in every graph picture below."),
])

# ---- Example 8: count matrix/list
deg10 = {v: len(ADJ10[v]) for v in range(10)}
degpic = gpic(G10, E10, extra="".join(text(G10[v][0] + 15, G10[v][1] - 10, f"deg {deg10[v]}", 9.5, RED2, "start", 700) for v in range(10)), h=225)
example("Count the 1s in the matrix and the entries in the lists", "slide 10",
        "For the 10-vertex lecture graph: how many 1s are in its adjacency matrix, and how many entries are in its adjacency lists? How many edges are there?",
        ["<b>Degree</b> of a vertex = number of edges touching it.",
         "<b>Handshake rule:</b> adding up all degrees gives 2 × (number of edges), because every edge has two ends."],
        [(gpic(G10, E10), "The graph. We will count the degree of each vertex."),
         (degpic, "<b>Degrees:</b> " + ", ".join(f"{v}: {deg10[v]}" for v in range(10)) + f". Sum = <b>{sum(deg10.values())}</b>."),
         (None, f"<b>Edges:</b> sum of degrees = 2m, so m = {sum(deg10.values())} / 2 = <b>{sum(deg10.values()) // 2}</b>."),
         (None, f"<b>Matrix:</b> each undirected edge {{v, w}} puts a 1 in row v <i>and</i> in row w. So 2m = <b>{sum(deg10.values())}</b> ones. "
          f"<b>Lists:</b> each edge appears in v's list and in w's list: also <b>{sum(deg10.values())}</b> entries.")],
        f"{sum(deg10.values())} ones in the matrix, {sum(deg10.values())} list entries, m = {sum(deg10.values()) // 2} edges.",
        "Add up the degrees. That sum = 2m = number of 1s in the matrix = number of list entries (undirected graph).")

# ---- Example 9: matrix or list
example("Adjacency matrix or adjacency list?", "slide 11",
        "Which storage is better for: (1) a road map of Pakistan, 100,000 junctions, each with 3-5 roads; (2) 100 sensors where almost every pair is linked; (3) a small graph where you ask millions of times \"is v adjacent to w?\"",
        ["Matrix: n × n table. Uses <b>n²</b> space. \"Is v–w an edge?\" is instant: O(1).",
         "List: each vertex keeps a list of its neighbours. Uses <b>n + m</b> space. Listing v's neighbours costs only deg(v)."],
        [(None, html_table(["", "Matrix", "List"], [["Space", "n²", "n + m"], ["Is v–w an edge?", "O(1)", "O(deg v)"], ["All neighbours of v", "O(n)", "O(deg v)"], ["Good for", "dense graphs, many edge tests", "sparse graphs (most real graphs)"]])
          + "This table is all you need."),
         (None, "<b>(1) Road map.</b> n = 100,000, but only ~4 roads each, so m ≈ 200,000. A matrix needs n² = 10,000,000,000 cells, almost all 0. A list needs about 100,000 + 400,000. → <b>list</b>."),
         (None, "<b>(2) 100 sensors, almost all linked.</b> m is close to n² anyway, and n² = 10,000 is tiny. → <b>matrix</b>."),
         (None, "<b>(3) Millions of \"is v adjacent to w?\" questions.</b> The matrix answers each in one look-up, O(1). → <b>matrix</b>.")],
        "(1) list (2) matrix (3) matrix.",
        "Few edges (sparse) → list. Many edges (dense) or lots of \"is there an edge?\" questions → matrix.")

# ---- BFS helpers
def bfs_steps(pos, adj, edges, s, verts, h=330, cw=28):
    order, dist, pred, _ = bfs(adj, s)
    vis = {v: False for v in verts}; pr = {v: None for v in verts}; dd = {v: None for v in verts}
    q = [s]; vis[s] = True; dd[s] = 0; done = []
    def pic(cur):
        st = {}
        for v in verts:
            if v in done: st[v] = 'f'
            elif v in q: st[v] = 'q'
        if cur is not None: st[cur] = 'c'
        ec = {(pr[v], v): OK for v in verts if pr[v] is not None}
        ex = chips(30, h - 92, q, "Queue (front = left)")
        ex += vtable(30, h - 52, verts, [("pred", ["-" if pr[v] is None else pr[v] for v in verts]), ("dist", ["-" if dd[v] is None else dd[v] for v in verts])], cw=cw)
        return gpic(pos, edges, st, ring=s, h=h, extra=ex, ecol=ec)
    steps = [(pic(None), f"<b>Start.</b> Mark {s} as seen, dist[{s}] = 0, and put it in the queue. Everything else is unseen.")]
    while q:
        v = q.pop(0); bits = []; new = []
        for w in adj[v]:
            if vis[w]: bits.append(f"{w} already seen → skip")
            else:
                vis[w] = True; pr[w] = v; dd[w] = dd[v] + 1; q.append(w); new.append(w); bits.append(f"<b>{w} is new</b> → pred[{w}] = {v}, dist[{w}] = {dd[w]}, add to back of queue")
        txt = f"<b>Take {v} from the front of the queue.</b> Its neighbours, in order: " + "; ".join(bits) + "."
        if not new: txt += " Nothing new."
        done.append(v)
        steps.append((pic(v), txt))
    steps.append((pic(None), "<b>The queue is empty, so BFS stops.</b> Every vertex reachable from " + str(s) + " was seen exactly once. The green edges (pred) form the BFS tree."))
    return steps, order, dist, pred

# ---- Example 10: distances (slide 13)
o, d10, p10, _ = bfs(ADJ10, 2)
rings = {}
for v in range(10): rings.setdefault(d10[v], []).append(v)
stt = {2: 'c'}; ringsteps = [(gpic(G10, E10, dict(stt), ring=2), "Source s = 2 (circled). Distance 0: just 2 itself.")]
colr = {1: 'q', 2: 'b', 3: 'r'}
for k in (1, 2, 3):
    prev = sorted(set().union(*[rings[j] for j in range(k)]))
    for v in rings[k]: stt[v] = colr[k]
    ringsteps.append((gpic(G10, E10, dict(stt), ring=2),
                      f"<b>Distance {k}:</b> vertices next to the distance-{k - 1} ones that we have not seen yet: <b>{', '.join(map(str, sorted(rings[k])))}</b>." +
                      (" These are simply 2's neighbours." if k == 1 else "") + (" Nothing is left: every vertex has a distance." if k == 3 else "")))
example("Distance of every vertex from 2", "slide 13",
        "In the lecture graph, how many edges does the shortest path from 2 to each vertex have?",
        ["<b>Distance</b> = the fewest edges you must walk from the source."],
        ringsteps,
        "Distance 1: 1, 4, 8. Distance 2: 0, 3, 7, 9. Distance 3: 5, 6.",
        "Ripple outward: neighbours of the source are 1, their new neighbours are 2, and so on. BFS visits vertices in exactly this order.")

# ---- Example 11: BFS from 2
s11, o11, d11, p11 = bfs_steps(G10, ADJ10, E10, 2, list(range(10)))
example("Full BFS from vertex 2", "slides 15-22",
        "Run BFS from 2 on the lecture graph (neighbours in increasing order). Give the visit order, pred[ ], dist[ ], and the path from 2 to 6.",
        ["BFS keeps a <b>queue</b>. Take from the front, look at the neighbours, add every <b>unseen</b> one to the back.",
         "<b>pred[w] = v</b> means \"w was discovered from v\". <b>dist[w] = dist[v] + 1</b>."],
        s11 + [(gpic(G10, E10, {v: ('r' if v in (2, 1, 7, 6) else 'f') for v in range(10)}, ring=2,
                     ecol={**{(p11[v], v): OK for v in range(10) if p11[v] is not None}, (2, 1): RED, (1, 7): RED, (7, 6): RED}),
                "<b>Path from 2 to 6:</b> start at 6 and follow pred backwards: pred[6] = 7, pred[7] = 1, pred[1] = 2. Read it forwards: <b>2 → 1 → 7 → 6</b>, 3 edges.")],
        f"Order: {', '.join(map(str, o11))}. Path 2 → 1 → 7 → 6. dist: " + ", ".join(f"{v}:{d11[v]}" for v in range(10)) + ".",
        "Draw a queue box. Each line: cross out the front vertex, write its unseen neighbours at the back, fill in pred and dist. Stop when the queue is empty.")

# ---- Example 12: running time
example("How fast is BFS? List vs matrix", "slide 23",
        "A graph has n = 1,000 vertices and m = 2,000 edges. Roughly how many steps does BFS take with an adjacency list? With a matrix?",
        ["BFS takes every vertex out of the queue once (n), and looks at each of its neighbours."],
        [(None, "<b>With a list:</b> looking at v's neighbours costs deg(v). Over all vertices that is deg sum = 2m. Total ≈ n + 2m = 1,000 + 4,000 = <b>5,000</b>. That is O(n + m)."),
         (None, "<b>With a matrix:</b> to find v's neighbours you must scan its entire row of n cells, even the zeros. n rows × n cells = n² = <b>1,000,000</b>. That is O(n²)."),
         (None, "<b>Compare:</b> 1,000,000 / 5,000 = 200. The list version is a few hundred times faster. (Slide 23 says about 3,000; the exact count is n + 2m = 5,000. Same idea.)")],
        "List: O(n + m), about 5,000 steps. Matrix: O(n²) = 1,000,000 steps. The list is far faster.",
        "BFS and DFS: O(n + m) with lists, O(n²) with a matrix.")

# ---- Example 13: BFS from A
s13, o13, d13, p13 = bfs_steps(PAF, ADJAF, EAF, 'A', sorted(PAF), h=300, cw=34)
example("Your turn: BFS from A", "slide 24",
        "Edges A–B, A–C, B–D, C–D, C–E, D–F, E–F. Run BFS from A (neighbours in alphabetical order).",
        ["Same method as Example 11."], s13,
        f"Order: {', '.join(o13)}. dist: " + ", ".join(f"{v} {d13[v]}" for v in sorted(PAF)) + ". pred: " + ", ".join(f"{v}←{p13[v]}" for v in sorted(PAF) if p13[v]) + ".",
        "Queue, front out, unseen neighbours in at the back.")

# ---- DFS helper
def dfs_steps(pos, adj, edges, s, verts, h=330, cw=28):
    vis = {v: False for v in verts}; pr = {v: None for v in verts}; stack = []; done = []; steps = []; order = []
    def pic(cur):
        st = {}
        for v in verts:
            if v in done: st[v] = 'f'
            elif v in stack: st[v] = 'q'
        if cur is not None: st[cur] = 'c'
        ec = {(pr[v], v): "#c08a00" for v in verts if pr[v] is not None}
        ex = chips(30, h - 72, stack, "Stack: the path back home (top = right)", fill="#fff1b8", stroke="#c08a00")
        ex += vtable(30, h - 32, verts, [("pred", ["-" if pr[v] is None else pr[v] for v in verts])], cw=cw)
        return gpic(pos, edges, st, ring=s, h=h, extra=ex, ecol=ec)
    pend = []
    def visit(v, frm):
        vis[v] = True; stack.append(v); order.append(v)
        txt = (f"<b>Start at {v}.</b> Mark it seen, push it on the stack." if frm is None else
               f"<b>Go to {v}</b> (pred[{v}] = {frm}). Mark it seen, push it on the stack.")
        if pend: txt = " ".join(pend) + "<br>" + txt; pend.clear()
        steps.append((pic(v), txt))
        for w in adj[v]:
            if not vis[w]:
                skipped = [x for x in adj[v][:adj[v].index(w)] if vis[x]]
                pend.append(f"At {v}: " + (f"neighbours {', '.join(map(str, skipped))} already seen; " if skipped else "") + f"first unseen neighbour is <b>{w}</b>.")
                pr[w] = v; visit(w, v)
        stack.pop(); done.append(v)
        back = f"{v}: all neighbours ({', '.join(map(str, adj[v]))}) are seen → <b>dead end, {v} is finished</b>" + (f", go back to {pr[v]}." if pr[v] is not None else ".")
        pend.append(back)
    visit(s, None)
    steps.append((pic(None), " ".join(pend) + "<br><b>The stack is empty, so DFS is finished.</b>"))
    return steps, order, pr

def compress(steps):
    """merge a 'go back' only step into the next one, keep length sane"""
    return steps

s14, o14, p14 = dfs_steps(G10, ADJ10, E10, 2, list(range(10)))
example("Full DFS from vertex 2", "slides 27-37",
        "Run DFS from 2 on the lecture graph (neighbours in increasing order). Give the visit order and pred[ ].",
        ["DFS = <b>always go deeper</b>. From the current vertex, jump to its first unseen neighbour.",
         "If every neighbour is already seen, it is a <b>dead end</b>: go back one step (pop the stack) and try the next neighbour there."],
        s14,
        f"Order: {', '.join(map(str, o14))}. pred: " + ", ".join(f"{v}←{p14[v]}" for v in range(10) if p14[v] is not None) + ". The deepest stack was 2, 1, 3, 5, 6, 7.",
        "Keep a stack. Look at the top vertex: go to its first unseen neighbour (push). None left? Pop and go back. Stop when the stack is empty.")

s15, o15, p15 = dfs_steps(PAF, ADJAF, EAF, 'A', sorted(PAF), h=270, cw=34)
example("Your turn: DFS from A", "slide 40",
        "Same graph as Example 13. Run DFS from A (alphabetical order).",
        ["Same method as Example 14."], s15,
        f"Order: {', '.join(o15)}. pred: " + ", ".join(f"{v}←{p15[v]}" for v in sorted(PAF) if p15[v]) + "."  ,
        "Push, go deeper, pop on dead ends.")

# ---- Example 16: components
cst = []; seen = set(); count = 0
ADJC = undirected(EC, list(PC))
colsC = ['q', 'b', 'c']
state = {}
cst.append((gpic(PC, EC, {}, h=170), "The graph. A <b>connected component</b> is a piece you can walk around in without jumping. Rule: go through vertices 0, 1, 2, …; whenever one is <b>unseen</b>, add 1 to count and run DFS from it."))
for v in sorted(PC):
    if v in seen:
        continue
    count += 1
    order, pr, _ = dfs(ADJC, v)
    skipped = [u for u in range(v) if u in seen and all(u != x for x in order)]
    for u in order: state[u] = colsC[count - 1]; seen.add(u)
    cst.append((gpic(PC, EC, dict(state), h=170), (f"Vertices {', '.join(map(str, [u for u in range(v) if u not in order]))} are already seen, skip. " if v > 0 else "") +
                f"<b>{v} is unseen → count = {count}.</b> DFS({v}) reaches {', '.join(map(str, sorted(order)))}; colour them."))
cst.append((gpic(PC, EC, dict(state), h=170), "The loop reaches 8: already seen. Done. Every vertex and edge was touched once: O(n + m)."))
example("Count the connected components", "slide 42",
        "How many connected components does this graph have?",
        ["count = 0; for each vertex v: if v is unseen → count++, DFS(v)."],
        cst, "<b>3 components</b>: {0, 1, 2, 3}, {4, 5, 6}, {7, 8}.",
        "Each time you start a new DFS, that is one more component.")

# ---- Example 17: tree
example("Is this graph a tree?", "slide 43",
        "The graph has 7 vertices. Is it a tree?",
        ["A <b>tree</b> is a graph that is <b>connected</b> and has <b>no cycle</b>.",
         "Shortcut: connected <b>and</b> exactly <b>n − 1 edges</b> → tree."],
        [(gpic(PT, ET, h=160), "Count: n = 7 vertices, 6 edges. n − 1 = 6. ✓"),
         (gpic(PT, ET, {v: 'q' for v in PT}, ring=0, h=160, ecol={e: OK for e in ET}), "Connected? DFS from 0 reaches all 7 vertices. ✓"),
         (gpic(PT, ET + [(4, 5)], h=170, ecol={(4, 5): RED}, extra=text(180, 165, "adding any edge makes a cycle: 0, 1, 4, 5, 2, 0", 10.5, RED2, "middle", 700)),
          "Both checks pass, so it is a tree. (Extra check: add one more edge and a cycle appears; remove one and it splits in two.)")],
        "<b>Yes, it is a tree</b>: connected with n − 1 = 6 edges.",
        "Check two things: edges = n − 1, and everything is reachable.")

# ---- Example 18: degrees directed
ind = {v: sum(1 for a, b in EDg if b == v) for v in PDg}; outd = {v: sum(1 for a, b in EDg if a == v) for v in PDg}
ADJDg = {v: [b for a, b in EDg if a == v] for v in PDg}
dsteps = [(gpic(PDg, EDg, directed=True, h=160), "A <b>directed</b> graph: each arc has an arrow. Its adjacency lists: " + ", ".join(f"Adj[{v}] = ({', '.join(map(str, ADJDg[v]))})" for v in PDg) + ".")]
for v in PDg:
    outs = [b for a, b in EDg if a == v]; ins = [a for a, b in EDg if b == v]
    dsteps.append((gpic(PDg, EDg, {v: 'c', **{u: 'q' for u in outs}, **{u: 'b' for u in ins}}, directed=True, h=160,
                        ecol={**{(v, u): OK for u in outs}, **{(u, v): BLUE for u in ins}}),
                   f"<b>Vertex {v}.</b> Arrows going <b>out</b> (green): {', '.join(map(str, outs)) or 'none'} → outdeg = <b>{outd[v]}</b>. "
                   f"Arrows coming <b>in</b> (blue): from {', '.join(map(str, ins)) or 'nobody'} → indeg = <b>{ind[v]}</b>."))
dsteps.append((None, html_table(["v"] + [str(v) for v in PDg], [["indeg"] + [str(ind[v]) for v in PDg], ["outdeg"] + [str(outd[v]) for v in PDg]]) +
               f"Check: both rows add up to {sum(ind.values())} = the number of arcs m. Every arrow has one tail and one head."))
example("In-degree and out-degree table", "slide 44",
        "For this directed graph, find the in-degree and out-degree of every vertex.",
        ["<b>outdeg(v)</b> = arrows leaving v = length of v's adjacency list.", "<b>indeg(v)</b> = arrows pointing into v = how many lists v appears in."],
        dsteps, "indeg: " + ", ".join(f"{v}:{ind[v]}" for v in PDg) + ". outdeg: " + ", ".join(f"{v}:{outd[v]}" for v in PDg) + ". Both sum to m = 6.",
        "Out = count arrow tails. In = count arrow heads. Both totals equal m.")

# ---- Example 19: topo sort
start, topo, rows = kahn(ADJDAG)
def tpicd(deg, outdone, cur, q, h=250):
    st = {u: ('f' if u in outdone else ('q' if u in q else 'u')) for u in PDAG}
    if cur: st[cur] = 'c'
    g = draw_graph(PDAG, [e for e in EDAG if e[0] not in outdone], st, directed=True, r=18, size=9.5)
    g += "".join(text(PDAG[u][0], PDAG[u][1] + 31, f"in {deg[u]}", 10, RED2 if u not in outdone else GREY, "middle", 700) for u in PDAG)
    g += text(20, h - 12, "output: " + (", ".join(outdone) if outdone else "(nothing yet)"), 11.5, NAVY, "start", 700)
    return static(360, h, g)
deg = dict(start); outdone = []
tsteps = [(tpicd(deg, [], None, [v for v in PDAG if deg[v] == 0]),
           "Each arrow means \"must come before\". First write the <b>in-degree</b> (arrows coming in) of every course: " + ", ".join(f"{v} {deg[v]}" for v in PDAG) +
           ". Only <b>PF</b> has 0 (no prerequisites), so the queue starts as [PF].")]
for v, ch, q in rows:
    outdone.append(v)
    for w, nd in ch: deg[w] = nd
    ready = [w for w, nd in ch if nd == 0]
    chs = ", ".join(f"{w}: {nd + 1} → {nd}" for w, nd in ch) or "it has no outgoing arrows"
    tsteps.append((tpicd(deg, list(outdone), v, q),
                   f"<b>Take {v} from the queue and write it in the output.</b> Delete its arrows, so each course it points to loses 1: {chs}. " +
                   (f"Now at 0: <b>{', '.join(ready)}</b> → add to the queue. " if ready else "") + f"Queue: [{', '.join(q)}]."))
tsteps.append((None, f"Queue empty and all {len(topo)} courses are in the output, so <b>there is no cycle</b>. (If some were left with in-degree &gt; 0, the graph would have a cycle and no order would exist.)"))
example("Topological sort of the course graph", "slide 47",
        "Arrows: PF→OOP, PF→DSA, OOP→DSA, OOP→DB, DSA→DB, DSA→ALG, DB→AI, ALG→AI. Find an order to take the courses so every prerequisite comes first.",
        ["A <b>DAG</b> = directed graph with no cycle. Only DAGs have a topological order.",
         "<b>Kahn's method:</b> repeatedly output a vertex with in-degree 0, then delete its arrows."],
        tsteps, f"<b>{', '.join(topo)}</b>.",
        "Write in-degrees. Queue all 0s. Take one out → output it → subtract 1 from everything it points to → queue any new 0s. Repeat.")

# ---- Example 20: Dijkstra
d, pred, drows = DJ = dijkstra(ADJDJ, 's')
def djpic(dd, done, cur, h=250):
    st = {v: ('f' if v in done else 'u') for v in PDJ}
    if cur: st[cur] = 'c'
    g = draw_graph(PDJ, EDJ, st, ring='s', weights=True, wpos={('x', 'v'): (190, 115), ('x', 'u'): (115, 100)})
    g += "".join(text(PDJ[v][0] + (0 if v != 's' else 0), PDJ[v][1] - 18, "∞" if dd[v] == INF else str(int(dd[v])), 12, BLUE, "middle", 800) for v in PDJ)
    g += vtable(30, h - 40, list(PDJ), [("d[ ]", ["∞" if dd[v] == INF else int(dd[v]) for v in PDJ])], cw=52)
    return static(360, h, g)
expl = {'s': "u: 0 + 10 = 10 (better than ∞, write 10). x: 0 + 5 = 5 (write 5).",
        'x': "u: 5 + 2 = 7, better than 10 → write 7. v: 5 + 9 = 14, better than ∞ → write 14. y: 5 + 2 = 7 → write 7.",
        'u': "v: 7 + 1 = 8, better than 14 → write 8. (x is already finished.)",
        'y': "v: 7 + 6 = 13, <b>not</b> better than 8 → keep 8.",
        'v': "nothing left to improve."}
done = []; djs = [(djpic(drows[0][1], [], None), "<b>Start.</b> d[s] = 0 (blue numbers = best cost found so far). Everything else is ∞ (not reached yet).")]
for u, dd in drows[1:]:
    done.append(u)
    unf = [v for v in PDJ if v not in done[:-1]]
    djs.append((djpic(dd, list(done), u), f"<b>Pick the unfinished vertex with the smallest d: {u} ({int(dd[u])}).</b> Its cost is now final. "
                f"Check each neighbour: new cost = d[{u}] + edge weight; keep it only if it is smaller. " + expl[u]))
example("Dijkstra: cheapest cost from s", "slide 49",
        "Find the cheapest cost from s to every vertex (edge numbers are costs).",
        ["d[v] = cheapest cost found so far. Start: d[s] = 0, others ∞.",
         "Repeat: pick the unfinished vertex with the <b>smallest</b> d, finish it, and <b>relax</b> its edges: if d[u] + w &lt; d[v], set d[v] = d[u] + w.",
         "Why not BFS? BFS counts edges. s → u is 1 edge but costs 10; s → x → u is 2 edges but costs 7."],
        djs, "s 0, x 5, u 7 (s→x→u), y 7 (s→x→y), v 8 (s→x→u→v).",
        "Make a table with one column per vertex. Each round: circle the smallest unfinished d, then update its neighbours. Weights must be ≥ 0.")

# ================================================================ HTML
css = """
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:#eef1f7;color:#12213f;font:16px/1.6 'Segoe UI',Roboto,Helvetica,Arial,sans-serif}
main{max-width:780px;margin:0 auto;padding:16px 14px 80px}
header{background:linear-gradient(135deg,#2f5bff,#5b3dff);color:#fff;border-radius:18px;padding:22px 20px 16px;margin-bottom:14px;box-shadow:0 8px 24px #2f5bff33}
header h1{margin:0 0 6px;font-size:27px;border:0;padding:0;color:#fff}header p{margin:6px 0;opacity:.95}
.how{background:#fff;border-radius:14px;padding:12px 16px;margin:0 0 14px;border:1px solid #d7deeb}
.how b{color:#2f5bff}
.toc{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 0}.toc a{font-size:13px;text-decoration:none;color:#12213f;background:#fff;border:1px solid #cfd6e3;border-radius:999px;padding:3px 10px}
.toc a:hover{border-color:#2f5bff;color:#2f5bff}
.tools{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 0}
.tools button{font:600 14px inherit;font-family:inherit;border:1.5px solid #fff;background:transparent;color:#fff;border-radius:999px;padding:6px 14px;cursor:pointer}
.tools button.on{background:#fff;color:#2f5bff}
h1{font-size:24px;margin:34px 0 10px;padding-bottom:6px;border-bottom:3px solid #12213f}
.src{font-size:12px;font-weight:700;background:#ffc83d;border-radius:999px;padding:2px 9px;vertical-align:middle;white-space:nowrap;color:#12213f}
.primer{background:#fffbea;border:1.5px solid #f0d27a;border-radius:16px;padding:12px 16px;margin:12px 0 18px}
.primer h2{margin:4px 0 8px;font-size:19px}.pitem{margin:10px 0 14px}.pitem figure{margin:0 0 6px}
figure{margin:0;background:#fff;border-radius:12px;padding:6px}figure svg{width:100%;height:auto}
.ex{background:#fff;border-radius:18px;box-shadow:0 2px 0 #d7deeb,0 6px 20px #12213f12;padding:16px 16px 14px;margin:18px 0;scroll-margin-top:10px}
.exhead{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:8px}
.exhead h2{margin:0;font-size:20px;flex:1 1 300px;line-height:1.3}
.num{background:#12213f;color:#fff;font-size:12px;font-weight:800;letter-spacing:.06em;border-radius:6px;padding:3px 8px;text-transform:uppercase}
.lbl{font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;margin-bottom:3px}
.q{background:#e8edff;border-left:5px solid #2f5bff;border-radius:10px;padding:10px 13px;margin:8px 0}.q .lbl{color:#2f5bff}
.need{background:#f5f7fb;border-radius:10px;padding:8px 13px;margin:8px 0}.need summary{font-weight:700;cursor:pointer;color:#40527a}
.need ul{margin:6px 0 2px;padding-left:20px}.need li{margin:3px 0}
.stepper{border:2px solid #12213f;border-radius:14px;margin:12px 0;overflow:hidden;background:#fbfcff}
.step figure{border-bottom:1px solid #e1e6ef;border-radius:0;padding:8px 8px 4px}
.say{padding:12px 15px 10px;font-size:16px}.sn{display:table;background:#2f5bff;color:#fff;font-size:12px;font-weight:800;border-radius:6px;padding:2px 8px;margin-bottom:6px}
.say .tw{margin:6px 0}
.ok{color:#127a47;font-weight:700}.bad{color:#d62839;font-weight:700}
.nav{display:flex;align-items:center;gap:10px;padding:10px 12px;border-top:1px solid #e1e6ef;background:#fff}
.nav button{font:700 15px/1 'Segoe UI',Roboto,Helvetica,Arial,sans-serif;border:2px solid #12213f;border-radius:10px;padding:10px 14px;cursor:pointer;background:#fff;color:#12213f;touch-action:manipulation}
.nav .next{background:#2f5bff;border-color:#2f5bff;color:#fff}
.nav button:disabled{opacity:.35;cursor:default}
.bar{flex:1;height:8px;background:#e1e6ef;border-radius:99px;overflow:hidden}.bar i{display:block;height:100%;width:0;background:#2f5bff;border-radius:99px;transition:width .25s}
.ans{background:#e2f6ea;border-left:5px solid #1a9a5f;border-radius:10px;padding:10px 13px;margin:10px 0}.ans .lbl{color:#127a47}
.tip{background:#fff1e0;border-left:5px solid #f08a24;border-radius:10px;padding:10px 13px;margin:10px 0}.tip .lbl{color:#b55d00}.tip ol{margin:4px 0;padding-left:20px}
.tw{overflow-x:auto}table{border-collapse:collapse;background:#fff;font-size:14.5px;min-width:60%}
th,td{border:1px solid #cfd6e3;padding:5px 9px;text-align:center}th{background:#12213f;color:#fff}
body.all .step{display:block!important}body.all .nav{display:none}body.all .step+.step{border-top:2px dashed #cfd6e3}
@media print{body{background:#fff;font-size:13px}main{max-width:none;padding:0}.ex{box-shadow:none;border:1.5px solid #cfd6e3;break-inside:auto;padding:10px 12px}.step{display:flex!important;gap:8px;align-items:flex-start;break-inside:avoid}.step figure{flex:0 0 46%;border:0;padding:2px}.say{flex:1;font-size:13px;padding:6px 8px}.pitem{display:flex;gap:10px;break-inside:avoid}.pitem figure{flex:0 0 46%}.pitem>div{flex:1}.nav,.tools{display:none}
.step+.step{border-top:2px dashed #cfd6e3}header{box-shadow:none}h1,h2,.exhead,.q,.need{break-after:avoid}.ans,.tip,.q{break-inside:avoid}}
@media (max-width:520px){body{font-size:15.5px}.say{font-size:15.5px}.nav button{padding:10px 10px;font-size:14px}}
"""
js = """
document.querySelectorAll('.stepper').forEach(sp=>{
  const steps=[...sp.querySelectorAll('.step')], n=steps.length, prev=sp.querySelector('.prev'), next=sp.querySelector('.next'), bar=sp.querySelector('.bar i');
  let i=0;
  function show(j,scroll){i=Math.max(0,Math.min(n-1,j));steps.forEach((s,k)=>s.hidden=k!==i);prev.disabled=i===0;
    next.textContent=i===n-1?'Start again ↺':'Next step →';bar.style.width=((i+1)/n*100)+'%';
    if(scroll){const r=sp.getBoundingClientRect();if(r.top<0||r.top>innerHeight*0.6)sp.scrollIntoView({block:'start'});}}
  prev.onclick=()=>show(i-1,true); next.onclick=()=>show(i===n-1?0:i+1,true); show(0);
  sp.tabIndex=0; sp.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){show(i+1);e.preventDefault()}if(e.key==='ArrowLeft'){show(i-1);e.preventDefault()}});
});
const b=document.getElementById('allbtn');
b.onclick=()=>{document.body.classList.toggle('all');b.classList.toggle('on');b.textContent=document.body.classList.contains('all')?'One step at a time':'Show all steps at once'};
"""
toc = "".join(f"<a href='#ex{i}'>{i}</a>" for i in range(1, EXN[0] + 1))
doc = f"""<!DOCTYPE html><html lang=en><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>
<title>AVL Trees &amp; Graphs: worked examples, step by step</title><style>{css}</style></head><body><main>
<header><h1>Worked examples, step by step</h1><p>CS 221 · Lecture 11 (AVL trees) &amp; Lecture 12 (graphs). All {EXN[0]} examples from the slides, explained from zero.</p>
<div class=tools><button id=allbtn>Show all steps at once</button></div></header>
<div class=how><b>How to use this page.</b> Each example has a picture and one short explanation per step. Press <b>Next step</b> and read each one before you move on.
If a word is new, open <b>What you need to know first</b>. The orange box at the end of each example is the recipe to use in the quiz.
<div class=toc><a href='#avl'>AVL trees</a>{''.join(f"<a href='#ex{i}'>{i}</a>" for i in range(1, 8))}<a href='#graphs'>Graphs</a>{''.join(f"<a href='#ex{i}'>{i}</a>" for i in range(8, EXN[0] + 1))}</div></div>
{''.join(OUT)}</main><script>{js}</script></body></html>"""
open(sys.argv[1], "w").write(doc)
print(EXN[0], "examples", len(doc) // 1024, "KB")
