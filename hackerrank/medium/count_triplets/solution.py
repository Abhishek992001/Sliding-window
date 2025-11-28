"""HackerRank - Count Triplets"""
def countTriplets(arr, r):
    from collections import defaultdict
    right_map = defaultdict(int)
    left_map = defaultdict(int)
    
    for num in arr:
        right_map[num] += 1
    
    count = 0
    for num in arr:
        right_map[num] -= 1
        if num % r == 0:
            count += left_map[num // r] * right_map[num * r]
        left_map[num] += 1
    
    return count

if __name__ == "__main__":
    print(countTriplets([1,2,2,4], 2))  # 2
