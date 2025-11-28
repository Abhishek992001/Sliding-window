"""HackerRank - Service Lane"""
def serviceLane(width, cases):
    return [min(width[i:j+1]) for i, j in cases]

if __name__ == "__main__":
    print(serviceLane([2,3,1,2,3,2,3,3], [[0,3],[4,6],[6,7],[3,5],[0,7]]))
