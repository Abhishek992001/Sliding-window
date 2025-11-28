"""
Test cases for Longest Substring Without Repeating Characters
"""

import sys
sys.path.append('..')
from solution import lengthOfLongestSubstring


def test_example_1():
    assert lengthOfLongestSubstring("abcabcbb") == 3
    print("✓ Test example 1 passed")


def test_example_2():
    assert lengthOfLongestSubstring("bbbbb") == 1
    print("✓ Test example 2 passed")


def test_example_3():
    assert lengthOfLongestSubstring("pwwkew") == 3
    print("✓ Test example 3 passed")


def test_empty_string():
    assert lengthOfLongestSubstring("") == 0
    print("✓ Test empty string passed")


def test_single_char():
    assert lengthOfLongestSubstring("a") == 1
    print("✓ Test single character passed")


def test_all_unique():
    assert lengthOfLongestSubstring("abcdef") == 6
    print("✓ Test all unique passed")


def test_complex():
    assert lengthOfLongestSubstring("dvdf") == 3
    print("✓ Test complex case passed")


if __name__ == "__main__":
    print("Running tests for Longest Substring Without Repeating Characters...\n")
    
    test_example_1()
    test_example_2()
    test_example_3()
    test_empty_string()
    test_single_char()
    test_all_unique()
    test_complex()
    
    print("\n✅ All tests passed!")
