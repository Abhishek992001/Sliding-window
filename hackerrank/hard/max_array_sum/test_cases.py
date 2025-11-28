"""Test cases"""
import sys
sys.path.append('..')
from solution import maxSubsetSum
def test_all():
    assert maxSubsetSum([3,7,4,6,5]) == 13
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
