# Max Consecutive Ones III

## Problem Description

**Difficulty**: Easy  
**Platform**: LeetCode  
**Problem Link**: https://leetcode.com/problems/max-consecutive-ones-iii/

Given a binary array `nums` and an integer `k`, return the maximum number of consecutive `1`'s in the array if you can flip at most `k` `0`'s.

### Example 1:
```
Input: nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
Output: 6
Explanation: [1,1,1,0,0,1,1,1,1,1,1]
Flipped the 5th and 11th zeros to get longest sequence of 1's.
```

### Example 2:
```
Input: nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3
Output: 10
Explanation: [0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1]
```

### Constraints:
- `1 <= nums.length <= 10^5`
- `nums[i]` is either `0` or `1`
- `0 <= k <= nums.length`

## Approach

This is a **variable-size sliding window** problem where we track the number of zeros in our window.

### Algorithm:
1. Use two pointers (left and right) to define window
2. Expand window by moving right pointer
3. Count zeros in the current window
4. When zeros exceed k, shrink window from left
5. Track maximum window size

### Key Insight:
We can flip at most k zeros, so we maintain a window with at most k zeros.

### Visual Example:
```
nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2

Window expands:
[1,1,1,0,0] → 2 zeros, valid, length = 5
[1,1,1,0,0,0] → 3 zeros, INVALID! Shrink from left
  [1,1,0,0,0] → still 3 zeros
    [1,0,0,0] → still 3 zeros
      [0,0,0] → still 3 zeros
        [0,0,1] → 2 zeros, valid
Continue expanding...
        [0,0,1,1,1,1] → 2 zeros, length = 6 (maximum!)
```

## Complexity Analysis

- **Time Complexity**: O(n)
  - Each element is visited at most twice (once by right, once by left)
  
- **Space Complexity**: O(1)
  - Only using constant extra space

## Key Takeaways

1. Variable window size grows and shrinks based on constraint
2. Track constraint violations (zeros > k) to shrink window
3. Maximum window size is the answer
