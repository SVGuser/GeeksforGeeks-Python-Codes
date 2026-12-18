
## Corrected Python Code

```python
import heapq

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        v = len(adj)
        dist = [float('inf')] * (v + 1)
        dist[dest] = 0
        pq = [(0, dest)]
        
        while pq:
            d, node = heapq.heappop(pq)
            if d > dist[node]:
                continue
            for neighbor, weight in adj[node - 1]:
                new_dist = d + weight
                if new_dist < dist[neighbor]:
                    dist[neighbor] = new_dist
                    heapq.heappush(pq, (new_dist, neighbor))
                    
        if dist[src] == float('inf'):
            return [-1]
            
        path = [src]
        node = src
        visited = {src}
        
        while node != dest:
            candidates = []
            for neighbor, weight in adj[node - 1]:
                if dist[node] == weight + dist[neighbor] and neighbor not in visited:
                    candidates.append(neighbor)
            if not candidates:
                return [-1]
            next_node = min(candidates)
            node = next_node
            path.append(node)
            visited.add(node)
            
        return path
```

---

## Line-by-Line Code Explanation

### 1. Imports & Method Signature
* **`import heapq`**: Imports Python's built-in min-heap module, which lets us efficiently fetch the unvisited node with the smallest distance in $O(\log V)$ time.
* **`class Solution:`**: Defines the wrapper class required by the coding platform.
* **`def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:`**: Defines the method taking:
  * `adj`: A 0-indexed adjacency list where `adj[i]` holds `[neighbor, weight]` pairs for vertex `i + 1`.
  * `src`: The starting vertex (1-based).
  * `dest`: The target vertex (1-based).
  * Returns a `list[int]` representing the shortest path from `src` to `dest` (or `[-1]` if unreachable).

### 2. Initialization (Backward Dijkstra Setup)
* **`v = len(adj)`**: Stores the total number of vertices in the graph.
* **`dist = [float('inf')] * (v + 1)`**: Creates a distance array of size `v + 1` initialized to infinity (`inf`). Using `v + 1` allows indices `1` through `v` to match the 1-based vertex numbers directly without an `IndexError`.
* **`dist[dest] = 0`**: Sets the distance from the destination to itself as `0`. Dijkstra's algorithm is run backward from `dest` so we know the exact shortest distance from every node *to* `dest` when reconstructing the path later.
* **`pq = [(0, dest)]`**: Initializes the priority queue (min-heap) with a tuple `(distance, vertex)` starting at `dest` with distance `0`.

### 3. Dijkstra's Shortest Distance Calculation
* **`while pq:`**: Loops until all reachable nodes from `dest` have been processed.
* **`d, node = heapq.heappop(pq)`**: Pops the vertex with the smallest known distance `d` from the min-heap.
* **`if d > dist[node]:`**: Checks if this popped entry is outdated (i.e., a shorter path to `node` was already found and processed earlier).
* **`continue`**: Skips outdated entries to avoid redundant work.
* **`for neighbor, weight in adj[node - 1]:`**: Iterates over all adjacent vertices and edge weights of `node`. We use `node - 1` because `node` is 1-based while `adj` is a 0-based list.
* **`new_dist = d + weight`**: Calculates the potential new shortest distance to `neighbor` through `node`.
* **`if new_dist < dist[neighbor]:`**: Checks if going through `node` gives a strictly shorter path to `neighbor` than previously recorded.
* **`dist[neighbor] = new_dist`**: Updates the shortest distance for `neighbor`.
* **`heapq.heappush(pq, (new_dist, neighbor))`**: Pushes the updated distance and `neighbor` into the priority queue to explore its neighbors later.

### 4. Reachability Check
* **`if dist[src] == float('inf'):`**: After the priority queue empties, checks if `src` was ever reached from `dest`.
* **`return [-1]`**: Returns `[-1]` if no valid path exists between `src` and `dest`.

### 5. Lexicographically Smallest Path Reconstruction
* **`path = [src]`**: Initializes the result path list starting at `src`.
* **`node = src`**: Sets the current pointer `node` to `src` to walk forward toward `dest`.
* **`visited = {src}`**: Keeps a set of visited nodes during path reconstruction to prevent infinite loops in case of zero-weight cycles.
* **`while node != dest:`**: Continues stepping forward until the path reaches `dest`.
* **`candidates = []`**: Creates a list to store all valid next vertices that lie on a shortest path to `dest`.
* **`for neighbor, weight in adj[node - 1]:`**: Inspects all outgoing edges from the current `node` (adjusting by `- 1` for 0-based indexing).
* **`if dist[node] == weight + dist[neighbor] and neighbor not in visited:`**: Verifies two conditions:
  1. `dist[node] == weight + dist[neighbor]`: Moving to `neighbor` preserves the exact minimum remaining distance to `dest`.
  2. `neighbor not in visited`: Ensures we do not revisit a node already in our current path.
* **`candidates.append(neighbor)`**: Adds valid next steps to `candidates`.
* **`if not candidates:`**: Safety check in case no valid next step exists.
* **`return [-1]`**: Returns `[-1]` if path reconstruction gets stuck.
* **`next_node = min(candidates)`**: Picks the smallest vertex number among all valid shortest-path neighbors, ensuring the **lexicographically smallest** shortest path when ties occur.
* **`node = next_node`**: Advances the current vertex pointer to `next_node`.
* **`path.append(node)`**: Appends `next_node` to the final path list.
* **`visited.add(node)`**: Marks `next_node` as visited.
* **`return path`**: Returns the completed shortest path from `src` to `dest`.

---

## Important Caveat
> **Undirected vs. Directed Graphs:** Because Dijkstra runs backward from `dest`, `adj[node - 1]` looks at edges leaving `node`. In an **undirected** graph, edge weights are symmetric, so this works directly. If the graph is **directed**, you must reverse the edges before running backward from `dest`.