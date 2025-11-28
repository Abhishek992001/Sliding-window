"""HackerRank - Sales by Match"""
def sockMerchant(n, ar):
    freq = {}
    for sock in ar:
        freq[sock] = freq.get(sock, 0) + 1
    return sum(count // 2 for count in freq.values())

if __name__ == "__main__":
    print(sockMerchant(9, [10,20,20,10,10,30,50,10,20]))  # 3
