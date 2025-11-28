"""Test cases"""
import sys
sys.path.append('..')
from solution import monkAndMonster
def test_all():
    assert monkAndMonster([1,3,2,5,4], 3) == [3,5,5]
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
