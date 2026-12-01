class Solution:
    def isCycle(self, adj: list) -> bool:
        V = len(adj)
        parent = list(range(V))
        rank = [0] * V

        def find(i: int) -> int:
            if parent[i] != i:
                parent[i] = find(parent[i])  # Path compression
            return parent[i]

        def union(u: int, v: int) -> bool:
            root_u = find(u)
            root_v = find(v)

            if root_u == root_v:
                return True  # Cycle detected

            # Union by rank
            if rank[root_u] < rank[root_v]:
                parent[root_u] = root_v
            elif rank[root_u] > rank[root_v]:
                parent[root_v] = root_u
            else:
                parent[root_v] = root_u
                rank[root_u] += 1

            return False

        for u in range(V):
            for v in adj[u]:
                if u < v:  # Process each undirected edge only once
                    if union(u, v):
                        return True

        return False
