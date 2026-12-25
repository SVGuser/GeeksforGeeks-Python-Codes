# Solving the Nth Term of Product Sequence Using `deque` in Python

This guide solves the GeeksforGeeks problem **[Nth Term of Product Sequence](https://www.geeksforgeeks.org/problems/nth-term-in-product-of-previous-k-terms-series/1)** in **$O(n)$ time** and **$O(k)$ space** using `collections.deque`.

---

## Problem Statement & Recurrence

Given an integer $n$ and an array `arr` of length $k$ representing the first $k$ terms of a 0-indexed sequence:

* $F[i] = \text{arr}[i]$ for $0 \le i < k$
* $F[i] = \left(\prod_{j=i-k}^{i-1} F[j]\right) \bmod (10^9 + 7)$ for $i \ge k$

Return $F[n] \bmod (10^9 + 7)$.

---

## Why a Naive Sliding Window Fails

A naive approach multiplies in the newest element and divides out the oldest evicted element from the front of the `deque`. Under modulo $10^9 + 7$, **division fails** whenever:

1. A term is $0$ (or a multiple of $10^9 + 7$), making division by zero impossible.
2. You would otherwise need modular inverses, which do not exist for $0$.

**Solution:** Use a **two-part sliding window** inside `dq`:

* Maintain **suffix products** for the remaining `old` elements from the previous block.
* Maintain a running product `pre` for the newly appended elements.
* Whenever `old == 0`, rebuild the suffix products across the current window in-place. Because this rebuild happens once every $k$ steps and takes $O(k)$ time, the amortized cost per step is **$O(1)$**.

---

## Python Implementation

```python
from collections import deque

MOD = 10**9 + 7


def findNthTerm(n: int, arr: list[int]) -> int:
    k = len(arr)
    if n < k:
        return arr[n] % MOD

    dq = deque(x % MOD for x in arr)
    old = 0
    pre = 1

    # Generate F[k], F[k+1], ..., F[n]
    for _ in range(k, n + 1):
        if old == 0:
            # Convert the current window in-place into suffix products
            suffix = 1
            for i in range(k - 1, -1, -1):
                suffix = (suffix * dq[i]) % MOD
                dq[i] = suffix
            old = k
            pre = 1

        term = (dq[0] * pre) % MOD
        dq.popleft()
        old -= 1
        dq.append(term)
        pre = (pre * term) % MOD

    return dq[-1]


# Example usage
if __name__ == "__main__":
    print(nth_term_product_seq(5, [1, 2]))      # Output: 32
    print(nth_term_product_seq(5, [1, 2, 3]))   # Output: 648
    print(nth_term_product_seq(7, [2, 3]))      # Output: 408146688
```

---

## Line-by-Line Explanation

 1. **`from collections import deque`**

    * Imports `deque`, allowing $O(1)$ `popleft()` and `append()` operations as the window slides forward.

 2. **`MOD = 10**9 + 7`**

    * Defines the prime modulus required by the problem to prevent integer overflow and satisfy output constraints.

 3. **`k = len(arr)`** & **`if n < k: return arr[n] % MOD`**

    * Handles the base case directly: if the requested 0-based index $n$ is already within the initial array, return it modulo $10^9 + 7$.

 4. **`dq = deque(x % MOD for x in arr)`**

    * Initializes the deque with the first $k$ terms, each reduced modulo `MOD`.

 5. **`old = 0`** & **`pre = 1`**

    * `old` tracks how many elements at the front of `dq` currently store precomputed suffix products. Starting at `0` triggers an initial suffix build on the first loop iteration.
    * `pre` tracks the product of newly appended terms added since the last rebuild.

 6. **`for _ in range(k, n + 1):`**

    * Computes each term from $F[k]$ up to $F[n]$ inclusive.

 7. **`if old == 0:` ...**

    * Converts the current $k$ elements in `dq` into suffix products from right to left (`k - 1` down to `0`).
    * After this loop, `dq[0]` holds the product of the entire window, `dq[1]` holds the product of the last $k-1$ elements, and so on.
    * Resets `old = k` and `pre = 1`.

 8. **`term = (dq[0] * pre) % MOD`**

    * Computes the next term $F[i]$ by multiplying the suffix product of the remaining old elements (`dq[0]`) with the product of the newly appended elements (`pre`).

 9. **`dq.popleft()`**, **`old -= 1`**, **`dq.append(term)`**, **`pre = (pre * term) % MOD`**

    * Slides the window forward by removing the oldest suffix entry, decrementing `old`, appending the newly calculated `term`, and updating `pre`.

10. **`return dq[-1]`**

    * After the loop finishes, the rightmost element of `dq` is $F[n]$.

---

| Step ($i$) | Action | `dq` (before step) | `old` | `pre` | `term` ($F[i]$) | `dq` (after step) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Init** | Load `arr` | `[1, 2, 3]` | `0` | `1` | — | `[1, 2, 3]` |
| **3** | Rebuild suffixes $\to$ `[6, 6, 3]`, compute | `[6, 6, 3]` | `3` | `1` | $6 \times 1 = 6$ | `[6, 3, 6]` |
| **4** | Use front suffix (`6`) $\times$ `pre` (`6`) | `[6, 3, 6]` | `2` | `6` | $6 \times 6 = 36$ | `[3, 6, 36]` |
| **5** | Use front suffix (`3`) $\times$ `pre` (`216`) | `[3, 6, 36]` | `1` | `216` | $3 \times 216 = 648$ | `[6, 36, 648]` |

**Output:** `648`

---

## Complexity Analysis

* **Time Complexity:** $O(n)$ amortized — The loop runs $n - k + 1$ times. The suffix-product rebuild takes $O(k)$ time, but it only runs once every $k$ iterations, giving $O(1)$ amortized work per iteration.
* **Space Complexity:** $O(k)$ — The `deque` stores at most $k$ elements at any time.