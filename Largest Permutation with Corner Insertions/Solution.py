from collections import deque 
class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        if not arr:
            return []
        dq = deque([arr[0]])
        for number in arr[1:]:
            if number >= dq[0]:
                dq.appendleft(number)
            else:
                dq.append(number)
        return list(dq)
