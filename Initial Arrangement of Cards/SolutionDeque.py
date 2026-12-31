from collections import deque
class Solution:
    def rotation(self, n: int) -> list[int]:
        bundle = deque()
        for i in range(n, 0, -1):
            bundle.appendleft(i)
            bundle.rotate(i % len(bundle))
        return list(bundle)
