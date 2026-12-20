class Solution:
    def longCommSubstr(self, s1: str, s2: str) -> int:
        if len(s1) < len(s2):
            s1, s2 = s2, s1
        p, q = len(s1), len(s2)
        res = 0
        dp = [0] * (q + 1)
        for t in range(1, p + 1):
            for u in range(q, 0, -1):
                if s1[t - 1] == s2[u - 1]:
                    dp[u] = dp[u - 1] + 1
                    res = max(res, dp[u])
                else:
                    dp[u] = 0
        return res
