# Minimize the Heights

## Problem Overview

**Platform:** GeeksforGeeks (GFG)  
**Topic:** Greedy Algorithm, Sorting, Arrays  
**Difficulty:** Medium  
**Language:** Python 3

### Problem Statement

Given an array `arr[]` representing the heights of towers and an integer `k`, modify the height of each tower by either adding or subtracting `k` exactly once.

The task is to minimize the difference between the maximum and minimum heights after modification.

**Conditions:**
- Every tower's height must be modified exactly once.
- You can either add `k` or subtract `k`.
- The resulting height of a tower cannot be negative.

## Approach: Greedy Algorithm + Sorting

The solution uses a greedy strategy to minimize the difference between the maximum and minimum tower heights.

### Algorithm

1. Calculate the number of towers.
2. If there is only one tower, return `0`.
3. Sort the array in ascending order.
4. Initialize the answer with the original difference between the maximum and minimum heights.
5. Iterate through the sorted array starting from index `1`.
6. Skip any modification that would result in a negative height.
7. Calculate the possible minimum and maximum heights after modifying the towers.
8. Update the minimum difference whenever a smaller value is found.
9. Return the final minimum difference.

## Python 3 Solution

**File:** `Python Code.py`

```python
class Solution:
    def getMinDiff(self, arr: list[int], k: int) -> int:
        n = len(arr)

        if n == 1:
            return 0

        arr.sort()

        ans = arr[n - 1] - arr[0]

        for i in range(1, n):
            if arr[i] - k < 0:
                continue

            min_height = min(arr[0] + k, arr[i] - k)
            max_height = max(arr[i - 1] + k, arr[n - 1] - k)

            ans = min(ans, max_height - min_height)

        return ans
```

## Example

**Input:**
```python
arr = [1, 5, 8, 10]
k = 2
```

**Output:**
```text
5
```

**Explanation:**

After modifying the heights:

- 1 + 2 = 3
- 5 - 2 = 3
- 8 - 2 = 6
- 10 - 2 = 8

Modified array: `[3, 3, 6, 8]`

Maximum height = 8  
Minimum height = 3

Minimum difference = 8 - 3 = **5**

## Complexity Analysis

| Complexity | Value | Explanation |
|---|---|---|
| Time | O(n log n) | Sorting the array |
| Traversal | O(n) | Single iteration |
| Auxiliary Space | O(1) | Constant extra space, excluding sorting implementation |

**Overall Time Complexity:** O(n log n)

## Key Concepts

- Greedy Algorithm
- Array Sorting
- Minimum and Maximum Operations
- Optimization Techniques

## Source Code

[View Python Solution on GitHub](https://github.com/SVGuser/GeeksforGeeks-Python-Codes/blob/main/Minimize%20the%20Heights/Python%20Code.py)

## Author

**Shreshth Vardhan Godaria**

[GitHub Profile](https://github.com/SVGuser)

---

*Part of the GeeksforGeeks Python Codes collection.*
