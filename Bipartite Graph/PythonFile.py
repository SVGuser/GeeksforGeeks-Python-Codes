from collections import deque
from typing import List
class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        V = len(adj)
        color = [-1] * V
        for start in range(V):
            if color[start] == -1:
                queue = deque([start])
                color[start] = 0
                while queue:
                    curr = queue.popleft()
                    for child in adj[curr]:
                        if color[child] == -1:
                            color[child] = 1 - color[curr]
                            queue.append(child)
                        elif color[child] == color[curr]:
                            return False
        return True
