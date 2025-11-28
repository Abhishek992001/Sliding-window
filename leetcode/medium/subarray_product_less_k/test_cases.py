"""Test cases"""
import sys
sys.path.append('..')
from solution import numSubarrayProductLessThanK

def test_all():
    assert numSubarrayProductLessThanK([10,5,2,6], 100) == 8
    assert numSubarrayProductLessThanK([1,2,3], 0) == 0
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
