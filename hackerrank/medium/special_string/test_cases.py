"""Test cases"""
import sys
sys.path.append('..')
from solution import substrCount
def test_all():
    assert substrCount(5, "asasd") == 7
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
