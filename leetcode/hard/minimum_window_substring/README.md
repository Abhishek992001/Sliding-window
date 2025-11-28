# Minimum Window Substring
**Difficulty**: Hard | **Platform**: LeetCode | **Link**: https://leetcode.com/problems/minimum-window-substring/

Given strings s and t, return minimum window substring of s containing all characters of t. If no such substring, return "".

## Example:
```
Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
```

## Approach
Variable sliding window with character frequency tracking. Expand to find valid window, shrink to minimize.

## Complexity
- Time: O(|s| + |t|)
- Space: O(|s| + |t|)

## Key Insight
Use two hashmaps: one for target frequencies, one for window frequencies. Track "formed" characters that meet requirement.
