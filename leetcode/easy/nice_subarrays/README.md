# Count Number of Nice Subarrays

## Problem Description

**Difficulty**: Easy  
**Platform**: LeetCode

Given array of integers nums and integer k, return number of nice subarrays. A nice subarray is one with exactly k odd numbers.

### Example:
```
Input: nums = [1,1,2,1,1], k = 3
Output: 2
Explanation: Nice subarrays are [1,1,2,1] and [1,2,1,1].
```

## Approach
Variable sliding window with odd number counting.

## Complexity
- Time: O(n)
- Space: O(1)
