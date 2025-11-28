"""HackerRank - Special String Again"""
def substrCount(n, s):
    count = n  # Each character is a special substring
    
    # Count consecutive same characters
    i = 0
    while i < n:
        j = i
        while j < n and s[j] == s[i]:
            j += 1
        length = j - i
        count += (length * (length - 1)) // 2
        i = j
    
    # Count palindromes with middle different character
    for i in range(1, n - 1):
        left = right = 0
        while i - left - 1 >= 0 and i + right + 1 < n and \
              s[i - left - 1] == s[i + right + 1] == s[i - 1] and s[i] != s[i - 1]:
            count += 1
            left += 1
            right += 1
    
    return count

if __name__ == "__main__":
    print(substrCount(5, "asasd"))  # 7
