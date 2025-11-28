"""
LeetCode - Max Consecutive Ones III
Difficulty: Easy
Topic: Variable Sliding Window

Problem: Find max consecutive 1's after flipping at most k zeros.
"""

def longestOnes(nums, k):
    """
    Find maximum consecutive 1's with at most k flips.
    
    Args:
        nums: Binary array (0s and 1s)
        k: Maximum number of flips allowed
        
    Returns:
        int: Maximum length of consecutive 1's
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    left = 0
    zero_count = 0
    max_length = 0
    
    for right in range(len(nums)):
        # Expand window: count zeros
        if nums[right] == 0:
            zero_count += 1
        
        # Shrink window if we have too many zeros
        while zero_count > k:
            if nums[left] == 0:
                zero_count -= 1
            left += 1
        
        # Update maximum window size
        max_length = max(max_length, right - left + 1)
    
    return max_length


def longestOnes_alternative(nums, k):
    """
    Alternative: Instead of while loop, use if statement.
    This works because we only care about max length.
    """
    left = 0
    zero_count = 0
    
    for right in range(len(nums)):
        if nums[right] == 0:
            zero_count += 1
        
        # If too many zeros, move left (not while, just if)
        # This maintains the max window size
        if zero_count > k:
            if nums[left] == 0:
                zero_count -= 1
            left += 1
    
    # Window size at the end is the maximum
    return len(nums) - left


# Example usage
if __name__ == "__main__":
    # Test case 1
    nums1 = [1,1,1,0,0,0,1,1,1,1,0]
    k1 = 2
    print(f"Input: nums = {nums1}, k = {k1}")
    print(f"Output: {longestOnes(nums1, k1)}")
    print(f"Expected: 6")
    print()
    
    # Test case 2
    nums2 = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1]
    k2 = 3
    print(f"Input: nums = {nums2}, k = {k2}")
    print(f"Output: {longestOnes(nums2, k2)}")
    print(f"Expected: 10")
