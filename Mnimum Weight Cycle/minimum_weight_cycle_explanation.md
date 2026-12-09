# Minimum Weight Cycle in an Undirected Weighted Graph

**Problem Link:** [GeeksforGeeks - Minimum Weight Cycle](https://www.geeksforgeeks.org/problems/minimum-weight-cycle/1)

---

## 1. The Core Idea (Intuition)

Imagine you are standing at point **U**, and there is a direct road connecting **U** and **V** with distance **$w$**. 

If you want to make a round trip (a **cycle**) that includes this specific road, you can:
1. Temporarily block/remove the direct road between **U** and **V**.
2. Find the shortest alternative path from **U** to **V** using the remaining roads (via Dijkstra's Algorithm).
3. Add the weight **$w$** of the blocked road back to that shortest alternative path.

$$\text{Cycle Weight} = \text{Shortest Path}(U \to V \text{ without edge } e) + w$$

By doing this for **every edge** in the graph and taking the minimum result, we are guaranteed to find the minimum weight cycle!

---

## 2. Visual Example (Dry Run)

Consider a simple triangle graph with 3 vertices (`0, 1, 2`) and 3 edges:
* Edge `(0, 1)` with weight `2`
* Edge `(1, 2)` with weight `3`
* Edge `(0, 2)` with weight `10`

### Step-by-Step Execution:
1. **Test Edge `(0, 1)` (weight = 2):**
   * Ignore edge `(0, 1)`.
   * Shortest path from `0` to `1` goes `0 -> 2 -> 1`, which costs $10 + 3 = 13$.
   * Total Cycle Weight = $13 + 2 = 15$.
2. **Test Edge `(1, 2)` (weight = 3):**
   * Ignore edge `(1, 2)`.
   * Shortest path from `1` to `2` goes `1 -> 0 -> 2`, which costs $2 + 10 = 12$.
   * Total Cycle Weight = $12 + 3 = 15$.
3. **Test Edge `(0, 2)` (weight = 10):**
   * Ignore edge `(0, 2)`.
   * Shortest path from `0` to `2` goes `0 -> 1 -> 2`, which costs $2 + 3 = 5$.
   * Total Cycle Weight = $5 + 10 = 15$.

**Minimum Cycle Found:** `15`

---

## 3. Code Breakdown

### Part A: Handling Different Input Formats
```python
is_adj_list = True
if adj and isinstance(adj[0], list) and len(adj[0]) > 0:
    if isinstance(adj[0][0], int):
        is_adj_list = False
```
* **Why is this here?** Depending on the platform's test cases, `adj` might be passed either as an **Adjacency List** (`[[[v, w], ...], ...]`) or an **Edge List** (`[[u, v, w], ...]`).
* This block safely detects the format and standardizes the data into two structures:
  1. `graph`: Standard adjacency list for Dijkstra's algorithm.
  2. `all_edges`: A list of unique undirected edges `(u, v, w)` to iterate over.

---

### Part B: Modified Dijkstra's Algorithm
```python
def shortest_path(src: int, dest: int, ignore_u: int, ignore_v: int, ignore_w: int) -> float:
```
* This is a standard Dijkstra shortest-path search using a min-heap (`pq`), with one special rule:
```python
if not skipped_once and w == ignore_w and (
    (u == ignore_u and v == ignore_v) or (u == ignore_v and v == ignore_u)
):
    skipped_once = True
    continue
```
* **Why `skipped_once`?** Instead of physically deleting and re-adding edges from `graph` (which is slow), we simply tell Dijkstra to ignore the specific edge `(ignore_u, ignore_v)` with weight `ignore_w` **one time**. If there happens to be a parallel edge between `u` and `v` with the same weight, the parallel edge will still be allowed!
* **Early Exit:** As soon as `u == dest`, we return `d` immediately because Dijkstra guarantees the first time we pop `dest` from the priority queue, we have found the shortest path.

---

### Part C: Finding the Minimum Cycle
```python
least_cycle = float('inf')

for u, v, w in all_edges:
    if u == v:
        least_cycle = min(least_cycle, w)
        continue

    path_weight = shortest_path(u, v, u, v, w)
    if path_weight != float('inf'):
        least_cycle = min(least_cycle, path_weight + w)
```
* **Self-loops (`u == v`):** A self-loop is already a cycle of length 1 with weight `w`.
* **Normal edges:** We find the shortest path between `u` and `v` without using the current edge. If a path exists (`path_weight != inf`), we update `least_cycle`.
* Finally, if `least_cycle` is still infinity, no cycle exists in the graph, so we return `-1`.

---

## 4. Complexity Analysis

Let $V$ be the number of vertices and $E$ be the number of edges.

* **Time Complexity:** $\mathcal{O}(E \cdot (V + E) \log V)$
  * We run Dijkstra's algorithm once for every edge ($E$ times).
  * Each Dijkstra run takes $\mathcal{O}((V + E) \log V)$ using a binary heap (`heapq`).
* **Space Complexity:** $\mathcal{O}(V + E)$
  * Storing the adjacency list `graph` and `all_edges` takes $\mathcal{O}(V + E)$ space.
  * Dijkstra's `dist` array and priority queue take $\mathcal{O}(V)$ space.

---

## 5. Complete Annotated Code

```python
import heapq
from typing import List

class Solution:
    def findMinCycle(self, adj: List[List[List[int]]]) -> int:
        # 1. Detect if input is an Adjacency List or an Edge List
        is_adj_list = True
        if adj and isinstance(adj[0], list) and len(adj[0]) > 0:
            if isinstance(adj[0][0], int):
                is_adj_list = False

        # 2. Build standardized graph & unique edge list
        if is_adj_list:
            V = len(adj)
            graph = [[] for _ in range(V)]
            all_edges = []
            for u in range(V):
                for item in adj[u]:
                    v, w = item[0], item[1]
                    graph[u].append((v, w))
                    if u < v:  # Avoid duplicate undirected edges
                        all_edges.append((u, v, w))
        else:
            V = 0
            for u, v, w in adj:
                V = max(V, u + 1, v + 1)
            graph = [[] for _ in range(V)]
            all_edges = []
            for u, v, w in adj:
                graph[u].append((v, w))
                graph[v].append((u, w))
                all_edges.append((u, v, w))

        # 3. Dijkstra's algorithm ignoring one specific edge
        def shortest_path(src: int, dest: int, ignore_u: int, ignore_v: int, ignore_w: int) -> float:
            dist = [float('inf')] * V
            dist[src] = 0
            pq = [(0, src)]
            skipped_once = False

            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                if u == dest:
                    return d

                for v, w in graph[u]:
                    # Ignore the direct edge once
                    if not skipped_once and w == ignore_w and (
                        (u == ignore_u and v == ignore_v) or (u == ignore_v and v == ignore_u)
                    ):
                        skipped_once = True
                        continue

                    if dist[u] + w < dist[v]:
                        dist[v] = dist[u] + w
                        heapq.heappush(pq, (dist[v], v))

            return float('inf')

        # 4. Test every edge to find the minimum weight cycle
        least_cycle = float('inf')

        for u, v, w in all_edges:
            if u == v:  # Handle self-loops
                least_cycle = min(least_cycle, w)
                continue

            path_weight = shortest_path(u, v, u, v, w)
            if path_weight != float('inf'):
                least_cycle = min(least_cycle, path_weight + w)

        return int(least_cycle) if least_cycle != float('inf') else -1
```