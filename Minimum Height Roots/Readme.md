# Graph Approaches: Quick & Easy Guide

Here is a short and simple breakdown of both approaches discussed so far.

---

## 1. Minimum Height Roots (MHR) — Leaf-Trimming BFS

### Goal
Find the node(s) in an **unweighted tree** (connected graph with no cycles) that give the **minimum possible tree height** when chosen as the root. There are always 1 or 2 such center nodes.

### How It Works (Short & Easy)
1. **Leaves aren't ideal roots:** Outer nodes (`degree == 1`) are farthest from the center, so moving inward always keeps or reduces max height.
2. **Trim layer by layer:** Put all `degree == 1` nodes in a queue, remove one full layer at a time, and reduce their neighbors' degrees.
3. **Stop at 1 or 2 nodes:** When `remaining_nodes <= 2`, the remaining nodes are the answer.

### Complexity
* **Time:** O(V)
* **Space:** O(V)

### Python Code
```python
from collections import deque


class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        v = len(adj)
        if v <= 2:
            return list(range(v))

        degree = [len(neighbors) for neighbors in adj]
        leaves = deque([i for i in range(v) if degree[i] == 1])
        remaining_nodes = v

        while remaining_nodes > 2:
            leaf_count = len(leaves)
            remaining_nodes -= leaf_count

            for _ in range(leaf_count):
                leaf = leaves.popleft()
                for neighbor in adj[leaf]:
                    degree[neighbor] -= 1
                    if degree[neighbor] == 1:
                        leaves.append(neighbor)

        return list(leaves)
