"""Test cases"""
import sys
sys.path.append('..')
from solution import dietPlanPerformance

def test_all():
    assert dietPlanPerformance([1,2,3,4,5], 1, 3, 3) == 0
    assert dietPlanPerformance([3,2], 2, 0, 1) == 1
    assert dietPlanPerformance([6,5,0,0], 2, 1, 5) == 0
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
