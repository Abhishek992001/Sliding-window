"""LeetCode - Diet Plan Performance"""

def dietPlanPerformance(calories, k, lower, upper):
    """Calculate diet plan performance score."""
    points = 0
    window_sum = sum(calories[:k])
    
    # Check first window
    if window_sum < lower * k:
        points -= 1
    elif window_sum > upper * k:
        points += 1
    
    # Slide window
    for i in range(k, len(calories)):
        window_sum = window_sum - calories[i - k] + calories[i]
        if window_sum < lower * k:
            points -= 1
        elif window_sum > upper * k:
            points += 1
    
    return points

if __name__ == "__main__":
    print(dietPlanPerformance([1,2,3,4,5], 1, 3, 3))  # 0
    print(dietPlanPerformance([3,2], 2, 0, 1))  # 1
    print(dietPlanPerformance([6,5,0,0], 2, 1, 5))  # 0
