from collections import deque
class Solution:
    def diameter(self, adj: list) -> int:
        V = len(adj)
        if V <= 1:
            return 0
        def bfs(go: int) -> tuple[int, int]:
            dist = [-1] * V
            dist[go] = 0
            queue = deque([go])
            far = go
            more_dist = 0
            while queue:
                curr = queue.popleft()
                for child in adj[curr]:
                    if dist[child] == -1:
                        dist[child] = dist[curr] + 1
                        queue.append(child)
                        if dist[child] > more_dist:
                            more_dist = dist[child]
                            far = child
            return far, more_dist
        far_node, _ = bfs(0)
        _, diameter = bfs(far_node)
        return diameter
