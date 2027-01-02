class Solution:
    def countSubarrays(self, arr: list[int], l: int, r: int) -> int:
        def countmore(bound: int) -> int:
            total, fix = 0, 0
            for num in arr:
                if num <= bound:
                    fix += 1
                    total += fix
                else:
                    fix = 0
            return total
        return countmore(r) - countmore(l - 1) 
