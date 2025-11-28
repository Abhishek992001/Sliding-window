"""Test cases"""
import sys
sys.path.append('..')
from solution import maxSlidingWindow

def test_all():
    assert maxSlidingWindow([1,3,-1,-3,5,3,6,7], 3) == [3,3,5,5,6,7]
    assert maxSlidingWindow([1], 1) == [1]
    print("✅ All tests passed!")

if __name() == "__main__":
    test_all()
