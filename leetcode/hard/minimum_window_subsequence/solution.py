"""LeetCode - Minimum Window Subsequence"""

def minWindow(S, T):
    """Find minimum window subsequence."""
    m, n = len(S), len(T)
    start = -1
    min_len = float('inf')
    i = 0
    
    while i < m:
        j = 0
        
        while i < m:
            if S[i] == T[j]:
                j += 1
                if j == n:
                    break
            i += 1
        
        if i == m:
            break
        
        end = i
        j = n - 1
        
        while j >= 0:
            if S[i] == T[j]:
                j -= 1
            i -= 1
        
        i += 1
        
        if end - i + 1 < min_len:
            min_len = end - i + 1
            start = i
        
        i += 1
    
    return "" if start == -1 else S[start:start + min_len]

if __name__ == "__main__":
    print(minWindow("abcdebdde", "bde"))  # "bcde"
