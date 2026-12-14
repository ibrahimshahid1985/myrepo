import json, html
c = json.load(open("course.json"))
QSRC = {"q1": "Quest 1 · bridge (not in slides)", "q2": "Quest 2 · AVL slides 2-3, 24", "q3": "Quest 3 · AVL slides 4-13", "q4": "Quest 4 · AVL slides 14-37",
        "q5": "Quest 5 · Graphs slides 2-6", "q6": "Quest 6 · Graphs slides 7-11", "q7": "Quest 7 · Graphs slides 12-24", "q8": "Quest 8 · Graphs slides 25-43",
        "q9": "Quest 9 · Graphs slides 44-47", "q10": "Quest 10 · Graphs slides 48-51", "q11": "Quest 11"}
EXTRA = {
 "q1": [("Height of a perfect BST holding 7 keys? Of the same keys inserted in sorted order?", "Perfect: height 2 (3 comparisons). Sorted: height 6, a chain (7 comparisons).")],
 "q2": [("What are N_4 and N_5? What do they tell you?", "N_4 = 12, N_5 = 20. An AVL tree of height 5 needs at least 20 nodes, so 19 nodes can be at most height 4."),
        ("Worst-case height of an AVL tree with N keys?", "About 1.44 log2 N, so O(log N). A million keys: at most about 28 levels.")],
 "q3": [("How do you name the case at α (the deepest broken node)?", "By the first two turns from α towards the new key: LL, LR, RL or RR."),
        ("RR case: which rotation, and who goes up?", "Single LEFT rotation at α. α's right child goes up."),
        ("In a single rotation, what happens to the middle subtree Y?", "It changes parent: from k1's right to k2's left. Its keys lie between k1 and k2, so BST order holds."),
        ("Insert 3, 2, 1 into an AVL tree. Result?", "LL at 3, single right rotation: 2 with children 1 and 3.")],
 "q4": [("Insert 30, 10, 20 into an AVL tree. Case and result?", "LR at 30: double rotation, 20 goes to the root with children 10 and 30."),
        ("Why does a single rotation fail on a zig-zag (LR / RL)?", "The extra height is in the middle subtree Y; a single rotation keeps Y at the same depth, so the tree is still unbalanced, now on the other side."),
        ("Cost of one AVL insertion? Of one rotation?", "Insertion O(log N) (one path down and back up). A rotation is O(1).")],
 "q6": [("How many 1s are in the adjacency matrix of an undirected graph with m edges?", "2m: every edge sets A[u][v] and A[v][u].")],
 "q7": [("When does BFS mark a vertex visited: when enqueued or dequeued? Why?", "When enqueued, so no vertex enters the queue twice.")],
 "q8": [("Are DFS tree paths shortest paths?", "No. From 2, DFS reaches 7 via 2, 1, 3, 5, 6, 7 (5 edges) though 2, 1, 7 has 2. Only BFS tree paths are shortest.")],
 "q9": [("What is a DAG, and why do schedules need one?", "A directed graph with no directed cycle. On a cycle no task can go first."),
        ("Kahn's algorithm outputs fewer than n vertices. Meaning?", "The graph has a directed cycle; no topological order exists.")],
 "q10": [("Why must Dijkstra's weights be ≥ 0?", "A finished vertex's d must never improve later. A negative edge could make it cheaper after it was finished."),
         ("Dijkstra's running time with a priority queue? How is BFS related?", "O((n + m) log n). BFS is Dijkstra with every weight = 1.")],
}
sections = [("AVL trees", "Lecture 11", ["q1", "q2", "q3", "q4"]), ("Graphs", "Lecture 12", ["q5", "q6", "q7", "q8", "q9", "q10", "q11"])]
cards = []
for sname, lec, qids in sections:
    for qid in qids:
        q = next(x for x in c["quests"] if x["id"] == qid)
        for k in q["cards"]: cards.append((sname, qid, q["title"], k["front"], k["back"]))
        for f, b in EXTRA.get(qid, []): cards.append((sname, qid, q["title"], f, b))
