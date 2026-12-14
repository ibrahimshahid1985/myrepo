from c1 import *

code_single = """Position SingleRotateWithLeft( Position K2 )   /* case LL */
{
   Position K1;
   K1 = K2->Left;            /* 1. k1 is k2's left child      */
   K2->Left = K1->Right;     /* 2. Y moves across to k2       */
   K1->Right = K2;           /* 3. k2 hangs below k1          */
   K2->Height = Max( Height(K2->Left), Height(K2->Right) ) + 1;
   K1->Height = Max( Height(K1->Left), K2->Height ) + 1;
   return K1;                /* 4. k1 is the new subtree root */
}"""

q3 = {
 "id": "q3", "title": "How do you repair a tree after inserting?", "world": "1-3", "minutes": 16, "source": "AVL:4-13",
 "question": "Inserting one key can break the AVL rule somewhere up the tree. How do you fix it by moving only three links?",
 "previously": "Quest 2 gave the AVL rule and the balance factor. An insert can push some balance factor to ±2. Now we repair it.",
 "needs": ["bst_insert", "balance_factor", "avl_property"],
 "outcomes": ["Insert into an AVL tree: BST insert, walk up, fix the deepest broken node", "Name the four cases LL, RR, LR, RL", "Perform a single rotation (LL and RR) by hand and read the C++ code"],
 "next_hook": "Single rotations fix LL and RR. But slide 14 asks: what about the zig-zag cases LR and RL? A single twist fails there. Next quest.",
 "steps": [
  {"type": "predict", "prompt": "In the tree on slide 4 (root 5, ..., right child 8 with left child 7) you insert 6. Which node becomes unbalanced first, looking from 6 upward: 7, 8 or 5?",
   "answer": "**8.** 7 is fine (+1). At 8 the left side now has height 1 and the right side is empty (-1): +2. The deepest broken node is the one we repair."},
  {"type": "idea", "title": "AVL insert = BST insert + repair", "teaches": ["avl_insert"], "needs": ["bst_insert", "balance_factor"], "viz": fig_ins, "source": "AVL:4-5, AVL:9",
   "lines": ["1. Insert the key as a new leaf, exactly as in a BST.",
             "2. Only nodes on the path from the new leaf up to the root can change height, because only their subtrees changed.",
             "3. Walk up that path. At each node check the balance factor.",
             "4. At the **first** (deepest) node with ±2, call it α, do a rotation. After that one repair the whole tree is AVL again; insertion stops."],
   "keep": "Walk up from the new leaf; repair the deepest broken node; done. Cost: the path length, $O(\\log N)$."},
  {"type": "quiz", "ids": ["c1"]},
  {"type": "idea", "title": "Four ways to break α", "teaches": ["four_cases"], "needs": ["avl_insert"], "viz": fig_cases, "source": "AVL:6, AVL:8",
   "lines": ["Look at the first two steps on the path from α down to the new key.",
             "**LL** (case 1): Left, then Left. **LR** (case 2): Left, then Right.",
             "**RL** (case 3): Right, then Left. **RR** (case 4): Right, then Right.",
             "Straight lines (LL, RR) need a **single rotation**. Zig-zags (LR, RL) need a **double rotation** (slide 7)."],
   "trap": "The case is decided at α by the **first two** steps towards the new key, not by where the leaf ends up far below."},
  {"type": "quiz", "ids": ["c2"]},
  {"type": "idea", "title": "Single rotation (LL case)", "teaches": ["single_rotation"], "needs": ["four_cases", "bst"], "viz": fig_single, "source": "AVL:10",
   "lines": ["k2 = α (broken), k1 = its left child. X, Y, Z are whole subtrees.",
             "Lift k1 up. k2 becomes k1's right child. Y, which lived between k1 and k2, becomes k2's left child.",
             "Slide 8 calls this a **single right rotation**. The mirror image, for RR, is a **single left rotation**.",
             "Only 3 links change, so it costs $O(1)$."],
   "keep": "LL → rotate right at α. RR → rotate left at α. The middle child goes up."},
  {"type": "code", "title": "The same move in C++ (slide 30)", "needs": ["single_rotation"], "source": "AVL:30-31", "code": code_single,
   "lines": ["Lines 1 to 3 are exactly the three link moves from the picture.",
             "Heights are recomputed bottom-up: k2 first (it is now lower), then k1.",
             "The caller stores the return value: `T = SingleRotateWithLeft(T)`, so the parent now points at k1.",
             "`SingleRotateWithRight` (slide 31) is the mirror: swap every Left and Right."],
   "trap": "The names follow Weiss: 'RotateWithLeft' means 'rotate with the left child', which is a right rotation. Do not let the word 'Left' confuse the direction."},
  {"type": "worked", "title": "Worked: insert 3, 2, 1, 4, 5, 6, 7 into an AVL tree", "needs": ["single_rotation", "avl_insert", "four_cases"], "viz": fig_w1, "source": "AVL:11-13",
   "problem": "Same keys as Quest 1, which built a tree of height 4. Now keep it AVL.",
   "steps": [
     {"label": "3, 2, 1", "work": "After 1, node 3 has balance +2; path 3 → 2 → 1 is LL. Rotate right at 3: 2[1, 3].", "why": "Straight line to the left, so a single right rotation lifts the middle key 2."},
     {"label": "4", "work": "4 goes right of 3. Balances: 3 is -1, 2 is -1. Fine.", "why": "No node reaches ±2."},
     {"label": "5", "work": "5 goes right of 4. Node 3 is -2, path R, R: RR. Rotate left at 3: 4 takes its place, 2[1, 4[3, 5]].", "why": "3 is the deepest broken node; 2 is still fine (-1) after the fix."},
     {"label": "6", "work": "6 goes right of 5. Now the root 2 is -2 (left height 0, right height 2), path R, R: RR. Rotate left at 2: 4[2[1, 3], 5[ , 6]].", "why": "3 moves across: it was 4's left subtree (the Y), it becomes 2's right subtree."},
     {"label": "7", "work": "7 goes right of 6. Node 5 is -2, RR. Rotate left at 5: 6[5, 7].", "why": "The deepest broken node is 5, not the root."}],
   "answer": "Final tree 4[2[1, 3], 6[5, 7]]: height **2**, a perfect tree. The plain BST had height 4.",
   "check": "In-order (left, node, right) reads 1, 2, 3, 4, 5, 6, 7: the rotations kept the BST order."},
  {"type": "solve", "title": "Your turn: 10, 20, 30, 40, 50", "needs": ["single_rotation", "avl_insert", "four_cases"],
   "problem": "Insert 10, 20, 30, 40, 50 into an empty AVL tree. Name each rotation (case and node) and draw the final tree.",
   "hints": ["After 30, check 10's balance factor. Which case?", "All of these are RR cases: rotate left at the deepest broken node.", "After 50, the deepest broken node is 30, not the root."],
   "steps": [{"label": "30", "work": "10 is -2, RR: rotate left at 10 → 20[10, 30]."},
             {"label": "40", "work": "40 right of 30. Balances fine (30 is -1, 20 is -1)."},
             {"label": "50", "work": "30 is -2, RR: rotate left at 30 → 20[10, 40[30, 50]]."}],
   "answer": "Two RR rotations (at 10, then at 30). Final: **20[10, 40[30, 50]]**, height 2."},
  {"type": "quiz", "ids": ["c3", "c4"]},
  {"type": "cards"}],
 "quiz": [
  Q("c1", "After inserting a key into an AVL tree, which nodes can have a new balance factor?", "Only the nodes on the path from the new leaf to the root", ["Every node in the tree", "Only the new leaf's parent", "Only the root"], "Only those nodes got a changed subtree (slide 5). That is why we walk up the path and why insert is O(log N).", ["avl_insert"], "AVL:5"),
  Q("c2", "Keys 50, 20, 30 are inserted in that order. Which case is it at 50?", "LR", ["LL", "RL", "RR"], "From 50 the path to 30 goes Left (to 20), then Right (30 > 20): LR. LL would need the third key to be smaller than 20.", ["four_cases"], "AVL:8"),
  Q("c3", "In the LL single rotation at k2 (left child k1), what happens to k1's right subtree Y?", "It becomes k2's left subtree", ["It stays k1's right subtree", "It becomes k1's left subtree", "It is moved to the root"], "k1's right link must point to k2 now, so Y moves to the slot k1 frees up: k2's left. Its keys lie between k1 and k2, so the order holds.", ["single_rotation", "bst"], "AVL:30"),
  Q("c4", "Insert 3, 2, 1 into an empty AVL tree. What is the root afterwards?", "2", ["3", "1", "The tree stays 3[2[1]]"], "Node 3 gets +2 (LL), so a single right rotation lifts 2 (slide 11). 3[2[1]] is the plain BST, which breaks the AVL rule.", ["single_rotation", "avl_property"], "AVL:11")],
 "cards": [
  {"front": "Steps of AVL insertion?", "back": "BST insert as a leaf; walk up the path; at the deepest node with ±2, rotate; stop.", "concepts": ["avl_insert"]},
  {"front": "Which cases need a single rotation, which a double?", "back": "LL, RR: single. LR, RL: double.", "concepts": ["four_cases"]},
  {"front": "LL single rotation at k2: three moves?", "back": "k1 = k2.left; k2.left = k1.right (Y moves); k1.right = k2. k1 is the new root.", "concepts": ["single_rotation"]}],
 "recap": {"lines": ["Insert like a BST, then walk up and fix the deepest broken node.", "Case = first two turns from α: LL, LR, RL, RR.", "LL: rotate right; RR: rotate left. Y changes parent.", "One rotation per insert is enough."], "teach": "Draw X, Y, Z and show a friend how a single rotation fixes LL without breaking the BST order."}
}

