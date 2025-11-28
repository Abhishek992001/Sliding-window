"""HackerRank - Picking Numbers"""

def pickingNumbers(a):
    """Find max length subarray with diff <= 1."""
    freq = {}
    for num in a:
        freq[num] = freq.get(num, 0) + 1
    
    max_length = 0
    for num in freq:
        # Count for num and num+1
        max_length = max(max_length, freq[num] + freq.get(num + 1, 0))
    
    return max_length

if __name__ == "__main__":
    print(pickingNumbers([4,6,5,3,3,1]))  # 3