# capstone cards: AVL-code card belongs with AVL; move it
cards = [x for x in cards if not (x[1] == "q11" and "AVL" in x[3])] + []
cap_avl = [x for x in cards]  # noop
c11 = next(x for x in c["quests"] if x["id"] == "q11")
avl_code = [("AVL trees", "q4", "When one twist is not enough", k["front"], k["back"]) for k in c11["cards"] if "AVL" in k["front"]]
idx = max(i for i, x in enumerate(cards) if x[1] == "q4") + 1
cards = cards[:idx] + avl_code + cards[idx:]
N = len(cards)
e = lambda s: html.escape(s)
css = """
@page{size:390px 844px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Bricolage Grotesque','Instrument Sans','Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:#12213f;
 background:#eef0f4;background-image:linear-gradient(#dde1ea 1px,transparent 1px),linear-gradient(90deg,#dde1ea 1px,transparent 1px);background-size:28px 28px}
.page{width:390px;height:844px;padding:26px 22px;display:flex;flex-direction:column;break-after:page;position:relative}
.top{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.chip{border:2px solid #12213f;border-radius:999px;padding:3px 10px;font-size:12px;font-weight:700;background:#fff}
.chip.blue{background:#2f5bff;color:#fff}.chip.yel{background:#ffc83d}
.qt{font-size:12.5px;color:#40527a;margin-top:10px;font-weight:600}
.card{flex:1;margin:22px 4px 26px 0;border:2.5px solid #12213f;border-radius:18px;box-shadow:6px 6px 0 #12213f;padding:28px 24px;display:flex;flex-direction:column;justify-content:center}
.front .card{background:#ffc83d}.back .card{background:#fff}
.lab{font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;margin-bottom:14px}
.front .lab{color:#12213f}.back .lab{color:#2f5bff}
.txt{font-size:25px;line-height:1.3;font-weight:700}
.back .txt{font-size:21px;font-weight:600}
.small{font-size:16px;color:#40527a;margin-top:18px;line-height:1.35}
.foot{font-size:12.5px;color:#40527a;text-align:center;font-weight:600}
.bar{height:8px;border:2px solid #12213f;border-radius:6px;background:#fff;margin-top:10px;overflow:hidden}.bar i{display:block;height:100%;background:#2f5bff}
.cover .card{background:#2f5bff;color:#fff}
.cover h1{font-size:38px;line-height:1.05;margin-bottom:14px}.cover p{font-size:16px;line-height:1.4;margin-top:10px}
.sheet{overflow:hidden}
.sheet h2{font-size:22px;margin:6px 0 10px}
.row{background:#fff;border:2px solid #12213f;border-radius:10px;padding:8px 10px;margin-bottom:7px;font-size:12.3px;line-height:1.32;break-inside:avoid}
.row b{display:block;margin-bottom:2px}
.sec{font-size:13px;font-weight:800;color:#2f5bff;margin:12px 0 6px;text-transform:uppercase;letter-spacing:.06em}
"""
out = [f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}</style></head><body>"]
nav = sum(1 for x in cards if x[0] == "AVL trees")
out.append(f"""<div class='page cover'><div class='top'><span class='chip yel'>CS 221</span><span class='chip'>Lectures 11 + 12</span></div>
<div class='card'><h1>AVL Trees &amp; Graphs<br>Flashcards</h1><p>{N} cards: {nav} on AVL trees, {N-nav} on graphs.</p>
<p><b>How to use:</b> read the yellow question page, say your answer out loud, then swipe to the white page to check.</p>
<p>Missed one? Note its number and redo only those tomorrow, then again in 3 days.</p><p>The last pages are a compact cheat sheet of every answer.</p></div>
<div class='foot'>From your AVL Trees &amp; Graphs study game · {N} cards</div></div>""")
cur = None
for i, (s, qid, qt, f, b) in enumerate(cards, 1):
    if s != cur:
        cur = s; lec = "Lecture 11" if s == "AVL trees" else "Lecture 12"
        cnt = sum(1 for x in cards if x[0] == s)
        out.append(f"<div class='page cover'><div class='top'><span class='chip yel'>{lec}</span></div><div class='card'><h1>{e(s)}</h1><p>{cnt} cards. Question first, answer on the next page.</p></div><div class='foot'>&nbsp;</div></div>")
    pct = round(100 * i / N)
    head = f"<div class='top'><span class='chip blue'>{e(s)}</span><span class='chip'>Card {i} / {N}</span></div><div class='qt'>{e(QSRC[qid])}: {e(qt)}</div><div class='bar'><i style='width:{pct}%'></i></div>"
    out.append(f"<div class='page front'>{head}<div class='card'><div class='lab'>Question</div><div class='txt'>{e(f)}</div></div><div class='foot'>Say it out loud, then swipe for the answer →</div></div>")
    out.append(f"<div class='page back'>{head}<div class='card'><div class='lab'>Answer</div><div class='txt'>{e(b)}</div><div class='small'>Q: {e(f)}</div></div><div class='foot'>Got it? Next card →  ·  Missed it? Note #{i}</div></div>")
# cheat sheet, split into real pages
CH = 8
chunks = [cards[k:k + CH] for k in range(0, N, CH)]
for ci, ch in enumerate(chunks):
    out.append(f"<div class='page sheet'><div class='top'><span class='chip yel'>Cheat sheet</span><span class='chip'>{ci+1} / {len(chunks)}</span></div><div style='margin-top:12px'>")
    cur = None
    for (s_, qid, qt, f, b) in ch:
        i = cards.index((s_, qid, qt, f, b)) + 1
        if s_ != cur: cur = s_; out.append(f"<div class='sec'>{e(s_)}</div>")
        out.append(f"<div class='row'><b>{i}. {e(f)}</b>{e(b)}</div>")
    out.append("</div></div>")
out.append("</body></html>")
open("flash.html", "w").write("".join(out))
print(N, nav)