code_insert = """AvlTree Insert( int X, AvlTree T )
{
  if ( T == NULL ) {                 /* new leaf, height 0        */
      T = new AvlNode;  T->Element = X;  T->Height = 0;
      T->Left = T->Right = NULL;
  }
  else if ( X < T->Element ) {
      T->Left = Insert( X, T->Left );                 /* go left  */
      if ( Height( T->Left ) - Height( T->Right ) == 2 )
          if ( X < T->Left->Element )
              T = SingleRotateWithLeft( T );          /* LL       */
          else
              T = DoubleRotateWithLeft( T );          /* LR       */
  }
  else if ( X > T->Element ) {
      T->Right = Insert( X, T->Right );               /* go right */
      if ( Height( T->Right ) - Height( T->Left ) == 2 )
          if ( X > T->Right->Element )
              T = SingleRotateWithRight( T );         /* RR       */
          else
              T = DoubleRotateWithRight( T );         /* RL       */
  }
  /* else X is already in the tree: do nothing */
  T->Height = Max( Height( T->Left ), Height( T->Right ) ) + 1;
  return T;
}

Position DoubleRotateWithLeft( Position K3 )      /* LR */
{
  K3->Left = SingleRotateWithRight( K3->Left );   /* turn at k1 */
  return SingleRotateWithLeft( K3 );              /* turn at k3 */
}"""

