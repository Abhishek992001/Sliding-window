"""LeetCode - Minimum Number of K Consecutive Bit Flips"""

def minKBitFlips(nums, k):
    """Min k-bit flips to make all 1."""
    n = len(nums)
    flipped = [0] * n
    flips = 0
    flip_count = 0
    
    for i in range(n):
        if i >= k:
            flip_count ^= flipped[i - k]
        
        if flip_count % 2 == nums[i]:
            if i + k > n:
                return -1
            flipped[i] = 1
            flip_count ^= 1
            flips += 1
    
    return flips

if __name__ == "__main__":
    print(minKBitFlips([0,1,0], 1))  # 2
    print(minKBitFlips([1,1,0], 2))  # -1
