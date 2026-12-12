class Solution:
    def minHeightRoot(self, V, edges):
        from collections import deque

        # Build adjacency list
        adj = [[] for _ in range(V)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        # BFS to get farthest node and parent array
        def bfs(start):
            dist = [-1] * V
            parent = [-1] * V
            q = deque([start])
            dist[start] = 0
            far = start

            while q:
                u = q.popleft()
                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        parent[v] = u
                        q.append(v)
                        if dist[v] > dist[far]:
                            far = v
            return far, parent

        # First BFS: from node 0
        A, _ = bfs(0)

        # Second BFS: from A
        B, parent = bfs(A)

        # Reconstruct path A -> B
        path = []
        cur = B
        while cur != -1:
            path.append(cur)
            cur = parent[cur]

        # Middle node(s) of diameter
        n = len(path)
        if n % 2 == 1:
            return [path[n // 2]]
        else:
            return [path[n // 2], path[n // 2 - 1]]
