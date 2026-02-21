# AI সার্চ অ্যালগরিদম - পরীক্ষার স্টাডি গাইড

## মূল সার্চ অ্যালগরিদম এর Pseudocode

### ১. Depth-First Search (DFS) - গভীরতা-প্রথম অনুসন্ধান

```
DFS(initial_state, goal_state):
    stack = [initial_state]
    visited = set()

    while stack is not empty:
        current = stack.pop()

        if current in visited:
            continue

        visited.add(current)

        if current == goal_state:
            return solution

        for each successor of current:
            if successor not in visited:
                stack.push(successor)

    return no solution
```

**মনে রাখবে:** Stack ব্যবহার করে, গভীরে যায় আগে, মেমরি কম লাগে

### ২. Breadth-First Search (BFS) - প্রস্থ-প্রথম অনুসন্ধান

```
BFS(initial_state, goal_state):
    queue = [initial_state]
    visited = set()

    while queue is not empty:
        current = queue.dequeue()

        if current in visited:
            continue

        visited.add(current)

        if current == goal_state:
            return solution

        for each successor of current:
            if successor not in visited:
                queue.enqueue(successor)

    return no solution
```

**মনে রাখবে:** Queue ব্যবহার করে, লেভেল বাই লেভেল যায়, shortest path পায়

### ৩. Depth-Limited Search (DLS) - সীমাবদ্ধ গভীরতা অনুসন্ধান

```
DLS(initial_state, goal_state, limit):
    stack = [(initial_state, 0)]  // (state, depth)
    visited = set()

    while stack is not empty:
        current, depth = stack.pop()

        if current in visited:
            continue

        visited.add(current)

        if current == goal_state:
            return solution

        if depth < limit:
            for each successor of current:
                if successor not in visited:
                    stack.push((successor, depth + 1))

    return no solution
```

**মনে রাখবে:** DFS এর মতো কিন্তু depth limit আছে

### ৪. Iterative Deepening Search (IDDS) - পুনরাবৃত্তিমূলক গভীরতা বৃদ্ধি

```
IDDS(initial_state, goal_state):
    for depth_limit = 0 to infinity:
        result = DLS(initial_state, goal_state, depth_limit)
        if result is not failure:
            return result

    return no solution
```

**মনে রাখবে:** বারবার DLS কল করে depth বাড়িয়ে বাড়িয়ে

### ৫. A\* Search - এ-স্টার সার্চ

```
A_Star(initial_state, goal_state):
    priority_queue = [(f_score, initial_state)]  // f = g + h
    visited = set()
    g_score = {initial_state: 0}

    while priority_queue is not empty:
        current = priority_queue.pop_min()

        if current in visited:
            continue

        visited.add(current)

        if current == goal_state:
            return solution

        for each successor of current:
            new_g = g_score[current] + cost(current, successor)

            if successor not in g_score or new_g < g_score[successor]:
                g_score[successor] = new_g
                f_score = new_g + heuristic(successor, goal_state)
                priority_queue.push((f_score, successor))

    return no solution
```

**মনে রাখবে:** f(n) = g(n) + h(n) ব্যবহার করে, heuristic লাগে

### ৬. Uniform Cost Search (UCS) - সমান খরচ অনুসন্ধান

```
UCS(initial_state, goal_state):
    priority_queue = [(0, initial_state)]  // (cost, state)
    visited = set()

    while priority_queue is not empty:
        cost, current = priority_queue.pop_min()

        if current in visited:
            continue

        visited.add(current)

        if current == goal_state:
            return solution

        for each successor of current:
            if successor not in visited:
                new_cost = cost + step_cost
                priority_queue.push((new_cost, successor))

    return no solution
```

**মনে রাখবে:** সবচেয়ে কম cost এর node আগে expand করে

---

## সমস্যা-নির্দিষ্ট বিস্তারিত তথ্য

### ১. Water Jug Problem - পানির জগ সমস্যা

**সমস্যা:** দুইটা জগ (৪L এবং ৩L) দিয়ে ঠিক ২L পানি মাপতে হবে

**State Representation:** `(jug1, jug2)`  
**Initial State:** `(0, 0)`  
**Goal State:** `(2, *)` অথবা `(*, 2)`

**অপারেশন গুলো:**

1. জগ১ সম্পূর্ণ ভর্তি করো
2. জগ২ সম্পূর্ণ ভর্তি করো
3. জগ১ খালি করো
4. জগ২ খালি করো
5. জগ১ থেকে জগ২-তে ঢালো (যতক্ষণ জগ২ ভরে যায় বা জগ১ খালি হয়)
6. জগ২ থেকে জগ১-এ ঢালো (যতক্ষণ জগ১ ভরে যায় বা জগ২ খালি হয়)

