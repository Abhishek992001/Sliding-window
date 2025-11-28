"""Test cases"""
import sys
sys.path.append('..')
from solution import balancedString
def test_all():
    assert balancedString("QWER") == 0
    assert balancedString("QQWE") == 1
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
