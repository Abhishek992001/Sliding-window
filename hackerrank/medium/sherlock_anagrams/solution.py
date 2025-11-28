"""HackerRank - Sherlock and Anagrams"""
from collections import Counter

def sherlockAndAnagrams(s):
    count = 0
    for length in range(1, len(s)):
        freq_map = {}
        for i in range(len(s) - length + 1):
            substring = ''.join(sorted(s[i:i+length]))
            freq_map[substring] = freq_map.get(substring, 0) + 1
        for freq in freq_map.values():
            count += (freq * (freq - 1)) // 2
    return count

if __name__ == "__main__":
    print(sherlockAndAnagrams("abba"))  # 4
