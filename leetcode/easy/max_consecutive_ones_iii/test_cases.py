"""
Test cases for Max Consecutive Ones III
"""

import sys
sys.path.append('..')
from solution import longestOnes


def test_example_1():
    nums = [1,1,1,0,0,0,1,1,1,1,0]
    k = 2
    assert longestOnes(nums, k) == 6
    print("✓ Test example 1 passed")


def test_example_2():
    nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1]
    k = 3
    assert longestOnes(nums, k) == 10
    print("✓ Test example 2 passed")


def test_all_ones():
    nums = [1,1,1,1,1]
    k = 0
    assert longestOnes(nums, k) == 5
    print("✓ Test all ones passed")


def test_all_zeros():
    nums = [0,0,0,0]
    k = 2
    assert longestOnes(nums, k) == 2
    print("✓ Test all zeros passed")


def test_k_zero():
    nums = [1,1,0,1,1]
    k = 0
    assert longestOnes(nums, k) == 2
    print("✓ Test k=0 passed")


def test_k_equals_zeros():
    nums = [0,0,0,1,1]
    k = 3
    assert longestOnes(nums, k) == 5
    print("✓ Test k equals number of zeros passed")


if __name__ == "__main__":
    print("Running tests for Max Consecutive Ones III...\n")
    
    test_example_1()
    test_example_2()
    test_all_ones()
    test_all_zeros()
    test_k_zero()
    test_k_equals_zeros()
    
    print("\n✅ All tests passed!")
