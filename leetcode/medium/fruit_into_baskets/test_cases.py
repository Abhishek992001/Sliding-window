"""Test cases"""
import sys
sys.path.append('..')
from solution import totalFruit

def test_all():
    assert totalFruit([1,2,1]) == 3
    assert totalFruit([0,1,2,2]) == 3
    assert totalFruit([1,2,3,2,2]) == 4
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
