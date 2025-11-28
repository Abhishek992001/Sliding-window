"""LeetCode - Substrings of Size Three with Distinct Characters"""

def countGoodSubstrings(s):
    """Count substrings of length 3 with distinct characters."""
    if len(s) < 3:
        return 0
    
    count = 0
    for i in range(len(s) - 2):
        substring = s[i:i+3]
        if len(set(substring)) == 3:
            count += 1
    
    return count

if __name__ == "__main__":
    print(countGoodSubstrings("xyzzaz"))  # 1
    print(countGoodSubstrings("aababcabc"))  # 4
