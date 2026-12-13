# Longest Cycle in Special Graph

## Problem Overview
You are a directed graph with 'V' number of vertices where **each vertex has at most one outgoing edge**. Our goal is to find the length of the **longest cycle** in the graph.
If no cycle exists, return '-1'.

## Core idea (Working)
Code is working because each vertex has at most one outgoing edge, any path you follow cannot branch out multiple directions. Once you start at a node, there is only one single path forward.

 To detect a cycle and measure its length in O(V) time.
1. Keep a global step counter ('time') that increases by '1' every time you visit a new node.
2. Record the exact step when each node is visited in a 'visited' array.
3. For every new traversal starting from an unvisited node, save the 'start_time' of that walk.
4. If your walk hits a node whose 'visited' is greater than or equal to 'start_time', We have looped back into the **current path**, it means we found a cycle.
5. Subtract the node's recorded 'visited' time from the current 'time' to get the exact cycle length. 

## Complete Python Solution 
'''python
class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
        V = len(adj)
        visited = [0] * V
        kite = -1
        time = 1
        for j in range(V):
            if visited[j] > 0:
                continue
            go = time
            first = j
            while len(adj[first]) > 0 and visited[first] == 0:
                visited[first] = time
                time += 1
                first = adj[first][0]
            if visited[first] >= go:
                kite = max(kite, time - visited[first])
        return kite
'''
## Easy Line-by-Line Code Explanation

- **`V = len(adj)`**: Counts the total number of vertices in the graph.
- **`visited = [0] * V`**: Creates a tracker array filled with `0`s. A `0` means a vertex has not been visited yet. Any positive number tells us the exact step (`time`) when we first reached that vertex.
- **`kite = -1`**: Stores the longest cycle length found so far. It starts at `-1` in case the graph has no cycles at all.
- **`time = 1`**: A global stopwatch that ticks up by `1` each time we step onto a new unvisited vertex.
- **`for j in range(V):`**: Loops through every vertex to ensure we check disconnected parts of the graph.
- **`if visited[j] > 0: continue`**: If vertex `j` was already visited during a previous walk, we skip it because its path has already been fully checked.
- **`go = time`**: Bookmarks the exact step when this new walk begins. This prevents us from confusing an old path from an earlier loop with a brand-new cycle.
- **`first = j`**: Sets our current pointer to the starting vertex `i`.
- **`while len(adj[first]) > 0 and visited[first] == 0:`**: Keeps walking forward as long as the current vertex has an outgoing edge (`len(adj[first]) > 0`) and we haven't stepped on it yet (`visited_time[curr] == 0`).
- **`visited[first] = time` & `time += 1`**: Stamps the current vertex with the current step number and advances the stopwatch.
- **`first = adj[first][0]`**: Moves our pointer to the next vertex along the single outgoing edge.
- **`if visited[first] >= go:`**: Once the `while` loop stops, we check *why* it stopped. If first` has a timestamp `>= go`, it means we ran into a vertex that we already visited **during this exact walk**â€”confirming a cycle. (If its timestamp is smaller than `start_time`, we simply merged into an older, already-explored path with no new cycle).
- **`kite = max(kite, time - visited[first])`**: Calculates the cycle's length (`current time - time when we first saw curr`) and updates `ans` if this cycle is longer than previous ones.
- **`return kite`**: Returns the maximum cycle length found, or `-1` if none existed.

---

## Dry Run on Example 1
**Input:** `adj = [[5], [0], [4], [1], [6], [6], [3]]`

1. **Start at vertex `0`** (`go = 1`):
   - Visit `0` (`time = 1`) -> move to `5`
   - Visit `5` (`time = 2`) -> move to `6`
   - Visit `6` (`time = 3`) -> move to `3`
   - Visit `3` (`time = 4`) -> move to `1`
   - Visit `1` (`time = 5`) -> move to `0`
   - Stop! Vertex `0` is already visited (`visited[0] = 1`).
   - Check condition: `visited[0] >= go` (`1 >= 1` is **True**).
   - Cycle length: `time - visited[0] = 6 - 1 = 5`. Update `kite = 5`.
2. **Vertex `1`**: Already visited (`visited[1] = 5 > 0`), skip.
3. **Start at vertex `2`** (`go = 6`):
   - Visit `2` (`time = 6`) -> move to `4`
   - Visit `4` (`time = 7`) -> move to `6`
   - Stop! Vertex `6` is already visited (`visited_time[6] = 3`).
   - Check condition: `visited_time[6] >= go` (`3 >= 6` is **False**). It just merged into our first pathâ€”not a new cycle.
4. **Vertices `3, 4, 5, 6`**: All already visited, skip.
5. **Final Output:** `5`

---

## Complexity Summary
| Metric | Complexity | Reason |
| :--- | :--- | :--- |
| **Time Complexity** | $O(V)$ | Every vertex is visited and stamped at most once. |
| **Space Complexity** | $O(V)$ | Uses a single `visited` array of size $V$. |
