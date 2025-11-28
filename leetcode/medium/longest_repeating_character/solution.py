"""LeetCode - Longest Repeating Character Replacement"""

def characterReplacement(s, k):
    """Longest substring after k replacements."""
    char_count = {}
    left = 0
    max_length = 0
    max_freq = 0
    
    for right in range(len(s)):
        char_count[s[right]] = char_count.get(s[right], 0) + 1
        max_freq = max(max_freq, char_count[s[right]])
        
        # If replacements needed > k, shrink window
        if (right - left + 1) - max_freq > k:
            char_count[s[left]] -= 1
            left += 1
        
        max_length = max(max_length, right - left + 1)
    
    return max_length

if __name__ == "__main__":
    print(characterReplacement("ABAB", 2))  # 4
    print(characterReplacement("AABABBA", 1))  # 4
