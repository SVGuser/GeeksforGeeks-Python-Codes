# Level Of Node

**Source:** [`Python Solution.py`](https://github.com/SVGuser/GeeksforGeeks-Python-Codes/blob/main/Level%20Of%20Node/Python%20Solution.py)

## Problem Overview

Given an adjacency list `adj` representing a graph of `V` vertices (starting from root/source node `0`) and a target node `x`, find the **level** (shortest distance in edges from node `0`) of node `x`. If `x` is out of bounds or unreachable from node `0`, return `-1`.

## Python Solution

```python
from collections import deque


class Solution:

  def nodeLevel(self, adj: list[list[int]], x: int) -> int:
    V = len(adj)
    if x < 0 or x >= V:
      return -1
    vis = [False] * V
    q = deque([(0, 0)])
    vis[0] = True
    while q:
      curr, lvl = q.popleft()
      if curr == x:
        return lvl
      for child in adj[curr]:
        if not vis[child]:
          vis[child] = True
          q.append((child, lvl + 1))
    return -1
```

## How It Works

1. **Boundary Validation:**
   - The function first checks whether the target node `x` is valid (`0 <= x < V`). If `x` is negative or greater than or equal to the total number of vertices `V`, it immediately returns `-1`.
2. **BFS Initialization:**
   - A boolean list `vis` of size `V` tracks visited nodes to prevent infinite loops in cyclic graphs.
   - A double-ended queue (`deque`) is initialized with `(0, 0)`, representing `(current_node, current_level)`, and node `0` is marked as visited.
3. **Level-by-Level Traversal (Breadth-First Search):**
   - While the queue is not empty, the front tuple `(curr, lvl)` is popped using `popleft()`.
   - If `curr` matches the target `x`, the current `lvl` is returned immediately. Because BFS explores nodes layer by layer, the first time `x` is reached is guaranteed to be via the shortest path (minimum level).
   - Otherwise, the algorithm iterates through all adjacent neighbors (`child`) of `curr`. Any unvisited neighbor is marked as visited and appended to the queue with an incremented level `(child, lvl + 1)`.
4. **Unreachable Target Fallback:**
   - If the queue becomes empty without encountering `x`, the target node is disconnected from node `0`, and the function returns `-1`.

## Complexity Analysis

* **Time Complexity:** $O(V + E)$
  * Every vertex $V$ is enqueued and dequeued at most once, taking $O(V)$ time.
  * Across the entire traversal, the adjacency list of each visited vertex is iterated over once, examining all $E$ edges in $O(E)$ time.
* **Space Complexity:** $O(V)$
  * The visited array `vis` requires $O(V)$ auxiliary space.
  * In the worst case (such as a star graph where node `0` connects to all other nodes), the BFS queue `q` stores up to $O(V)$ elements simultaneously.