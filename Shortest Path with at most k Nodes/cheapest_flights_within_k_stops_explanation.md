# Shortest Path with at most K Stops (Bellman-Ford Variant)

**Problem Link:** [GeeksforGeeks - Shortest Path with at most K Nodes](https://www.geeksforgeeks.org/problems/shortest-path-with-at-most-k-nodes/1)

---

## 1. Problem Overview
Given a directed weighted graph with $V$ vertices (numbered from $0$ to $V-1$), a list of directed edges where each edge is represented as `[u, v, w]` (an edge from `u` to `v` with weight/cost `w`), a source vertex `src`, a destination vertex `dst`, and an integer `k`, the goal is to find the **cheapest cost** from `src` to `dst` using **at most `k` intermediate stops** (nodes). 

If no such path exists within `k` stops, return `-1`.

> **Note:** Having at most $k$ intermediate stops means the path can contain at most $k + 1$ edges.

---

## 2. Python Implementation

```python
class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        # Initialize distances from src to all vertices as infinity
        distance = [float('inf')] * V
        distance[src] = 0
        
        # At most k stops means at most k + 1 edges
        for _ in range(k + 1):
            # Create a copy of the current distance array to avoid 
            # cascading updates within the same iteration
            temp = list(distance)
            
            for b, m, w in edges:
                # If vertex 'b' is reachable, try relaxing the edge b -> m
                if distance[b] != float('inf') and distance[b] + w < temp[m]:
                    temp[m] = distance[b] + w
            
            # Update the main distance array after relaxing all edges
            distance = temp
            
        return -1 if distance[dst] == float('inf') else distance[dst]
```

---

## 3. How the Code Works (Intuition)

This solution uses a **modified Bellman-Ford algorithm**:

1. **Initialization:** We create a `distance` array of size $V$ filled with `float('inf')` and set `distance[src] = 0`.
2. **Loop $k + 1$ times:** In standard Bellman-Ford, we relax all edges $V - 1$ times to find the shortest path of any length. Here, since we are restricted to at most $k$ intermediate nodes, we can traverse at most $k + 1$ edges. Thus, the outer loop runs $k + 1$ times.
3. **Why `temp = list(distance)` is crucial:** 
   In a single iteration, we only want to explore paths that use **one additional edge** compared to the previous iteration. If we updated `distance` directly in-place, an edge updated early in the loop could immediately be used by another edge later in the *same* loop, effectively allowing multiple stops in a single iteration. Copying `distance` into `temp` ensures all edge relaxations rely strictly on the distances from the previous step.
4. **Result:** After $k + 1$ iterations, if `distance[dst]` is still `float('inf')`, the destination is unreachable within $k$ stops, so we return `-1`. Otherwise, we return `distance[dst]`.

---

## 4. Step-by-Step Example Walkthrough

### Input:
* **Vertices ($V$):** `4` (Nodes: `0, 1, 2, 3`)
* **Edges:** `[[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]`
* **Source (`src`):** `0`
* **Destination (`dst`):** `3`
* **Max Stops (`k`):** `1`

*(Notice that the absolute shortest path from `0` to `3` is `0 -> 1 -> 2 -> 3` with cost `400`, which requires **2 stops** (`1` and `2`). Since $k = 1$, we can only use at most **1 stop**, meaning at most $k + 1 = 2$ edges.)*

---

### Execution Trace:

#### **Initial State:**
* `distance = [0, inf, inf, inf]`

---

#### **Iteration 1 (Paths using at most 1 edge / 0 stops):**
* `temp = [0, inf, inf, inf]`
* Check all edges against `distance`:
  * `[0, 1, 100]`: `distance[0] + 100 < temp[1]` $\implies 0 + 100 < \infty \implies$ `temp[1] = 100`
  * `[1, 2, 100]`: `distance[1]` is `inf` (skip)
  * `[2, 0, 100]`: `distance[2]` is `inf` (skip)
  * `[1, 3, 600]`: `distance[1]` is `inf` (skip)
  * `[2, 3, 200]`: `distance[2]` is `inf` (skip)
* End of Iteration 1: `distance = temp` $\implies$ `[0, 100, inf, inf]`

---

#### **Iteration 2 (Paths using at most 2 edges / 1 stop):**
* `temp = [0, 100, inf, inf]`
* Check all edges against `distance`:
  * `[0, 1, 100]`: `0 + 100 < 100` is False (no change)
  * `[1, 2, 100]`: `distance[1] + 100 < temp[2]` $\implies 100 + 100 < \infty \implies$ `temp[2] = 200`
  * `[2, 0, 100]`: `distance[2]` is `inf` (skip)
  * `[1, 3, 600]`: `distance[1] + 600 < temp[3]` $\implies 100 + 600 < \infty \implies$ `temp[3] = 700`
  * `[2, 3, 200]`: `distance[2]` is `inf` (skip — *Notice how `temp` prevented `distance[2]` from being used in the same round!*)
* End of Iteration 2: `distance = temp` $\implies$ `[0, 100, 200, 700]`

---

#### **Final Output:**
The loop terminates after $k + 1 = 2$ iterations.
`distance[dst]` (`distance[3]`) is **`700`** (via path `0 -> 1 -> 3`), which is returned as the final answer.

---

## 5. Complexity Analysis

* **Time Complexity:** $\mathcal{O}(K \cdot E)$, where $K$ is the maximum number of stops and $E$ is the total number of edges. We iterate $K + 1$ times, and in each iteration, we loop through all $E$ edges.
* **Space Complexity:** $\mathcal{O}(V)$, where $V$ is the number of vertices, used to store the `distance` and `temp` arrays.