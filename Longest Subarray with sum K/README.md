# Longest Subarray with Sum K

## Problem Statement

Given an array `arr` of size `n` and an integer `k`, find the length of the longest subarray whose sum is equal to `k`.

### Example

**Input**

```text
arr = [10, 5, 2, 7, 1, 9]
k = 15
```

**Output**

```text
4
```

**Explanation**

The longest subarray with sum `15` is:

```text
[5, 2, 7, 1]
```

Length = `4`

---

# Intuition

A brute force solution would generate every possible subarray and calculate its sum.

For an array of size `n`, there are roughly:

```text
O(n²)
```

possible subarrays.

Checking the sum of each subarray would make the solution too slow for large inputs.

Instead, we can use a **Prefix Sum + HashMap** approach to solve the problem in linear time.

---

# Key Observation

Suppose at some index we have:

```text
Current Prefix Sum = pref_sum
```

We need a subarray whose sum equals `k`.

If there exists a previous prefix sum:

```text
previous_prefix = pref_sum - k
```

then:

```text
pref_sum - previous_prefix = k
```

This means the elements between those two positions form a subarray with sum `k`.

Therefore, instead of checking all subarrays, we only need to know whether a required prefix sum has appeared before.

---

# Prefix Sum Concept

For the array:

```text
[10, 5, 2, 7, 1, 9]
```

The prefix sums are:

```text
10
15
17
24
25
34
```

At index `4`:

```text
pref_sum = 25
```

To find a subarray with sum `15`, we look for:

```text
25 - 15 = 10
```

A prefix sum of `10` was seen earlier.

Therefore, the elements between those two positions form a valid subarray with sum `15`.

---

# Why Store Only the First Occurrence?

A prefix sum may appear multiple times.

For this problem, we are interested in the **longest** subarray.

To maximize the length:

```text
Length = Current Index - Previous Index
```

we want the previous index to be as small as possible.

Therefore, whenever a prefix sum appears for the first time, we store its index and never overwrite it.

Keeping the earliest occurrence guarantees the maximum possible subarray length.

---

# Algorithm

1. Initialize a hashmap to store:

   * Prefix Sum → First Occurrence Index

2. Traverse the array while maintaining a running prefix sum.

3. If the current prefix sum equals `k`, then the subarray from index `0` to the current index is valid.

4. Check whether:

   ```text
   prefix_sum - k
   ```

   exists in the hashmap.

5. If it exists:

   * A valid subarray ending at the current index has been found.
   * Update the maximum length.

6. Store the current prefix sum only if it has not been seen before.

7. Return the maximum length found.

---

# Dry Run

### Input

```text
arr = [10, 5, 2, 7, 1, 9]
k = 15
```

| Index | Element | Prefix Sum | Required Prefix (`pref_sum - k`) | Result     |
| ----- | ------- | ---------- | -------------------------------- | ---------- |
| 0     | 10      | 10         | -5                               | Not Found  |
| 1     | 5       | 15         | 0                                | Length = 2 |
| 2     | 2       | 17         | 2                                | Not Found  |
| 3     | 7       | 24         | 9                                | Not Found  |
| 4     | 1       | 25         | 10                               | Length = 4 |
| 5     | 9       | 34         | 19                               | Not Found  |

Final Answer:

```text
4
```

---

# Why Sliding Window Doesn't Work?

Sliding Window works only when all numbers are non-negative.

When negative numbers exist, expanding or shrinking the window does not guarantee predictable changes in the sum.

Example:

```text
[-2, 3, -1, 4]
```

Because negative numbers can increase or decrease the running sum unexpectedly, the sliding window technique fails.

Prefix Sum + HashMap works correctly for:

* Positive numbers
* Negative numbers
* Mixed arrays

---

# Complexity Analysis

### Time Complexity

Each element is processed exactly once.

```text
O(n)
```

### Space Complexity

In the worst case, every prefix sum is unique and stored in the hashmap.

```text
O(n)
```

---

# Pattern Recognition

This problem belongs to the **Prefix Sum + HashMap** pattern.

Common variations include:

| Problem                  | HashMap Stores            |
| ------------------------ | ------------------------- |
| Longest Subarray Sum = K | First Index of Prefix Sum |
| Count Subarrays Sum = K  | Frequency of Prefix Sum   |
| Check if Subarray Exists | Presence of Prefix Sum    |

Whenever you see:

```text
Longest subarray with sum K
Count subarrays with sum K
Subarray sum equals K
```

you should immediately consider:

```text
Prefix Sum + HashMap
```

---

# Interview Takeaway

The core idea is:

> If the current prefix sum is `P` and a previous prefix sum `P - K` exists, then the elements between those two positions form a subarray with sum `K`. By storing the first occurrence of each prefix sum, we maximize the length of the subarray and achieve an O(n) solution.
