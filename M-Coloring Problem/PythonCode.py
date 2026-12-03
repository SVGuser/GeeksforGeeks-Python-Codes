class Solution:
    def graphColoring(self, adj, m):
        v = len(adj)
        ways = [0] * v
        def possibility(node, point):
            for child in adj[node]:
                if ways[child] == point:
                    return False
            return True
        def required(node):
            if node == v:
                return True
            for val in range(1, m + 1):
                if possibility(node, val):
                    ways[node] = val
                    if required(node + 1):
                        return True
                    ways[node] = 0
            return False
        return required(0)
