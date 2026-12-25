from collections import deque
MOD = 10 ** 9 + 7
class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        k = len(arr)
        if n < k:
            return arr[n] % MOD
        dq = deque(x % MOD for x in arr)
        old = 0
        pre = 1
        for _ in range(k, n + 1):
            if old == 0:
                suffix = 1
                for i in range(k - 1, -1, -1):
                    suffix = (suffix * dq[i]) % MOD
                    dq[i] = suffix
                old = k
                pre = 1
            term = (dq[0] * pre) % MOD
            dq.popleft()
            old -= 1
            dq.append(term)
            pre = (pre * term) % MOD
        return dq[-1]
