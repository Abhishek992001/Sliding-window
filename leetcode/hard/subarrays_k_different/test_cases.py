"""Test cases"""
import sys
sys.path.append('..')
from solution import subarraysWithKDistinct

def test_all():
    assert subarraysWithKDistinct([1,2,1,2,3], 2) == 7
    assert subarraysWithKDistinct([1,2,1,3,4], 3) == 3
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
