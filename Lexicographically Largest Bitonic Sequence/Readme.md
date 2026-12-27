# Bitonic Array Generator (`bitonicArray`)

This Python function constructs a **bitonic array** of length `n` using integers strictly within the range `[l, r]`. A bitonic array strictly increases up to a peak element and then strictly decreases.

If it is impossible to form such an array under the given constraints, it returns `[-1]`.

---

## Code Breakdown

### 1. Calculate Maximum Distinct Elements
```python
distinct_max = r - l + 1
```
Determines the total number of unique integers available in the inclusive range [l, r].

### 2. Validate Constraints

```python if n < 3 or n > 2 * distinct_max - 1:
return [-1]
```
Checks if a valid bitonic array can be built:

n < 3: A bitonic array needs at least 3 elements (at least 1 increasing, 1 peak, and 1 decreasing).
n > 2 * distinct_max - 1: Each unique integer can appear at most twice (once on the increasing slope, once on the decreasing slope), except for the peak element r, which appears only once.

### 3. Determine Slope Lengths

```python
dec_len = min(distinct_max, n - 1)
inc_len = n - dec_len

```
Splits the total length n into two parts:

dec_len: The length of the strictly decreasing part (including the peak r). It is maximized up to the number of available distinct numbers, while leaving at least 1 element for the increasing part (n - 1).
inc_len: The remaining number of elements needed for the strictly increasing part (excluding the peak).

### 4. Construct Both Parts

```python 
part_inc = list(range(r - inc_len, r))
part_dec = list(range(r, r - dec_len, -1))

```
part_inc: Generates inc_len consecutive integers strictly increasing up to r - 1.
part_dec: Generates dec_len consecutive integers starting at the peak r and strictly decreasing downwards.

### 5. Return the Result
```python
return part_inc + part_dec

```
### Complexity
Time Complexity: $O(n)$ — Generates and concatenates a total of n elements.
Space Complexity: $O(n)$ — Stores the resulting array of length n.
