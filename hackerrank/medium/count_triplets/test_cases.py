"""Test cases"""
import sys
sys.path.append('..')
from solution import countTriplets
def test_all():
    assert countTriplets([1,2,2,4], 2) == 2
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
