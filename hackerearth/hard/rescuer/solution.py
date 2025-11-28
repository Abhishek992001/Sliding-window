"""HackerEarth - Rescuer (Simplified)"""
def rescuer(arr, target):
    # Simplified sliding window problem
    left = 0
    current_sum = 0
    min_len = float('inf')
    
    for right in range(len(arr)):
        current_sum += arr[right]
        
        while current_sum >= target:
            min_len = min(min_len, right - left + 1)
            current_sum -= arr[left]
            left += 1
    
    return min_len if min_len != float('inf') else 0

if __name__ == "__main__":
    print(rescuer([1,2,3,4,5], 11))  # 3
