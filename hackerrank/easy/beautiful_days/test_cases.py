"""Test cases"""
import sys
sys.path.append('..')
from solution import beautifulDays
def test_all():
    assert beautifulDays(20, 23, 6) == 2
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
