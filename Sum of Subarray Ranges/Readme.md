# Sum of Subarray Ranges (`subarrayRanges`) 
This Python solution solves the [Sum of Subarray Ranges](https://www.geeksforgeeks.org/problems/sum-of-subarray-ranges--102202/1) problem. The range of a subarray is defined as the difference between its largest and smallest elements. This function efficiently computes the sum of ranges across all contiguous subarrays in linear time using a **Monotonic Stack**. —

 ## Code Breakdown 

### 1. Core Formula 
((subarray)-(subarray))=(subarray)-(subarray)
 Instead of generating all subarrays, the code calculates how many times each element acts as a **maximum** and how many times it acts as a **minimum**, then subtracts the two totals. 

### 2. Helper Function (`sum_last`)
 ```python def sum_last(is_max: bool) -> int: ``` Uses a single reusable monotonic stack function to compute: * Total sum of subarray maximums when `is_max=True` (using a monotonically decreasing stack). * Total sum of subarray minimums when `is_max=False` (using a monotonically increasing stack). 

### 3. Loop & Sentinel Trigger

 ```python for i in range(n + 1): while stack and ( i == n or (arr[stack[-1]] < arr[i] if is_max else arr[stack[-1]] > arr[i]) ): ``` 

Iterates through the array indices up to `n`. The extra iteration `i == n` acts as a sentinel value to force-pop and process any remaining indices left in the stack at the end. 

### 4. Contribution Calculation
 ```python mid = stack.pop() left = stack[-1] if stack else -1 right = i cnt = (mid - left) * (right - mid) all_range += arr[mid] * cnt ``` 

When an element at index `mid` is popped: * **`left`**: The previous index in the stack (representing the nearest smaller/greater element on the left, or `-1` if none exists). * **`right`**: The current index `i` (representing the nearest smaller/greater element on the right). * **`cnt`**: The total number of subarrays where `arr[mid]` is the extreme (maximum or minimum), calculated as `(mid - left) * (right - mid)`. * **`all_range`**: Adds `arr[mid] * cnt` to the running total. 

### 5. Return the Difference

 ```python return sum_last(is_max=True) - sum_last(is_max=False) ``` 


Returns the total sum of subarray maximums minus the total sum of subarray minimums. --- 

## Complexity 
* **Time Complexity**: O(n) — Each element is pushed onto and popped from the stack at most once in each call. 


* **Space Complexity**: O(n) — The stack stores at most n indices.
