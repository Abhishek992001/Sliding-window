"""Test cases"""
import sys
sys.path.append('..')
from solution import smallestRange
def test_all():
    assert smallestRange([[4,10,15,24,26],[0,9,12,20],[5,18,22,30]]) == [20,24]
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
