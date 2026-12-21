from typing import List
class Solution:
    def decodeArray(self, presum: list[int]) -> list[int]:
        if not presum:
            return []
        return [presum[0]] + [presum[i] - presum[i - 1] for i in range(1, len(presum))]
