"""Test cases"""
import sys
sys.path.append('..')
from solution import lengthOfLongestSubstringKDistinct
def test_all():
    assert lengthOfLongestSubstringKDistinct("eceba", 2) == 3
    assert lengthOfLongestSubstringKDistinct("aa", 1) == 2
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
