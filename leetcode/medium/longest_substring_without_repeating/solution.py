"""
LeetCode - Longest Substring Without Repeating Characters
Difficulty: Medium
Topic: Variable Sliding Window with Hash Set

Classic sliding window problem!
"""

def lengthOfLongestSubstring(s):
    """
    Find length of longest substring without repeating characters.
    
    Args:
        s: Input string
        
    Returns:
        int: Length of longest substring without repeating characters
        
    Time Complexity: O(n)
    Space Complexity: O(min(n, m)) where m is charset size
    """
    char_set = set()
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        # Shrink window until no duplicates
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        
        # Add current character
        char_set.add(s[right])
        
        # Update maximum length
        max_length = max(max_length, right - left + 1)
    
    return max_length


def lengthOfLongestSubstring_hashmap(s):
    """
    Alternative: Using hashmap to store character indices.
    Allows jumping left pointer instead of incremental shrinking.
    """
    char_index = {}
    left = 0
    max_length = 0
    
    for right, char in enumerate(s):
        # If character seen and within current window
        if char in char_index and char_index[char] >= left:
            # Jump left pointer
            left = char_index[char] + 1
        
        # Update character index
        char_index[char] = right
        
        # Update maximum length
        max_length = max(max_length, right - left + 1)
    
    return max_length


# Example usage
if __name__ == "__main__":
    # Test case 1
    s1 = "abcabcbb"
    print(f"Input: s = \"{s1}\"")
    print(f"Output: {lengthOfLongestSubstring(s1)}")
    print(f"Expected: 3")
    print()
    
    # Test case 2
    s2 = "bbbbb"
    print(f"Input: s = \"{s2}\"")
    print(f"Output: {lengthOfLongestSubstring(s2)}")
    print(f"Expected: 1")
    print()
    
    # Test case 3
    s3 = "pwwkew"
    print(f"Input: s = \"{s3}\"")
    print(f"Output: {lengthOfLongestSubstring(s3)}")
    print(f"Expected: 3")
