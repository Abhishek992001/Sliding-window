"""
LeetCode - Contains Duplicate II
Difficulty: Easy
Topic: Sliding Window with Hash Set

Problem: Check if there are duplicate values within k distance.
"""

def containsNearbyDuplicate(nums, k):
    """
    Check if array contains duplicates within k distance.
    
    Args:
        nums: List of integers
        k: Maximum distance between duplicate indices
        
    Returns:
        bool: True if duplicates within k distance exist
        
    Time Complexity: O(n)
    Space Complexity: O(min(n, k))
    """
    # Set to store elements in current window
    window = set()
    
    for i in range(len(nums)):
        # Check if current element already exists in window
        if nums[i] in window:
            return True
        
        # Add current element to window
        window.add(nums[i])
        
        # If window size exceeds k, remove the oldest element
        if len(window) > k:
            window.remove(nums[i - k])
    
    return False


def containsNearbyDuplicate_hashmap(nums, k):
    """
    Alternative solution using hashmap to store indices.
    """
    # Dictionary to store value -> most recent index
    index_map = {}
    
    for i, num in enumerate(nums):
        # If we've seen this number before
        if num in index_map:
            # Check if within k distance
            if i - index_map[num] <= k:
                return True
        
        # Update most recent index for this number
        index_map[num] = i
    
    return False


# Example usage
if __name__ == "__main__":
    # Test case 1
    nums1 = [1, 2, 3, 1]
    k1 = 3
    print(f"Input: nums = {nums1}, k = {k1}")
    print(f"Output: {containsNearbyDuplicate(nums1, k1)}")
    print(f"Expected: True")
    print()
    
    # Test case 2
    nums2 = [1, 0, 1, 1]
    k2 = 1
    print(f"Input: nums = {nums2}, k = {k2}")
    print(f"Output: {containsNearbyDuplicate(nums2, k2)}")
    print(f"Expected: True")
    print()
    
    # Test case 3
    nums3 = [1, 2, 3, 1, 2, 3]
    k3 = 2
    print(f"Input: nums = {nums3}, k = {k3}")
    print(f"Output: {containsNearbyDuplicate(nums3, k3)}")
    print(f"Expected: False")
