# Longest Common Substring

## Problem Overview

- **Platform:** GeeksforGeeks
- **Problem:** Longest Common Substring
- **Difficulty:** Medium
- **Topic:** Dynamic Programming, Strings
- **Company Tags:** Morgan Stanley, Amazon, Microsoft
- **Language:** Python 3

**Problem Link:** [Longest Common Substring - GeeksforGeeks](https://www.geeksforgeeks.org/problems/longest-common-substring1452/1)

## Problem Statement

Given two strings `s1` and `s2`, find the length of the longest substring that appears in both strings.

A substring is a contiguous sequence of characters within a string.

The objective is to determine the maximum length of a common contiguous sequence of characters.

## Examples

### Example 1

**Input:**
```python
s1 = "ABCDGH"
s2 = "ACDGHR"
```

**Output:**
```text
4
```

**Explanation:**

The longest common substring is `"CDGH"`.

Its length is `4`.

### Example 2

**Input:**
```python
s1 = "abc"
s2 = "acb"
```

**Output:**
```text
1
```

**Explanation:**

The longest common substrings are `"a"`, `"b"`, and `"c"`.

Each has a length of `1`.

### Example 3

**Input:**
```python
s1 = "YZ"
s2 = "yz"
```

**Output:**
```text
0
```

**Explanation:**

String comparison is case-sensitive. Therefore, there is no common substring.

## Approach 1: Dynamic Programming (Space Optimized)

We use Dynamic Programming to find matching characters between the two strings.

### DP Concept

Let:

`dp[u]` represent the length of the longest common substring ending at the current character of `s1` and position `u` of `s2`.

If the characters match:

```python
dp[u] = dp[u - 1] + 1
```

If the characters do not match:

```python
dp[u] = 0
```

We maintain a variable `res` to store the maximum substring length.

### Algorithm

1. Get the lengths of both strings.
2. Use the shorter string as the DP array dimension to optimize space.
3. Initialize a DP array with zeros.
4. Traverse the first string character by character.
5. Traverse the second string from right to left.
6. If both characters match, extend the previous matching substring.
7. Otherwise, reset the current DP value to zero.
8. Update the maximum length.
9. Return the maximum length.

**Important:** Traverse the DP array backwards to prevent previously updated values from affecting the current iteration.

## Python 3 Solution

**File:** `Python Code.py`

```python
class Solution:
    def longestCommonSubstr(self, s1, s2):
        if len(s1) < len(s2):
            s1, s2 = s2, s1

        p, q = len(s1), len(s2)

       
        res = 0
        dp = [0] * (q + 1)

        for t in range(1, p + 1):
            for u in range(q, 0, -1):
                if s1[t - 1] == s2[u - 1]:
                    dp[u] = dp[u - 1] + 1
                    ans = max(ans, dp[u])
                else:
                    dp[u] = 0

        return res
```

## Dry Run

Consider:

```python
s1 = "ABCDGH"
s2 = "ACDGHR"
```

The matching characters are:

| Character | Matching substring | Length |
|---|---|---:|
| A | A | 1 |
| C | CD | 2 |
| D | CD | 2 |
| G | CDG | 3 |
| H | CDGH | 4 |

The longest common substring is:

```text
CDGH
```

Therefore:

```text
Output = 4
```

## Complexity Analysis

Let:
- `m` = length of string `s1`
- `n` = length of string `s2`

| Complexity | Value | Explanation |
|---|---|---|
| Time Complexity | O(p × q) | Both strings are traversed |
| Auxiliary Space | O(min(p, q)) | One optimized DP array |

**Overall Time Complexity:** O(m × n)

**Overall Auxiliary Space:** O(min(m, n))

## Important Concepts Learned

1. Dynamic Programming
2. String Matching
3. Longest Common Substring
4. Space Optimization
5. Nested Loop Traversal
6. Maximum Value Tracking

## Substring vs Subsequence

These two concepts are different and frequently asked in coding interviews.

| Substring | Subsequence |
|---|---|
| Characters must be consecutive. | Characters need not be consecutive. |
| Uses contiguous matching. | Maintains relative character order. |
| Mismatch resets the DP value to zero. | Mismatch can use previous DP states. |

## Expected Constraints

- 1 ≤ length of `s1` ≤ 1000
- 1 ≤ length of `s2` ≤ 1000
- Both strings contain uppercase and lowercase English letters.
- Character comparison is case-sensitive.

## Source Code

[View Problem on GeeksforGeeks](https://www.geeksforgeeks.org/problems/longest-common-substring1452/1)

## Author

**Shreshth Vardhan Godaria**

- GitHub: [SVGuser](https://github.com/SVGuser)
- Repository: [GeeksforGeeks Python Codes](https://github.com/SVGuser/GeeksforGeeks-Python-Codes)

---

*Part of the GeeksforGeeks Python Codes collection.*

**Happy Coding!**
