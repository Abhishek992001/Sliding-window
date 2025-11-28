"""Test cases"""
import sys
sys.path.append('..')
from solution import largestRectangle
def test_all():
    assert largestRectangle([1,2,3,4,5]) == 9
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