**মূল কোড:**

```
is_goal(state):
    return state[0] == 2 or state[1] == 2

get_successors(state):
    jug1, jug2 = state
    successors = []

    successors.add((4, jug2))           # জগ১ ভরো
    successors.add((jug1, 3))           # জগ২ ভরো
    successors.add((0, jug2))           # জগ১ খালি করো
    successors.add((jug1, 0))           # জগ২ খালি করো

    # জগ১ থেকে জগ২-তে ঢালো
    pour = min(jug1, 3 - jug2)
    successors.add((jug1 - pour, jug2 + pour))

    # জগ২ থেকে জগ১-এ ঢালো
    pour = min(jug2, 4 - jug1)
    successors.add((jug1 + pour, jug2 - pour))

    return successors
```

---

### ২. Missionaries and Cannibals Problem - মিশনারি ও নরখাদক সমস্যা

**সমস্যা:** ৩ জন মিশনারি এবং ৩ জন নরখাদক নদী পার হবে একটা নৌকা দিয়ে (ধারণক্ষমতা ২)  
**শর্ত:** কোন পাশেই নরখাদক মিশনারি থেকে বেশি হতে পারবে না

**State Representation:** `(m_left, c_left, m_right, c_right, boat)`  
যেখানে boat: 0 = বাম পাশ, 1 = ডান পাশ  
**Initial State:** `(3, 3, 0, 0, 0)`  
**Goal State:** `(0, 0, 3, 3, 1)`

**ভ্যালিডেশন:**

```
is_valid(state):
    m_left, c_left, m_right, c_right, boat = state

    // সীমানা চেক করো
    if any value < 0 or > 3:
        return false

    // মিশনারি কম আছে কিনা চেক করো
    if m_left > 0 and c_left > m_left:
        return false
    if m_right > 0 and c_right > m_right:
        return false

    return true
```

**মুভ গুলো:** (1,0), (2,0), (0,1), (0,2), (1,1)  
নৌকায় মিশনারি এবং নরখাদক এর সংখ্যা

---

### ৩. Farmer, Goat, Cabbage, and Tiger Problem - কৃষক, ছাগল, বাঁধাকপি ও বাঘ সমস্যা

**সমস্যা:** সবাইকে নদী পার করাতে হবে। ছাগল বাঁধাকপি বা বাঘের সাথে একা থাকতে পারবে না

**State Representation:** `(farmer, goat, cabbage, tiger)`  
যেখানে 0 = বাম পাশ, 1 = ডান পাশ  
**Initial State:** `(0, 0, 0, 0)`  
**Goal State:** `(1, 1, 1, 1)`

**ভ্যালিডেশন:**

```
is_valid(state):
    farmer, goat, cabbage, tiger = state

    // ছাগল ও বাঁধাকপি একা (কৃষক ছাড়া)
    if goat == cabbage and farmer != goat:
        return false

    // ছাগল ও বাঘ একা (কৃষক ছাড়া)
    if goat == tiger and farmer != goat:
        return false

    return true
```

**মুভ গুলো:** কৃষক একা বা একটা জিনিস নিয়ে পার হয়

---

### ৪. Maze Problem - গোলকধাঁধা সমস্যা

**সমস্যা:** শুরু (0,0) থেকে লক্ষ্য (4,4) পর্যন্ত পথ খুঁজে বের করো

**State Representation:** `(row, col)`  
**Initial State:** `(0, 0)`  
**Goal State:** `(4, 4)`

**Maze প্রতিনিধিত্ব:**

```
maze = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [0, 1, 0, 0, 0],
    [0, 0, 0, 1, 0]
]
// 0 = পথ, 1 = দেয়াল
```

**সাকসেসর:**

```
get_successors(state):
    row, col = state
    moves = [(0,1), (1,0), (0,-1), (-1,0)]  // ডান, নিচ, বাম, উপর
    successors = []

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 5 and 0 <= new_col < 5:
            if maze[new_row][new_col] == 0:
                successors.add((new_row, new_col))

    return successors
```

---

### ৫. 8-Puzzle Problem - ৮-পাজল সমস্যা

**সমস্যা:** টাইল স্লাইড করে initial state থেকে goal state এ যেতে হবে

**State Representation:** 3x3 grid যেখানে 0 মানে খালি জায়গা

```
Initial:              Goal:
1  2  3              1  2  3
4  0  6       →      4  5  6
7  5  8              7  8  0
```

**সাকসেসর:**

```
get_successors(board):
    // খালি জায়গা (0) খুঁজে বের করো
    blank_row, blank_col = find_blank(board)

    moves = [(-1,0), (1,0), (0,-1), (0,1)]  // উপর, নিচ, বাম, ডান
    successors = []

    for dr, dc in moves:
        new_row = blank_row + dr
        new_col = blank_col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_board = copy(board)
            swap(new_board, blank_row, blank_col, new_row, new_col)
            successors.add(new_board)

    return successors
```

