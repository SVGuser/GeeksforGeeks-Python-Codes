# Bipartite Graph Check (BFS)

## Problem Statement
Given an undirected graph with $V$ vertices represented as an adjacency list `adj`, determine whether the graph is **bipartite**. 

A graph is bipartite if its vertices can be divided into two disjoint and independent sets $U$ and $V$ such that every edge connects a vertex in $U$ to one in $V$ (i.e., the graph can be 2-colored with no two adjacent vertices sharing the same color).

---

## Approach: Breadth-First Search (2-Coloring)
1. **Initialization:** Maintain a `color` array of size $V$ initialized to `-1` (unvisited/uncolored).
2. **Handle Disconnected Components:** Loop through every vertex `start` from $0$ to $V - 1$. If `color[start] == -1`, initiate a BFS traversal from that vertex.
3. **BFS Traversal & Coloring:**
   - Color the starting vertex with `0` and push it into a `deque`.
   - While the queue is non-empty, pop the front vertex `curr` and inspect each neighbor `child` in `adj[curr]`:
     - If `child` is uncolored (`-1`), assign it the opposite color (`1 - color[curr]`) and enqueue it.
     - If `child` already has the same color as `curr`, an odd-length cycle exists—return `False`.
4. **Completion:** If all components are successfully 2-colored without conflicts, return `True`.

---

## Implementation

```python
from collections import deque
from typing import List


class Solution:
    def isBipartite(self, adj: List[List[int]]) -> bool:
        V = len(adj)
        color = [-1] * V

        for start in range(V):
            if color[start] == -1:
                queue = deque([start])
                color[start] = 0

                while queue:
                    curr = queue.popleft()
                    for child in adj[curr]:
                        if color[child] == -1:
                            color[child] = 1 - color[curr]
                            queue.append(child)
                        elif color[child] == color[curr]:
                            return False

        return True
