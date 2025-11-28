"""Test cases"""
import sys
sys.path.append('..')
from solution import minWindow

def test_all():
    assert minWindow("ADOBECODEBANC", "ABC") == "BANC"
    assert minWindow("a", "a") == "a"
    assert minWindow("a", "aa") == ""
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
