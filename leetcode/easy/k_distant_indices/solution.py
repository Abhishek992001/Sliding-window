"""LeetCode - Find All K-Distant Indices"""

def findKDistantIndices(nums, key, k):
    """Find all k-distant indices."""
    result = set()
    
    # Find all indices where nums[j] == key
    key_indices = [j for j, val in enumerate(nums) if val == key]
    
    # For each key index, mark all indices within k distance
    for j in key_indices:
        for i in range(max(0, j - k), min(len(nums), j + k + 1)):
            result.add(i)
    
    return sorted(result)

if __name__ == "__main__":
    print(findKDistantIndices([3,4,9,1,3,9,5], 9, 1))  # [1,2,3,4,5,6]
    print(findKDistantIndices([2,2,2,2,2], 2, 2))  # [0,1,2,3,4]
