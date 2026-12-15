import json, re, sys
c = json.load(open("course.json"))
GONE = {"tree_terms", "bst", "bst_insert", "degenerate"}
c["quests"] = c["quests"][1:]                      # cut Quest 1 (bridge, not in slides)
c["title"] = "AVL Trees & Graphs: quiz cram"
c["slug"] = "cs221-avl-graphs-cram"
c["subtitle"] = "CS 221, Lectures 11 and 12: the slide content only, for tomorrow's quiz."
c["about"] = c["about"].replace("Quest 1 (trees and BSTs) is a bridge that is not in the slides. ", "Cram version: guess-first questions, analogies, slider labs and the BST bridge quest are cut. ")
c["concepts"] = [x for x in c["concepts"] if x["id"] not in GONE]
for g in c["glossary"]:
    if g["where"] == "Quest 1": g["where"] = "Background"

def clean(o):
    if isinstance(o, dict):
        for k in ("needs", "concepts"):
            if k in o and isinstance(o[k], list): o[k] = [x for x in o[k] if x not in GONE]
        o.pop("analogy", None)
        for v in o.values(): clean(v)
    elif isinstance(o, list):
        for x in o: clean(x)

for q in c["quests"]:
    q["steps"] = [s for s in q["steps"] if s["type"] not in ("predict", "lab")]
    q["minutes"] = max(8, q["minutes"] - 3)
clean(c["quests"])

q2 = c["quests"][0]
q2["previously"] = "A binary search tree (BST) keeps smaller keys on the left and bigger keys on the right. Fed keys in sorted order it becomes one long chain, as slow as a list (slide 10: height 4 for 7 keys). AVL trees prevent that."
avl = next(s for s in q2["steps"] if s.get("title") == "The AVL property")
avl["teaches"] = ["height", "avl_property"]; avl["needs"] = []
avl["lines"].insert(0, "**Height** of a node = edges on the longest path down to a leaf. A leaf has height 0, an empty subtree -1 (slide 2).")
for s in q2["steps"]:
    if s.get("teaches") == ["log_height"]:
        s["lines"] = [l.replace("Compare Quest 1: a plain BST could reach height N - 1.", "Compare: a plain BST built from sorted keys can reach height N - 1.") for l in s["lines"]]
q2["needs"] = []

txt = json.dumps(c, ensure_ascii=False)
txt = txt.replace("Same keys as Quest 1, which built a tree of height 4. Now keep it AVL.", "A plain BST of these keys has height 4 (slide 10). Now keep it AVL.")
txt = txt.replace("That kills the five-friends puzzle: 15 is odd.", "Example: 5 people who each have exactly 3 friends among them is impossible: 5 × 3 = 15 is odd.")
txt = txt.replace("Quests 1 to 4", "Quests 1 to 3").replace("Quests 5 to 10", "Quests 4 to 9")
txt = re.sub(r"Quest (\d+)", lambda m: f"Quest {int(m.group(1)) - 1}" if int(m.group(1)) >= 2 else m.group(0), txt)
c = json.loads(txt)
a = g_ = 0
for q in c["quests"]:
    if q["world"].startswith("1-"): a += 1; q["world"] = f"1-{a}"
    elif q["world"].startswith("2-"): g_ += 1; q["world"] = f"2-{g_}"
json.dump(c, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(len(c["quests"]), sum(len(q["steps"]) for q in c["quests"]))
