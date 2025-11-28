# Defuse the Bomb

## Problem Description

**Difficulty**: Easy  
**Platform**: LeetCode

You have circular array `code` of length n and integer `k`.  
- If k > 0: replace ith number with sum of next k numbers  
- If k < 0: replace with sum of previous k numbers  
- If k = 0: replace with 0

### Example:
```
Input: code = [5,7,1,4], k = 3
Output: [12,10,16,13]
```

## Approach
Circular fixed sliding window.

## Complexity
- Time: O(n*k)
- Space: O(n)
