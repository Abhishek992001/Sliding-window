# Subarrays with K Different Integers
**Difficulty**: Hard | **Platform**: LeetCode

Count subarrays with exactly K distinct integers.

## Approach
Use "at most K" trick: exactly K = atMost(K) - atMost(K-1)

## Complexity: O(n) time, O(K) space
