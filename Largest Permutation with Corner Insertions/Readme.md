# Largest Permutation with Corner Insertions 
## Problem Statement
Given an array arr[] of positive integers, construct a result array with the lexicographically largest possible permutation following these rules:

The result array starts empty.
Process elements of arr[] from left to right.
For each element, insert it either at the beginning (front) or at the end (back) of the result array.
Approach: Greedy with a Deque (collections.deque)
To make an array lexicographically largest, we always want the largest possible number as early as possible (especially at index 0).

When processing each element x from arr[]:

If the result array is empty, simply add x.
If x >= dq[0] (greater than or equal to the current first element), insert x at the beginning (appendleft).
Placing a larger number at the front immediately gives a lexicographically larger array.
Even if x == dq[0], placing it at the front keeps the prefix maximized (e.g., [3, 3, 1] is larger than [3, 1, 3]).
Otherwise (x < dq[0]), insert x at the end (append) so we don't decrease the value of the first element.
Using Python's collections.deque allows us to perform both front (appendleft) and back (append) insertions in O(1) time, instead of O(N) time with a regular list's insert(0, x).

Python Solution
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
Dry Run / Walkthrough
Example 1: arr = [3, 1, 2, 4]
Start: dq = [3]
Process 1: 1 < 3  rightarrow append to end rightarrow dq = [3, 1]
Process 2: 2 < 3 rightarrow append to end rightarrow dq = [3, 1, 2]
Process 4: 4 >= 3 rightarrow insert at front rightarrow dq = [4, 3, 1, 2]
Result: [4, 3, 1, 2]
Example 2: arr = [2, 5, 1, 7, 3]
Start: dq = [2]
Process 5: 5 >= 2 rightarrow insert at front rightarrow dq = [5, 2]
Process 1: 1 < 5 rightarrow append to end rightarrow dq = [5, 2, 1]
Process 7: 7 >= 5 rightarrow insert at front rightarrow dq = [7, 5, 2, 1]
Process 3: 3 < 7 rightarrow append to end rightarrow dq = [7, 5, 2, 1, 3]
Result: [7, 5, 2, 1, 3]
## Complexity Analysis
### Time Complexity: O(N) 
, where N is the length of arr. We iterate through the array once, and each deque operation (append / appendleft) takes O(1) time.
### Space Complexity: O(N) 
to store the resulting deque and returned list.
