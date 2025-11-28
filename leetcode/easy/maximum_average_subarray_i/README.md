# Maximum Average Subarray I

## Problem Description

**Difficulty**: Easy  
**Platform**: LeetCode  
**Problem Link**: https://leetcode.com/problems/maximum-average-subarray-i/

You are given an integer array `nums` consisting of `n` elements, and an integer `k`.

Find a contiguous subarray whose length is equal to `k` that has the maximum average value and return this value.

### Example 1:
```
Input: nums = [1,12,-5,-6,50,3], k = 4
Output: 12.75000
Explanation: Maximum average is (12 - 5 - 6 + 50) / 4 = 51 / 4 = 12.75
```

### Example 2:
```
Input: nums = [5], k = 1
Output: 5.00000
```

### Constraints:
- `n == nums.length`
- `1 <= k <= n <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

## Approach

This is a classic **fixed-size sliding window** problem.

### Algorithm:
1. **Initialize the first window**: Calculate the sum of the first `k` elements
2. **Slide the window**: For each subsequent position:
   - Remove the leftmost element of the previous window
   - Add the new rightmost element
   - Update the maximum sum if current sum is larger
3. **Calculate average**: Divide the maximum sum by `k`

### Why Sliding Window?

**Brute Force Approach**: O(n*k)
- For each starting position, calculate sum of k elements
- Very inefficient for large inputs

**Sliding Window Approach**: O(n)
- Calculate the first window sum: O(k)
- Slide and update: O(n-k)
- Total: O(k + n - k) = O(n)

### Visual Example:
```
nums = [1, 12, -5, -6, 50, 3], k = 4

Window 1: [1, 12, -5, -6] → sum = 2
Window 2: [12, -5, -6, 50] → sum = 51 (remove 1, add 50)
Window 3: [-5, -6, 50, 3] → sum = 42 (remove 12, add 3)

Maximum sum = 51, Average = 51 / 4 = 12.75
```

## Complexity Analysis

- **Time Complexity**: O(n) where n is the length of nums
  - We process each element exactly twice (once when adding, once when removing)
  
- **Space Complexity**: O(1)
  - Only using a constant amount of extra space for variables

## Key Takeaways

1. Fixed-size sliding window is perfect for "subarray of length k" problems
2. The key optimization is reusing the previous window's sum
3. Only need to track one value (sum) as the window slides
