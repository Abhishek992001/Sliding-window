# Contains Duplicate II

## Problem Description

**Difficulty**: Easy  
**Platform**: LeetCode  
**Problem Link**: https://leetcode.com/problems/contains-duplicate-ii/

Given an integer array `nums` and an integer `k`, return `true` if there are two distinct indices `i` and `j` in the array such that `nums[i] == nums[j]` and `abs(i - j) <= k`.

### Example 1:
```
Input: nums = [1,2,3,1], k = 3
Output: true
```

### Example 2:
```
Input: nums = [1,0,1,1], k = 1
Output: true
```

### Example 3:
```
Input: nums = [1,2,3,1,2,3], k = 2
Output: false
```

### Constraints:
- `1 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`
- `0 <= k <= 10^5`

## Approach

This problem uses a **variable-size sliding window with a hash set** to track elements within distance k.

### Algorithm:
1. Use a **set** to store elements in the current window
2. For each element:
   - Check if it exists in the set (duplicate found)
   - Add current element to set
   - If window size exceeds k, remove the oldest element
3. Return false if no duplicates found

### Key Insight:
We only care about elements within `k` distance, so we maintain a sliding window of maximum size k+1.

### Visual Example:
```
nums = [1,2,3,1], k = 3

i=0: window={1}, no duplicate
i=1: window={1,2}, no duplicate  
i=2: window={1,2,3}, no duplicate
i=3: window={1,2,3,1} → found duplicate 1! return True
```

## Complexity Analysis

- **Time Complexity**: O(n) where n is the length of nums
  - Single pass through array
  - Set operations (add, remove, contains) are O(1)
  
- **Space Complexity**: O(min(n, k))
  - Set stores at most k+1 elements

## Key Takeaways

1. Use hash set for O(1) duplicate checking
2. Maintain sliding window of size k
3. Remove oldest element when window exceeds size k
