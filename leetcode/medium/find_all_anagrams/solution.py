"""LeetCode - Find All Anagrams in a String"""

def findAnagrams(s, p):
    """Find all anagram start positions."""
    if len(p) > len(s):
        return []
    
    p_count = {}
    window_count = {}
    result = []
    
    for char in p:
        p_count[char] = p_count.get(char, 0) + 1
    
    for i in range(len(p)):
        char = s[i]
        window_count[char] = window_count.get(char, 0) + 1
    
    if window_count == p_count:
        result.append(0)
    
    for i in range(len(p), len(s)):
        char = s[i]
        window_count[char] = window_count.get(char, 0) + 1
        
        old_char = s[i - len(p)]
        window_count[old_char] -= 1
        if window_count[old_char] == 0:
            del window_count[old_char]
        
        if window_count == p_count:
            result.append(i - len(p) + 1)
    
    return result

if __name__ == "__main__":
    print(findAnagrams("cbaebabacd", "abc"))  # [0, 6]
    print(findAnagrams("abab", "ab"))  # [0, 1, 2]