q4 = {
 "id": "q4", "title": "When one twist is not enough", "world": "1-4", "minutes": 16, "source": "AVL:14-37",
 "question": "Insert 30, 10, 20. A single rotation just flips the problem to the other side. What fixes a zig-zag?",
 "previously": "Quest 3 fixed the straight-line cases LL and RR with one rotation. The zig-zag cases LR and RL are left.",
 "needs": ["single_rotation", "four_cases", "avl_insert"],
 "outcomes": ["Explain why a single rotation fails on LR / RL", "Perform a double rotation by hand", "Trace a long insertion sequence with all four cases", "Read the C++ Insert and DoubleRotate code"],
 "next_hook": "AVL trees are done: every insert is O(log N). Trees are one kind of network. Next: graphs, where any node may link to any other, and cycles appear.",
 "steps": [
  {"type": "predict", "prompt": "Insert 30, 10, 20 into an AVL tree. You try one single right rotation at 30. Is the tree balanced afterwards?",
   "answer": "**No.** You get 10 with right child 30, and 20 under 30: now 10 is broken the other way (-2). The middle key 20 has to go to the top, which takes two rotations."},
  {"type": "idea", "title": "Why a single rotation fails", "needs": ["single_rotation", "four_cases"], "viz": fig_fail, "source": "AVL:14",
   "lines": ["In an LR case the extra height is in the **middle** subtree Y (between k1 and k2).",
             "A single rotation moves Y across but keeps it at the same depth, so the tree stays one too tall, just on the other side.",
             "The fix is to lift the root of Y itself."]},
  {"type": "idea", "title": "Double rotation (LR and RL)", "teaches": ["double_rotation"], "needs": ["single_rotation"], "viz": fig_double, "source": "AVL:15-16",
   "lines": ["LR at k3: k1 = k3's left child, k2 = k1's right child (the grandchild where the key went).",
             "Step 1: single **left** rotation at k1. Step 2: single **right** rotation at k3.",
             "Net effect: k2 goes to the top with k1 on its left and k3 on its right. B goes to k1, C goes to k3.",
             "RL is the mirror: right rotation at the child, then left rotation at α."],
   "keep": "Zig-zag: the **grandchild** becomes the new root of the subtree."},
  {"type": "quiz", "ids": ["d1"]},
  {"type": "compare", "title": "Single vs double, side by side", "needs": ["single_rotation", "double_rotation", "four_cases"], "source": "AVL:7-8",
   "headers": ["Single rotation", "Double rotation"],
   "rows": [["Cases", "LL, RR (straight line)", "LR, RL (zig-zag)"],
            ["Who goes to the top", "The child of α", "The grandchild of α"],
            ["Example from slide 8", "30, 20, 10 or 10, 20, 30", "30, 10, 20 or 10, 30, 20"],
            ["Result in all four examples", "20 becomes the root", "20 becomes the root"],
            ["Number of turns", "1", "2 (child first, then α)"],
            ["Cost", "$O(1)$", "$O(1)$"]],
   "keep": "All four examples on slide 8 end with 20 at the top: the middle key wins."},
  {"type": "worked", "title": "Worked: insert 16, 15, 14, 13, 12, 11, 10, 8, 9", "needs": ["double_rotation", "single_rotation", "four_cases", "avl_insert"], "viz": fig_w2, "source": "AVL:17-23",
   "problem": "Continue from the perfect tree 4[2[1, 3], 6[5, 7]] of Quest 3 (slides 17 to 23). Name every repair.",
   "steps": [
     {"label": "16", "work": "Right of 7. No node at ±2.", "why": "Heights on the path change only by 1."},
     {"label": "15", "work": "7 is -2. Path from 7: Right (16), Left (15): **RL**. Double rotation: 15 rises, 7[ ] and 16 become its children.", "why": "Zig-zag, so the grandchild 15 goes to the top (slide 17)."},
     {"label": "14", "work": "6 is -2. Path 6 → 15 → 7: Right, Left: **RL** at 6. 7 rises: 7[6[5], 15[14, 16]].", "why": "The new key went into the left subtree of 6's right child (slide 19)."},
     {"label": "13", "work": "Root 4 is -2. Path 4 → 7 → 15: Right, Right: **RR**. Single left rotation at 4: 7 becomes the root.", "why": "Slide 20 says it: 'this is single rotation: RR case'. 6 moves across to 4's right."},
     {"label": "12", "work": "14 is +2, path Left, Left: **LL** at 14. Single right rotation: 13[12, 14].", "why": "Deepest broken node is 14 (slide 21)."},
     {"label": "11, 10", "work": "11: **LL** at 15 → 13 rises. 10: **LL** at 12 → 11[10, 12].", "why": "Straight lines to the left each time (slide 22)."},
     {"label": "8", "work": "Left of 10. All balances within ±1.", "why": "10 is +1, 11 is +1, 13 is +1, root 7 is -1."},
     {"label": "9", "work": "10 is +2. Path 10 → 8 → 9: Left, Right: **LR**. Double rotation: 9[8, 10].", "why": "Zig-zag, the grandchild 9 goes up (slide 23)."}],
   "answer": "Final: 7[4[2[1, 3], 6[5]], 13[11[9[8, 10], 12], 15[14, 16]]]: 16 keys, height **4**. A plain BST of this sequence would be far taller.",
   "check": "Height 4 needs at least $N_4 = 12$ nodes and fits at most 31: 16 is inside that range."},
  {"type": "code", "title": "Insert and DoubleRotate in C++ (slides 27-33)", "teaches": ["avl_code"], "needs": ["avl_insert", "double_rotation"], "source": "AVL:25-33", "code": code_insert,
   "lines": ["Each node stores its `Height`; `Height(NULL)` returns -1 (slide 26), so the empty-subtree rule is built in.",
             "Recursion goes down; the checks run on the way **back up**, so the first node that finds a difference of 2 is the deepest one.",
             "`X < T->Left->Element` tells LL from LR: did the key go left or right at the child?",
             "A double rotation is literally two single rotations: first at the child, then at α.",
             "The last line recomputes the height of every node on the path, which is $O(1)$ each, $O(\\log N)$ in total."],
   "trap": "A difference of exactly 2 is tested (not ≥ 2): after one insert it can never be 3, because the tree was AVL before."},
  {"type": "quiz", "ids": ["d2"]},
  {"type": "solve", "title": "Your turn: the practice from slide 37", "needs": ["double_rotation", "single_rotation", "avl_insert", "avl_code"], "source": "AVL:37",
   "problem": "Insert 10, 20, 30, 40, 50, 25 into an empty AVL tree. Name each rotation and give the final tree. (Slide 37 asks you to compare with the program's output.)",
   "hints": ["The first five keys are your Quest 3 exercise: 20[10, 40[30, 50]].", "Insert 25: go 20 → 40 → 30 → left of 30. Which node is now ±2?", "Root 20 is -2. The path goes Right (40), then Left (30): which case?"],
   "steps": [{"label": "10 to 50", "work": "RR at 10, then RR at 30: 20[10, 40[30, 50]]."},
             {"label": "25", "work": "25 is the left child of 30. Root 20: left height 0, right height 2 → -2."},
             {"label": "Case", "work": "From 20: Right to 40, Left to 30: **RL**. Double rotation, grandchild 30 to the top."},
             {"label": "Result", "work": "30[20[10, 25], 40[ , 50]]: 25 (subtree B) goes to 20, 40 keeps 50."}],
   "answer": "Rotations: RR at 10, RR at 30, **RL at 20**. Final tree **30[20[10, 25], 40[, 50]]**."},
  {"type": "quiz", "ids": ["d3", "d4"]},
  {"type": "cards"}],
 "quiz": [
  Q("d1", "In an LR case at k3 (left child k1, grandchild k2), which node is the root after the double rotation?", "k2", ["k1", "k3", "It depends on the subtree sizes"], "The grandchild always goes up in a double rotation. k1 would be the answer for a single rotation, which fails here.", ["double_rotation"], "AVL:15"),
  Q("d2", "In the C++ Insert, how does the code tell case LL from case LR at node T?", "It compares X with T->Left->Element", ["It compares the heights of T->Left->Left and T->Left->Right", "It counts the nodes in T->Left", "It checks whether T is the root"], "If the new key is smaller than the left child's key, it went left again (LL); otherwise it went right (LR). Comparing grandchild heights would also work, but it is not what this code does.", ["avl_code", "four_cases"], "AVL:28"),
  Q("d3", "Insert 10, 30, 20 into an empty AVL tree. Which repair happens?", "RL double rotation at 10; 20 becomes the root", ["RR single rotation at 10; 30 becomes the root", "LR double rotation at 30", "No repair, the tree is balanced"], "From 10: Right (30), then Left (20). A zig-zag, so the grandchild 20 rises (slide 8). A single left rotation would leave 30 on top with 10 and 20 hanging badly.", ["double_rotation", "four_cases"], "AVL:8"),
  Q("d4", "What is the running time of one AVL insertion with N keys?", "$O(\\log N)$", ["$O(1)$", "$O(N)$", "$O(N \\log N)$"], "Walking down and back up is one path, and the height is O(log N) (Quest 2). A rotation is O(1), so it does not change that. O(1) is the rotation alone.", ["avl_insert", "log_height"], "AVL:9")],
 "cards": [
  {"front": "Double rotation for LR at k3: which two single rotations?", "back": "Left rotation at k1 (k3's left child), then right rotation at k3. Grandchild k2 goes up.", "concepts": ["double_rotation"]},
  {"front": "Why does Height(NULL) return -1 in the C++ code?", "back": "An empty subtree has height -1, so a leaf gets 1 + max(-1, -1) = 0 without special cases.", "concepts": ["avl_code", "height"]}],
 "recap": {"lines": ["Zig-zag cases (LR, RL) need a double rotation: the grandchild goes up.", "A double rotation = single at the child + single at α.", "The C++ code checks balance on the way back up the recursion.", "Insert costs O(log N)."], "teach": "Take 30, 10, 20 and show why one rotation fails and two succeed."}
}
