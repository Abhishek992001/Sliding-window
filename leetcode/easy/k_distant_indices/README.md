# Find All K-Distant Indices

## Problem Description

**Difficulty**: Easy  
**Platform**: LeetCode

Given 0-indexed array nums, integer key, and integer k. A k-distant index is an index i where there exists at least one index j such that |i - j| <= k and nums[j] == key. Return list of all k-distant indices sorted in increasing order.

### Example:
```
Input: nums = [3,4,9,1,3,9,5], key = 9, k = 1
Output: [1,2,3,4,5,6]
```

## Approach
For each occurrence of key, mark indices within k distance.

## Complexity
- Time: O(n*k)
- Space: O(n)
