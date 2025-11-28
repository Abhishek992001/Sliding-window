"""HackerEarth - Monk and Monster (Simplified)"""
def monkAndMonster(arr, k):
    # Simplified: Find max in sliding window
    max_vals = []
    for i in range(len(arr) - k + 1):
        max_vals.append(max(arr[i:i+k]))
    return max_vals

if __name__ == "__main__":
    print(monkAndMonster([1,3,2,5,4], 3))  # [3,5,5]
