"""Test cases"""
import sys
sys.path.append('..')
from solution import numberOfSubarrays

def test_all():
    assert numberOfSubarrays([1,1,2,1,1], 3) == 2
    assert numberOfSubarrays([2,4,6], 1) == 0
    assert numberOfSubarrays([2,2,2,1,2,2,1,2,2,2], 2) == 16
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
