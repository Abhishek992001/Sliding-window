"""LeetCode - Number of Substrings Containing All Three Characters"""

def numberOfSubstrings(s):
    """Count substrings with at least one a, b, c."""
    count = {'a': 0, 'b': 0, 'c': 0}
    left = 0
    result = 0
    
    for right in range(len(s)):
        count[s[right]] += 1
        
        while count['a'] > 0 and count['b'] > 0 and count['c'] > 0:
            result += len(s) - right
            count[s[left]] -= 1
            left += 1
    
    return result

if __name__ == "__main__":
    print(numberOfSubstrings("abcabc"))  # 10
    print(numberOfSubstrings("aaacb"))  # 3
