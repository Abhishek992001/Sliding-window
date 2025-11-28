"""Test cases for Longest Nice Substring"""
import sys
sys.path.append('..')
from solution import longestNiceSubstring

def test_all():
    assert longestNiceSubstring("YazaAay") == "aAa"
    assert longestNiceSubstring("Bb") == "Bb"
    assert longestNiceSubstring("c") == ""
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_all()
