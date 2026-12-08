# Minimum Spanning Tree (Prim's Algorithm)

**Problem Link:** [GeeksforGeeks - Minimum Spanning Tree](https://www.geeksforgeeks.org/problems/minimum-spanning-tree/1)

## Python Implementation

```python
import heapq


class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        V = len(adj)
        weight = 0
        visited = [False] * V

        # Min-heap storing (node_weight, next_node)
        pq: list[tuple[int, int]] = [(0, 0)]

        while pq:
            node_weight, next_node = heapq.heappop(pq)

            if visited[next_node]:
                continue

            visited[next_node] = True
            weight += node_weight

            for child, edge in adj[next_node]:
                if not visited[child]:
                    heapq.heappush(pq, (edge, child))

        return weight
```

## Overview & Complexity

* **Min-Heap (`heapq`):** Extracts the edge with the minimum weight at each step, mirroring C++'s `priority_queue` with `greater`.
* **Adjacency List Format:** Each element in `adj[next_node]` represents `[child, edge]`.
* **Time Complexity:** $O(E \log E)$, where $V$ is the number of vertices and $E$ is the number of edges.
* **Space Complexity:** $O(V + E)$ for the adjacency list, visited array, and priority queue.