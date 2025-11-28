"""Test cases"""
import sys
sys.path.append('..')
from solution import freqQuery
def test_all():
    assert freqQuery([[1,5],[1,6],[3,2],[1,10],[1,10],[1,6],[2,5],[3,2]]) == [0,1]
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
