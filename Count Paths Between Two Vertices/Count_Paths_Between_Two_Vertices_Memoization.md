# Count Paths Between Two Vertices | Memoization | GeeksforGeeks

## Problem Statement

Given a directed graph represented using an adjacency list and two vertices `source` and `destination`, count the total number of distinct paths from `source` to `destination`.

---

## Memoization (Top-Down Dynamic Programming)

### Code

```python
class Solution:
    def countPaths(self, adj, source, destination):
        memo = {}

        def dfs(node):
            if node == destination:
                return 1

            if node in memo:
                return memo[node]

            paths = 0

            for neighbor in adj[node]:
                paths += dfs(neighbor)

            memo[node] = paths
            return paths

        return dfs(source)
```

---

## Intuition

Instead of recalculating the number of paths from the same vertex multiple times, we store the result once it is computed.

If a vertex is reached again during DFS traversal, the stored answer is returned immediately.

This optimization converts overlapping recursive computations into a Dynamic Programming solution.

---

## Algorithm

1. Create a memoization dictionary `memo`.
2. Start DFS from the source vertex.
3. If the current vertex equals the destination, return `1`.
4. If the current vertex already exists in `memo`, return the stored value.
5. Traverse all adjacent vertices.
6. Recursively count paths from each neighbor.
7. Sum all returned path counts.
8. Store the result in `memo`.
9. Return the stored value.
10. The answer is the number of paths from source to destination.

---

## Dry Run

### Input

```python
adj = [
    [1, 2],
    [3],
    [3],
    []
]

source = 0
destination = 3
```

### Graph

```text
0
| \
|  \
1   2
 \ /
  3
```

### Execution

```text
countPaths(0)
|
|-- countPaths(1)
|     |
|     └── countPaths(3) = 1
|
|-- countPaths(2)
      |
      └── countPaths(3) = 1
```

Total Paths:

```text
1 + 1 = 2
```

### Output

```python
2
```

---

## Why Memoization Works?

Many vertices may be part of multiple paths.

Without memoization, DFS repeatedly computes the number of paths from the same vertex.

Memoization ensures that every vertex's answer is calculated only once and reused whenever needed.

---

## Complexity Analysis

### Time Complexity

```text
O(V + E)
```

Where:

- V = Number of vertices
- E = Number of edges

Each vertex is solved once and every edge is processed during DFS.

### Space Complexity

```text
O(V)
```

Used by:

- Memoization dictionary
- Recursive call stack

---

## Key Insight

Memoization transforms a recursive DFS solution into an efficient Dynamic Programming approach by caching previously computed path counts. This eliminates redundant calculations and significantly improves performance for graphs containing overlapping subproblems.
