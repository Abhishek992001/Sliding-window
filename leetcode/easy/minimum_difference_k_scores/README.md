# Minimum Difference Between Highest and Lowest of K Scores

## Problem Description

**Difficulty**: Easy  
**Platform**: LeetCode  
**Problem Link**: https://leetcode.com/problems/minimum-difference-between-highest-and-lowest-of-k-scores/

You are given a **0-indexed** integer array `nums`, where `nums[i]` represents the score of the `ith` student. You are also given an integer `k`.

Pick the scores of any `k` students from the array so that the **difference** between the **highest** and the **lowest** of the `k` scores is **minimized**.

Return the **minimum** possible difference.

### Example 1:
```
Input: nums = [90], k = 1
Output: 0
Explanation: There is one way to pick score(s) of one student: [90]. The difference is 90 - 90 = 0.
```

### Example 2:
```
Input: nums = [9,4,1,7], k = 2
Output: 2
Explanation: Pick scores [7,9]. The difference is 9 - 7 = 2.
```

### Constraints:
- `1 <= k <= nums.length <= 1000`
- `0 <= nums[i] <= 10^5`

## Approach

This is a **fixed-size sliding window** problem after sorting.

### Algorithm:
1. **Sort the array**: This ensures consecutive elements in window have minimum spread
2. **Use fixed window of size k**
3. **Calculate difference** between max and min in each window (last - first element)
4. **Track minimum difference**

### Key Insight:
After sorting, the minimum difference will always be between k consecutive elements. Why? Because any non-consecutive selection would have a larger spread.

### Visual Example:
```
nums = [9,4,1,7], k = 2

Step 1: Sort → [1,4,7,9]

Step 2: Try all windows of size 2:
Window [1,4]: diff = 4-1 = 3
Window [4,7]: diff = 7-4 = 3  
Window [7,9]: diff = 9-7 = 2 ← minimum!

Answer: 2
```

## Complexity Analysis

- **Time Complexity**: O(n log n)
  - Sorting: O(n log n)
  - Sliding window: O(n)
  - Total: O(n log n)
  
- **Space Complexity**: O(1) or O(n)
  - Depends on sorting algorithm (in-place or not)

## Key Takeaways

1. Sorting is often a prerequisite for sliding window optimization
2. After sorting, consecutive elements minimize the range
3. Fixed window of size k slides through sorted array
