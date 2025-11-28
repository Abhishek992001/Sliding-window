"""
LeetCode - Minimum Difference Between Highest and Lowest of K Scores
Difficulty: Easy
Topic: Sliding Window with Sorting

Problem: Find minimum difference in any k scores after selecting k students.
"""

def minimumDifference(nums, k):
    """
    Find minimum difference between highest and lowest of k scores.
    
    Args:
        nums: List of student scores
        k: Number of students to select
        
    Returns:
        int: Minimum possible difference
        
    Time Complexity: O(n log n) due to sorting
    Space Complexity: O(1) if ignoring sort space
    """
    # Edge case: if k is 1, difference is always 0
    if k == 1:
        return 0
    
    # Sort the scores
    nums.sort()
    
    # Initialize minimum difference with first window
    min_diff = nums[k-1] - nums[0]
    
    # Slide the window of size k through sorted array
    for i in range(1, len(nums) - k + 1):
        # Difference is between last and first element of window
        current_diff = nums[i + k - 1] - nums[i]
        min_diff = min(min_diff, current_diff)
    
    return min_diff


def minimumDifference_verbose(nums, k):
    """
    More verbose version showing the sliding window concept clearly.
    """
    if k == 1:
        return 0
    
    # Sort to group similar scores together
    nums.sort()
    
    min_difference = float('inf')
    
    # Window slides from index 0 to len(nums) - k
    for left in range(len(nums) - k + 1):
        # Right boundary of window
        right = left + k - 1
        
        # Minimum in window is nums[left] (sorted)
        # Maximum in window is nums[right] (sorted)
        difference = nums[right] - nums[left]
        
        min_difference = min(min_difference, difference)
    
    return min_difference


# Example usage
if __name__ == "__main__":
    # Test case 1
    nums1 = [90]
    k1 = 1
    print(f"Input: nums = {nums1}, k = {k1}")
    print(f"Output: {minimumDifference(nums1, k1)}")
    print(f"Expected: 0")
    print()
    
    # Test case 2
    nums2 = [9, 4, 1, 7]
    k2 = 2
    print(f"Input: nums = {nums2}, k = {k2}")
    print(f"Output: {minimumDifference(nums2, k2)}")
    print(f"Expected: 2")
    print()
    
    # Test case 3
    nums3 = [41900, 69441, 94407, 37498, 20299, 10856, 36221, 2231, 54526, 79072, 84309, 76765, 92282, 13401, 44698, 17586, 98455, 47895, 98889, 65298, 32271, 23801, 83153, 12186, 7453, 79460, 67209, 54576, 87785, 47738, 40750, 31265, 77990, 93502, 50364, 75098, 11712, 80013, 24193, 35209, 56300, 85733, 90377, 75028, 96471, 75533, 72273, 57988, 83417, 20656]
    k3 = 42
    print(f"Input: nums = {nums3}, k = {k3}")
    print(f"Output: {minimumDifference(nums3, k3)}")
    print(f"Expected: 61193")
