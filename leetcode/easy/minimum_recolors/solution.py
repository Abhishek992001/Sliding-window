"""LeetCode - Minimum Recolors to Get K Consecutive Black Blocks"""

def minimumRecolors(blocks, k):
    """Find minimum recolors needed for k consecutive black blocks."""
    # Count white blocks in first window
    white_count = blocks[:k].count('W')
    min_recolors = white_count
    
    # Slide window
    for i in range(k, len(blocks)):
        if blocks[i - k] == 'W':
            white_count -= 1
        if blocks[i] == 'W':
            white_count += 1
        min_recolors = min(min_recolors, white_count)
    
    return min_recolors

if __name__ == "__main__":
    print(minimumRecolors("WBBWWBBWBW", 7))  # 3
    print(minimumRecolors("WBWBBBW", 2))  # 0
