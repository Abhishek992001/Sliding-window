"""Test cases"""
import sys
sys.path.append('..')
from solution import twoStrings
def test_all():
    assert twoStrings("hello", "world") == "YES"
    assert twoStrings("hi", "world") == "NO"
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