**Manhattan Distance Heuristic (A\* এর জন্য):**

```
manhattan_distance(board, goal):
    distance = 0
    for each tile in board:
        if tile != 0:
            current_row, current_col = position_of(tile, board)
            goal_row, goal_col = position_of(tile, goal)
            distance += |current_row - goal_row| + |current_col - goal_col|
    return distance
```

---

## অ্যালগরিদম তুলনা (এক নজরে)

| অ্যালগরিদম | ডেটা স্ট্রাকচার | সম্পূর্ণ? | সর্বোত্তম? | সময়   | স্পেস  |
| ---------- | --------------- | --------- | ---------- | ------ | ------ |
| DFS        | Stack (LIFO)    | না        | না         | O(b^m) | O(bm)  |
| BFS        | Queue (FIFO)    | হ্যাঁ     | হ্যাঁ\*    | O(b^d) | O(b^d) |
| DLS        | Stack + Depth   | না        | না         | O(b^l) | O(bl)  |
| IDDS       | DLS iterations  | হ্যাঁ     | হ্যাঁ\*    | O(b^d) | O(bd)  |
| A\*        | Priority Queue  | হ্যাঁ     | হ্যাঁ\*\*  | O(b^d) | O(b^d) |
| UCS        | Priority Queue  | হ্যাঁ     | হ্যাঁ      | O(b^d) | O(b^d) |

\*সর্বোত্তম যদি step cost সমান হয়  
\*\*সর্বোত্তম যদি heuristic admissible হয়

---

## মনে রাখার মূল পয়েন্ট

1. **DFS:** Stack ব্যবহার করে, গভীরে যায় আগে, মেমরি কম লাগে
2. **BFS:** Queue ব্যবহার করে, লেভেল বাই লেভেল যায়, shortest path পায়
3. **DLS:** DFS কিন্তু depth limit সহ, infinite path এড়ায়
4. **IDDS:** বারবার DLS কল করে depth বাড়িয়ে বাড়িয়ে
5. **A\*:** f(n) = g(n) + h(n) ব্যবহার করে, admissible heuristic লাগে
6. **UCS:** সবচেয়ে কম cost এর node আগে expand করে, heuristic লাগে না

### State Representation টিপস:

- Tuple ব্যবহার করো immutability এবং hashing এর জন্য
- Path/cost state এর সাথে রাখো যখন দরকার
- সবসময় visited set চেক করো cycle এড়াতে

### সাধারণ ভুল গুলো এড়াবে:

- State কে visited mark করতে ভুলে যাওয়া
- Successor state validate না করা
- ভুল data structure (stack vs queue)
- DLS এ depth limit ভুলে যাওয়া

---

## পরীক্ষার টিপস

1. **Pseudocode এ থাকতে হবে:**
    - Initialization (data structure + visited set)
    - Main loop with termination condition
    - Goal check
    - Successor generation
    - Visited check

2. **প্রতিটা সমস্যার জন্য মনে রাখবে:**
    - State representation কী
    - Initial এবং goal state কী
    - Valid operations/moves কী কী
    - Constraints/validation কী

3. **অ্যালগরিদম নির্বাচন:**
    - BFS ব্যবহার করবে shortest path এর জন্য (unweighted)
    - A\* ব্যবহার করবে shortest path এর জন্য (weighted/heuristic available)
    - DFS ব্যবহার করবে memory-constrained সমস্যার জন্য
    - IDDS ব্যবহার করবে complete+optimal কম মেমরিতে

---

## পরীক্ষায় মনে রাখার সহজ কৌশল

### অ্যালগরিদম চেনার উপায়:

- **Stack দেখলে** = DFS বা DLS
- **Queue দেখলে** = BFS
- **Priority Queue + heuristic** = A\*
- **Priority Queue + শুধু cost** = UCS
- **Loop এর মধ্যে DLS** = IDDS

### কোড লেখার সময়:

1. প্রথমে data structure declare করো
2. visited set ভুলবে না
3. while loop লিখো
4. goal check করো
5. successor generate করো
6. visited check করে push/enqueue করো

### সমস্যা solve করার সময়:

1. State কী হবে সেটা ঠিক করো (tuple হলে ভালো)
2. Initial আর goal state লিখো
3. Operations/moves গুলো লিস্ট করো
4. Validation function লিখো (যদি constraint থাকে)
5. Successor generation function লিখো

---

**তোমার পরীক্ষা ভালো হোক! 🎓 সব মনে রাখতে পারবে ইনশাআল্লাহ!**
