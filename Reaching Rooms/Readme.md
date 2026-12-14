
# Reaching Rooms

## Problem Overview

The Reaching Rooms problem involves a directed graph where:
- Each room represents a vertex.
- Each gate represents a directed edge.
- We need to identify the unique Strongly Connected Component (SCC) with no outgoing edges to other SCCs.

**Approach:** Kosaraju's Algorithm

## Python Solution

```python
class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        moves = [[] for _ in range(n + 1)]
        rev_adj = [[] for _ in range(n + 1)]

        for p, q in gates:
            moves[p].append(q)
            rev_adj[q].append(p)

        vis = [False] * (n + 1)
        deg = []

        for go in range(1, n + 1):
            if vis[go]:
                continue

            vis[go] = True
            stack = [(go, 0)]

            while stack:
                node, idx = stack[-1]

                if idx < len(moves[node]):
                    stack[-1] = (node, idx + 1)
                    nxt = moves[node][idx]

                    if not vis[nxt]:
                        vis[nxt] = True
                        stack.append((nxt, 0))
                else:
                    deg.append(node)
                    stack.pop()

        comp = [-1] * (n + 1)
        comp_size = []
        scc = 0

        for go in reversed(deg):
            if comp[go] != -1:
                continue

            comp[go] = scc
            length = 0
            stack = [go]

            while stack:
                node = stack.pop()
                length += 1

                for nxt in rev_adj[node]:
                    if comp[nxt] == -1:
                        comp[nxt] = scc
                        stack.append(nxt)

            comp_size.append(length)
            scc += 1

        scc_deg = [0] * scc

        for p, q in gates:
            u, v = comp[p], comp[q]

            if u != v:
                scc_deg[u] += 1

        remain_scc = [
            i for i in range(scc) if scc_deg[i] == 0
        ]

        if len(remain_scc) == 1:
            return comp_size[remain_scc[0]]

        return 0
```

## Algorithm Explanation

### 1. Graph Construction
- `moves` stores the original directed graph.
- `rev_adj` stores the reversed graph.
- Every edge `p -> q` is reversed to `q -> p`.

### 2. First DFS Pass
- Traverse every unvisited vertex.
- Use an iterative DFS stack.
- Store vertices in `deg` after completing their traversal.
- This generates the finishing order.

### 3. Second DFS Pass
- Process vertices in reverse finishing order.
- Traverse the reversed graph.
- Assign each vertex an SCC ID.
- Store the size of each component in `comp_size`.

### 4. Calculate Outgoing Edges
- `scc_deg` tracks outgoing edges between different SCCs.
- Ignore edges within the same SCC.
- Identify SCCs with zero outgoing edges.

### 5. Final Result
- If exactly one SCC has zero outgoing edges, return its size.
- Otherwise, return `0`.

## Complexity Analysis

Let:
- V = Number of vertices (rooms).
- E = Number of edges (gates).

| Operation | Complexity |
|---|---|
| Graph construction | O(V + E) |
| First DFS | O(V + E) |
| Second DFS | O(V + E) |
| Outgoing edge calculation | O(E) |
| Finding sink SCC | O(V) |

**Time Complexity:** O(V + E)

**Space Complexity:** O(V + E)

## Key Concepts

- Directed Graph
- Depth First Search (DFS)
- Reverse Graph
- Strongly Connected Components
- Kosaraju's Algorithm
- Sink Components

## Source

[GitHub - Reaching Rooms Python Solution](https://github.com/SVGuser/GeeksforGeeks-Python-Codes/blob/main/Reaching%20Rooms/Python%20Solution.py)

[GeeksforGeeks](https://www.geeksforgeeks.org/)
