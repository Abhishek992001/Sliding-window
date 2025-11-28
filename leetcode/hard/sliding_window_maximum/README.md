# Sliding Window Maximum
**Difficulty**: Hard | **Platform**: LeetCode

Given array and integer k, return max of each sliding window of size k.

## Example:
```
Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
Output: [3,3,5,5,6,7]
```

## Approach
Use deque to maintain decreasing order of elements in current window.

## Complexity: O(n) time, O(k) space
