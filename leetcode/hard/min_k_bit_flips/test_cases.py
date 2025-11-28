"""Test cases"""
import sys
sys.path.append('..')
from solution import minKBitFlips
def test_all():
    assert minKBitFlips([0,1,0], 1) == 2
    assert minKBitFlips([1,1,0], 2) == -1
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
