class Solution:
	def isCycle(self, adj: list) -> bool:
	    Vertex = len(adj)
	    visit = [False] * Vertex
	    def dfs(node: int, parent: int) -> bool:
	        visit[node] = True
	        for child in adj[node]:
	            if not visit[child]:
	                if dfs(child, node):
	                    return True
	            elif child != parent:
	                return True
	        return False
	    for i in range(Vertex):
	        if not visit[i]:
	            if dfs(i, -1):
	                return True
	    return False