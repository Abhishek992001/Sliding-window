# Substrings of Size Three with Distinct Characters

## Problem Description

**Difficulty**: Easy  
**Platform**: LeetCode

Given string `s`, return count of substrings of length 3 with distinct characters.

### Example:
```
Input: s = "xyzzaz"
Output: 1
Explanation: "xyz" has 3 distinct characters.
```

## Approach
Fixed sliding window of size 3, check if all characters are distinct.

## Complexity
- Time: O(n)
- Space: O(1)
