"""
LeetCode - Maximum Average Subarray I
Difficulty: Easy
Topic: Sliding Window (Fixed Size)

Problem: Find the contiguous subarray of length k with the maximum average.
"""

def findMaxAverage(nums, k):
    """
    Find the maximum average of a contiguous subarray of length k.
    
    Args:
        nums: List of integers
        k: Length of the subarray
        
    Returns:
        float: Maximum average value
        
    Time Complexity: O(n) where n is the length of nums
    Space Complexity: O(1)
    """
    # Calculate the sum of the first window
    window_sum = sum(nums[:k])
    max_sum = window_sum
    
    # Slide the window from index k to end
    for i in range(k, len(nums)):
        # Remove the leftmost element of previous window and add new element
        window_sum = window_sum - nums[i - k] + nums[i]
        
        # Update max_sum if current window has larger sum
        max_sum = max(max_sum, window_sum)
    
    # Return the maximum average
    return max_sum / k


def findMaxAverage_verbose(nums, k):
    """
    Alternative implementation with more explicit variable names for learning.
    
    This shows the sliding window concept more clearly.
    """
    # Edge case: if k equals array length, return average of entire array
    if k == len(nums):
        return sum(nums) / k
    
    # Step 1: Calculate sum of first window
    current_sum = 0
    for i in range(k):
        current_sum += nums[i]
    
    max_sum = current_sum
    
    # Step 2: Slide the window
    left = 0
    right = k
    
    while right < len(nums):
        # Remove leftmost element from window
        current_sum -= nums[left]
        
        # Add new rightmost element to window
        current_sum += nums[right]
        
        # Update maximum
        max_sum = max(max_sum, current_sum)
        
        # Move window forward
        left += 1
        right += 1
    
    return max_sum / k


# Example usage
if __name__ == "__main__":
    # Test case 1
    nums1 = [1, 12, -5, -6, 50, 3]
    k1 = 4
    print(f"Input: nums = {nums1}, k = {k1}")
    print(f"Output: {findMaxAverage(nums1, k1)}")
    print(f"Expected: 12.75")
    print()
    
    # Test case 2
    nums2 = [5]
    k2 = 1
    print(f"Input: nums = {nums2}, k = {k2}")
    print(f"Output: {findMaxAverage(nums2, k2)}")
    print(f"Expected: 5.0")
    print()
    
    # Test case 3
    nums3 = [0, 4, 0, 3, 2]
    k3 = 1
    print(f"Input: nums = {nums3}, k = {k3}")
    print(f"Output: {findMaxAverage(nums3, k3)}")
    print(f"Expected: 4.0")
