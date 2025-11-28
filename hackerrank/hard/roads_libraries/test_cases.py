"""Test cases"""
import sys
sys.path.append('..')
from solution import roadsAndLibraries
def test_all():
    assert roadsAndLibraries(3, 2, 1, [[1,2],[3,1],[2,3]]) == 4
    print("✅ All tests passed!")
if __name__ == "__main__":
    test_all()
