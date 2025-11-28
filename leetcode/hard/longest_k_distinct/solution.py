"""LeetCode - Longest Substring with At Most K Distinct Characters"""

def lengthOfLongestSubstringKDistinct(s, k):
    """Longest substring with at most k distinct chars."""
    if k == 0:
        return 0
    
    char_count = {}
    left = 0
    max_len = 0
    
    for right in range(len(s)):
        char_count[s[right]] = char_count.get(s[right], 0) + 1
        
        while len(char_count) > k:
            char_count[s[left]] -= 1
            if char_count[s[left]] == 0:
                del char_count[s[left]]
            left += 1
        
        max_len = max(max_len, right - left + 1)
    
    return max_len

if __name__ == "__main__":
    print(lengthOfLongestSubstringKDistinct("eceba", 2))  # 3
    print(lengthOfLongestSubstringKDistinct("aa", 1))  # 2
