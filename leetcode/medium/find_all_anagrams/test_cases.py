"""Test cases"""
import sys
sys.path.append('..')
from solution import findAnagrams

def test_all():
    assert findAnagrams("cbaebabacd", "abc") == [0, 6]
    assert findAnagrams("abab", "ab") == [0, 1, 2]
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
