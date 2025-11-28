"""LeetCode - Replace Substring for Balanced String"""

def balancedString(s):
    """Min length substring to replace for balanced string."""
    count = {'Q': 0, 'W': 0, 'E': 0, 'R': 0}
    n = len(s)
    target = n // 4
    
    for char in s:
        count[char] += 1
    
    if all(count[c] == target for c in count):
        return 0
    
    left = 0
    min_len = n
    
    for right in range(n):
        count[s[right]] -= 1
        
        while left <= right and all(count[c] <= target for c in count):
            min_len = min(min_len, right - left + 1)
            count[s[left]] += 1
            left += 1
    
    return min_len

if __name__ == "__main__":
    print(balancedString("QWER"))  # 0
    print(balancedString("QQWE"))  # 1
