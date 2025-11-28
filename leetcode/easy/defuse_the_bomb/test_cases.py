"""Test cases"""
import sys
sys.path.append('..')
from solution import decrypt

def test_all():
    assert decrypt([5,7,1,4], 3) == [12,10,16,13]
    assert decrypt([1,2,3,4], 0) == [0,0,0,0]
    assert decrypt([2,4,9,3], -2) == [12,5,6,13]
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
