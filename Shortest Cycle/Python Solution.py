from collections import deque
class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        V = len(adj)
        res = float('inf')
        for go in range(V):
            dist = [-1] * V
            root = [-1] * V
            dist[go] = 0
            queue = deque([go])
            while queue:
                u = queue.popleft()
                for p in adj[u]:
                    if p == root[u]:
                        continue
                    if dist[p] == -1:
                        dist[p] = dist[u] + 1
                        root[p] = u
                        queue.append(p)
                    else:
                        cycle_occur = dist[u] + dist[p] + 1
                        if cycle_occur < res:
                            res = cycle_occur
        return -1 if res == float('inf') else res
