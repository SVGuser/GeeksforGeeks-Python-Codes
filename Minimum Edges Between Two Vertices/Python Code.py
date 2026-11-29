from collections import deque
from typing import List
class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
      # Edge case: start and destination are the same
        if u == v:
            return 0
        count_vertices = len(adj)
        vis = [False] * count_vertices
      #Queue stores tuples of (current_vertex, edge_count)
        queue = deque([(u, 0)])
        vis[u] = True
        while queue:
            curr, dist = queue.popleft()
          #Explore all adjacent vertices
            for next_node in adj[curr]:
                if next_node == v:
                    return dist + 1
                if not vis[next_node]:
                    vis[next_node] = True
                    queue.append((next_node, dist + 1))
      # Return -1 if v is unreachable from u
        return -1
