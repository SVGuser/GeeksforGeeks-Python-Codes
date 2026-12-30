class Solution:
    def minTime(self, times: list[int]) -> int:
        times.sort()
        n = len(times)
        if n == 1:
            return times[0]
        if n == 2:
            return times[1]
        if n == 3:
            return times[0] + times[1] + times[2] 
        dp = [0] * n
        dp[0] = times[0]
        dp[1] = times[1]
        dp[2] = times[0] + times[1] + times[2]
        for i in range(3, n):
            worth_A = dp[i - 1] + times[0] + times[i]
            worth_B = dp[i - 2] + times[0] + 2 * times[1] + times[i]
            dp[i] = min(worth_A, worth_B)
        return dp[n - 1]
