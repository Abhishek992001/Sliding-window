"""LeetCode - Grumpy Bookstore Owner"""

def maxSatisfied(customers, grumpy, minutes):
    """Max satisfied customers with grumpiness suppression."""
    # Base satisfied (when not grumpy)
    satisfied = sum(customers[i] for i in range(len(customers)) if grumpy[i] == 0)
    
    # Find best window to use technique
    additional = sum(customers[i] * grumpy[i] for i in range(minutes))
    max_additional = additional
    
    for i in range(minutes, len(customers)):
        additional += customers[i] * grumpy[i] - customers[i - minutes] * grumpy[i - minutes]
        max_additional = max(max_additional, additional)
    
    return satisfied + max_additional

if __name__ == "__main__":
    print(maxSatisfied([1,0,1,2,1,1,7,5], [0,1,0,1,0,1,0,1], 3))  # 16
