"""HackerRank - Array Manipulation"""
def arrayManipulation(n, queries):
    arr = [0] * (n + 2)
    for a, b, k in queries:
        arr[a] += k
        arr[b + 1] -= k
    
    max_val = current = 0
    for val in arr:
        current += val
        max_val = max(max_val, current)
    
    return max_val

if __name__ == "__main__":
    print(arrayManipulation(10, [[1,5,3],[4,8,7],[6,9,1]]))  # 10
