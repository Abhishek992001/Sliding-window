"""HackerRank - Frequency Queries"""
from collections import defaultdict

def freqQuery(queries):
    freq = defaultdict(int)
    freq_count = defaultdict(int)
    results = []
    
    for query_type, value in queries:
        if query_type == 1:
            if freq[value] > 0:
                freq_count[freq[value]] -= 1
            freq[value] += 1
            freq_count[freq[value]] += 1
        elif query_type == 2:
            if freq[value] > 0:
                freq_count[freq[value]] -= 1
                freq[value] -= 1
                if freq[value] > 0:
                    freq_count[freq[value]] += 1
        elif query_type == 3:
            results.append(1 if freq_count[value] > 0 else 0)
    
    return results

if __name__ == "__main__":
    print(freqQuery([[1,5],[1,6],[3,2],[1,10],[1,10],[1,6],[2,5],[3,2]]))  # [0,1]
