from collections import deque
class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        n = len(arr)
        if n == 0:
            return 0
        max_dq: deque[int] = deque()
        left, window, len_max = 0, 0, 0
        for right in range(n):
            val = arr[right]
            window += val
            while max_dq and arr[max_dq[-1]] <= val:
                max_dq.pop()
            max_dq.append(right)
            while (right - left + 1) * arr[max_dq[0]] - window > k:
                window -= arr[left]
                left += 1
                if max_dq[0] < left:
                    max_dq.popleft()
            len_max = max(len_max, right - left + 1)
        return len_max
