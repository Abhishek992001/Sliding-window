"""LeetCode - Subarrays with K Different Integers"""

def subarraysWithKDistinct(nums, k):
    """Count subarrays with exactly k distinct integers."""
    def atMostK(k):
        count = {}
        left = 0
        result = 0
        
        for right in range(len(nums)):
            if nums[right] not in count or count[nums[right]] == 0:
                k -= 1
            count[nums[right]] = count.get(nums[right], 0) + 1
            
            while k < 0:
                count[nums[left]] -= 1
                if count[nums[left]] == 0:
                    k += 1
                left += 1
            
            result += right - left + 1
        
        return result
    
    return atMostK(k) - atMostK(k - 1)

if __name__ == "__main__":
    print(subarraysWithKDistinct([1,2,1,2,3], 2))  # 7
    print(subarraysWithKDistinct([1,2,1,3,4], 3))  # 3
