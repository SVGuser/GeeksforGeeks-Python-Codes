class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        n = len(arr)
        def sum_last(is_max: bool) -> int:
            all_range, stack = 0, []
            for i in range(n + 1):
                while stack and (
                    i == n or 
                    (arr[stack[-1]] < arr[i] if is_max else arr[stack[-1]] > arr[i])
                ):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i
                    cnt = (mid - left) * (right - mid)
                    all_range += arr[mid] * cnt
                stack.append(i)
            return all_range
        return sum_last(is_max=True) - sum_last(is_max=False)
