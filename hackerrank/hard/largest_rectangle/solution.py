"""HackerRank - Largest Rectangle"""
def largestRectangle(h):
    stack = []
    max_area = 0
    
    for i, height in enumerate(h):
        while stack and h[stack[-1]] > height:
            h_idx = stack.pop()
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, h[h_idx] * width)
        stack.append(i)
    
    while stack:
        h_idx = stack.pop()
        width = len(h) if not stack else len(h) - stack[-1] - 1
        max_area = max(max_area, h[h_idx] * width)
    
    return max_area

if __name__ == "__main__":
    print(largestRectangle([1,2,3,4,5]))  # 9
