"""Test cases"""
import sys
sys.path.append('..')
from solution import monkAndFriends
def test_all():
    assert monkAndFriends(3, 3, [1,2,3]) == ['NO','NO','NO']
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
