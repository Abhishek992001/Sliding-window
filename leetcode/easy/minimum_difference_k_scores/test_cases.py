"""
Test cases for Minimum Difference Between Highest and Lowest of K Scores
"""

import sys
sys.path.append('..')
from solution import minimumDifference


def test_example_1():
    nums = [90]
    k = 1
    assert minimumDifference(nums, k) == 0
    print("✓ Test example 1 passed")


def test_example_2():
    nums = [9, 4, 1, 7]
    k = 2
    assert minimumDifference(nums, k) == 2
    print("✓ Test example 2 passed")


def test_k_equals_length():
    nums = [1, 5, 9, 2]
    k = 4
    assert minimumDifference(nums, k) == 8  # 9 - 1
    print("✓ Test k equals length passed")


def test_sorted_array():
    nums = [1, 2, 3, 4, 5]
    k = 3
    assert minimumDifference(nums, k) == 2  # [1,2,3] or [3,4,5]
    print("✓ Test sorted array passed")


def test_identical_scores():
    nums = [5, 5, 5, 5]
    k = 2
    assert minimumDifference(nums, k) == 0
    print("✓ Test identical scores passed")


if __name__ == "__main__":
    print("Running tests for Minimum Difference K Scores...\n")
    
    test_example_1()
    test_example_2()
    test_k_equals_length()
    test_sorted_array()
    test_identical_scores()
    
    print("\n✅ All tests passed!")
