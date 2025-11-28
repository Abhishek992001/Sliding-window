"""LeetCode - Longest Nice Substring"""

def longestNiceSubstring(s):
    """Find longest nice substring."""
    def is_nice(substring):
        char_set = set(substring)
        for char in char_set:
            if char.swapcase() not in char_set:
                return False
        return True
    
    result = ""
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            substring = s[i:j]
            if is_nice(substring) and len(substring) > len(result):
                result = substring
    return result

if __name__ == "__main__":
    print(longestNiceSubstring("YazaAay"))  # "aAa"
    print(longestNiceSubstring("Bb"))  # "Bb"
    print(longestNiceSubstring("c"))  # ""
