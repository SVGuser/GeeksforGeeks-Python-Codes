class Solution:
    def isEulerCircuit(self, adj):
        V = len(adj)
        vis = [False] * V
        def DFS(u):
            vis[u] = True
            for v in adj[u]:
                if not vis[v]:
                    DFS(v)
        go_node = -1
        for i in range(V):
            if len(adj[i]) > 0:
                go_node = i
                break
        if go_node == -1:
            return 2
        DFS(go_node)
        for i in range(V):
            if len(adj[i]) > 0 and not vis[i]:
                return 0
        odd_cnt = 0
        for i in range(V):
            if len(adj[i]) % 2 != 0:
                odd_cnt += 1
        if odd_cnt == 0:
            return 2
        elif odd_cnt == 2:
            return 1
        else:
            return 0
