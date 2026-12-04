class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        V = len(adj)
        state = [0] * V
        def search(node: int) -> bool:
            state[node] = 1
            for child in adj[node]:
                if state[child] == 1:
                    return True
                if state[child] == 0:
                    if search(child):
                        return True
            state[node] = 2
            return False
        for i in range(V):
            if state[i] == 0:
                if search(i):
                    return True
        return False
