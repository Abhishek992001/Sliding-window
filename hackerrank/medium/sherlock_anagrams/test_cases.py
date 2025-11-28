"""Test cases"""
import sys
sys.path.append('..')
from solution import sherlockAndAnagrams
def test_all():
    assert sherlockAndAnagrams("abba") == 4
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
