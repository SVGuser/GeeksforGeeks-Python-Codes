from collections import deque
class Solution:
    def isTree(self, V: int, edges: list[list[int]]) -> bool:
        if len(edges) != V - 1:
            return False
        adj = [[] for _ in range(V)]
        for p, q in edges:
            adj[p].append(q)
            adj[q].append(p)
        visit = {0}
        queue = deque([0])
        while queue:
            node = queue.popleft()
            for child in adj[node]:
                if child not in visit:
                    visit.add(child)
                    queue.append(child)
        return len(visit) == V
