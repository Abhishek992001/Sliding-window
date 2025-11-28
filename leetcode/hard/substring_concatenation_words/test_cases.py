"""Test cases"""
import sys
sys.path.append('..')
from solution import findSubstring

def test_all():
    assert findSubstring("barfoothefoobarman", ["foo","bar"]) == [0, 9]
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
