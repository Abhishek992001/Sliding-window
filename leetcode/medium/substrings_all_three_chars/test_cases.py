"""Test cases"""
import sys
sys.path.append('..')
from solution import numberOfSubstrings
def test_all():
    assert numberOfSubstrings("abcabc") == 10
    assert numberOfSubstrings("aaacb") == 3
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
