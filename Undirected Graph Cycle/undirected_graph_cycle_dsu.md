# Undirected Graph Cycle Detection (Disjoint Set Union)

## Problem Overview
Given an undirected graph with $V$ vertices numbered from `0` to `V - 1` represented by an adjacency list `adj[][]`, determine whether the graph contains a cycle. Note that the graph may consist of multiple disconnected components.

---

## Approach: Disjoint Set Union (Union-Find)

To detect a cycle using **Disjoint Set Union (Union-Find)**, group connected vertices into sets and check whether an edge connects two vertices that already belong to the same set.

### Step-by-Step Logic
1. **Initialize:** Create a `parent` array where every vertex `i` is initially its own parent (`parent[i] = i`), representing $V$ disjoint sets, and a `rank` array initialized to `0`.
2. **Avoid Duplicate Edges:** Since `adj` represents an undirected graph, each edge `(u, v)` appears twice (once in `adj[u]` and once in `adj[v]`). Process each edge only once by checking `if u < v:`.
3. **Find & Union:**
   - Find the root representatives `root_u` and `root_v` using **path compression**.
   - If `root_u == root_v`, the two vertices are already connected by another path—adding this edge forms a **cycle**, so return `True`.
   - Otherwise, merge the two sets using **union by rank**.

---

## Python 3 Solution

```python
class Solution:
    def isCycle(self, adj: list) -> bool:
        V = len(adj)
        parent = list(range(V))
        rank = [0] * V

        def find(i: int) -> int:
            if parent[i] != i:
                parent[i] = find(parent[i])  # Path compression
            return parent[i]

        def union(u: int, v: int) -> bool:
            root_u = find(u)
            root_v = find(v)

            if root_u == root_v:
                return True  # Cycle detected

            # Union by rank
            if rank[root_u] < rank[root_v]:
                parent[root_u] = root_v
            elif rank[root_u] > rank[root_v]:
                parent[root_v] = root_u
            else:
                parent[root_v] = root_u
                rank[root_u] += 1

            return False

        for u in range(V):
            for v in adj[u]:
                if u < v:  # Process each undirected edge only once
                    if union(u, v):
                        return True

        return False
```

---

## Complexity Analysis
- **Time Complexity:** $O(V + E \cdot \alpha(V))$, where $\alpha(V)$ is the inverse Ackermann function (nearly constant time per operation).
- **Space Complexity:** $O(V)$ for the `parent` and `rank` arrays.
