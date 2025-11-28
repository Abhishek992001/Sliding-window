"""LeetCode - Longest Turbulent Subarray"""

def maxTurbulenceSize(arr):
    """Longest turbulent subarray length."""
    if len(arr) <= 1:
        return len(arr)
    
    left = 0
    max_len = 1
    
    for right in range(1, len(arr)):
        if right >= 2 and ((arr[right-2] < arr[right-1] > arr[right]) or 
                          (arr[right-2] > arr[right-1] < arr[right])):
            continue
        elif arr[right-1] == arr[right]:
            left = right
        elif right >=1 and ((arr[right-2] < arr[right-1] and arr[right-1] < arr[right]) or
                            (arr[right-2] > arr[right-1] and arr[right-1] > arr[right])):
            left = right - 1
        
        max_len = max(max_len, right - left + 1)
    
    return max_len

if __name__ == "__main__":
    print(maxTurbulenceSize([9,4,2,10,7,8,8,1,9]))  # 5
