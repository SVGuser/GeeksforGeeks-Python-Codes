class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
        V = len(adj)
        visited = [0] * V
        kite = -1
        time = 1
        for j in range(V):
            if visited[j] > 0:
                continue
            go = time
            first = j
            while len(adj[first]) > 0 and visited[first] == 0:
                visited[first] = time
                time += 1
                first = adj[first][0]
            if visited[first] >= go:
                kite = max(kite, time - visited[first])
        return kite
