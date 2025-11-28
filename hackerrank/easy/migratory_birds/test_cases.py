"""Test cases"""
import sys
sys.path.append('..')
from solution import migratoryBirds
def test_all():
    assert migratoryBirds([1,4,4,4,5,3]) == 4
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
