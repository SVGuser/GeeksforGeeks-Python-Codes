import heapq
class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        V = len(adj)
        dist = [float('inf')] * (V + 1)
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
