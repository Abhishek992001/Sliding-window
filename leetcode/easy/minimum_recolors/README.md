# Minimum Recolors to Get K Consecutive Black Blocks

## Problem Description

**Difficulty**: Easy  
**Platform**: LeetCode

You are given 0-indexed string blocks of length n, where blocks[i] is either 'W' or 'B', representing white or black. Return minimum recolors to get at least one k consecutive black blocks.

### Example:
```
Input: blocks = "WBBWWBBWBW", k = 7
Output: 3
Explanation: Recolor "WBBWWBBWBW" -> "WBBBBBBBW": 3 white blocks to black.
```

## Approach
Fixed sliding window counting white blocks.

## Complexity
- Time: O(n)
- Space: O(1)
