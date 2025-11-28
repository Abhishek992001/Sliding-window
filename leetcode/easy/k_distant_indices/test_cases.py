"""Test cases"""
import sys
sys.path.append('..')
from solution import findKDistantIndices

def test_all():
    assert findKDistantIndices([3,4,9,1,3,9,5], 9, 1) == [1,2,3,4,5,6]
    assert findKDistantIndices([2,2,2,2,2], 2, 2) == [0,1,2,3,4]
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
