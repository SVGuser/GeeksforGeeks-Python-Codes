# Detect Cycle in a Directed Graph (DFS + 3-Color States)

A clean Python solution to the GeeksforGeeks problem
[Detect Cycle in a Directed Graph](https://www.geeksforgeeks.org/problems/detect-cycle-in-a-directed-graph/1)
using **Depth-First Search (DFS)** with three node states.

---

## 📌 Problem Statement

Given a **directed graph** with `V` vertices (numbered `0` to `V-1`) represented as an
adjacency list `adj`, where `adj[i]` contains all vertices that `i` points to,
determine whether the graph contains **at least one cycle**.

- Return `True` if a cycle exists.
- Return `False` otherwise.

### Example 1

```
Input:  adj = [[1], [2], [0]]
Graph:  0 → 1 → 2 → 0
Output: True   (0 → 1 → 2 → 0 is a cycle)
```

### Example 2

```
Input:  adj = [[1, 2], [2], []]
Graph:  0 → 1, 0 → 2, 1 → 2
Output: False  (no way to come back to a starting node)
```

### Constraints (typical for this problem)

- `1 ≤ V, E ≤ 10^5`
- The graph may be **disconnected**, so every node must be checked as a possible start.

---

## 💻 Solution

```python
class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        V = len(adj)
        state = [0] * V   # 0 = unvisited, 1 = in current path, 2 = fully done

        def search(node: int) -> bool:
            state[node] = 1                 # entering node: mark "in current path"
            for child in adj[node]:
                if state[child] == 1:       # reached a node already in our path -> cycle!
                    return True
                if state[child] == 0:       # unvisited -> go deeper
                    if search(child):
                        return True
            state[node] = 2                 # leaving node: all descendants explored, no cycle
            return False

        for i in range(V):                  # handle disconnected graphs
            if state[i] == 0:
                if search(i):
                    return True
        return False
```

---

## 🧒 Easy Explanation

Imagine you are walking through a maze of one-way streets (the directed graph).

Whenever you walk, you leave a **colored marker** on each intersection (node):

| State | Color  | Meaning                                                      |
|-------|--------|--------------------------------------------------------------|
| `0`   | ⚪ White | Never visited                                              |
| `1`   | 🟡 Yellow | **Currently on the path I'm walking right now**          |
| `2`   | 🟢 Green  | Fully explored; everything reachable from here is safe    |

**The golden rule:**

> If, while walking, you step onto a 🟡 yellow node, you have walked in a circle.
> That's a cycle.

**Why is a 🟢 green node safe?**
A green node was completely explored earlier and led nowhere back into a current path.
Reaching it again just means two paths merge. That is *not* a cycle.

**Why do we need 3 states and not just "visited / not visited"?**
With only two states, this graph would be wrongly flagged:

```
0 → 1 → 3
0 → 2 → 3
```

Node `3` is reached twice (via `1` and via `2`), but there is **no cycle**.
The yellow/green difference tells us: reaching `3` the second time is fine because
`3` is already *finished* (green), not *in the current path* (yellow).

---

## 🔍 How the Code Works, Step by Step

1. **`state = [0] * V`**
   Every node starts as unvisited (white).

2. **Outer loop `for i in range(V)`**
   The graph may be disconnected, so we start a DFS from every node that is still white.

3. **`search(node)`**, the DFS:
   - Mark `node` as `1` (yellow): *"I'm currently inside this node."*
   - For each `child` of `node`:
     - `state[child] == 1` → child is in the current path → **cycle found**, return `True`.
     - `state[child] == 0` → child is new → recurse. If the recursion finds a cycle, pass `True` upward.
     - `state[child] == 2` → already safe → skip.
   - After all children are processed, mark `node` as `2` (green): *"Done, no cycle through me."*
   - Return `False`.

4. If no DFS call ever returns `True`, the graph is **acyclic** → return `False`.

---

## 🧪 Dry Run

**Graph:** `adj = [[1], [2], [0]]`  (0 → 1 → 2 → 0)

| Step | Action                                   | `state`      |
|------|------------------------------------------|--------------|
| 1    | Start `search(0)`, mark 0 yellow         | `[1, 0, 0]`  |
| 2    | Visit child `1`, mark yellow             | `[1, 1, 0]`  |
| 3    | Visit child `2`, mark yellow             | `[1, 1, 1]`  |
| 4    | Child of `2` is `0`, and `state[0] == 1` | **Cycle! Return `True`** |

**Graph:** `adj = [[1, 2], [2], []]`  (no cycle)

| Step | Action                                      | `state`      |
|------|---------------------------------------------|--------------|
| 1    | `search(0)`: mark 0 yellow                  | `[1, 0, 0]`  |
| 2    | Go to child `1`: mark yellow                | `[1, 1, 0]`  |
| 3    | Go to child `2`: mark yellow                | `[1, 1, 1]`  |
| 4    | `2` has no children, mark green, return     | `[1, 1, 2]`  |
| 5    | Back in `1`, done, mark green               | `[1, 2, 2]`  |
| 6    | Back in `0`, next child `2` is green, skip  | `[1, 2, 2]`  |
| 7    | `0` done, mark green                        | `[2, 2, 2]`  |
| 8    | No cycle found → return `False`             |              |

---

## ⏱️ Complexity

| Metric | Value      | Why                                                                 |
|--------|------------|---------------------------------------------------------------------|
| Time   | `O(V + E)` | Each node is entered once, each edge is checked once                |
| Space  | `O(V)`     | `state` array + recursion stack (up to `V` deep in the worst case)  |

---

## ⚠️ Notes & Edge Cases

- **Self-loop** (`adj = [[0]]`): node `0` sees itself as yellow → returns `True`. ✅
- **Disconnected graph**: handled by the outer `for` loop. ✅
- **Empty edges** (`adj = [[], [], []]`): no cycle → `False`. ✅
- **Deep recursion in Python**: Python's default recursion limit is about 1000.
  For very large or long-chain graphs (`V` up to `10^5`), you may hit `RecursionError`.
  Fix by raising the limit:

  ```python
  import sys
  sys.setrecursionlimit(10**6)
  ```

  or by using an iterative DFS / Kahn's algorithm (below).

---

## 🔁 Alternative Approach: Kahn's Algorithm (BFS Topological Sort)

A directed graph has a cycle **if and only if** it cannot be fully topologically sorted.

```python
from collections import deque

class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        V = len(adj)
        indegree = [0] * V
        for u in range(V):
            for v in adj[u]:
                indegree[v] += 1

        queue = deque(i for i in range(V) if indegree[i] == 0)
        processed = 0
        while queue:
            node = queue.popleft()
            processed += 1
            for child in adj[node]:
                indegree[child] -= 1
                if indegree[child] == 0:
                    queue.append(child)

        return processed != V   # some nodes never reached indegree 0 -> cycle
```

Same `O(V + E)` time, but no recursion, so it is safe for very large inputs.

---

## 🚀 Usage

```python
sol = Solution()

print(sol.isCyclic([[1], [2], [0]]))      # True
print(sol.isCyclic([[1, 2], [2], []]))    # False
print(sol.isCyclic([[0]]))                # True  (self-loop)
```

---

## 📚 Key Takeaways

- Directed-graph cycle detection = DFS + tracking **the current recursion path**.
- Three states (`unvisited`, `in path`, `done`) are what separate a real cycle from a harmless merge of paths.
- Always loop over **all** nodes to cover disconnected components.
- Time `O(V + E)`, space `O(V)`.

---

## 🏷️ Tags

`Graph` · `DFS` · `Cycle Detection` · `Directed Graph` · `Data Structures & Algorithms` · `GeeksforGeeks`
