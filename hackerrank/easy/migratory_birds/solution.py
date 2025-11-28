"""HackerRank - Migratory Birds"""
def migratoryBirds(arr):
    freq = {}
    for bird in arr:
        freq[bird] = freq.get(bird, 0) + 1
    return min(k for k, v in freq.items() if v == max(freq.values()))

if __name__ == "__main__":
    print(migratoryBirds([1,4,4,4,5,3]))  # 4
