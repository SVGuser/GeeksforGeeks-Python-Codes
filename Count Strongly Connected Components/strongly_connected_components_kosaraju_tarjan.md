# Strongly Connected Components (SCC)
## Kosaraju's Algorithm and Tarjan's Algorithm — Python 3

**Problem:** [GeeksforGeeks — Strongly Connected Components (Kosaraju's Algo)](https://www.geeksforgeeks.org/problems/strongly-connected-components-kosarajus-algo/1)

---

## 1. What is a Strongly Connected Component?

A **Strongly Connected Component (SCC)** is a maximal set of vertices in a directed graph such that every vertex in the set can reach every other vertex in the same set.

- **Strongly connected:** For every pair of vertices `u` and `v`, there is a directed path from `u` to `v` and from `v` to `u`.
- **Component:** A maximal group with this property. You cannot add another vertex without losing strong connectivity.

### Example

Consider these directed edges:

```text
0 → 1
1 → 2
2 → 0
1 → 3
3 → 4
4 → 3
```

The SCCs are:

```text
{0, 1, 2}
{3, 4}
```

There are **2 strongly connected components**. The edge from `1` to `3` does not make the two groups one SCC because there is no path back from the second group to the first.

---

## 2. Kosaraju's Algorithm

Kosaraju's algorithm finds SCCs using **two DFS passes** and the **transpose (reversed-edge) graph**.

### Main idea

1. Run DFS on the original graph.
2. When a vertex has finished exploring all its outgoing paths, push it onto a stack (or append it to a list).
3. Reverse every edge to build the transpose graph.
4. Process vertices in decreasing order of finishing time (pop the stack).
5. For each unvisited vertex, run DFS on the transpose graph. All vertices reached in that DFS form one SCC.

### Why does it work?

The first DFS pass orders vertices by finishing time. In the graph of SCCs (where each SCC is treated as one node), edges form a directed acyclic graph. Processing in decreasing finishing-time order ensures that a DFS in the transpose graph starts from an SCC that can be collected without incorrectly merging it with another SCC.

### Python 3 code (GeeksforGeeks-style signature)

```python
class Solution:
    def kosaraju(self, V, adj):
        visited = [False] * V
        order = []

        # First DFS: record vertices by finishing time.
        def dfs1(node):
            visited[node] = True

            for nei in adj[node]:
                if not visited[nei]:
                    dfs1(nei)

            order.append(node)

        for node in range(V):
            if not visited[node]:
                dfs1(node)

        # Build the transpose graph (reverse every edge).
        transpose = [[] for _ in range(V)]

        for node in range(V):
            for nei in adj[node]:
                transpose[nei].append(node)

        # Second DFS: count components in reverse finishing order.
        visited = [False] * V
        scc_count = 0

        def dfs2(node):
            visited[node] = True

            for nei in transpose[node]:
                if not visited[nei]:
                    dfs2(nei)

        while order:
            node = order.pop()

            if not visited[node]:
                dfs2(node)
                scc_count += 1

        return scc_count
```

### Code explanation

| Code | Explanation |
|---|---|
| `visited = [False] * V` | Tracks vertices visited in the current DFS pass. |
| `order = []` | Stores vertices in DFS finishing order. |
| `dfs1(node)` | Explores the original graph from `node`. |
| `visited[node] = True` | Marks the current vertex as visited. |
| `dfs1(nei)` | Visits an unvisited outgoing neighbour. |
| `order.append(node)` | Adds a vertex only after all its neighbours have been explored. |
| `transpose = [[] for _ in range(V)]` | Creates an empty reversed graph. |
| `transpose[nei].append(node)` | Reverses the edge `node → nei` into `nei → node`. |
| `order.pop()` | Gets the vertex with the latest finishing time. |
| `dfs2(node)` | Explores one SCC in the transpose graph. |
| `scc_count += 1` | Counts one newly discovered SCC. |

**Important:** Append a vertex to `order` after exploring its neighbours, not before. The second pass must process vertices in reverse finishing order.

---

## 3. Tarjan's Algorithm

Tarjan's algorithm finds SCCs using **one DFS traversal**, a stack, and two arrays: `disc` and `low`.

It does not need to create a transpose graph.

### Important concepts

- **`disc[u]` — Discovery time:** The time/order at which vertex `u` is first visited.
- **`low[u]` — Low-link value:** The smallest discovery time reachable from `u` by following DFS tree edges and, when appropriate, a back edge to a vertex that is still on the stack.
- **`stack`:** Holds vertices that have been visited but have not yet been assigned to a completed SCC.
- **`on_stack[u]`:** Indicates whether `u` is currently in that stack.

### Main idea

1. Start DFS from every unvisited vertex.
2. When visiting a vertex, assign its discovery time and initialize its low-link value to that time.
3. Push it onto the stack and mark it as being on the stack.
4. Explore its outgoing neighbours:
   - If a neighbour is unvisited, DFS it and update `low[u]` using `low[neighbour]`.
   - If a neighbour is already on the stack, update `low[u]` using `disc[neighbour]`.
   - If a neighbour has already been assigned to a completed SCC, ignore it.
5. If `low[u] == disc[u]`, `u` is the root of an SCC. Pop vertices until `u` is popped. Those popped vertices form one SCC.

### Python 3 implementation

```python
class Solution:
    def countSCCs(self, V, adj):
        disc = [-1] * V
        low = [0] * V
        on_stack = [False] * V
        stack = []

        timer = 0
        scc_count = 0

        def dfs(u):
            nonlocal timer, scc_count

            disc[u] = low[u] = timer
            timer += 1

            stack.append(u)
            on_stack[u] = True

            for v in adj[u]:

                # Case 1: v has not been visited.
                if disc[v] == -1:
                    dfs(v)
                    low[u] = min(low[u], low[v])

                # Case 2: v is still active in the DFS stack.
                elif on_stack[v]:
                    low[u] = min(low[u], disc[v])

            # u is the root of an SCC.
            if low[u] == disc[u]:
                while True:
                    node = stack.pop()
                    on_stack[node] = False

                    if node == u:
                        break

                scc_count += 1

        for u in range(V):
            if disc[u] == -1:
                dfs(u)

        return scc_count
```

### Code explanation

| Code | Explanation |
|---|---|
| `disc = [-1] * V` | `-1` means a vertex has not been visited. |
| `low = [0] * V` | Stores the low-link value of each vertex. |
| `on_stack = [False] * V` | Tracks whether a vertex is still active in the SCC stack. |
| `stack = []` | Stores vertices whose SCC has not yet been completed. |
| `timer = 0` | Assigns a unique discovery order. |
| `disc[u] = low[u] = timer` | Initializes discovery and low-link values. |
| `stack.append(u)` | Pushes the vertex onto the stack. |
| `on_stack[u] = True` | Marks it as active. |
| `if disc[v] == -1` | Checks whether the neighbour is unvisited. |
| `dfs(v)` | Visits that neighbour recursively. |
| `low[u] = min(low[u], low[v])` | Propagates the child's low-link value to its parent. |
| `elif on_stack[v]` | Checks for an edge to a vertex still in the active stack. |
| `low[u] = min(low[u], disc[v])` | Uses the neighbour's discovery time for this back-edge case. |
| `if low[u] == disc[u]` | Detects the root of an SCC. |
| `stack.pop()` | Removes vertices belonging to this SCC. |
| `scc_count += 1` | Increments the number of SCCs. |

**Important distinction:** For an unvisited DFS child, update with `low[v]`. For a neighbour already on the stack, update with `disc[v]`, not `low[v]`. Ignore edges to vertices that are no longer on the stack.

> **GeeksforGeeks note:** The linked problem asks for Kosaraju's algorithm. Its expected method name/signature is `kosaraju(self, V, adj)`. The Tarjan implementation above is an alternative algorithm; a judge expecting `kosaraju` will not accept a differently named method unless its interface is adapted.

---

## 4. Kosaraju vs Tarjan

| Feature | Kosaraju | Tarjan |
|---|---|---|
| DFS traversals | 2 | 1 |
| Transpose graph | Required | Not required |
| Stack | Finishing-order stack/list | Active SCC stack |
| Main arrays | `visited` | `disc`, `low`, `on_stack` |
| Main technique | Reverse finishing order | Low-link values |
| Time complexity | `O(V + E)` | `O(V + E)` |
| Auxiliary space | `O(V + E)` including transpose | `O(V)` beyond the input graph, excluding recursion stack details |

Both algorithms have linear time complexity. Kosaraju is often easier to understand and implement. Tarjan avoids building a second graph, but its low-link and stack rules require more care.

---

## 5. Complexity Analysis

Let:

- `V` = number of vertices
- `E` = number of directed edges

### Kosaraju

| Operation | Complexity |
|---|---|
| First DFS | `O(V + E)` |
| Build transpose graph | `O(V + E)` |
| Second DFS | `O(V + E)` |
| **Total time** | **`O(V + E)`** |
| **Auxiliary space** | **`O(V + E)`** for transpose, visited/order arrays and traversal storage |

### Tarjan

| Operation | Complexity |
|---|---|
| DFS traversal | `O(V + E)` |
| Discovery/low-link updates | `O(1)` per vertex or edge processing |
| Stack operations | `O(V)` total |
| **Total time** | **`O(V + E)`** |
| **Auxiliary space** | **`O(V)`** for arrays and stack, plus recursion stack |

Both implementations use recursive DFS. For very deep graphs, Python may hit its recursion limit. An iterative DFS implementation or a carefully managed recursion limit may be needed in environments with large constraints.

---

## 6. Dry Run

Use this graph:

```text
0 → 1
1 → 2
2 → 0
1 → 3
3 → 4
4 → 3
```

### SCC groups

- `0, 1, 2` form one SCC because each can reach the others.
- `3, 4` form another SCC because `3 → 4` and `4 → 3`.

Therefore:

```text
Number of SCCs = 2
```

### What Kosaraju does

1. First DFS records vertices after their descendants finish.
2. It reverses every edge.
3. It processes the recorded order backwards.
4. Each second-pass DFS identifies one SCC.

### What Tarjan does

1. Assigns discovery and low-link values while exploring.
2. Keeps active vertices on its stack.
3. When `low[u] == disc[u]`, it pops one complete SCC.
4. Repeats until all vertices have been processed.

---

## 7. Common Mistakes

### Kosaraju

- Appending a vertex before exploring its neighbours.
- Forgetting to reverse all graph edges.
- Processing the second DFS in normal finishing order instead of reverse finishing order.
- Not resetting `visited` before the second DFS.
- Incrementing the component count for every vertex rather than once per DFS tree in the second pass.

### Tarjan

- Using `low[v]` instead of `disc[v]` for an edge to a vertex already on the stack.
- Updating low-link values for vertices that have already been removed from the stack.
- Forgetting to mark a popped vertex as `on_stack = False`.
- Forgetting to pop the entire SCC up to and including its root.
- Forgetting `nonlocal` for variables modified inside the nested DFS function.

---

## 8. Interview Revision

**Q1. What is an SCC?**  
A maximal set of vertices in a directed graph where every vertex can reach every other vertex.

**Q2. Which algorithm uses a transpose graph?**  
Kosaraju's algorithm.

**Q3. Which algorithm uses discovery and low-link values?**  
Tarjan's algorithm.

**Q4. What is the time complexity of both algorithms?**  
`O(V + E)`.

**Q5. Why does Tarjan use `on_stack`?**  
To distinguish vertices that are still part of an unfinished SCC from vertices already assigned to a completed SCC.

**Q6. Why does Tarjan use `disc[v]` for an edge to an on-stack vertex?**  
That edge can connect the current DFS path to an active ancestor. Its discovery time is the value used to lower the current vertex's low-link value.

**Q7. Which algorithm should I use?**  
Use Kosaraju when you want a straightforward two-pass solution. Use Tarjan when you want a one-pass solution without constructing a transpose graph.

---

## Final Takeaway

- **Kosaraju:** DFS finishing order → transpose graph → DFS in reverse finishing order.
- **Tarjan:** Discovery time + low-link value + active stack.
- **Both:** Find all strongly connected components in `O(V + E)` time.

For the linked GeeksforGeeks problem, practice and submit the `kosaraju(self, V, adj)` implementation.
