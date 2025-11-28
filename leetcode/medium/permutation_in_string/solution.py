"""LeetCode - Permutation in String"""

def checkInclusion(s1, s2):
    """Check if s2 contains permutation of s1."""
    if len(s1) > len(s2):
        return False
    
    s1_count = {}
    window_count = {}
    
    # Count characters in s1
    for char in s1:
        s1_count[char] = s1_count.get(char, 0) + 1
    
    # Initialize first window
    for i in range(len(s1)):
        char = s2[i]
        window_count[char] = window_count.get(char, 0) + 1
    
    if window_count == s1_count:
        return True
    
    # Slide window
    for i in range(len(s1), len(s2)):
        # Add new character
        char = s2[i]
        window_count[char] = window_count.get(char, 0) + 1
        
        # Remove old character
        old_char = s2[i - len(s1)]
        window_count[old_char] -= 1
        if window_count[old_char] == 0:
            del window_count[old_char]
        
        if window_count == s1_count:
            return True
    
    return False

if __name__ == "__main__":
    print(checkInclusion("ab", "eidbaooo"))  # True
    print(checkInclusion("ab", "eidboaoo"))  # False
