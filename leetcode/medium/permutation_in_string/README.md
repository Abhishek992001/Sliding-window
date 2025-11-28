# Permutation in String

## Problem Description

**Difficulty**: Medium  
**Platform**: LeetCode

Given two strings s1 and s2, return true if s2 contains a permutation of s1.

### Example:
```
Input: s1 = "ab", s2 = "eidbaooo"
Output: true
Explanation: s2 contains one permutation of s1 ("ba").
```

## Approach

Fixed sliding window with character frequency counting. Window size = len(s1).

## Complexity
- Time: O(n)
- Space: O(1) - fixed alphabet size
