class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        distinct_max = r - l + 1
        if n < 3 or n > 2 * distinct_max - 1:
            return [-1]
        dec_len = min(distinct_max, n - 1)
        inc_len = n - dec_len
        part_inc = list(range(r - inc_len, r))
        part_dec = list(range(r, r - dec_len, -1))
        return part_inc + part_dec
