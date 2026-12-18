# Shortest Path in Weighted Undirected Graph | Python 3

**Platform:** [GeeksforGeeks](https://www.geeksforgeeks.org/problems/shortest-path-in-weighted-undirected-graph/1)  
**Topic:** Graph  
**Algorithm:** Dijkstra's Algorithm + Greedy Approach  
**Difficulty:** Medium

---

## 1. Problem Understanding

We are given:
- `V`: Number of vertices in the graph.
- `edges`: List of weighted undirected edges.
- `src`: Starting vertex.
- `dest`: Destination vertex.

Our task is to find the shortest path from the source vertex to the destination vertex.

**Important conditions:**
1. Every edge has a non-negative weight.
2. The graph is undirected.
3. If multiple shortest paths exist, return the lexicographically smallest path.
4. If no path exists, return `[-1]`.

## 2. Approach: Dijkstra's Algorithm

We use Dijkstra's algorithm with a Min-Heap.

### Why Dijkstra's Algorithm?

Dijkstra's algorithm finds the minimum distance between vertices in a weighted graph when edge weights are non-negative.

A Min-Heap helps us process the vertex having the smallest known distance first.

### Step-by-step approach

**Step 1: Create an adjacency list**

Convert the given edges into an adjacency list.

Since the graph is undirected, add both directions:

```python
adj[u].append((v, w))
adj[v].append((u, w))
```

**Step 2: Run Dijkstra from the destination**

Instead of starting from `src`, start from `dest`.

Calculate the shortest distance from every vertex to the destination.

**Step 3: Initialize the Min-Heap**

```python
pq = [(0, dest)]
dist = [float('inf')] * (V + 1)
dist[dest] = 0
```

**Step 4: Update shortest distances**

For every neighboring vertex, calculate:

```python
new_dist = current_dist + weight
```

If the new distance is smaller, update the distance and push it into the heap.

**Step 5: Reconstruct the shortest path**

Start from `src`.

Choose the smallest neighboring vertex that satisfies:

```python
dist[node] == weight + dist[neighbor]
```

This condition ensures that moving to the selected neighbor keeps us on a shortest path.

Choosing the smallest valid neighbor at every step gives the lexicographically smallest shortest path.

**Step 6: Return the answer**

If the source cannot reach the destination, return `[-1]`. Otherwise, return the reconstructed path.

---

## 3. Python 3 Solution (Optimized)

```python
import heapq

class Solution:
    def shortestPath(self, V, edges, src, dest):

        # Step 1: Create adjacency list
        adj = [[] for _ in range(V + 1)]

        for u, v, w in edges:
            adj[u].append((v, w))
            adj[v].append((u, w))

        # Step 2: Initialize distances
        dist = [float('inf')] * (V + 1)
        dist[dest] = 0

        # Step 3: Initialize min heap
        pq = [(0, dest)]

        # Step 4: Dijkstra's Algorithm
        while pq:

            d, node = heapq.heappop(pq)

            # Skip outdated heap entries
            if d > dist[node]:
                continue

            for neighbor, weight in adj[node]:

                new_dist = d + weight

                if new_dist < dist[neighbor]:

                    dist[neighbor] = new_dist

                    heapq.heappush(
                        pq, (new_dist, neighbor)
                    )

        # Step 5: Check whether destination is reachable
        if dist[src] == float('inf'):
            return [-1]

        # Step 6: Reconstruct lexicographically smallest path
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

---

## 4. Easy Explanation of the Code

| Code | Explanation |
|---|---|
| `import heapq` | Imports Python's Min-Heap functionality. |
| `adj = [[] for _ in range(V + 1)]` | Creates an adjacency list. |
| `for u, v, w in edges` | Iterates through all edges. |
| `adj[u].append((v, w))` | Connects vertex `u` to vertex `v`. |
| `adj[v].append((u, w))` | Connects vertex `v` back to vertex `u`. |
| `dist = [float('inf')] * (V + 1)` | Initializes all distances as infinity. |
| `dist[dest] = 0` | Sets the destination distance to zero. |
| `pq = [(0, dest)]` | Inserts the destination into the Min-Heap. |
| `heapq.heappop(pq)` | Removes the vertex with the smallest distance. |
| `if d > dist[node]` | Ignores outdated heap entries. |
| `new_dist = d + weight` | Calculates a new possible distance. |
| `if new_dist < dist[neighbor]` | Checks whether a shorter distance exists. |
| `heapq.heappush(pq, ...)` | Adds the updated distance to the heap. |
| `path = [src]` | Starts building the shortest path. |
| `dist[node] == weight + dist[neighbor]` | Checks whether a neighbor belongs to a shortest path. |
| `neighbor < next_node` | Selects the smallest valid neighboring vertex. |
| `path.append(node)` | Adds the selected vertex to the path. |
| `return path` | Returns the final shortest path. |

---

## 5. Example Walkthrough

**Input:**

```python
V = 5

edges = [
    [1, 2, 2],
    [2, 5, 5],
    [2, 3, 4],
    [1, 4, 1],
    [4, 3, 3],
    [3, 5, 1]
]

src = 1
dest = 5
```

**Graph paths:**

| Possible Path | Total Weight |
|---|---:|
| 1 → 2 → 5 | 7 |
| 1 → 2 → 3 → 5 | 7 |
| 1 → 4 → 3 → 5 | 5 |

**Shortest path calculation:**

- Start at vertex `1`.
- Move to vertex `4` (weight = 1).
- Move to vertex `3` (weight = 3).
- Move to vertex `5` (weight = 1).

Total distance:

```python
1 + 3 + 1 = 5
```

**Output:**

```python
[1, 4, 3, 5]
```

---

## 6. Time and Space Complexity

Let:
- `V` = Number of vertices.
- `E` = Number of edges.

| Operation | Complexity |
|---|---|
| Building adjacency list | O(V + E) |
| Dijkstra's Algorithm | O((V + E) log V) |
| Reconstructing path | O(V + E) |
| Adjacency list storage | O(V + E) |
| Distance array | O(V) |
| Priority Queue | O(E) |

**Overall Time Complexity:**

```text
O((V + E) log V)
```

**Overall Space Complexity:**

```text
O(V + E)
```

---

## 7. Important Concepts to Remember

1. **Dijkstra's Algorithm:** Finds shortest distances in graphs with non-negative edge weights.
2. **Min-Heap:** Helps process the vertex with the minimum distance first.
3. **Adjacency List:** Efficiently represents graph connections.
4. **Greedy Approach:** Selects the smallest valid next vertex to achieve the lexicographically smallest shortest path.
5. **Path Reconstruction:** Uses shortest-distance information to rebuild the actual path.

### Final Takeaway

Remember this simple idea:

- Dijkstra calculates the shortest distances.
- Reverse Dijkstra starts from the destination.
- Greedy selection reconstructs the lexicographically smallest path.

**This combination solves the problem efficiently.**

---

**Reference:** [GeeksforGeeks – Shortest Path in Weighted Undirected Graph](https://www.geeksforgeeks.org/problems/shortest-path-in-weighted-undirected-graph/1)

**Language:** Python 3  
**Solution Type:** Optimized Graph Algorithm  
**Status:** Ready for GeeksforGeeks-style submission.
