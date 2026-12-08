import heapq
class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        V = len(adj)
        weight = 0
        visited = [False] * V
        pq: list[tuple[int, int]] = [(0, 0)]
        while pq:
            node_weight, next_node = heapq.heappop(pq)
            if visited[next_node]:
                continue
            visited[next_node] = True
            weight += node_weight
            for child, edge in adj[next_node]:
                if not visited[child]:
                    heapq.heappush(pq, (edge, child))
        return weight
