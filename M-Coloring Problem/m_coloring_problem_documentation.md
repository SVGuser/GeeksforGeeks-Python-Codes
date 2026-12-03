# M-Coloring Problem (Graph Coloring)

## 1. Problem Overview
Given an undirected graph represented as an adjacency list `adj` with $V$ vertices and an integer $m$, determine if the graph can be colored with at most $m$ colors such that no two adjacent vertices share the same color. 

* **Input:** 
  * `adj`: A list of lists where `adj[i]` contains all vertices directly connected to vertex $i$.
  * `m`: The maximum number of distinct colors available (represented as integers $1$ through $m$).
* **Output:** `True` if a valid coloring exists, otherwise `False`.

---

## 2. Algorithmic Intuition & Approach
This problem is solved using **Backtracking**, a systematic way to iterate through all possible configurations of a search space. 

Instead of blindly generating every possible color combination ($m^V$ combinations) and checking validity at the end, we build the solution incrementally—vertex by vertex—and prune invalid paths early:
1. Start at vertex `0`.
2. Try assigning colors from `1` to `m`.
3. Before assigning a color to the current vertex, check its neighbors (`possibility` function). If any neighbor already has that color, skip it.
4. If the color is valid, assign it and recursively attempt to color the next vertex (`node + 1`).
5. If the recursive call reaches `node == v`, all vertices have been successfully colored, and we return `True`.
6. If a color leads to a dead end (no valid colors for subsequent vertices), **backtrack** by resetting the current vertex's color to `0` (uncolored) and try the next available color.

---

## 3. Source Code

```python
class Solution:
    def graphColoring(self, adj, m):
        v = len(adj)
        ways = [0] * v
        
        def possibility(node, point):
            for child in adj[node]:
                if ways[child] == point:
                    return False
            return True
            
        def required(node):
            if node == v:
                return True
            for val in range(1, m + 1):
                if possibility(node, val):
                    ways[node] = val
                    if required(node + 1):
                        return True
                    ways[node] = 0
            return False
            
        return required(0)
```

---

## 4. Code Breakdown

### Initialization
* `v = len(adj)`: Determines the total number of vertices in the graph.
* `ways = [0] * v`: A state array of size $V$ to track the color assigned to each vertex. A value of `0` indicates that the vertex is currently uncolored.

### Helper Function: `possibility(node, point)`
* **Purpose:** Validates whether assigning color `point` to vertex `node` violates the graph coloring constraint.
* **Logic:** Iterates through every neighbor (`child`) in `adj[node]`. If `ways[child] == point`, an adjacent vertex already uses this color, so it returns `False`. If the loop completes without conflicts, it returns `True`.

### Recursive Backtracking Function: `required(node)`
* **Base Case (`if node == v:`):** If the current vertex index equals $V$, vertices $0$ through $V-1$ have all been validly colored. Returns `True`.
* **Recursive Step (`for val in range(1, m + 1):`):** Loops through all candidate colors from $1$ to $m$.
  * **Check:** Calls `possibility(node, val)`.
  * **Choose:** Sets `ways[node] = val`.
  * **Explore:** Calls `required(node + 1)`. If this returns `True`, propagates `True` all the way up the call stack.
  * **Un-choose (Backtrack):** If `required(node + 1)` returns `False`, the current color choice did not lead to a complete solution. Resets `ways[node] = 0` and moves to the next color in the loop.
* **Failure Case (`return False`):** If all $m$ colors are exhausted for `node` without finding a valid path, returns `False` to trigger backtracking in the previous recursive frame.

---

## 5. Step-by-Step Dry Run

Consider a triangle graph ($K_3$) with $V = 3$ and $m = 2$ colors:
* `adj = [[1, 2], [0, 2], [0, 1]]`
* `ways = [0, 0, 0]`

1. **`required(0)`**:
   * Tries `val = 1`. `possibility(0, 1)` is `True`.
   * Sets `ways = [1, 0, 0]`. Calls `required(1)`.
2. **`required(1)`**:
   * Tries `val = 1`. `possibility(1, 1)` is `False` (neighbor `0` has color `1`).
   * Tries `val = 2`. `possibility(1, 2)` is `True`.
   * Sets `ways = [1, 2, 0]`. Calls `required(2)`.
3. **`required(2)`**:
   * Tries `val = 1`. `possibility(2, 1)` is `False` (neighbor `0` has color `1`).
   * Tries `val = 2`. `possibility(2, 2)` is `False` (neighbor `1` has color `2`).
   * Loop ends. Returns `False` to `required(1)`.
4. **Backtrack in `required(1)`**:
   * Resets `ways[1] = 0` $\rightarrow$ `ways = [1, 0, 0]`.
   * Loop ends (no more colors after `2`). Returns `False` to `required(0)`.
5. **Backtrack in `required(0)`**:
   * Resets `ways[0] = 0` $\rightarrow$ `ways = [0, 0, 0]`.
   * Tries `val = 2`. Sets `ways = [2, 0, 0]` and mirrors the exact same failure path.
   * Ultimately returns `False` (a triangle cannot be colored with $2$ colors).

---

## 6. Complexity Analysis

### Time Complexity: $\mathcal{O}(m^V)$
* In the worst-case scenario (such as a complete graph where $m$ is insufficient), the recursion tree branches $m$ times at each of the $V$ levels.
* At each node, `possibility()` takes $\mathcal{O}(V)$ time to check neighbors, making the strict upper bound $\mathcal{O}(V \cdot m^V)$, though early pruning significantly reduces the runtime on sparse graphs.

### Space Complexity: $\mathcal{O}(V)$
* **State Array (`ways`):** Requires $\mathcal{O}(V)$ auxiliary space to store vertex colors.
* **Recursion Call Stack:** The maximum depth of the recursion tree is $V$ (one stack frame per vertex), requiring $\mathcal{O}(V)$ stack space. *(Note: The input adjacency list `adj` takes $\mathcal{O}(V + E)$ space, which is part of the input rather than auxiliary space).*