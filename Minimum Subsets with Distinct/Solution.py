class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        freq, res = {}, 0
        for p in arr:
            freq[p] = freq.get(p, 0) + 1
            res = max(res, freq[p])
        return res
