"""Test cases"""
import sys
sys.path.append('..')
from solution import minWindow
def test_all():
    assert minWindow("abcdebdde", "bde") == "bcde"
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
