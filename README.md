# Sliding Window Algorithm - Comprehensive Problem Collection

Welcome to the ultimate collection of **Sliding Window Algorithm** problems! This repository contains carefully curated problems from **LeetCode**, **HackerRank**, and **HackerEarth** with detailed Python solutions, explanations, and test cases.

## 📚 What is the Sliding Window Algorithm?

The **Sliding Window** technique is an efficient algorithmic pattern used to solve problems involving arrays, strings, or sequences. Instead of using nested loops (brute force), it maintains a dynamic "window" that slides over the data structure to achieve optimal time complexity.

### Key Concepts

- **Fixed-size Window**: The window size remains constant as it slides
- **Variable-size Window**: The window expands or contracts based on conditions
- **Two Pointers**: Uses left and right pointers to define window boundaries

### Common Use Cases

- Finding maximum/minimum sum of subarrays
- Longest/shortest substring problems
- Finding anagrams or permutations
- Counting distinct elements in windows
- String matching problems

### Time Complexity Advantage

- **Brute Force**: O(n²) or O(n³)
- **Sliding Window**: O(n) - processes each element at most twice

## 🗂️ Repository Structure

```
c:/Ai agent/
├── README.md                          # This file
├── leetcode/
│   ├── easy/                         # 12-15 Easy problems
│   ├── medium/                       # 12-15 Medium problems
│   └── hard/                         # 8-10 Hard problems
├── hackerrank/
│   ├── easy/                         # 6-8 Easy problems
│   ├── medium/                       # 6-8 Medium problems
│   └── hard/                         # 4-6 Hard problems
└── hackerearth/
    ├── easy/                         # 6-8 Easy problems
    ├── medium/                       # 6-8 Medium problems
    └── hard/                         # 4-6 Hard problems
```

Each problem directory contains:
- `solution.py` - Clean, well-commented Python solution
- `README.md` - Problem description, approach explanation, and complexity analysis
- `test_cases.py` - Comprehensive test cases

## 📋 Problem Index

### LeetCode Problems

