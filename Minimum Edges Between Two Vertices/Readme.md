# Minimum Edges Between Two Vertices | Practice | GeeksforGeeks

## Problem Statement

Given an undirected graph represented by an adjacency list `adj` and two vertices `u` and `v`, find the minimum number of edges required to reach vertex `v` from vertex `u`.

If no path exists between the vertices, return `-1`.

---

## Code

```python
from collections import deque
from typing import List

class Solution:

    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:

        if u == v:
            return 0

        count_vertices = len(adj)
        vis = [False] * count_vertices

        queue = deque([(u, 0)])
        vis[u] = True

        while queue:
            curr, dist = queue.popleft()

            for next_node in adj[curr]:

                if next_node == v:
                    return dist + 1

                if not vis[next_node]:
                    vis[next_node] = True
                    queue.append((next_node, dist + 1))

        return -1
```

---

## Algorithm

1. If source and destination are the same vertex, return `0`.
2. Create a visited array to avoid processing the same vertex multiple times.
3. Initialize a queue for BFS and insert the source vertex with distance `0`.
4. Mark the source vertex as visited.
5. While the queue is not empty:
   - Remove the front vertex and its distance.
   - Visit all adjacent vertices.
6. If the destination vertex is found:
   - Return `distance + 1`.
7. For every unvisited adjacent vertex:
   - Mark it visited.
   - Push it into the queue with updated distance.
8. If BFS completes without reaching the destination, return `-1`.

---

## Dry Run

### Input

```python
adj = [
    [1, 2],
    [0, 3],
    [0, 3],
    [1, 2]
]

u = 0
v = 3
```

### Initial State

```text
Visited = [True, False, False, False]
Queue = [(0, 0)]
```

### Iteration 1

```text
Pop (0, 0)

Adjacent Nodes: 1, 2

Visit 1:
Queue = [(1, 1)]

Visit 2:
Queue = [(1, 1), (2, 1)]
```

### Iteration 2

```text
Pop (1, 1)

Adjacent Nodes: 0, 3

3 is destination.
Return 1 + 1 = 2
```

### Output

```python
2
```

---

## Approach

This solution uses **Breadth-First Search (BFS)**.

BFS explores vertices level by level starting from the source vertex. Since all edges have equal weight, the first time the destination vertex is encountered, it is guaranteed to be reached using the minimum number of edges.

The queue stores:

```python
(node, distance_from_source)
```

allowing us to track the number of edges used to reach every vertex.

---

## Why BFS Works?

- BFS visits nodes in increasing order of distance.
- Vertices at distance `1` are processed before vertices at distance `2`.
- Vertices at distance `2` are processed before vertices at distance `3`, and so on.
- Therefore, the first occurrence of the destination node corresponds to the shortest path in terms of edge count.

---

## Complexity Analysis

### Time Complexity

```text
O(V + E)
```

Where:

- `V` = Number of vertices
- `E` = Number of edges

Each vertex and edge is processed at most once.

### Space Complexity

```text
O(V)
```

Used by:

- Visited array
- BFS queue

---

## Key Insight

BFS naturally computes the shortest path in an unweighted graph. By storing the current distance along with each vertex in the queue, we can directly determine the minimum number of edges required to reach the destination
