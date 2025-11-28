"""LeetCode - Count Number of Nice Subarrays"""

def numberOfSubarrays(nums, k):
    """Count subarrays with exactly k odd numbers."""
    def atMost(k):
        count = 0
        left = 0
        odd_count = 0
        
        for right in range(len(nums)):
            if nums[right] % 2 == 1:
                odd_count += 1
            
            while odd_count > k:
                if nums[left] % 2 == 1:
                    odd_count -= 1
                left += 1
            
            count += right - left + 1
        
        return count
    
    return atMost(k) - atMost(k - 1)

if __name__ == "__main__":
    print(numberOfSubarrays([1,1,2,1,1], 3))  # 2
    print(numberOfSubarrays([2,4,6], 1))  # 0
    print(numberOfSubarrays([2,2,2,1,2,2,1,2,2,2], 2))  # 16
