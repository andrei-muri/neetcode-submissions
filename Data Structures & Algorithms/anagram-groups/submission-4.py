from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for word in strs:
            counter = [0] * 26
            for letter in word:
                ascii_code = ord(letter)
                counter[ascii_code - 97] = counter[ascii_code - 97] + 1

            groups[tuple(counter)].append(word)
        
        return list(groups.values())
            