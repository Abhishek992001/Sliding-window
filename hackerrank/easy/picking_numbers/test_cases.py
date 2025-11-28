"""Test cases"""
import sys
sys.path.append('..')
from solution import pickingNumbers
def test_all():
    assert pickingNumbers([4,6,5,3,3,1]) == 3
    assert pickingNumbers([1,2,2,3,1,2]) == 5
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
