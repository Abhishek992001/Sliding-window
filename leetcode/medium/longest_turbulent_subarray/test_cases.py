"""Test cases"""
import sys
sys.path.append('..')
from solution import maxTurbulenceSize
def test_all():
    assert maxTurbulenceSize([9,4,2,10,7,8,8,1,9]) == 5
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
