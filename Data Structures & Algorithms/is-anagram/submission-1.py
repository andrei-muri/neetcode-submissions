class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        alphabet_counter = [0] * 26
        size_strings = len(s)
        if size_strings != len(t):
            return False
        for i in range(0, size_strings):
            alphabet_counter[ord(s[i]) - ord('a')] = alphabet_counter[ord(s[i]) - ord('a')] + 1
            alphabet_counter[ord(t[i]) - ord('a')] = alphabet_counter[ord(t[i]) - ord('a')] - 1

        for count in alphabet_counter:
            if count != 0:
                return False

        return True
        
        