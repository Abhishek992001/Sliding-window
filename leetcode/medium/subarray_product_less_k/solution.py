"""LeetCode - Subarray Product Less Than K"""

def numSubarrayProductLessThanK(nums, k):
    """Count subarrays with product < k."""
    if k <= 1:
        return 0
    
    product = 1
    left = 0
    count = 0
    
    for right in range(len(nums)):
        product *= nums[right]
        
        while product >= k:
            product //= nums[left]
            left += 1
        
        count += right - left + 1
    
    return count

if __name__ == "__main__":
    print(numSubarrayProductLessThanK([10,5,2,6], 100))  # 8
    print(numSubarrayProductLessThanK([1,2,3], 0))  # 0
