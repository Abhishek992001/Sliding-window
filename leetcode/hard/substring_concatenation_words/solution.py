"""LeetCode - Substring with Concatenation of All Words"""

def findSubstring(s, words):
    """Find all starting indices of concatenated words."""
    if not s or not words:
        return []
    
    word_len = len(words[0])
    word_count = len(words)
    total_len = word_len * word_count
    word_map = {}
    
    for word in words:
        word_map[word] = word_map.get(word, 0) + 1
    
    result = []
    
    for i in range(len(s) - total_len + 1):
        seen = {}
        j = 0
        
        while j < word_count:
            word_index = i + j * word_len
            word = s[word_index:word_index + word_len]
            
            if word not in word_map:
                break
            
            seen[word] = seen.get(word, 0) + 1
            
            if seen[word] > word_map[word]:
                break
            
            j += 1
        
        if j == word_count:
            result.append(i)
    
    return result

if __name__ == "__main__":
    print(findSubstring("barfoothefoobarman", ["foo","bar"]))  # [0, 9]
    print(findSubstring("wordgoodgoodgoodbestword", ["word","good","best","word"]))  # []
