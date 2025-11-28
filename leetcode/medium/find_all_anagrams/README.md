# Find All Anagrams in a String

## Problem Description

**Difficulty**: Medium  
**Platform**: LeetCode

Given strings s and p, return array of all start indices of p's anagrams in s.

### Example:
```
Input: s = "cbaebabacd", p = "abc"
Output: [0,6]
Explanation: Substring "cba" at 0, "bac" at 6.
```

## Approach
Fixed sliding window with character frequency matching.

## Complexity
- Time: O(n)
- Space: O(1)
