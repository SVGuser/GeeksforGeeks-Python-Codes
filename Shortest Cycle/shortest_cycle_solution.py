from collections import deque


class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        n = len(adj)
        ans = float("inf")

        # Run BFS starting from every vertex to find the shortest cycle passing through it
        for start in range(n):
            dist = [-1] * n
            parent = [-1] * n
            dist[start] = 0

            queue = deque([start])

            while queue:
                u = queue.popleft()

                for v in adj[u]:
                    # Ignore the immediate parent edge in an undirected graph
                    if v == parent[u]:
                        continue

                    if dist[v] == -1:
                        # Unvisited vertex: record distance and parent
                        dist[v] = dist[u] + 1
                        parent[v] = u
                        queue.append(v)
                    else:
                        # Already visited vertex (not immediate parent) means a cycle is found!
                        # Cycle length = distance from start to u + distance from start to v + 1 (edge u-v)
                        cycle_len = dist[u] + dist[v] + 1
                        if cycle_len < ans:
                            ans = cycle_len

        return -1 if ans == float("inf") else ans