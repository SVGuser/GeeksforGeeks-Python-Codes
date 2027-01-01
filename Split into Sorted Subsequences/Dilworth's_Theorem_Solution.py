from bisect import bisect_right
class Solution:
    def minDecreasingSub(self, arr):
      # Stores the last element of each strictly decreasing subsequences
        empty = []
        for nums in arr:
          # Find the index of the first element strictly greater than 'nums' 
            index = bisect_right(empty, nums)
          # If no ending element is greater than "nums" , start a new subsequence
            if index == len(empty):
                empty.append(nums)
            # Otherwise, extend the subsequence with thesmallest ending greater than "nums"
            else:
                empty[index] = nums
        return len(empty)
