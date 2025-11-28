"""Test cases"""
import sys
sys.path.append('..')
from solution import minimumRecolors

def test_all():
    assert minimumRecolors("WBBWWBBWBW", 7) == 3
    assert minimumRecolors("WBWBBBW", 2) == 0
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
