import sys
sys.setrecursionlimit(10**6)
class Solution:
    def countSCC(self, adj):
        V = len(adj)
        visit = [False] * V
        stack = []
        def fitDFS(u):
            visit[u] = True
            for p in adj[u]:
                if not visit[p]:
                    fitDFS(p)
            stack.append(u)
        for i in range(V):
            if not visit[i]:
                fitDFS(i)
        rev_adj = [[] for _ in range(V)]
        for u in range(V):
            for v in adj[u]:
                rev_adj[v].append(u)
        visit = [False] * V
        def secondDFS(u):
            visit[u] = True
            for p in rev_adj[u]:
                if not visit[p]:
                    secondDFS(p)
        count_scc = 0
        while stack:
            u = stack.pop()
            if not visit[u]:
                count_scc += 1
                secondDFS(u)
        return count_scc
