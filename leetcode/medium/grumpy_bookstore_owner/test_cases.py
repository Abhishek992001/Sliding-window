"""Test cases"""
import sys
sys.path.append('..')
from solution import maxSatisfied
def test_all():
    assert maxSatisfied([1,0,1,2,1,1,7,5], [0,1,0,1,0,1,0,1], 3) == 16
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
