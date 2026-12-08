class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        longest = 0
        max_freq = 0
        counts = {}
        for right, char in enumerate(s):
            counts[char] = counts.get(char, 0) + 1

            max_freq = max(max_freq, counts[char])

            if right - left + 1 - max_freq > k:
                counts[s[left]] -= 1
                left += 1
                continue

            longest = max(longest, right - left + 1)

        return longest                
