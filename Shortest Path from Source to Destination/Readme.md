
# Shortest Path in Weighted Undirected Graph | Python 3

**Platform:** GeeksforGeeks  
**Topic:** Graph  
**Algorithm:** Dijkstra's Algorithm  
**Difficulty:** Medium

[Problem Link](https://www.geeksforgeeks.org/problems/shortest-path-in-weighted-undirected-graph/1)

---

## 1. Problem Understanding

Given a weighted undirected graph represented by an adjacency list, find the shortest path from a source vertex (`src`) to a destination vertex (`dest`).

If multiple shortest paths exist, return the lexicographically smallest path.

If no path exists, return `[-1]`.

## 2. Approach

We use **Dijkstra's Algorithm with a Min-Heap** to calculate the shortest distances.

### Steps:

1. Calculate the number of vertices using `len(adj)`.
2. Initialize the distance array with infinity.
3. Set the destination distance to zero.
4. Use a Min-Heap to process vertices with minimum distances.
5. Update distances whenever a shorter path is found.
6. Reconstruct the shortest path using the distance array.
7. Choose the smallest valid neighboring vertex to obtain the lexicographically smallest path.

## 3. Python 3 Solution

```python
import heapq

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:

        V = len(adj)

        # Step 1: Initialize distances
        dist = [float('inf')] * V
        dist[dest] = 0

        # Step 2: Initialize Min-Heap
        pq = [(0, dest)]

        # Step 3: Apply Dijkstra's Algorithm
        while pq:
            d, node = heapq.heappop(pq)

            if d > dist[node]:
                continue

            for neighbor, weight in adj[node]:
                new_dist = d + weight

                if new_dist < dist[neighbor]:
                    dist[neighbor] = new_dist
                    heapq.heappush(pq, (new_dist, neighbor))

        # Step 4: Check reachability
        if dist[src] == float('inf'):
            return [-1]

        # Step 5: Reconstruct shortest path
        path = [src]
        node = src

        while node != dest:
            next_node = -1

            for neighbor, weight in adj[node]:
                if dist[node] == weight + dist[neighbor]:
                    if next_node == -1 or neighbor < next_node:
                        next_node = neighbor

            if next_node == -1:
                return [-1]

            node = next_node
            path.append(node)

        return path
```

## 4. Easy Code Explanation

| Code | Explanation |
|---|---|
| `import heapq` | Imports Python's Min-Heap module. |
| `V = len(adj)` | Finds the total number of vertices. |
| `dist = [float('inf')] * V` | Initializes all distances as infinity. |
| `dist[dest] = 0` | Sets destination distance to zero. |
| `pq = [(0, dest)]` | Inserts destination into the Min-Heap. |
| `heapq.heappop(pq)` | Removes the vertex with minimum distance. |
| `if d > dist[node]` | Skips outdated heap entries. |
| `new_dist = d + weight` | Calculates a new possible distance. |
| `dist[neighbor] = new_dist` | Updates the shortest distance. |
| `heapq.heappush(pq, ...)` | Adds the updated distance to the heap. |
| `path = [src]` | Initializes the shortest path. |
| `dist[node] == weight + dist[neighbor]` | Checks whether the neighbor maintains a shortest path. |
| `neighbor < next_node` | Selects the smallest valid neighbor. |
| `path.append(node)` | Adds the selected vertex to the path. |
| `return path` | Returns the final shortest path. |

## 5. Example

**Input Graph:**

```python
adj = [
    [[1, 2], [3, 1]],
    [[0, 2], [2, 4], [4, 5]],
    [[1, 4], [3, 3], [4, 1]],
    [[0, 1], [2, 3]],
    [[1, 5], [2, 1]]
]

src = 0
dest = 4
```

**Shortest Path:**

```text
0 → 3 → 2 → 4
```

**Output:**

```python
[0, 3, 2, 4]
```

**Total Weight:**

```text
1 + 3 + 1 = 5
```

## 6. Complexity Analysis

Let `V` represent vertices and `E` represent edges.

| Operation | Complexity |
|---|---|
| Dijkstra's Algorithm | O((V + E) log V) |
| Path Reconstruction | O(V + E) |
| Distance Array | O(V) |
| Priority Queue | O(E) |

**Overall Time Complexity:**

```text
O((V + E) log V)
```

**Overall Space Complexity:**

```text
O(V + E)
```

## 7. Important Concepts

- **Dijkstra's Algorithm:** Finds shortest distances in graphs with non-negative edge weights.
- **Min-Heap:** Processes the vertex with the smallest distance first.
- **Greedy Approach:** Selects the smallest valid neighboring vertex during path reconstruction.
- **Path Reconstruction:** Uses the distance array to identify the shortest path.

## 8. Key Takeaway

Dijkstra's Algorithm calculates the shortest distances, while greedy path reconstruction helps obtain the lexicographically smallest shortest path.

**Reference:** [GeeksforGeeks - Shortest Path in Weighted Undirected Graph](https://www.geeksforgeeks.org/problems/shortest-path-in-weighted-undirected-graph/1)

**Language:** Python 3
