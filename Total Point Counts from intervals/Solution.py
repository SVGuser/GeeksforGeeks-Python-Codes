class Solution:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
        if n == 0:
            return []
        dp = [0] * (n + 1)
        for l, r, cnt in intervals:
            dp[l] += cnt
            dp[r + 1] -= cnt
        ans = []
        curr_sum = 0
        for g in range(n):
            curr_sum += dp[g]
            ans.append(curr_sum)
        return ans
