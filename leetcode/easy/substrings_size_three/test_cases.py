"""Test cases"""
import sys
sys.path.append('..')
from solution import countGoodSubstrings

def test_all():
    assert countGoodSubstrings("xyzzaz") == 1
    assert countGoodSubstrings("aababcabc") == 4
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
