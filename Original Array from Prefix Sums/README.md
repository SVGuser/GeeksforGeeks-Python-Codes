# Original Array from Prefix Sums

- **Platform:** GeeksforGeeks
- **Problem Link:** https://www.geeksforgeeks.org/problems/original-array-from-prefix-sums/1
- **Difficulty:** Easy
- **Topics:** Prefix Sum, Arrays

## Problem Statement

Given an array `presum[]` representing the prefix sums of an original array `arr[]`, reconstruct and return the original array. The prefix sum at index `i` represents the sum of all elements from index `0` to `i` in the original array:

$$\text{presum}[i] = \sum_{k=0}^{i} \text{arr}[k]$$

## Examples

### Example 1
- **Input:** `presum = [5, 7, 10, 11, 18]`
- **Output:** `[5, 2, 3, 1, 7]`
- **Validation:**
  - `arr[0] = 5`
  - `arr[1] = 7 - 5 = 2`
  - `arr[2] = 10 - 7 = 3`
  - `arr[3] = 11 - 10 = 1`
  - `arr[4] = 18 - 11 = 7`

### Example 2
- **Input:** `presum = [45, 57, 63, 78, 89, 97]`
- **Output:** `[45, 12, 6, 15, 11, 8]`

## Constraints

- $1 \le \text{len}(\text{presum}) \le 10^5$
- $-10^9 \le \text{presum}[i] \le 10^9$

## Python Solution

```python
from typing import List


class Solution:
    def decodeArray(self, presum: list[int]) -> list[int]:
        if not presum:
            return []
        return [presum[0]] + [presum[i] - presum[i - 1] for i in range(1, len(presum))]
