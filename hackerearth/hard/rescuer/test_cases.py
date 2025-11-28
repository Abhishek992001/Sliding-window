"""Test cases"""
import sys
sys.path.append('..')
from solution import rescuer
def test_all():
    assert rescuer([1,2,3,4,5], 11) == 3
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
