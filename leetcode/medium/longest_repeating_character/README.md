# Longest Repeating Character Replacement

## Problem Description

**Difficulty**: Medium  
**Platform**: LeetCode

Given string s and integer k, return length of longest substring with same letter after changing at most k characters.

### Example:
```
Input: s = "ABAB", k = 2
Output: 4
Explanation: Replace two 'A's with 'B's → "BBBB"
```

## Approach
Variable sliding window tracking max frequency character.

## Complexity
- Time: O(n)
- Space: O(1)
