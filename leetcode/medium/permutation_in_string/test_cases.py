"""Test cases"""
import sys
sys.path.append('..')
from solution import checkInclusion

def test_all():
    assert checkInclusion("ab", "eidbaooo") == True
    assert checkInclusion("ab", "eidboaoo") == False
    assert checkInclusion("a", "ab") == True
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
