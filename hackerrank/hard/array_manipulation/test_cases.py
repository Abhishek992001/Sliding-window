"""Test cases"""
import sys
sys.path.append('..')
from solution import arrayManipulation
def test_all():
    assert arrayManipulation(10, [[1,5,3],[4,8,7],[6,9,1]]) == 10
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
