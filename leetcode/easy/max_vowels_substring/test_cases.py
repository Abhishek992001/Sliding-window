"""
Test cases for Maximum Number of Vowels in a Substring
"""

import sys
sys.path.append('..')
from solution import maxVowels


def test_example_1():
    assert maxVowels("abciiidef", 3) == 3
    print("✓ Test example 1 passed")


def test_example_2():
    assert maxVowels("aeiou", 2) == 2
    print("✓ Test example 2 passed")


def test_example_3():
    assert maxVowels("leetcode", 3) == 2
    print("✓ Test example 3 passed")


def test_no_vowels():
    assert maxVowels("rhythms", 3) == 0
    print("✓ Test no vowels passed")


def test_all_vowels():
    assert maxVowels("aeiou", 5) == 5
    print("✓ Test all vowels passed")


if __name__ == "__main__":
    print("Running tests for Maximum Vowels Substring...\n")
    test_example_1()
    test_example_2()
    test_example_3()
    test_no_vowels()
    test_all_vowels()
    print("\n✅ All tests passed!")
