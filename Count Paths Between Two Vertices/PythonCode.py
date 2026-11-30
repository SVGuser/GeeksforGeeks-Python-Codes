class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        MOD = 10 ** 9 + 7
        memo = {}
        def dfs(curr: int) -> int:
            if curr == v:
                return 1
            if curr in memo:
                return memo[curr]
            total = 0
            for neighbor in adj[curr]:
                total = (total + dfs(neighbor)) % MOD
            memo[curr] = total
            return total
        return dfs(u)
