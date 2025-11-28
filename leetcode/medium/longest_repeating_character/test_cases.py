"""Test cases"""
import sys
sys.path.append('..')
from solution import characterReplacement

def test_all():
    assert characterReplacement("ABAB", 2) == 4
    assert characterReplacement("AABABBA", 1) == 4
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
