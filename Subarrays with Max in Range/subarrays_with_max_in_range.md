# Subarrays with Max in Range

## Problem Statement
Given an integer array `arr[]` and two integers `l` and `r`, find the number of subarrays whose maximum element lies in the range `[l, r]` (inclusive).

### Examples
- **Input:** `arr = [1, 2, 3, 4, 5]`, `l = 2`, `r = 5`  
  **Output:** `14`  
  **Explanation:** Valid subarrays are `[2]`, `[3]`, `[4]`, `[5]`, `[1, 2]`, `[2, 3]`, `[3, 4]`, `[4, 5]`, `[1, 2, 3]`, `[2, 3, 4]`, `[3, 4, 5]`, `[1, 2, 3, 4]`, `[2, 3, 4, 5]`, `[1, 2, 3, 4, 5]`.

- **Input:** `arr = [3, 1, 6, 4]`, `l = 3`, `r = 6`  
  **Output:** `9`  
  **Explanation:** Valid subarrays are `[3]`, `[6]`, `[4]`, `[3, 1]`, `[1, 6]`, `[6, 4]`, `[3, 1, 6]`, `[1, 6, 4]`, `[3, 1, 6, 4]`.

- **Input:** `arr = [1, 2, 3, 4]`, `l = 5`, `r = 7`  
  **Output:** `0`  
  **Explanation:** There is no subarray where the maximum is at least `5` and at most `7`.

---

## Approach: Inclusion-Exclusion Principle

Instead of checking every subarray directly, we count subarrays whose maximum is at most `r` and subtract those whose maximum is strictly less than `l` (i.e., at most `l - 1`):

$$\text{Count}(\max \in [l, r]) = \text{Count}(\max \le r) - \text{Count}(\max \le l - 1)$$

### Step-by-Step Logic
1. **Helper Function `count_at_most(bound)`:** Counts all contiguous subarrays where every element is `<= bound` (which guarantees the subarray's maximum is also `<= bound`).
2. **Track Valid Streaks:** Iterate through `arr` maintaining a `streak` counter of consecutive elements `<= bound`:
   - If `num <= bound`, increment `streak` by `1` and add `streak` to `total` (each valid element extends all previous valid subarrays ending at the prior index and forms a new single-element subarray).
   - If `num > bound`, reset `streak` to `0` since no valid subarray can cross `num`.
3. **Final Result:** Compute `count_at_most(r) - count_at_most(l - 1)`.

---

## Python 3 Implementation

```python
class Solution:
    def countSubarrays(self, arr: list[int], l: int, r: int) -> int:
        def count_at_most(bound: int) -> int:
            total = 0
            streak = 0
            for num in arr:
                if num <= bound:
                    streak += 1
                    total += streak
                else:
                    streak = 0
            return total

        return count_at_most(r) - count_at_most(l - 1)
```

---

## Complexity Analysis
- **Time Complexity:** $O(n)$, where $n$ is the length of `arr`. We perform two linear passes over the array.
- **Space Complexity:** $O(1)$, as only a few scalar variables are used.

---

## Dry Run (Example 1)
For `arr = [1, 2, 3, 4, 5]`, `l = 2`, `r = 5`:
1. `count_at_most(5)`: All 5 elements are `<= 5`, yielding `1 + 2 + 3 + 4 + 5 = 15` subarrays.
2. `count_at_most(1)`: Only `[1]` is `<= 1`, yielding `1` subarray.
3. **Final Answer:** `15 - 1 = 14`.
