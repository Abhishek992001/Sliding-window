# Longest Nice Substring

## Problem Description

**Difficulty**: Easy  
**Platform**: LeetCode

A string is nice if, for every letter of alphabet that appears, both uppercase and lowercase appear. Return longest nice substring. If multiple, return earliest one.

### Example:
```
Input: s = "YazaAay"
Output: "aAa"
```

## Approach

Brute force checking all substrings with sliding window optimization.

## Complexity
- Time: O(n²)
- Space: O(1)