#### Easy
1. [Maximum Average Subarray I](file:///c:/Ai%20agent/leetcode/easy/maximum_average_subarray_i/) - Fixed window to find max average
2. [Contains Duplicate II](file:///c:/Ai%20agent/leetcode/easy/contains_duplicate_ii/) - Check duplicates within k distance
3. [Max Consecutive Ones III](file:///c:/Ai%20agent/leetcode/easy/max_consecutive_ones_iii/) - Max ones after k flips
4. [Minimum Difference Between Highest and Lowest of K Scores](file:///c:/Ai%20agent/leetcode/easy/minimum_difference_k_scores/) - Fixed window minimum difference
5. [Defuse the Bomb](file:///c:/Ai%20agent/leetcode/easy/defuse_the_bomb/) - Circular array sliding window
6. [Minimum Recolors to Get K Consecutive Black Blocks](file:///c:/Ai%20agent/leetcode/easy/minimum_recolors/) - Fixed window with counting
7. [Find All K-Distant Indices](file:///c:/Ai%20agent/leetcode/easy/k_distant_indices/) - Window-based index finding
8. [Count Number of Nice Subarrays](file:///c:/Ai%20agent/leetcode/easy/nice_subarrays/) - Variable window with odd numbers
9. [Diet Plan Performance](file:///c:/Ai%20agent/leetcode/easy/diet_plan_performance/) - Fixed window performance tracking
10. [Longest Nice Substring](file:///c:/Ai%20agent/leetcode/easy/longest_nice_substring/) - Variable window string validation
11. [Maximum Number of Vowels in a Substring](file:///c:/Ai%20agent/leetcode/easy/max_vowels_substring/) - Fixed window vowel counting
12. [Substrings of Size Three with Distinct Characters](file:///c:/Ai%20agent/leetcode/easy/substrings_size_three/) - Fixed size 3 window

#### Medium
1. [Longest Substring Without Repeating Characters](file:///c:/Ai%20agent/leetcode/medium/longest_substring_without_repeating/) - Classic variable window
2. [Longest Repeating Character Replacement](file:///c:/Ai%20agent/leetcode/medium/longest_repeating_character/) - Variable window with k replacements
3. [Permutation in String](file:///c:/Ai%20agent/leetcode/medium/permutation_in_string/) - Fixed window anagram detection
4. [Find All Anagrams in a String](file:///c:/Ai%20agent/leetcode/medium/find_all_anagrams/) - Fixed window anagram positions
5. [Fruit Into Baskets](file:///c:/Ai%20agent/leetcode/medium/fruit_into_baskets/) - Variable window with 2 types
6. [Subarray Product Less Than K](file:///c:/Ai%20agent/leetcode/medium/subarray_product_less_k/) - Variable window with product condition
7. [Grumpy Bookstore Owner](file:///c:/Ai%20agent/leetcode/medium/grumpy_bookstore_owner/) - Fixed window optimization
8. [Max Consecutive Ones II](file:///c:/Ai%20agent/leetcode/medium/max_consecutive_ones_ii/) - Variable window with one flip
9. [Longest Turbulent Subarray](file:///c:/Ai%20agent/leetcode/medium/longest_turbulent_subarray/) - Variable window pattern matching
10. [Number of Substrings Containing All Three Characters](file:///c:/Ai%20agent/leetcode/medium/substrings_all_three_chars/) - Variable window character tracking
11. [Replace the Substring for Balanced String](file:///c:/Ai%20agent/leetcode/medium/replace_substring_balanced/) - Variable window string balancing
12. [Max Consecutive Ones III](file:///c:/Ai%20agent/leetcode/medium/max_consecutive_ones_iii/) - Variable window with k flips

#### Hard
1. [Minimum Window Substring](file:///c:/Ai%20agent/leetcode/hard/minimum_window_substring/) - Classic hard sliding window
2. [Sliding Window Maximum](file:///c:/Ai%20agent/leetcode/hard/sliding_window_maximum/) - Deque-based max tracking
3. [Substring with Concatenation of All Words](file:///c:/Ai%20agent/leetcode/hard/substring_concatenation_words/) - Complex pattern matching
4. [Minimum Number of K Consecutive Bit Flips](file:///c:/Ai%20agent/leetcode/hard/min_k_bit_flips/) - Advanced flip tracking
5. [Smallest Range Covering Elements from K Lists](file:///c:/Ai%20agent/leetcode/hard/smallest_range_k_lists/) - Multi-list window
6. [Subarrays with K Different Integers](file:///c:/Ai%20agent/leetcode/hard/subarrays_k_different/) - Exactly k distinct elements
7. [Minimum Window Subsequence](file:///c:/Ai%20agent/leetcode/hard/minimum_window_subsequence/) - Subsequence matching
8. [Longest Substring with At Most K Distinct Characters](file:///c:/Ai%20agent/leetcode/hard/longest_k_distinct/) - Variable window k distinct

### HackerRank Problems

#### Easy
1. [Picking Numbers](file:///c:/Ai%20agent/hackerrank/easy/picking_numbers/) - Fixed constraint window
2. [Sales by Match](file:///c:/Ai%20agent/hackerrank/easy/sales_by_match/) - Counting pairs in window
3. [Migratory Birds](file:///c:/Ai%20agent/hackerrank/easy/migratory_birds/) - Frequency in window
4. [Beautiful Days](file:///c:/Ai%20agent/hackerrank/easy/beautiful_days/) - Range processing
5. [Chocolate Feast](file:///c:/Ai%20agent/hackerrank/easy/chocolate_feast/) - Window accumulation
6. [Service Lane](file:///c:/Ai%20agent/hackerrank/easy/service_lane/) - Range minimum query

#### Medium
1. [Two Strings](file:///c:/Ai%20agent/hackerrank/medium/two_strings/) - Substring common check
2. [Sherlock and Anagrams](file:///c:/Ai%20agent/hackerrank/medium/sherlock_anagrams/) - Anagram substrings
3. [Count Triplets](file:///c:/Ai%20agent/hackerrank/medium/count_triplets/) - Geometric progression window
4. [Frequency Queries](file:///c:/Ai%20agent/hackerrank/medium/frequency_queries/) - Dynamic frequency tracking
5. [Special String Again](file:///c:/Ai%20agent/hackerrank/medium/special_string/) - Palindrome substrings
6. [Highest Value Palindrome](file:///c:/Ai%20agent/hackerrank/medium/highest_palindrome/) - Window modifications

#### Hard
1. [Array Manipulation](file:///c:/Ai%20agent/hackerrank/hard/array_manipulation/) - Range update optimization
2. [Max Array Sum](file:///c:/Ai%20agent/hackerrank/hard/max_array_sum/) - Non-adjacent max sum
3. [Roads and Libraries](file:///c:/Ai%20agent/hackerrank/hard/roads_libraries/) - Graph window optimization
4. [Largest Rectangle](file:///c:/Ai%20agent/hackerrank/hard/largest_rectangle/) - Histogram window

### HackerEarth Problems

#### Easy
1. [Monk and his Friends](file:///c:/Ai%20agent/hackerearth/easy/monk_friends/) - Duplicate detection in stream
2. [Best Index](file:///c:/Ai%20agent/hackerearth/easy/best_index/) - Window sum optimization
3. [Little Jhool and the magical jewels](file:///c:/Ai%20agent/hackerearth/easy/magical_jewels/) - Character counting
4. [Monk and Welcome Problem](file:///c:/Ai%20agent/hackerearth/easy/monk_welcome/) - Array window operations
5. [Roy and Code Streak](file:///c:/Ai%20agent/hackerearth/easy/code_streak/) - Consecutive elements
6. [Seating Arrangement](file:///c:/Ai%20agent/hackerearth/easy/seating_arrangement/) - Pattern in range

#### Medium
1. [Monk and Monster](file:///c:/Ai%20agent/hackerearth/medium/monk_monster/) - Complex window conditions
2. [Little Shino and pairs](file:///c:/Ai%20agent/hackerearth/medium/shino_pairs/) - Pair finding in window
3. [Monk and Inversions](file:///c:/Ai%20agent/hackerearth/medium/monk_inversions/) - 2D window inversions
4. [Monk and the Magical Candy Bags](file:///c:/Ai%20agent/hackerearth/medium/magical_candy/) - Window with heap
5. [Monk's Encounter with Polynomial](file:///c:/Ai%20agent/hackerearth/medium/monk_polynomial/) - Mathematical window
6. [Xenny and Alternating Tasks](file:///c:/Ai%20agent/hackerearth/medium/alternating_tasks/) - Window state tracking

#### Hard
1. [Rescuer](file:///c:/Ai%20agent/hackerearth/hard/rescuer/) - Advanced optimization
2. [Monk and the Island](file:///c:/Ai%20agent/hackerearth/hard/monk_island/) - Graph sliding window
3. [The Crazy Transformation](file:///c:/Ai%20agent/hackerearth/hard/crazy_transformation/) - String transformation window
4. [Monks Dream Sequence](file:///c:/Ai%20agent/hackerearth/hard/dream_sequence/) - Complex pattern matching

## 🎯 How to Use This Repository

### Run Individual Tests
```bash
# Test a specific problem
python "c:/Ai agent/leetcode/easy/maximum_average_subarray_i/test_cases.py"
```

### Run All Tests (requires pytest)
```bash
# Install pytest
pip install pytest

# Run all LeetCode tests
pytest "c:/Ai agent/leetcode" -v

# Run all tests
pytest "c:/Ai agent" -v
```

### Study Approach
1. Start with **Easy** problems to understand basic patterns
2. Progress to **Medium** for complex variations
3. Tackle **Hard** problems for advanced techniques
4. Practice implementing from scratch without looking at solutions
5. Focus on understanding time/space complexity trade-offs

## 🔑 Common Sliding Window Patterns

### Pattern 1: Fixed-Size Window
```python
def fixed_window(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i-k] + arr[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum
```

### Pattern 2: Variable-Size Window (Expand/Contract)
```python
def variable_window(s, condition):
    left = 0
    result = 0
    
    for right in range(len(s)):
        # Expand window
        # Add s[right] to window
        
        while not condition_met:
            # Contract window
            # Remove s[left] from window
            left += 1
        
        result = max(result, right - left + 1)
    
    return result
```

### Pattern 3: Sliding Window with HashMap
```python
def window_with_map(s, pattern):
    char_count = {}
    left = 0
    
    for right in range(len(s)):
        # Update map with s[right]
        char_count[s[right]] = char_count.get(s[right], 0) + 1
        
        while needs_shrinking:
            # Update map, remove s[left]
            char_count[s[left]] -= 1
            left += 1
    
    return result
```

## 💡 Tips for Mastering Sliding Window

1. **Identify the Pattern**: Look for keywords like "subarray", "substring", "contiguous", "window"
2. **Choose Window Type**: Decide if you need fixed or variable size
3. **Track Window State**: Use variables, hashmaps, or sets to maintain window information
4. **Optimize**: Start with brute force, then optimize to sliding window
5. **Edge Cases**: Empty arrays, single element, window size larger than array

## 📊 Difficulty Distribution

- **Easy**: 24-31 problems (Foundation building)
- **Medium**: 24-31 problems (Pattern mastery)
- **Hard**: 16-22 problems (Advanced techniques)
- **Total**: 64-84 comprehensive problems

## 🚀 Getting Started

1. Clone or download this repository
2. Start with the [Maximum Average Subarray I](file:///c:/Ai%20agent/leetcode/easy/maximum_average_subarray_i/) (Easy)
3. Read the README for each problem before viewing the solution
4. Try to solve it yourself first
5. Compare your solution with the provided one
6. Run the test cases to verify correctness

## 📝 Contributing

Each problem follows a consistent structure:
- Clear problem statement
- Detailed approach explanation
- Well-commented code
- Comprehensive test cases
- Time and space complexity analysis

Happy Coding! 🎉
