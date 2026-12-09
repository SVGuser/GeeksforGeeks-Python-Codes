import heapq
from typing import List
class Solution:
    def findMinCycle(self, adj: List[List[List[int]]]) -> int:
        is_adj_list = True
        if adj and isinstance(adj[0], list) and len(adj[0]) > 0:
            if isinstance(adj[0][0], int):
                is_adj_list = False
        if is_adj_list:
            V = len(adj)
            graph = [[] for _ in range(V)]
            all_edges = []
            for u in range(V):
                for item in adj[u]:
                    v, w = item[0], item[1]
                    graph[u].append((v, w))
                    if u < v:
                        all_edges.append((u, v, w))
        else:
            V = 0
            for u, v, w in adj:
                V = max(V, u + 1, v + 1)
            graph = [[] for _ in range(V)]
            all_edges = []
            for u, v, w in adj:
                graph[u].append((v, w))
                graph[v].append((u, w))
                all_edges.append((u, v, w))

        def shortest_path(src: int, dest: int, ignore_u: int, ignore_v: int, ignore_w: int) -> float:
            dist = [float('inf')] * V
            dist[src] = 0
            pq = [(0, src)]
            skipped_once = False

            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                if u == dest:
                    return d

                for v, w in graph[u]:
                    if not skipped_once and w == ignore_w and (
                        (u == ignore_u and v == ignore_v) or (u == ignore_v and v == ignore_u)
                    ):
                        skipped_once = True
                        continue

                    if dist[u] + w < dist[v]:
                        dist[v] = dist[u] + w
                        heapq.heappush(pq, (dist[v], v))

            return float('inf')

        least_cycle = float('inf')

        for u, v, w in all_edges:
            if u == v:
                least_cycle = min(least_cycle, w)
                continue

            path_weight = shortest_path(u, v, u, v, w)
            if path_weight != float('inf'):
                least_cycle = min(least_cycle, path_weight + w)

        return int(least_cycle) if least_cycle != float('inf') else -1
