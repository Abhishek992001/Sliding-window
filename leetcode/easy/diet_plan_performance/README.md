# Diet Plan Performance

## Problem Description

**Difficulty**: Easy  
**Platform**: LeetCode

Dietitian analyzing diet plan. Given calories array, k (number of days), lower and upper thresholds. For every consecutive k days, if total < lower*k: -1 point, if > upper*k: +1 point. Return total points.

### Example:
```
Input: calories = [1,2,3,4,5], k = 1, lower = 3, upper = 3
Output: 0
```

## Approach
Fixed sliding window of k days, calculate sum and compare with thresholds.

## Complexity
- Time: O(n)
- Space: O(1)
