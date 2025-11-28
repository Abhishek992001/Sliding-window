# Longest Substring Without Repeating Characters

## Problem Description

**Difficulty**: Medium  
**Platform**: LeetCode  
**Problem Link**: https://leetcode.com/problems/longest-substring-without-repeating-characters/

Given a string `s`, find the length of the **longest substring** without repeating characters.

### Example 1:
```
Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with length 3.
```

### Example 2:
```
Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with length 1.
```

### Example 3:
```
Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with length 3. Note "pwke" is a subsequence not a substring.
```

## Approach

**Variable-size sliding window with hash set** - the classic sliding window problem!

### Algorithm:
1. Use two pointers (left, right) and a set to track characters in current window
2. Expand window by moving right pointer
3. If character already exists, shrink from left until duplicate removed
4. Track maximum window size

### Visual Example:
```
s = "abcabcbb"

Window "a": no duplicate, length = 1
Window "ab": no duplicate, length = 2
Window "abc": no duplicate, length = 3
Window "abca": duplicate 'a'! Remove from left → "bca"
Window "bcab": duplicate 'b'! Remove from left → "cab"
Window "cabc": duplicate 'c'! Remove from left → "abc"
...

Max length = 3
```

## Complexity Analysis

- **Time Complexity**: O(n)
  - Each character visited at most twice
  
- **Space Complexity**: O(min(n, m))
  - Where m is the charset size
  - Set stores unique characters

## Key Takeaways

1. Variable window expands with right pointer
2. Hash set enables O(1) duplicate detection
3. Shrink window when constraint violated (duplicate found)
4. Track maximum valid window size
