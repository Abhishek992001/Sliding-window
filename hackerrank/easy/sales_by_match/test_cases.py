"""Test cases"""
import sys
sys.path.append('..')
from solution import sockMerchant
def test_all():
    assert sockMerchant(9, [10,20,20,10,10,30,50,10,20]) == 3
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
