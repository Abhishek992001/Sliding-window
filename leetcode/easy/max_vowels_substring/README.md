# Maximum Number of Vowels in a Substring of Given Length

## Problem Description

**Difficulty**: Easy  
**Platform**: LeetCode  
**Problem Link**: https://leetcode.com/problems/maximum-number-of-vowels-in-substring-of-given-length/

Given a string `s` and an integer `k`, return the maximum number of vowel letters in any substring of `s` with length `k`.

Vowel letters in English are `'a'`, `'e'`, `'i'`, `'o'`, and `'u'`.

### Example 1:
```
Input: s = "abciiidef", k = 3
Output: 3
Explanation: The substring "iii" contains 3 vowel letters.
```

### Example 2:
```
Input: s = "aeiou", k = 2
Output: 2
Explanation: Any substring of length 2 contains 2 vowels.
```

### Example 3:
```
Input: s = "leetcode", k = 3
Output: 2
Explanation: "lee", "eet" and "ode" contain 2 vowels.
```

### Constraints:
- `1 <= s.length <= 10^5`
- `s` consists of lowercase English letters
- `1 <= k <= s.length`

## Approach

Classic **fixed-size sliding window** with character counting.

### Algorithm:
1. Count vowels in first window of size k
2. Slide window: remove leftmost, add rightmost
3. Update count and track maximum

### Visual Example:
```
s = "abciiidef", k = 3

Window "abc": vowels = 1 (a)
Window "bci": vowels = 1 (i)
Window "cii": vowels = 2 (i, i)
Window "iii": vowels = 3 (i, i, i) ← Maximum!
Window "iid": vowels = 2 (i, i)
Window "ide": vowels = 2 (i, e)
Window "def": vowels = 1 (e)

Answer: 3
```

## Complexity Analysis

- **Time Complexity**: O(n) where n = len(s)
- **Space Complexity**: O(1)
