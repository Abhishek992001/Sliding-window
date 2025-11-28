"""LeetCode - Smallest Range Covering Elements from K Lists"""
import heapq

def smallestRange(nums):
    """Find smallest range covering elements from all lists."""
    heap = []
    max_val = float('-inf')
    
    for i in range(len(nums)):
        heapq.heappush(heap, (nums[i][0], i, 0))
        max_val = max(max_val, nums[i][0])
    
    range_start, range_end = 0, float('inf')
    
    while len(heap) == len(nums):
        min_val, list_idx, elem_idx = heapq.heappop(heap)
        
        if max_val - min_val < range_end - range_start:
            range_start, range_end = min_val, max_val
        
        if elem_idx + 1 < len(nums[list_idx]):
            next_val = nums[list_idx][elem_idx + 1]
            heapq.heappush(heap, (next_val, list_idx, elem_idx + 1))
            max_val = max(max_val, next_val)
    
    return [range_start, range_end]

if __name__ == "__main__":
    print(smallestRange([[4,10,15,24,26],[0,9,12,20],[5,18,22,30]]))  # [20,24]
