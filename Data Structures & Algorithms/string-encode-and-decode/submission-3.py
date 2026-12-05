class Solution:
    key = "a"
    delimiter = chr(257)

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return chr(258)
        
        encodeds = [[] for _ in range(len(strs))]
        for i, word in enumerate(strs):
            for char in word:
                encodeds[i].append(chr(ord(char) ^ ord(self.key)))
    
        return self.delimiter.join(["".join(encoded) for encoded in encodeds])


    def decode(self, s: str) -> List[str]:
        if s == chr(258):
            return []

        strs = s.split(self.delimiter)
        decodeds = [[] for _ in range(len(strs))]
        for i, word in enumerate(strs):
            for char in word:
                decodeds[i].append(chr(ord(char) ^ ord(self.key)))

        return ["".join(decoded) for decoded in decodeds]