"""Test cases"""
import sys
sys.path.append('..')
from solution import serviceLane
def test_all():
    result = serviceLane([2,3,1,2,3,2,3,3], [[0,3],[4,6],[6,7],[3,5],[0,7]])
    assert result == [1,2,3,2,1]
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
