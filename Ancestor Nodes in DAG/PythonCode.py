class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        V = len(adj)
        answer = [[] for _ in range(V)]
        def DFS(ancestor: int, curr: int, visit: list[bool]) -> None:
            for next in adj[curr]:
                if not visit[next]:
                    visit[next] = True
                    answer[next].append(ancestor)
                    DFS(ancestor, next, visit)
        for u in range(V):
            visit = [False] * V
            visit[u] = True
            DFS(u, u, visit)
        return answer
