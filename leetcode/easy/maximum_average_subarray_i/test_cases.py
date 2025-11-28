"""
Test cases for Maximum Average Subarray I
"""

import sys
sys.path.append('..')
from solution import findMaxAverage


def test_example_1():
    """Test case from problem example 1"""
    nums = [1, 12, -5, -6, 50, 3]
    k = 4
    expected = 12.75
    result = findMaxAverage(nums, k)
    assert abs(result - expected) < 1e-5, f"Expected {expected}, got {result}"
    print("✓ Test example 1 passed")


def test_example_2():
    """Test case from problem example 2"""
    nums = [5]
    k = 1
    expected = 5.0
    result = findMaxAverage(nums, k)
    assert abs(result - expected) < 1e-5, f"Expected {expected}, got {result}"
    print("✓ Test example 2 passed")


def test_all_negative():
    """Test with all negative numbers"""
    nums = [-1, -2, -3, -4, -5]
    k = 3
    expected = -2.0  # Maximum is (-1 + -2 + -3) / 3 = -2.0
    result = findMaxAverage(nums, k)
    assert abs(result - expected) < 1e-5, f"Expected {expected}, got {result}"
    print("✓ Test all negative passed")


def test_k_equals_n():
    """Test when window size equals array length"""
    nums = [1, 2, 3, 4, 5]
    k = 5
    expected = 3.0  # (1 + 2 + 3 + 4 + 5) / 5 = 3.0
    result = findMaxAverage(nums, k)
    assert abs(result - expected) < 1e-5, f"Expected {expected}, got {result}"
    print("✓ Test k equals n passed")


def test_window_size_one():
    """Test with window size 1"""
    nums = [0, 4, 0, 3, 2]
    k = 1
    expected = 4.0  # Maximum single element
    result = findMaxAverage(nums, k)
    assert abs(result - expected) < 1e-5, f"Expected {expected}, got {result}"
    print("✓ Test window size 1 passed")


def test_identical_elements():
    """Test with identical elements"""
    nums = [7, 7, 7, 7, 7]
    k = 2
    expected = 7.0
    result = findMaxAverage(nums, k)
    assert abs(result - expected) < 1e-5, f"Expected {expected}, got {result}"
    print("✓ Test identical elements passed")


def test_alternating_values():
    """Test with alternating positive and negative"""
    nums = [10, -10, 10, -10, 10]
    k = 2
    expected = 0.0  # All windows have same sum: 0
    result = findMaxAverage(nums, k)
    assert abs(result - expected) < 1e-5, f"Expected {expected}, got {result}"
    print("✓ Test alternating values passed")


def test_large_numbers():
    """Test with large numbers"""
    nums = [10000, -10000, 10000, -10000, 10000]
    k = 3
    expected = 10000.0 / 3  # (10000 + -10000 + 10000) / 3
    result = findMaxAverage(nums, k)
    assert abs(result - expected) < 1e-5, f"Expected {expected}, got {result}"
    print("✓ Test large numbers passed")


if __name__ == "__main__":
    print("Running tests for Maximum Average Subarray I...\n")
    
    test_example_1()
    test_example_2()
    test_all_negative()
    test_k_equals_n()
    test_window_size_one()
    test_identical_elements()
    test_alternating_values()
    test_large_numbers()
    
    print("\n✅ All tests passed!")
