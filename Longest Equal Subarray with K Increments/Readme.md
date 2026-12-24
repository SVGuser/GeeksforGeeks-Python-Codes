# Explanation: `longestEqualK`

This algorithm finds the length of the longest contiguous subarray where all elements can be made equal by **incrementing** elements at most `k` times in total. It uses a **Sliding Window** combined with a **Monotonic Deque** to track the maximum element in the current window efficiently.

---

## Full Code

```python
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
```

---

## Line-by-Line Breakdown

 1. **`from collections import deque`**

    * Imports `deque` (double-ended queue) from Python's built-in `collections` module. It lets us add or remove items from both ends in $O(1)$ time.

 2. **`class Solution:`**

    * Defines the class wrapper (standard in coding platforms like LeetCode).

 3. **`def longestEqualK(self, arr: list[int], k: int) -> int:`**

    * Defines the function taking a list of integers (`arr`) and an integer budget (`k`). It returns an integer representing the maximum valid subarray length.

 4. **`n = len(arr)`**

    * Stores the total number of elements in `arr` for convenience.

 5. **`if n == 0:`** / **`return 0`**

    * Edge case check: if the input array is empty, the longest valid subarray has length `0`.

 6. **`max_dq: deque[int] = deque()`**

    * Creates an empty deque to store **indices** of elements in `arr`. It will be maintained in descending order of their corresponding values so that `max_dq[0]` always points to the **largest** element in the current window.

 7. **`left, window, len_max = 0, 0, 0`**

    * `left`: the starting index of the sliding window.
    * `window`: the sum of all elements currently inside the window `[left, right]`.
    * `len_max`: tracks the longest valid window length found so far.

 8. **`for right in range(n):`**

    * Moves the right boundary of the sliding window from index `0` to `n - 1`.

 9. **`val = arr[right]`**

    * Grabs the current value being added to the right side of the window.

10. **`window += val`**

    * Adds the current value to the running sum of the window.

11. **`while max_dq and arr[max_dq[-1]] <= val:`**

    * While the deque is not empty and the value at the **back** of the deque is less than or equal to our new value `val`:

12. **`max_dq.pop()`**

    * Remove that index from the back. Because `val` is both newer and larger (or equal), those older smaller elements can never be the maximum of the current or any future window.

13. **`max_dq.append(right)`**

    * Adds the current index `right` to the back of the deque. Now `max_dq[0]` is guaranteed to be the index of the maximum value in the current window.

14. **`while (right - left + 1) * arr[max_dq[0]] - window > k:`**

    * Checks if the current window is **invalid** (costs more than `k` increments).
    * `(right - left + 1)` is the current window length.
    * `arr[max_dq[0]]` is the maximum value in the window.
    * Multiplying them gives the target sum if every element were raised to the maximum value. Subtracting `window` (the actual sum) gives the exact number of increments needed.

15. **`window -= arr[left]`**

    * Since the window is invalid, we start shrinking it from the left by subtracting the leftmost element from the running sum.

16. **`left += 1`**

    * Moves the left boundary one step to the right.

17. **`if max_dq[0] < left:`**

    * Checks if the index of the current maximum element has fallen outside (to the left of) the newly shrunk window.

18. **`max_dq.popleft()`**

    * If it is out of bounds, removes it from the front of the deque so the next largest element becomes the new maximum.

19. **`len_max = max(len_max, right - left + 1)`**

    * Now that the window is valid again, updates `len_max` if the current window length is greater than our previous best.

20. **`return len_max`**

    * After checking all possible right endpoints, returns the longest valid subarray length found.
