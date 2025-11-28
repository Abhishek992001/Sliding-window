"""
Test cases for Contains Duplicate II
"""

import sys
sys.path.append('..')
from solution import containsNearbyDuplicate


def test_example_1():
    nums = [1, 2, 3, 1]
    k = 3
    assert containsNearbyDuplicate(nums, k) == True
    print("✓ Test example 1 passed")


def test_example_2():
    nums = [1, 0, 1, 1]
    k = 1
    assert containsNearbyDuplicate(nums, k) == True
    print("✓ Test example 2 passed")


def test_example_3():
    nums = [1, 2, 3, 1, 2, 3]
    k = 2
    assert containsNearbyDuplicate(nums, k) == False
    print("✓ Test example 3 passed")


def test_no_duplicates():
    nums = [1, 2, 3, 4, 5]
    k = 2
    assert containsNearbyDuplicate(nums, k) == False
    print("✓ Test no duplicates passed")


def test_k_zero():
    nums = [1, 1, 1]
    k = 0
    assert containsNearbyDuplicate(nums, k) == False
    print("✓ Test k=0 passed")


def test_immediate_duplicate():
    nums = [1, 1]
    k = 1
    assert containsNearbyDuplicate(nums, k) == True
    print("✓ Test immediate duplicate passed")


def test_single_element():
    nums = [1]
    k = 1
    assert containsNearbyDuplicate(nums, k) == False
    print("✓ Test single element passed")


if __name__ == "__main__":
    print("Running tests for Contains Duplicate II...\n")
    
    test_example_1()
    test_example_2()
    test_example_3()
    test_no_duplicates()
    test_k_zero()
    test_immediate_duplicate()
    test_single_element()
    
    print("\n✅ All tests passed!")
