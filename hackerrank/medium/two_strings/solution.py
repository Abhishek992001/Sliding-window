"""HackerRank - Two Strings"""
def twoStrings(s1, s2):
    return "YES" if set(s1) & set(s2) else "NO"

if __name__ == "__main__":
    print(twoStrings("hello", "world"))  # YES
    print(twoStrings("hi", "world"))  # NO
