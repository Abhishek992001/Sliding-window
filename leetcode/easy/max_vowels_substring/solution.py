"""
LeetCode - Maximum Number of Vowels in a Substring
Difficulty: Easy
Topic: Fixed Sliding Window
"""

def maxVowels(s, k):
    """
    Find maximum vowels in any substring of length k.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    vowels = set('aeiou')
    
    # Count vowels in first window
    vowel_count = sum(1 for char in s[:k] if char in vowels)
    max_vowels = vowel_count
    
    # Slide window
    for i in range(k, len(s)):
        # Remove leftmost character
        if s[i - k] in vowels:
            vowel_count -= 1
        
        # Add rightmost character
        if s[i] in vowels:
            vowel_count += 1
        
        max_vowels = max(max_vowels, vowel_count)
        
        # Early termination: can't do better than k vowels
        if max_vowels == k:
            return k
    
    return max_vowels


# Example usage
if __name__ == "__main__":
    print(maxVowels("abciiidef", 3))  # 3
    print(maxVowels("aeiou", 2))  # 2
    print(maxVowels("leetcode", 3))  # 2
