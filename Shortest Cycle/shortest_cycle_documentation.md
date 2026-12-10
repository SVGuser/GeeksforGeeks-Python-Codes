# Shortest Cycle in an Undirected Graph

## Commit Message

```
feat(graph): implement shortest cycle detection using multi-source BFS

Find the length of the shortest simple cycle in an unweighted, undirected
graph by running BFS from each vertex and tracking distances and parents.
Returns -1 when the graph is acyclic.

```

## Extended Description

Given an unweighted, undirected graph with $V$ vertices (numbered $0$ to $V-1$) represented as an adjacency list `adj`, the goal is to find the minimum number of edges in any cycle. If no cycle exists, return `-1`.

A standard Breadth-First Search (BFS) explores vertices level by level, which naturally finds shortest paths in unweighted graphs. By launching a BFS from each vertex `start` in turn:

* We maintain `dist[x]`, the shortest distance from `start` to `x`.

* We maintain `parent[x]`, the predecessor of `x` in the BFS tree so we do not falsely treat traversing back along the edge we just came from as a cycle.

* Whenever we inspect an edge `(u, v)` where `v` has already been visited (`dist[v] != -1`) and `v != parent[u]`, we have discovered a cycle whose length is `dist[u] + dist[v] + 1`.

Taking the minimum cycle length across all starting vertices and all discovered back-edges guarantees finding the shortest cycle in $O(V \cdot (V + E))$ time and $O(V)$ auxiliary space.

## Easy Explanation

Think of a cycle like walking out from a starting point along paths and coming back to a spot you've already reached—without just stepping right back to the spot you just came from.

1. **Start at each node one by one:** Pick a starting vertex (`start`) and use **BFS** to explore outward layer by layer. Because BFS visits closer nodes first, the first time a cycle closes around `start`, it gives a very short loop involving `start`.

2. **Keep track of how you got there:** Save `dist[node]` (how many steps from `start`) and `parent[node]` (the previous node on that path).

3. **Skip the immediate step back:** If neighbor `v` is `parent[u]`, going from `u` to `v` is just walking backward along the same edge—not a cycle.

4. **Spot a cycle when you hit a visited node:** If `v` already has a distance (`dist[v] != -1`) and isn't `parent[u]`, there are two paths connecting `start` to the cycle via `u` and `v`, joined by the edge `(u, v)`. The total edges in that cycle is:
   

   $$
   \text{cycle\_length} = \text{dist}[u] + \text{dist}[v] + 1
   $$

5. **Update the smallest answer:** Keep the smallest `cycle_length` found across all runs. If none is found, return `-1`.

### Complexity

* **Time Complexity:** $O(V \cdot (V + E))$, since we run a BFS (visiting vertices and scanning edges) from each of the $V$ vertices.

* **Space Complexity:** $O(V)$ for the `dist`, `parent`, and `queue` structures.