"""Test cases"""
import sys
sys.path.append('..')
from solution import findMaxConsecutiveOnes
def test_all():
    assert findMaxConsecutiveOnes([1,0,1,1,0]) == 4
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
