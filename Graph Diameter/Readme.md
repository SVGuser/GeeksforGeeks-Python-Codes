# Graph Diameter

Given an undirected connected graph with $V$ vertices numbered from `0` to `V - 1` and **no cycles** (i.e., a tree), find the **diameter** of the graph—the number of edges in the longest path between any two vertices.

## Approach (Two BFS Passes)

Because the graph is connected and acyclic:
1. Run Breadth-First Search (BFS) starting from vertex `0` to find a vertex `u` that is farthest from `0`. Vertex `u` is guaranteed to be one endpoint of a longest path in the tree.
2. Run BFS starting from vertex `u` to find the maximum distance from `u` to any other vertex. This distance (in edges) is the diameter of the tree.

## Complexity

- **Time Complexity:** $O(V + E)$, where $V$ is the number of vertices and $E$ is the number of edges ($E = V - 1$ for a tree). Each BFS visits every vertex and edge once.
- **Space Complexity:** $O(V)$ for the distance array and BFS queue.

## Example

Input:
```text
adj = [[1, 4], [0, 3, 2], [1, 5], [1], [0], [2]]
```

- Longest path: `4 -> 0 -> 1 -> 2 -> 5`
- Output: `4` (4 edges)

## Python Implementation

```python
from collections import deque


class Solution:
    def diameter(self, adj: list) -> int:
        n = len(adj)
        if n <= 1:
            return 0

        def bfs(start: int) -> tuple[int, int]:
            dist = [-1] * n
            dist[start] = 0
            queue = deque([start])
            farthest_node = start
            max_dist = 0

            while queue:
                curr = queue.popleft()
                for neighbor in adj[curr]:
                    if dist[neighbor] == -1:
                        dist[neighbor] = dist[curr] + 1
                        queue.append(neighbor)
                        if dist[neighbor] > max_dist:
                            max_dist = dist[neighbor]
                            farthest_node = neighbor

            return farthest_node, max_dist

        farthest_from_start, _ = bfs(0)
        _, max_diameter = bfs(farthest_from_start)
        return max_diameter
```
